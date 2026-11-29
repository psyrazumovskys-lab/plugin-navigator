// Поиск: сначала имя, фирма, семейство и тип обработки; совпадения только
// в описании — отдельным свёрнутым блоком. Регрессия 3.34.0: запрос
// «adaptive» выдавал все ревербераторы, у которых слово встретилось в тексте.
const fs = require('fs');
const { JSDOM, VirtualConsole } = require('jsdom');
const path = require('path');

const html = fs.readFileSync(path.join(__dirname, '..', 'Plugin_Navigator_Full.html'), 'utf8');
const errors = [];
const vc = new VirtualConsole();
vc.on('jsdomError', (e) => errors.push(e.message));
const dom = new JSDOM(html, {
  runScripts: 'dangerously', resources: 'usable',
  url: 'http://pn-search.local/', pretendToBeVisual: true, virtualConsole: vc,
  beforeParse(w) { w.scrollTo = () => {}; },
});
const w = dom.window;
const d = w.document;
const wait = (n = 0) => new Promise((r) => setTimeout(r, n));
const fails = [];
const ok = (cond, label) => { if (!cond) fails.push(label); };
const cards = () => [...d.querySelectorAll('.catalog-results > .grid .plugin-card h3')].map((x) => x.textContent);
const descCards = () => [...d.querySelectorAll('.desc-block .plugin-card h3')].map((x) => x.textContent);
const search = async (q) => {
  const input = d.querySelector('#search');
  input.value = q;
  input.dispatchEvent(new w.Event('input', { bubbles: true }));
  await wait(150);
};

async function run() {
  await wait(300);
  d.querySelector('[data-view="plugins"]').click();
  await wait(80);

  // 1. «adaptive» — точные совпадения по названию/типу, а не все ревербы.
  await search('adaptive');
  const adaptive = cards();
  ok(adaptive[0] === 'ADAPTIVERB', 'adaptive: первым должен быть ADAPTIVERB, а не ' + adaptive[0]);
  ok(adaptive.length <= 4, 'adaptive: слишком много точных совпадений — ' + adaptive.length);
  ok(!adaptive.includes('FabFilter Pro-R'), 'adaptive: Pro-R не должен попадать в точные');
  ok(descCards().includes('FabFilter Pro-R'), 'adaptive: Pro-R должен быть в блоке «по описанию»');
  ok(d.querySelector('.count').textContent.includes('по описанию'), 'adaptive: нет счётчика совпадений по описанию');

  // 2. «pro-r» — имя важнее описания.
  await search('pro-r');
  const pro = cards();
  ok(pro.includes('FabFilter Pro-R') || pro.includes('Pro-R 2'), 'pro-r: FabFilter Pro-R пропал');
  ok(pro.length < 20, 'pro-r: слишком широкий результат — ' + pro.length);

  // 3. Точное имя — первым.
  await search('waves h-reverb');
  ok(cards()[0] === 'Waves H-Reverb', 'waves h-reverb: первым должен быть Waves H-Reverb');

  // 4. Пустой запрос возвращает каталог.
  await search('zzzz-ничего');
  ok(d.querySelector('.empty') || cards().length === 0, 'нет состояния «ничего не найдено»');
  await search('');
  ok(cards().length > 0, 'после сброса каталог не вернулся');

  ok(errors.length === 0, 'jsdom errors: ' + errors.join('; '));
  if (fails.length) {
    console.log(JSON.stringify({ status: 'FAIL', fails }, null, 1));
    process.exit(1);
  }
  console.log(JSON.stringify({ status: 'PASS', checks: 12 }));
}

run().catch((e) => { console.error(e); process.exit(1); });
