// Проверка пояснений к фильтрам: категория и семейство объясняют себя
// под фильтрами, до списка плагинов. Полка производителя честно называется полкой.
const fs = require('fs');
const { JSDOM, VirtualConsole } = require('jsdom');
const path = require('path');

const html = fs.readFileSync(path.join(__dirname, '..', 'Plugin_Navigator_Full.html'), 'utf8');
const errors = [];
const vc = new VirtualConsole();
vc.on('jsdomError', (e) => errors.push(e.message));
vc.on('error', (e) => errors.push(String(e)));
const dom = new JSDOM(html, {
  runScripts: 'dangerously', resources: 'usable',
  url: 'http://pn-explain.local/', pretendToBeVisual: true, virtualConsole: vc,
});
const w = dom.window;
const d = w.document;
const wait = (n = 0) => new Promise((r) => setTimeout(r, n));
const fails = [];
const ok = (cond, label, extra = '') => { if (!cond) fails.push(label + (extra ? ' — ' + extra : '')); };
const pick = (sel, value) => {
  const el = d.querySelector(sel);
  el.value = value;
  el.dispatchEvent(new w.Event('change', { bubbles: true }));
};

async function run() {
  await wait(300);
  const DB = JSON.parse(d.querySelector('#db').textContent);
  d.querySelector('[data-view="plugins"]').click();
  await wait(60);

  ok(!d.querySelector('.explain'), 'при пустом фильтре пояснение не должно показываться');

  // Категория.
  pick('#catFilter', 'Dynamics');
  await wait(60);
  const cat = DB.categoryPlain['Dynamics'];
  let panel = d.querySelector('.explain');
  ok(!!panel, 'нет пояснения при выбранной категории');
  if (panel) {
    const text = panel.textContent;
    ok(text.includes(cat.what), 'нет блока «что это» категории');
    ok(text.includes(cat.diff), 'нет блока «чем отличается» категории');
    ok(/категория/.test(text), 'категория не подписана');
  }

  // Семейство.
  const famName = 'Opto-компрессоры';
  pick('#famFilter', famName);
  await wait(60);
  const fam = DB.familyPlain['Dynamics||' + famName];
  panel = d.querySelector('.explain');
  ok(!!panel, 'нет пояснения при выбранном семействе');
  if (panel) {
    const text = panel.textContent;
    ok(text.includes(fam.what), 'нет «что это» семейства');
    ok(text.includes(fam.why), 'нет «зачем» семейства');
    ok(text.includes(fam.hear), 'нет «что услышишь» семейства');
    ok(text.includes(fam.diff), 'нет «чем отличается» семейства');
    ok(/оптическ/i.test(text), 'в тексте opto нет объяснения оптического элемента');
  }

  // Подсказка в самом выпадающем списке — до выбора.
  pick('#catFilter', 'Dynamics');
  await wait(40);
  const shelfFam = DB.families.find((f) => f.category === 'Dynamics' && f.name.includes(' — ')).name;
  pick('#famFilter', shelfFam);
  await wait(60);
  panel = d.querySelector('.explain');
  ok(!!panel && /полка производителя/.test(panel.textContent), 'полка производителя не подписана как полка');
  ok(!!panel && /Не тип обработки/.test(panel.textContent), 'полка не объясняет, что это не тип');

  const opt = [...d.querySelectorAll('#famFilter option')].find((o) => o.value === 'Opto-компрессоры');
  ok(!!opt && !!opt.getAttribute('title'), 'у опции семейства нет title-подсказки');

  // Сброс фильтров убирает панель.
  pick('#catFilter', '');
  await wait(60);
  ok(!d.querySelector('.explain'), 'после сброса категории пояснение осталось');

  if (errors.length) fails.push('ошибки страницы: ' + errors.slice(0, 3).join(' | '));
  console.log(JSON.stringify({ status: fails.length ? 'FAIL' : 'PASS', families: Object.keys(DB.familyPlain || {}).length, categories: Object.keys(DB.categoryPlain || {}).length, fails }, null, 1));
  if (fails.length) process.exitCode = 1;
}

run().catch((e) => { console.error(e); process.exit(1); });
