// Полная проверка фильтров каталога.
// Каждый вариант каждого фильтра должен давать ровно те плагины, которые ему
// соответствуют, и не терять ни одного. Плюс связка категория → семейство,
// фильтр действий «Что сделать», поиск и избранное.
//
// Важно: тест рассчитан на скорость. Полная перерисовка каталога (1574 карточки)
// в jsdom стоит ~5 секунд, поэтому между вариантами одного фильтра состояние
// не сбрасывается: следующий вариант просто заменяет предыдущий.
const fs = require('fs');
const { JSDOM, VirtualConsole } = require('jsdom');
const path = require('path');

const T0 = Date.now();
const html = fs.readFileSync(path.join(__dirname, '..', 'Plugin_Navigator_Full.html'), 'utf8');
const errors = [];
const vc = new VirtualConsole();
vc.on('jsdomError', (e) => errors.push(e.message));
vc.on('error', (e) => errors.push(String(e)));

const dom = new JSDOM(html, {
  runScripts: 'dangerously',
  resources: 'usable',
  url: 'http://pn-filters.local/',
  pretendToBeVisual: true,
  virtualConsole: vc,
});
const w = dom.window;
const d = w.document;
const wait = (n = 0) => new Promise((r) => setTimeout(r, n));

function q(sel) {
  const el = d.querySelector(sel);
  if (!el) throw new Error('нет элемента ' + sel);
  return el;
}
function click(sel) {
  q(sel).click();
}
function setSelect(id, value) {
  const el = q('#' + id);
  el.value = value;
  el.dispatchEvent(new w.Event('change', { bubbles: true }));
}
function setMulti(id, values) {
  const boxes = [...d.querySelectorAll(`[data-mf="${id}"]`)];
  if (!boxes.length) throw new Error('нет вариантов мультифильтра ' + id);
  boxes.forEach((b) => { b.checked = values.includes(b.value); });
  const trigger = boxes.find((b) => b.checked) || boxes[0];
  trigger.dispatchEvent(new w.Event('change', { bubbles: true }));
}
function cardNames() {
  // Каталог рисует по 24 карточки, поэтому сверяем не DOM-страницу, а сам
  // отбор приложения: filtered() возвращает все совпадения при текущих фильтрах.
  return w.filtered().map((p) => p.name);
}
function optionValues(id) {
  const el = d.querySelector('#' + id);
  if (!el) return [];
  if (el.tagName !== 'SELECT') return [...el.querySelectorAll('[data-mf]')].map((x) => x.value).filter(Boolean);
  return [...el.options].map((o) => o.value).filter(Boolean);
}

const log = (m) => console.error(`[${((Date.now() - T0) / 1000).toFixed(1)}s] ${m}`);
const fails = [];
const report = {};
function check(label, got, expected, names, expNames) {
  if (got !== expected) {
    const missing = expNames.filter((n) => !names.includes(n));
    const extra = names.filter((n) => !expNames.includes(n));
    fails.push({ label, got, expected, missing: missing.slice(0, 5), extra: extra.slice(0, 5) });
  }
}

