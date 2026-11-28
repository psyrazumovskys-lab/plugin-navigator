// Проверка смежных категорий: плагин, который умеет больше, виден и там,
// но отдельным блоком «Также подходит» и с пометкой основной категории.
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
  url: 'http://pn-secondary.local/', pretendToBeVisual: true, virtualConsole: vc,
});
const w = dom.window;
const d = w.document;
const wait = (n = 0) => new Promise((r) => setTimeout(r, n));
const fails = [];
const ok = (cond, label, extra = '') => { if (!cond) fails.push(label + (extra ? ' — ' + extra : '')); };

async function run() {
  await wait(300);
  const DB = JSON.parse(d.querySelector('#db').textContent);
  d.querySelector('[data-view="plugins"]').click();
  await wait(50);

  const withAlso = DB.plugins.filter((p) => (p.also || []).length);
  ok(withAlso.length === 112, `плагинов со смежными категориями: ${withAlso.length}, ждём 112`);
  ok(withAlso.reduce((n, p) => n + p.also.length, 0) === 149, 'связей со смежными категориями не 149');

  const target = withAlso[0];
  const secCat = target.also[0].category;
  const sel = d.querySelector('#catFilter');
  ok(!!sel, 'нет фильтра категорий');
  if (!sel) return;
  sel.value = secCat;
  sel.dispatchEvent(new w.Event('change', { bubbles: true }));
  await wait(80);

  const all = w.filtered().map((p) => p.name);
  ok(all.includes(target.name), `«${target.name}» не виден в смежной категории ${secCat}`);
  const mainNames = w.filtered().filter((p) => p.category === secCat).map((p) => p.name);
  ok(!mainNames.includes(target.name), 'смежный плагин попал в основной список');

  const block = d.querySelector('.also-block');
  ok(!!block, 'нет блока «Также подходит»');
  if (block) {
    ok(/Также подходит/.test(block.textContent), 'у блока нет заголовка');
    const card = block.querySelector(`[data-plugin="${target.name.replace(/"/g, '\\"')}"]`);
    ok(!!card, `в блоке «Также подходит» нет карточки ${target.name}`);
    if (card) ok(/основное/i.test(card.textContent), 'на карточке нет пометки основной категории');
    const grid = d.querySelector('.catalog-results > .grid');
    ok(!grid || !grid.querySelector(`[data-plugin="${target.name.replace(/"/g, '\\"')}"]`), 'смежная карточка осталась в основном гриде');
  }

  const count = d.querySelector('.count')?.textContent || '';
  ok(/смежных/.test(count), `в счётчике нет «смежных»: ${count}`);

  const opt = [...sel.options].find((o) => o.value === secCat);
  ok(opt && /\+\d+/.test(opt.textContent), `в счётчике категории нет «+N»: ${opt && opt.textContent}`);

  const famSel = d.querySelector('#famFilter');
  const groups = [...famSel.querySelectorAll('optgroup')].map((g) => g.label);
  ok(groups.includes('Типы обработки'), `нет группы «Типы обработки»: ${groups.join(' / ')}`);
  if (DB.families.some((f) => f.category === secCat && f.name.includes(' — '))) {
    ok(groups.includes('Полки производителей'), 'нет группы «Полки производителей»');
  }

  // Поиск знает про смежные категории: название категории находит плагин.
  sel.value = '';
  sel.dispatchEvent(new w.Event('change', { bubbles: true }));
  await wait(50);
  const label = w.eval('catLabel(' + JSON.stringify(secCat) + ')');
  w.eval('state.query=' + JSON.stringify(label.toLowerCase()));
  const found = w.filtered().map((p) => p.name);
  ok(found.includes(target.name), `поиск по «${label}» не находит ${target.name}`);
  w.eval('state.query=""');

  if (errors.length) fails.push('ошибки страницы: ' + errors.slice(0, 3).join(' | '));
  console.log(JSON.stringify({ status: fails.length ? 'FAIL' : 'PASS', secondaryPlugins: withAlso.length, links: withAlso.reduce((n, p) => n + p.also.length, 0), fails }, null, 1));
  if (fails.length) process.exitCode = 1;
}

run().catch((e) => { console.error(e); process.exit(1); });
