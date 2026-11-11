// Проверка раздела «Основы сведения» в собранном приложении
const fs = require('fs');
const path = require('path');
const { JSDOM, VirtualConsole } = require('jsdom');
const html = fs.readFileSync(path.join(__dirname, '..', 'Plugin_Navigator_Full.html'), 'utf8');
const errors = [];
const vc = new VirtualConsole();
vc.on('jsdomError', e => errors.push(e.message));
const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true, url: 'http://localhost/', virtualConsole: vc });
const w = dom.window, d = w.document;
w.scrollTo = () => {};
const fail = m => { console.error('FAIL:', m); process.exit(1); };
const ok = m => console.log('ok -', m);
const E = code => w.eval(code);
const $ = s => d.querySelector(s);
const $$ = s => [...d.querySelectorAll(s)];

(async () => {
  await new Promise(r => setTimeout(r, 400));
  if (errors.length) fail('ошибки скрипта: ' + errors[0]);
  const count = E('DB.guides.length');
  if (count !== 14) fail('ожидалось 14 гайдов, есть ' + count);
  ok('14 гайдов в базе');

  const ids = E('JSON.stringify(DB.guides.map(g=>g.id))');
  if (new Set(JSON.parse(ids)).size !== 14) fail('id гайдов не уникальны');

  // каждый гайд имеет все блоки
  const blocks = JSON.parse(E(`JSON.stringify(DB.guides.map(g=>({id:g.id,why:!!g.why&&g.why.length>40,hear:g.hear.length,steps:g.steps.length,controls:g.controls.length,table:g.table.length,mistakes:g.mistakes.length,quiz:g.quiz.length,terms:g.terms.length,cats:g.categories.length})))`));
  for (const b of blocks) {
    if (!b.why) fail(b.id + ': пустой блок «зачем»');
    for (const k of ['hear', 'controls', 'table', 'mistakes', 'quiz', 'terms']) if (b[k] < 3) fail(b.id + ': мало данных в ' + k + ' (' + b[k] + ')');
    if (b.steps < 5) fail(b.id + ': мало шагов');
    if (b.cats < 1) fail(b.id + ': нет категорий');
  }
  ok('у каждого гайда десять блоков');

  const bad = JSON.parse(E(`JSON.stringify(DB.guides.filter(g=>!DB.guideLevels.includes(g.level)||!DB.guideTopics.includes(g.topic)).map(g=>g.id))`));
  if (bad.length) fail('недопустимые метки: ' + bad.join(','));

  // сетка через навигацию
  const navBtn = $$('#nav button').find(b => b.dataset.view === 'guides');
  if (!navBtn) fail('нет пункта «Основы сведения» в сайдбаре');
  navBtn.click();
  if (!d.querySelector('.guide-grid')) fail('сетка не отрисовалась');
  const cards = $$('.guide-card').length;
  if (cards !== 14) fail('в сетке ' + cards + ' карточек');
  ok('сетка: 14 карточек');

  // фильтр по уровню
  const lvl = $$('[data-guide-level]').find(b => b.dataset.guideLevel === 'Новичок');
  lvl.click();
  const beginner = $$('.guide-card').length;
  if (beginner !== 5) fail('фильтр «Новичок» дал ' + beginner);
  $$('[data-guide-level]')[0].click();
  ok('фильтр по уровню работает');

  // поиск
  const s = $('#guideSearch');
  s.value = 'компресс';
  s.dispatchEvent(new w.Event('input', { bubbles: true }));
  const found = $$('.guide-card').length;
  if (found < 2) fail('поиск нашёл ' + found);
  s.value = '';
  s.dispatchEvent(new w.Event('input', { bubbles: true }));
  ok('поиск по гайдам работает');

  // карточка гайда
  $$('[data-open-guide]').find(b => b.dataset.openGuide === 'compression').click();
  if (!d.querySelector('.guide-title')) fail('страница гайда не отрисовалась');
  for (const sel of ['.guide-block', '.steps li', '.guide-table tbody tr', '.quiz', '.guide-nav', '.guide-block [data-guide-cat]']) {
    if (!d.querySelector(sel)) fail('нет блока ' + sel);
  }
  if (!/Компрессия/.test(d.querySelector('.guide-title').textContent)) fail('открылся не тот гайд');
  ok('карточка гайда: шаги, таблица, самопроверка, термины, навигация');

  // отметка «прочитано»
  if (!JSON.parse(w.localStorage.getItem('pn-guides-read')).includes('compression')) fail('гайд не отмечен прочитанным');
  ok('прогресс сохраняется');

  // ссылка в каталог по категории
  d.querySelector('[data-guide-cat]').click();
  if (!d.querySelector('#catFilter') || !d.querySelector('#catFilter').value) fail('переход в каталог не сработал');
  if (!/Каталог плагинов/.test($('#content').textContent)) fail('каталог не открылся');
  ok('переход в каталог по категории');

  // инструмент ИИ
  const tool = JSON.parse(JSON.stringify(w.getGuide('компрессия')));
  if (!tool || tool.id !== 'compression' || !tool.steps.length) fail('getGuide не вернул гайд');
  if (w.getGuide('такого нет') !== null) fail('getGuide должен возвращать null');
  ok('get_guide(topic) работает');

  const ctx = w.guideContext('компрессия');
  if (!ctx.text || !ctx.text.includes('Компрессия')) fail('контекст ИИ не подхватил гайд');
  const ctx2 = w.guideContext('реверберация');
  if (!ctx2.text || !/Реверберация/.test(ctx2.hint)) fail('контекст ИИ не подхватил пространство');
  ok('ИИ подхватывает гайд в контекст');

  const catsBad = JSON.parse(E(`JSON.stringify(DB.guides.flatMap(g=>g.categories.filter(c=>!DB.plugins.some(p=>p.category===c))).map(c=>c))`));
  if (catsBad.length) fail('нет категорий в базе: ' + [...new Set(catsBad)].join(', '));
  ok('категории гайдов совпадают с базой');

  if (errors.length) fail('ошибки скрипта: ' + errors[0]);
  console.log('PASS guides');
})();
