const fs=require('fs');
const {JSDOM,VirtualConsole}=require('jsdom');
const path=require('path');
const html=fs.readFileSync(path.join(__dirname,'..','Plugin_Navigator_Full.html'),'utf8');
const errors=[],vc=new VirtualConsole();
vc.on('jsdomError',e=>errors.push(e.message));vc.on('error',e=>errors.push(String(e)));
const dom=new JSDOM(html,{runScripts:'dangerously',url:'http://pn-vst.local/',pretendToBeVisual:true,virtualConsole:vc,
  beforeParse(w){w.confirm=()=>true;w.prompt=()=>'x';w.URL.createObjectURL=()=>'blob:test';w.URL.revokeObjectURL=()=>{}}});
const w=dom.window,d=w.document,wait=(n=0)=>new Promise(r=>setTimeout(r,n));
function ok(v,m){if(!v)throw new Error(m)}
function q(s){const x=d.querySelector(s);ok(x,'нет элемента '+s);return x}
function click(s){q(s).click()}
function has(t){ok(q('#content').textContent.includes(t),'ожидалось: '+t)}
async function run(){
  await wait(250);
  const db=JSON.parse(q('#db').textContent);
  const p=db.installedVst;
  ok(p,'профиль установленных VST в базе');
  ok(p.totalVst===976,'976 VST-строк: '+p.totalVst);
  ok(p.matched.length===817,'817 карточек: '+p.matched.length);
  ok(p.unmatched.length===104,'104 VST без карточки: '+p.unmatched.length);
  ok(p.excluded.reaperJs===185&&p.excluded.reaperVst===23&&p.excluded.nonPlugin===2,'исключения REAPER: '+JSON.stringify(p.excluded));
  ok(p.matched.every(n=>db.plugins.some(x=>x.name===n)),'все совпадения есть в каталоге');
  ok(!p.matched.some(n=>/^Rea/i.test(n)),'ReaPlugs не попали в коллекцию');
  ok(!p.unmatched.some(x=>/cockos/i.test(x.vendor)),'Cockos нет в остатке');

  ok(q('#nav').textContent.includes('Мои VST'),'пункт «Мои VST» в меню');
  click('[data-view="myvst"]');await wait(150);
  has('Мои плагины VST');has('976');has('817');has('104');
  ok(d.querySelectorAll('.plugin-card').length===24,'первая порция карточек');
  ok(q('#content').textContent.includes('REAPER JS и ReaPlugs исключены'),'пояснение про REAPER');
  const det=q('#content details');ok(det.textContent.includes('Установлены, но карточки нет'),'список без карточек');
  ok(det.querySelectorAll('.badge').length===104,'104 бейджа без карточек');

  const search=q('#search');search.value='Alternate Timeline';search.dispatchEvent(new w.Event('input',{bubbles:true}));await wait(150);
  ok(w.eval("state.view")==='myvst','поиск не выкидывает из «Мои VST»');
  has('Среди карточек совпадений нет');
  has('Alternate Timeline');
  search.value='';search.dispatchEvent(new w.Event('input',{bubbles:true}));await wait(120);

  click('#myVstImport');await wait(120);
  const ta=q('#ownedImportText');ok(q('#ownedImportFile'),'загрузка файла');
  ta.value='VST3: 8K (Canvas Audio)\nVST3: ReaComp (Cockos)\nJS: Gain Reduction Scope (Cockos)\nVST3: FabFilter Pro-Q 4 (FabFilter)';
  ta.dispatchEvent(new w.Event('input',{bubbles:true}));await wait(120);
  has('Только VST');
  click('#ownedImportReplace');await wait(200);
  ok(w.eval("state.view")==='myvst','после импорта открыт «Мои VST»');
  ok(w.eval('state.owned.size')===2,'в коллекции 2 VST: '+w.eval('state.owned.size'));
  ok(w.eval('state.owned.has("8K")&&state.owned.has("FabFilter Pro-Q 4")'),'совпавшие добавлены');
  ok(!w.eval('[...state.owned].some(n=>/^Rea/i.test(n))'),'ReaComp отброшен');
  ok(w.eval('state.vstProfile.excluded.reaperVst')===1,'ReaPlugs посчитаны');
  ok(w.eval('state.vstProfile.excluded.reaperJs')===1,'JS посчитан');
  ok(!errors.length,'ошибки JS: '+errors.slice(0,2).join(' | '));
  console.log(JSON.stringify({status:'PASS',version:db.version,totalVst:p.totalVst,matched:p.matched.length,unmatched:p.unmatched.length,excluded:p.excluded}));
}
run().catch(e=>{console.error('FAIL',e.stack||e);if(errors.length)console.error(errors);process.exitCode=1}).finally(()=>setTimeout(()=>dom.window.close(),20));
