const fs=require('fs');const {JSDOM,VirtualConsole}=require('jsdom');const path=require('path');const html=fs.readFileSync(path.join(__dirname,'..','Plugin_Navigator_Full.html'),'utf8');
const errors=[],vc=new VirtualConsole();vc.on('jsdomError',e=>errors.push(e.message));vc.on('error',e=>errors.push(String(e)));
const dom=new JSDOM(html,{runScripts:'dangerously',resources:'usable',url:'http://pn-v2.local/',pretendToBeVisual:true,virtualConsole:vc,beforeParse(w){w.prompt=(m,d)=>d||'Test';w.confirm=()=>true;w.navigator.clipboard={writeText:async t=>w.__copied=t};w.URL.createObjectURL=()=>'blob:test';w.URL.revokeObjectURL=()=>{};w.scrollTo=()=>{};w.HTMLAnchorElement.prototype.click=function(){w.__download=this.download||this.href}}});
const w=dom.window,d=w.document,wait=(n=0)=>new Promise(r=>setTimeout(r,n));
function ok(v,m){if(!v)throw new Error(m)}function q(s){const x=d.querySelector(s);ok(x,'missing '+s);return x}function click(s){q(s).click()}function change(s,v){const x=q(s);x.value=v;x.dispatchEvent(new w.Event('change',{bubbles:true}))}function input(s,v){const x=q(s);x.value=v;x.dispatchEvent(new w.Event('input',{bubbles:true}))}function has(t){ok(q('#content').textContent.includes(t),'expected '+t)}function hasDrawer(t){ok(q('#drawer').textContent.includes(t),'drawer expected '+t)}
async function run(){
  await wait(200);ok(d.title.includes('Plugin Navigator'),'title');
  const appDB=JSON.parse(q('#db').textContent);ok(/^\d+\.\d+\.\d+$/.test(appDB.version),'version');
  ok(appDB.plugins.length===1883&&appDB.families.length===134&&appDB.sources.length===33&&appDB.chains.length===114,'catalog size');
  ok(appDB.markerLabels&&appDB.coverage.markers===1883&&appDB.plugins.every(p=>p.markers&&['simple','medium','complex'].includes(p.markers.level)&&['legend','golden','gem','workhorse'].includes(p.markers.status)),'markers 1582');
  ok(appDB.chains.every(c=>c.mixOrder&&c.webAudit&&c.preflight&&c.steps.every(s=>s.settings.trim()&&s.necessity&&s.purpose&&s.condition&&s.skipWhen&&s.listenFor)),'web-audited chains');
  ok(!d.querySelector('#modeToggle')&&!d.querySelector('#moreModeToggle'),'no mode toggle');
  ok(d.querySelectorAll('#bottomNav button').length===5&&q('#bottomNav').textContent.includes('Ещё'),'mobile bottom nav');
  ok(q('#nav').textContent.includes('Подготовка')&&q('#nav').textContent.includes('Цепи')&&q('#nav').textContent.includes('Сравнение')&&!d.querySelector('#sideSources'),'unified sidebar');
  has('Что вы хотите сделать?');
  const views={dashboard:'Что вы хотите сделать?',session:'Сессия — до плагинов',wizard:'Что вы обрабатываете?',builder:'Моя цепочка',plugins:'Каталог плагинов',saved:'Мои цепочки',ai:'ИИ-помощник',more:'Ещё',glossary:'Словарь английских терминов',favorites:'Избранное',sources:'Источники',families:'Смысловые семейства',chains:'Готовые цепочки',compare:'Сравнение',actions:'Что вы хотите сделать?',mixorder:'Теория и порядок сведения'};
  for(const [v,t] of Object.entries(views)){click(`[data-view="${v}"]`);has(t)}
  click('[data-view="chains"]');const axisTotal=d.querySelectorAll('.chain-card').length;ok(d.querySelectorAll('[data-chain-axis]').length===4,'chain axes');
  q('[data-chain-axis="modern"]').click();await wait(40);const axisModern=d.querySelectorAll('.chain-card').length;ok(axisModern>0&&axisModern<=axisTotal,'modern axis filter');ok(q('[data-chain-axis="modern"]').getAttribute('aria-pressed')==='true','modern axis pressed');
  q('[data-chain-axis=""]').click();await wait(40);ok(d.querySelectorAll('.chain-card').length===axisTotal,'all chains restored');
  click('[data-view="mixorder"]');has('Восемь правил');has('Порядок на мастере');has('С какой дорожки начать');has('Что повесить на мастер при начале сведения?');has('ADPTR Metric AB');ok(d.querySelectorAll('#content .master-q').length===4,'four master answers');const masterChip=q('#content [data-plugin="ADPTR Metric AB"]');masterChip.click();await wait(80);hasDrawer('ADPTR Metric AB');click('#closeDrawer');

  // Session checklist.
  click('[data-view="session"]');has('Сведение начинается не со стойки');has('Рабочий уровень — Clip Gain');has('−18 dBFS RMS');
  const phaseCard=q('[data-check="phase"]').closest('.check-item');const phaseChips=phaseCard.querySelectorAll('[data-plugin]');ok(phaseChips.length===6,'phase plugin chips');ok([...phaseChips].every(b=>appDB.plugins.some(p=>p.name===b.dataset.plugin)),'phase chips exist in catalog');ok(phaseCard.textContent.includes('Плагины для проверки фазы'),'phase chips title');phaseChips[0].click();await wait(60);hasDrawer('Waves InPhase');click('#closeDrawer');
  q('[data-check="setup"]').click();ok(JSON.parse(w.localStorage.getItem('pn-session-checks')).setup==='done','session setup persisted');
  q('[data-check="song"]').click();ok(JSON.parse(w.localStorage.getItem('pn-session-checks')).song==='done','session done persisted');
  change('#sessionLead','Lead Vocal');ok(JSON.parse(w.localStorage.getItem('pn-session-lead'))==='Lead Vocal','session lead persisted');
  // 3.20.0: Acon Digital Acoustica 8 Ultimate; панорама + Imager — 10 сценариев, 20 инструментов, гитары 2/3/4, 4 режима ширины.
  has('Панорама и Imager: универсальная карта');ok(d.querySelectorAll('.pan-row').length===20,'20 instrument rows');ok(d.querySelectorAll('.pan-dot').length===33,'universal map dots');ok(d.querySelectorAll('.imager-table tbody tr').length===9,'imager rows');ok(d.querySelectorAll('[data-imager-mode]').length===4,'4 imager modes');
  ok(q('#panGenre').value==='universal','universal is default');ok(q('#panGenre').options.length===10,'10 genres');ok(q('[data-pan-gtr="2"]').getAttribute('aria-pressed')==='true','2 guitar tracks is default');ok(q('[data-pan-view="audience"]').getAttribute('aria-pressed')==='true','audience is default');
  change('#panGenre','metal');await wait(40);ok(JSON.parse(w.localStorage.getItem('pn-pan-style'))==='metal','pan genre persisted');has('Металл:');ok(d.querySelectorAll('.pan-row.off').length===1,'metal hides sub');
  change('#panGenre','speech');await wait(40);has('Речь / подкаст');ok(d.querySelectorAll('.pan-row.off').length===16,'speech hides drums and melodic tools');
  change('#panGenre','latin');await wait(40);has('Latin / reggaeton');has('Дембоу и перрео');ok(d.querySelectorAll('.pan-row.off').length===0,'latin uses all rows');
  change('#panGenre','country');await wait(40);has('Кантри / фолк');has('Акустика шире электрики');ok(d.querySelectorAll('.pan-row.off').length===1,'country hides sub');
  ok(q('[data-imager-mode="natural"]').getAttribute('aria-pressed')==='true','natural imager is default');ok(d.querySelector('.imager-table tr.mono td:last-child').textContent.includes('bypass'),'mono row bypass');
  q('[data-imager-mode="extra"]').click();await wait(40);ok(JSON.parse(w.localStorage.getItem('pn-imager-mode'))==='extra','imager mode persisted');ok(q('[data-imager-mode="extra"]').getAttribute('aria-pressed')==='true','extra pressed');has('145–165');has('160–180');
  q('[data-imager-mode="natural"]').click();await wait(40);ok(JSON.parse(w.localStorage.getItem('pn-imager-mode'))==='natural','imager back to natural');
  q('[data-pan-gtr="3"]').click();await wait(40);has('3 дорожки: L, C, R');ok(q('[data-pan-role="rhythm"]').querySelectorAll('.pan-dot').length===3,'3 guitar dots');ok(JSON.parse(w.localStorage.getItem('pn-pan-gtr'))===3,'3 guitar tracks persisted');
  q('[data-pan-gtr="4"]').click();await wait(40);has('4 дубля: две пары');ok(q('[data-pan-role="rhythm"]').querySelectorAll('.pan-dot').length===4,'4 guitar dots');ok(JSON.parse(w.localStorage.getItem('pn-pan-gtr'))===4,'4 guitar tracks persisted');
  q('#panHideOff').click();await wait(40);ok(JSON.parse(w.localStorage.getItem('pn-pan-hide-off'))===true,'hide unused persisted');ok(!d.querySelector('[data-pan-role="sub"]'),'unused sub hidden');has('Показать неиспользуемые');
  q('#panHideOff').click();await wait(40);ok(d.querySelectorAll('.pan-row.off').length===1,'unused returns');
  q('[data-pan-view="drummer"]').click();await wait(40);ok(JSON.parse(w.localStorage.getItem('pn-pan-view'))==='drummer','pan view persisted');ok(q('[data-pan-view="drummer"]').getAttribute('aria-pressed')==='true','drummer pressed');has('От барабанщика: хэт слева');
  q('[data-open-guide="pan"]').click();await wait(40);has('Панорама и стерео');click('[data-view="session"]');

  // Wizard to builder.
  click('[data-view="wizard"]');click('[data-wizard-group]');has('Выберите источник');click('[data-wizard-source]');has('Какой результат нужен?');ok(d.querySelectorAll('[data-wizard-preset]').length>=3,'3+ presets');click('[data-wizard-preset]');has('Цепочка готова');ok(d.querySelectorAll('.chain-step-card').length>=1,'wizard steps');click('#wizardUse');has('Моя цепочка');ok(d.querySelectorAll('.bstage.filled').length>=1,'chain loaded');

  // One builder: add, advanced fields, save.
  const add=q('#simpleAddToggle');add.click();await wait(80);ok(q('#pluginPicker'),'picker from unified builder');const target=q("[data-pick-apply]").dataset.pickApply;q("[data-pick-apply]").click();await wait(120);
  ok(d.querySelectorAll('.bplugin').length>=1,'plugin added');ok(q('[data-stage-toggle]'),'stage disclosure');
  const adv=q('.bplugin .badvanced');ok(adv,'advanced controls present');ok(q('[data-stage-index]')&&q('[data-lane-index]')&&q('[data-bus-index]'),'stage/lane/bus controls');
  click('#saveBuilder');ok(JSON.parse(w.localStorage.getItem('pn-saved-chains')).length===1,'saved chain');
  ok(q('#autoBuilder'),'auto base button');click('#autoBuilder');await wait(120);ok(d.querySelectorAll('.bplugin').length>=1,'builder survives auto base');const bp=q('#builderPreset');if(bp&&bp.options.length>1){bp.value=bp.options[1].value;bp.dispatchEvent(new w.Event('change',{bubbles:true}));click('#loadBuilderPreset');await wait(120);ok(d.querySelectorAll('.bplugin').length>=1,'preset loads')}

  // Catalog: 24, show more, filters, chips, clear.
  click('[data-view="plugins"]');ok(d.querySelectorAll('.plugin-card').length===24,'catalog limit 24');ok(q('#content').textContent.includes('показано 24'),'honest shown count');ok(q('#levelFilter')&&q('#statusFilter')&&q('#charFilter')&&q('#famFilter')&&q('#priFilter'),'all filters visible');
  click('#showMorePlugins');await wait(80);ok(d.querySelectorAll('.plugin-card').length===72,'show more +48');
  change('#catFilter','Reverb');ok([...d.querySelectorAll('.plugin-card')].every(x=>appDB.plugins.find(p=>p.name===x.dataset.plugin)?.category==='Reverb'),'category filter');ok(q('[data-clear-filter="category"]'),'active filter chip');q('[data-clear-filter="category"]').click();await wait(40);ok(q('#catFilter').value==='','chip clears filter');
  change('#famFilter',appDB.families[0].name);ok(q('[data-clear-filter="family"]'),'family chip');click('#clearBtn');ok(q('#famFilter').value===''&&!q('#content').textContent.includes('показано 72'),'clear resets filters and limit');
  w.eval("state.ownedOnly=true;state.catalogLimit=24;renderContent()");click('#clearBtn');ok(!w.eval('state.ownedOnly'),'clear resets ownedOnly');

  // One card with four tabs; chains and analogues inside deep.
  click('.plugin-card');ok(d.querySelectorAll('#drawer .tab').length===4,'four drawer tabs');ok(q('#drawer .tabs').getAttribute('role')==='tablist'&&q('#drawer .tab.active').getAttribute('aria-selected')==='true','accessible tabs');hasDrawer('Что это и зачем');
  click('[data-tab="deep"]');hasDrawer('Полное практическое описание');hasDrawer('В готовых цепочках');hasDrawer('Как выбирать между аналогами');
  click('[data-tab="controls"]');ok(q('#drawer').textContent.includes('Уровень данных'),'controls provenance');click('[data-tab="settings"]');ok(d.querySelectorAll('#drawer .recipe').length>=3,'settings');click('[data-tab="quick"]');
  click('#addCompare');click('#addBuilder');click('#closeDrawer');ok(q('#compareDock').classList.contains('open'),'compare dock');

  // Nested backup import and export shape.
  w.applyImportedData({data:{favorites:['FabFilter Pro-Q 3'],notes:{'FabFilter Pro-Q 3':'nested'},builder:[],savedChains:[],sessionChecks:{},sessionLead:''}});await wait(40);ok(w.eval("state.favorites.has('FabFilter Pro-Q 3')"),'nested data import');
  click('[data-view="builder"]');click('#exportData');ok(String(w.__download)===`plugin-navigator-user-data-v${appDB.version}.json`,'versioned backup export');

  // About and restore/rollback UI.
  w.eval("state.view='about';render()");await wait(40);has('О программе');ok(q('#updateBtn'),'updates button');ok(d.body.textContent.includes('Вернуть предыдущую версию')||d.body.textContent.includes('Вернуться'),'rollback available in native mode only');

  // Corrupt localStorage must not break boot.
  const badErrors=[],badVc=new VirtualConsole();badVc.on('jsdomError',e=>badErrors.push(e.message));const bad=new JSDOM(html,{runScripts:'dangerously',url:'http://pn-corrupt.local/',pretendToBeVisual:true,virtualConsole:badVc,beforeParse(x){x.localStorage.setItem('pn-builder','{}');x.localStorage.setItem('pn-favorites','{}');x.localStorage.setItem('pn-saved-chains','"wrong"');x.confirm=()=>true;x.prompt=()=>''}});await new Promise(r=>setTimeout(r,150));ok(bad.window.document.querySelector('#content')?.textContent.includes('Что вы хотите сделать?'),'corrupt local data recovery');ok(!badErrors.length,'corrupt boot errors');bad.window.close();
  if(errors.length)throw new Error(errors.join(' | '));console.log(JSON.stringify({status:'PASS',version:appDB.version,buttons:d.querySelectorAll('button').length,sources:33,presets:114}));
}
run().catch(e=>{console.error('FAIL',e.stack||e);if(errors.length)console.error(errors);process.exitCode=1}).finally(()=>setTimeout(()=>dom.window.close(),20));