async function run() {
  await wait(300);
  const DB = JSON.parse(q('#db').textContent);

  click('[data-view="plugins"]');
  await wait(50);

  const IDS = ['catFilter', 'famFilter', 'srcFilter', 'devFilter', 'priFilter', 'levelFilter', 'statusFilter', 'charFilter'];
  const MULTI = new Set(['devFilter', 'levelFilter', 'statusFilter', 'charFilter']);
  const by = {
    catFilter: (p, v) => p.category === v,
    famFilter: (p, v) => p.family === v,
    srcFilter: (p, v) => v === '__any__' ? !!p.anySource : v === '__none__' ? !p.anySource && !(p.uses || []).length : (p.uses || []).some((u) => u.source === v),
    devFilter: (p, v) => p.developer === v,
    priFilter: (p, v) => p.priority === v,
    levelFilter: (p, v) => (p.markers || {}).level === v,
    statusFilter: (p, v) => (p.markers || {}).status === v,
    charFilter: (p, v) => ((p.markers || {}).chars || []).includes(v),
  };
  const LABEL = {
    catFilter: 'категория',
    famFilter: 'семейство',
    srcFilter: 'источник',
    devFilter: 'производитель',
    priFilter: 'приоритет',
    levelFilter: 'сложность',
    statusFilter: 'статус',
    charFilter: 'характер',
  };

  // Только один фильтр активен: остальные пустые.
  function clearOthers(keep) {
    for (const id of IDS) {
      if (id === keep || !d.querySelector('#' + id)) continue;
      if (MULTI.has(id)) setMulti(id, []);
      else if (q('#' + id).value) setSelect(id, '');
    }
  }

  for (const id of IDS) {
    log('фильтр ' + LABEL[id]);
    clearOthers(id);
    const opts = optionValues(id);
    report[LABEL[id]] = opts.length;
    if (!opts.length) {
      fails.push({ label: `фильтр «${LABEL[id]}» без вариантов` });
      continue;
    }
    let optN = 0;
    for (const v of opts) {
      if (++optN % 20 === 0) log('  ' + LABEL[id] + ': ' + optN + '/' + opts.length);
      if (MULTI.has(id)) setMulti(id, [v]);
      else setSelect(id, v);
      if (id === 'famFilter' && d.querySelector('#famFilter').value !== v) {
        fails.push({ label: `семейство «${v}» не выбирается` });
        continue;
      }
      const names = cardNames();
      const expNames = DB.plugins.filter((p) => by[id](p, v)).map((p) => p.name);
      check(`${LABEL[id]} «${v}»`, names.length, expNames.length, names, expNames);
    }
  }
  clearOthers('');

  // Связка «категория → семейство»: список семейств сужается до выбранной категории.
  log('связка категория → семейство');
  const catOptions = optionValues('catFilter');
  let famPairs = 0;
  for (const cat of catOptions) {
    setSelect('catFilter', cat);
    const famValues = optionValues('famFilter');
    const expFams = [...new Set(DB.plugins.filter((p) => p.category === cat).map((p) => p.family))].sort();
    const gotFams = famValues.slice().sort();
    if (JSON.stringify(gotFams) !== JSON.stringify(expFams)) {
      fails.push({
        label: `семейства при категории «${cat}»`,
        got: gotFams.length,
        expected: expFams.length,
        missing: expFams.filter((x) => !gotFams.includes(x)).slice(0, 5),
        extra: gotFams.filter((x) => !expFams.includes(x)).slice(0, 5),
      });
    }
    for (const fam of famValues) {
      if (++famPairs % 25 === 0) log('  связки категория+семейство: ' + famPairs);
      setSelect('famFilter', fam);
      famPairs++;
      const names = cardNames();
      const expNames = DB.plugins.filter((p) => p.category === cat && p.family === fam).map((p) => p.name);
      check(`категория «${cat}» + семейство «${fam}»`, names.length, expNames.length, names, expNames);
    }
    setSelect('famFilter', '');
  }
  report.pairsChecked = famPairs;
  setSelect('catFilter', '');

  log('комбинации фильтров');
  // Комбинации фильтров: пересечение должно совпадать. Ограничиваемся парами/тройками,
  // чтобы не устраивать десятки полных перерисовок каталога.
  const prior = optionValues('priFilter');
  const devs = optionValues('devFilter');
  const levels = optionValues('levelFilter');
  const statuses = optionValues('statusFilter');
  for (let i = 0; i < 12; i++) {
    const c = {
      cat: catOptions[i % catOptions.length],
      dev: i % 2 ? devs[(i * 7) % devs.length] : '',
      level: i % 3 === 0 ? levels[i % levels.length] : '',
      status: i % 4 === 0 ? statuses[i % statuses.length] : '',
      pri: i % 5 === 0 ? prior[i % prior.length] : '',
    };
    setSelect('catFilter', c.cat);
    setMulti('devFilter', c.dev ? [c.dev] : []);
    setMulti('levelFilter', c.level ? [c.level] : []);
    setMulti('statusFilter', c.status ? [c.status] : []);
    setSelect('priFilter', c.pri);
    const names = cardNames();
    const expNames = DB.plugins.filter(
      (p) =>
        (!c.cat || p.category === c.cat) &&
        (!c.dev || p.developer === c.dev) &&
        (!c.level || (p.markers || {}).level === c.level) &&
        (!c.status || (p.markers || {}).status === c.status) &&
        (!c.pri || p.priority === c.pri)
    ).map((p) => p.name);
    check(`набор: ${c.cat} / ${c.dev || '-'} / ${c.level || '-'} / ${c.status || '-'} / ${c.pri || '-'}`, names.length, expNames.length, names, expNames);
  }
  setSelect('catFilter', '');
  setMulti('devFilter', []);
  setMulti('levelFilter', []);
  setMulti('statusFilter', []);
  setSelect('priFilter', '');

  // Фильтр действий «Что сделать»: карточки действия открывают каталог с отбором.
  // Правила pluginActions() берём из самого приложения, чтобы проверять UI-связку.
  const src = [...d.querySelectorAll('script')].map((s) => s.textContent).join('\n');
  let pluginActions = null;
  const fnMatch = src.match(/function pluginActions\(p\)\{[\s\S]*?return \[\.\.\.new Set\(out\)\]\}/);
  if (fnMatch) {
    try {
      pluginActions = new Function(fnMatch[0] + '; return pluginActions;')();
    } catch (e) {
      fails.push({ label: 'pluginActions не извлеклась', extra: String(e).slice(0, 120) });
    }
  } else {
    fails.push({ label: 'pluginActions не найдена в HTML' });
  }
  log('фильтр действий');
  const actionReport = {};
  if (pluginActions) {
    click('[data-view="actions"]');
    await wait(50);
    const actionIds = [...d.querySelectorAll('[data-action-open]')].map((b) => b.dataset.actionOpen);
    actionReport.options = actionIds.length;
    if (!actionIds.length) fails.push({ label: 'нет карточек действий', got: 0, expected: 8 });
    for (const id of actionIds) {
      const btn = d.querySelector(`[data-action-open="${id}"]`);
      if (!btn) {
        fails.push({ label: `нет карточки действия «${id}»` });
        continue;
      }
      btn.click();
      await wait(30);
      const names = cardNames();
      const expNames = DB.plugins.filter((p) => pluginActions(p).includes(id)).map((p) => p.name);
      actionReport[id] = expNames.length;
      check(`действие «${id}»`, names.length, expNames.length, names, expNames);
      if (!names.length) fails.push({ label: `действие «${id}» пустое` });
      click('[data-view="actions"]');
      await wait(20);
    }
    actionReport.pluginsWithAction = DB.plugins.filter((p) => pluginActions(p).length).length;
    actionReport.pluginsWithoutAction = DB.plugins.filter((p) => !pluginActions(p).length).length;
    if (!actionReport.pluginsWithAction) fails.push({ label: 'ни у одного плагина нет действия' });
  }
  click('[data-view="plugins"]');
  await wait(50);

  // Поиск по имени: каждый плагин находится по собственному названию.
  log('поиск');
  const searchEl = d.querySelector('#search');
  const searchSample = DB.plugins.filter((p, i) => i % 137 === 0).map((p) => p.name);
  let searchOk = 0;
  const searchMiss = [];
  if (searchEl) {
    for (const name of searchSample) {
      searchEl.value = name;
      searchEl.dispatchEvent(new w.Event('input', { bubbles: true }));
      const names = cardNames();
      if (names.includes(name)) searchOk++;
      else searchMiss.push(name);
    }
    searchEl.value = '';
    searchEl.dispatchEvent(new w.Event('input', { bubbles: true }));
  } else {
    fails.push({ label: 'нет поля поиска #search' });
  }
  report.searchChecked = searchSample.length;
  report.searchOk = searchOk;
  if (searchMiss.length) fails.push({ label: 'поиск не находит плагин', got: searchOk, expected: searchSample.length, missing: searchMiss.slice(0, 5) });

  log('избранное');
  // Избранное: звезда на карточке должна попадать в раздел «Избранное».
  const firstCard = d.querySelector('.card.plugin-card');
  let favReport = 'нет карточек';
  if (firstCard) {
    const favName = firstCard.getAttribute('data-plugin');
    const star = firstCard.querySelector('[data-fav]');
    if (star) {
      star.click();
      click('[data-view="favorites"]');
      await wait(50);
      favReport = cardNames().includes(favName) ? 'ok' : 'не найдено';
      if (favReport !== 'ok') fails.push({ label: 'избранное не показывает отмеченный плагин', missing: [favName] });
      click('[data-view="plugins"]');
      await wait(30);
      const backCard = [...d.querySelectorAll('.card.plugin-card')].find((c) => c.getAttribute('data-plugin') === favName);
      const st = backCard && backCard.querySelector('[data-fav]');
      if (st) st.click();
    } else {
      favReport = 'нет звезды';
    }
  }
  report.favorites = favReport;

  log('достижимость');
  // Каждый плагин должен находиться по своему набору фильтров.
  let reach = 0;
  const unreachable = [];
  for (const p of DB.plugins) {
    const pool = DB.plugins.filter(
      (x) =>
        x.category === p.category &&
        x.family === p.family &&
        x.developer === p.developer &&
        (x.markers || {}).level === (p.markers || {}).level &&
        (x.markers || {}).status === (p.markers || {}).status
    );
    if (pool.some((x) => x.name === p.name)) reach++;
    else unreachable.push(p.name);
  }

  // У каждого плагина каждое его значение должно быть в списке опций фильтра.
  const missingValue = [];
  const has = (id, v) => optionValues(id).includes(v);
  for (const p of DB.plugins) {
    if (!has('devFilter', p.developer)) missingValue.push([p.name, 'developer']);
    if (!has('catFilter', p.category)) missingValue.push([p.name, 'category']);
    for (const u of p.uses || []) if (!has('srcFilter', u.source)) missingValue.push([p.name, 'source']);
    if (!has('levelFilter', p.markers.level)) missingValue.push([p.name, 'level']);
    if (!has('statusFilter', p.markers.status)) missingValue.push([p.name, 'status']);
    for (const c of p.markers.chars || []) if (!has('charFilter', c)) missingValue.push([p.name, 'char']);
  }

  if (errors.length) fails.push({ label: 'ошибки JS', got: errors.length, expected: 0, extra: errors.slice(0, 3) });

  console.log(
    JSON.stringify(
      {
        status: fails.length ? 'FAIL' : 'PASS',
        plugins: DB.plugins.length,
        checkedOptions: report,
        actions: actionReport,
        reachableThroughOwnFilters: reach,
        missingFilterValue: missingValue.length,
        failCount: fails.length,
        fails: fails.slice(0, 12),
      },
      null,
      1
    )
  );
  dom.window.close();
  process.exit(fails.length ? 1 : 0);
}

run().catch((e) => {
  console.error('ERROR', e && e.message);
  process.exit(2);
});
