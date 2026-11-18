// Короткая проверка мультивыбора в фильтрах каталога:
// две галочки производителя дают OR, выбранное видно чипами и снимается по одному.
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
  url: 'http://pn-multi.local/', pretendToBeVisual: true, virtualConsole: vc,
});
const w = dom.window;
const d = w.document;
const wait = (n = 0) => new Promise((r) => setTimeout(r, n));
const fails = [];
const ok = (cond, label, extra = '') => { if (!cond) fails.push(label + (extra ? ' — ' + extra : '')); };

function boxes(id) { return [...d.querySelectorAll(`[data-mf="${id}"]`)]; }
function setMulti(id, values) {
  const all = boxes(id);
  if (!all.length) throw new Error('нет мультифильтра ' + id);
  for (const b of all) b.checked = values.includes(b.value);
  const trigger = all.find((b) => b.checked) || all[0];
  trigger.dispatchEvent(new w.Event('change', { bubbles: true }));
}
function chips(k) {
  return [...d.querySelectorAll(`[data-clear-filter="${k}"][data-clear-value]`)].map((b) => b.dataset.clearValue);
}

async function run() {
  await wait(300);
  const DB = JSON.parse(d.querySelector('#db').textContent);
  d.querySelector('[data-view="plugins"]').click();
  await wait(50);

  const devs = DB.plugins.map((p) => p.developer).filter(Boolean);
  const a = devs.find((x) => DB.plugins.filter((p) => p.developer === x).length > 1);
  const b = devs.find((x) => x !== a && DB.plugins.some((p) => p.developer === x));
  ok(!!a && !!b, 'нужны два производителя с плагинами');
  if (!a || !b) return;

  setMulti('devFilter', [a, b]);
  await wait(30);
  const expected = DB.plugins.filter((p) => p.developer === a || p.developer === b).length;
  ok(w.filtered().length === expected, `OR двух производителей: ${w.filtered().length} вместо ${expected}`);
  ok(chips('developer').length === 2, `чипов производителя: ${chips('developer').length}, ждём 2`);

  // Снимаем один чип — остаётся второй производитель, а не весь список.
  const chip = [...d.querySelectorAll('[data-clear-filter="developer"][data-clear-value]')]
    .find((x) => x.dataset.clearValue === a) || [...d.querySelectorAll('[data-clear-filter="developer"][data-clear-value]')][0];
  chip.click();
  await wait(30);
  const left = chips('developer');
  ok(left.length === 1, `после снятия чипа осталось ${left.length}, ждём 1`);
  const remaining = left[0];
  const exp2 = DB.plugins.filter((p) => p.developer === remaining).length;
  ok(w.filtered().length === exp2, `после снятия чипа ${w.filtered().length} вместо ${exp2}`);

  const clearAll = d.querySelector('#clearAllFilters');
  ok(!!clearAll, 'нет кнопки «Сбросить все»');
  if (clearAll) {
    clearAll.click();
    await wait(30);
    ok(chips('developer').length === 0, 'после «Сбросить все» остались чипы');
    ok(w.filtered().length === DB.plugins.length, `после сброса ${w.filtered().length} вместо ${DB.plugins.length}`);
  }

  ok(!errors.length, 'ошибки страницы', errors.slice(0, 2).join(' | '));
  const out = { status: fails.length ? 'FAIL' : 'PASS', version: DB.version, developerA: a, developerB: b, fails };
  console.log(JSON.stringify(out, null, 1));
  process.exitCode = fails.length ? 1 : 0;
}
run().catch((e) => { console.error(e); process.exitCode = 1; });
