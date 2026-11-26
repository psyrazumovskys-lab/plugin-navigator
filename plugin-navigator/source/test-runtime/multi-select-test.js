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

  // «Выбрать все» + сохранение прокрутки и поиска внутри меню.
  const openBox = d.querySelector('#devFilter');
  openBox.open = true;
  const menu0 = openBox.querySelector('.mf-menu');
  menu0.scrollTop = 120;
  const search0 = openBox.querySelector('[data-mf-search]');
  search0.value = 'a';
  search0.dispatchEvent(new w.Event('input', { bubbles: true }));
  const firstDev = boxes('devFilter')[0];
  firstDev.checked = true;
  firstDev.dispatchEvent(new w.Event('change', { bubbles: true }));
  await wait(50);

  const box1 = d.querySelector('#devFilter');
  ok(box1.querySelector('.mf-menu').scrollTop === 120, `меню прыгнуло вверх: scrollTop ${box1.querySelector('.mf-menu').scrollTop}`);
  ok(box1.querySelector('[data-mf-search]').value === 'a', 'поиск внутри меню сбросился');

  const allBtn = box1.querySelector('[data-mf-all]');
  ok(!!allBtn && !allBtn.disabled, 'нет кнопки «Выбрать все»');
  if (allBtn) {
    allBtn.click();
    await wait(50);
    ok(w.filtered().length === DB.plugins.length, `«Выбрать все»: ${w.filtered().length} вместо ${DB.plugins.length}`);
    const sum = d.querySelector('#devFilter summary').textContent;
    ok(/все/i.test(sum), `в подписи меню нет «все»: ${sum}`);
    const allChips = [...d.querySelectorAll('[data-clear-filter="developer"]')];
    ok(allChips.length === 1 && /Все производители/.test(allChips[0].textContent), 'нет одного итогового чипа на всех производителей');
  }

  const clearBtn = d.querySelector('#devFilter [data-mf-clear]');
  ok(!!clearBtn, 'нет кнопки «Снять всё»');
  if (clearBtn) {
    clearBtn.click();
    await wait(50);
    ok(boxes('devFilter').every((b) => !b.checked), 'после «Снять всё» остались галочки');
    ok(chips('developer').length === 0, 'после «Снять всё» остались чипы');
    ok(w.filtered().length === DB.plugins.length, 'после «Снять всё» каталог не вернулся целиком');
  }

  // Настоящий клик по выпадающему списку: summary открывает меню, галочка применяет фильтр.
  const sumDev = d.querySelector('#devFilter summary');
  if (d.querySelector('#devFilter').open) { sumDev.click(); await wait(40); }
  ok(d.querySelector('#devFilter').open === false, 'список производителей должен быть закрыт перед проверкой');
  sumDev.click();
  await wait(30);
  ok(d.querySelector('#devFilter').open === true, 'клик по summary не открыл список производителей');
  ok(w.eval('state.multiOpen') === 'devFilter', 'открытый список не запомнился: ' + w.eval('state.multiOpen'));
  const pickDev = d.querySelector('#devFilter [data-mf]');
  pickDev.click();
  await wait(50);
  ok(w.eval('state.developer').includes(pickDev.value), 'клик по галочке не применил производителя: ' + JSON.stringify(w.eval('state.developer')));
  ok(d.querySelector('#devFilter').open === true, 'после выбора список закрылся');
  ok(d.querySelector('#devFilter .mf-menu').scrollHeight > 0 || d.querySelector('#devFilter .mf-menu').children.length > 0, 'меню пустое');

  ok(!errors.length, 'ошибки страницы', errors.slice(0, 2).join(' | '));
  const out = { status: fails.length ? 'FAIL' : 'PASS', version: DB.version, developerA: a, developerB: b, fails };
  console.log(JSON.stringify(out, null, 1));
  process.exitCode = fails.length ? 1 : 0;
}
run().catch((e) => { console.error(e); process.exitCode = 1; });
