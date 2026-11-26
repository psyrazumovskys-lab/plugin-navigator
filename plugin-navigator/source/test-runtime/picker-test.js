const fs=require('fs');const {JSDOM,VirtualConsole}=require('jsdom');const path=require('path');
const html=fs.readFileSync(path.join(__dirname,'..','Plugin_Navigator_Full.html'),'utf8');
const errors=[],vc=new VirtualConsole();vc.on('jsdomError',e=>errors.push(e.message));vc.on('error',e=>errors.push(String(e)));
const dom=new JSDOM(html,{runScripts:'dangerously',url:'http://pn-picker.local/',pretendToBeVisual:true,virtualConsole:vc,
  beforeParse(w){w.confirm=()=>true;w.prompt=()=>'x';w.URL.createObjectURL=()=>'blob:test';w.URL.revokeObjectURL=()=>{}}});
const w=dom.window,d=w.document,wait=(n=0)=>new Promise(r=>setTimeout(r,n));
function ok(v,m){if(!v)throw new Error(m)}function q(s){const x=d.querySelector(s);ok(x,'нет элемента '+s);return x}
function click(s){q(s).click()}function change(s,v){const x=q(s);x.value=v;x.dispatchEvent(new w.Event('change',{bubbles:true}))}function multi(id,values){const boxes=[...d.querySelectorAll('[data-mf="'+id+'"]')];ok(boxes.length,'нет вариантов в '+id);boxes.forEach(b=>{b.checked=values.includes(b.value)});const first=boxes.find(b=>b.checked)||boxes[0];first.dispatchEvent(new w.Event('change',{bubbles:true}))}
function input(s,v){const x=q(s);x.value=v;x.dispatchEvent(new w.Event('input',{bubbles:true}))}
function text(){return q('#pluginPicker').textContent.replace(/\s+/g,' ')}
function found(){const m=text().match(/Найдено: (\d+)/);ok(m,'нет строки «Найдено»');return +m[1]}
async function run(){
  await wait(200);
  const total=w.eval('DB.plugins.length'),version=w.eval('DB.version');ok(total===1859,'каталог 1859');
  // ---- 1. Полный охват: каждый плагин достижим через окно ----
  ok(w.eval('[...new Set(DB.plugins.flatMap(p=>pluginStages(p)))].sort().length')===22,'22 канонических этапа');
  const unreachable=w.eval("DB.plugins.filter(p=>!pluginStages(p).length).map(p=>p.name)");
  ok(unreachable.length===0,'у каждой карточки есть этап: '+unreachable.slice(0,5).join(', '));
  // ---- 2. Открытие окна в экспертной цепочке ----
  w.eval("state.view='builder';render()");await wait(120);
  click('#simpleAddToggle');await wait(120);
  ok(q('#pluginPicker'),'окно открылось');
  ok(found()===total,'без фильтров видно весь каталог: '+found());
  ok(d.querySelectorAll('.pick-row').length===24,'первая порция 24');
  click('#pickerMore');await wait(120);
  ok(d.querySelectorAll('.pick-row').length===72,'порция +48');
  ok(text().includes('Показать остальные'),'честный остаток');
  // ---- 3. Фильтры ----
  change('#pickerTask','Компрессия / уровень');await wait(120);
  const comp=found();ok(comp>300&&comp<700,'компрессоров по роли: '+comp);
  multi('pickerDeveloper',['FabFilter','Waves']);await wait(120);
  const devNames=[...d.querySelectorAll('.pick-row b')].map(x=>w.eval('DB.plugins.find(p=>p.name==='+JSON.stringify(x.textContent)+').developer'));
  ok(devNames.every(x=>['FabFilter','Waves'].includes(x)),'несколько производителей: '+[...new Set(devNames)].join(', '));
  ok(text().includes('Производители: 2'),'счётчик выбранных производителей');
  q('#pickerDeveloper [data-mf-all]').click();await wait(120);
  ok(found()===comp,'«Выбрать все» в пикере не расширяет фильтр этапа: '+found()+' / '+comp);
  ok(text().includes('Производители: все'),'подпись «все производители» в пикере');
  click('#pickerReset');await wait(120);
  ok(found()===total,'сброс фильтров возвращает весь каталог');
  input('#pickerQuery','pro-c');await wait(150);
  ok([...d.querySelectorAll('.pick-row b')].slice(0,1)[0].textContent.includes('Pro-C'),'поиск ставит точное имя первым');
  // ---- 3b. Мультифильтры сложности, статуса и характера в окне ----
  for (const [id, key, value] of [['pickerLevel','level','simple'],['pickerStatus','status','legend'],['pickerChar','char','pro']]) {
    const sum = q('#' + id + ' summary');
    sum.click();
    await wait(40);
    ok(q('#' + id).open === true, 'не открылся список ' + id);
    const cb = q('#' + id + ' input[value="' + value + '"]');
    cb.click();
    await wait(80);
    ok(w.eval('state.picker.' + key).includes(value), 'не применился фильтр ' + id + ': ' + w.eval('JSON.stringify(state.picker.' + key + ')'));
    ok(q('#' + id).open === true, 'список ' + id + ' закрылся после выбора');
  }
  ok(found() < total, 'фильтры сложности, статуса и характера не сузили список');
  click('#pickerReset');
  await wait(120);
  ok(found() === total, 'сброс после мультифильтров не вернул каталог');

  // ---- 4. Добавление в цепочку ----
  click('#pickerReset');await wait(120);
  change('#pickerCategory','Reverb');await wait(120);
  const first=found();ok(first>0,'фильтр категории работает');
  const target=q('[data-pick-apply]').dataset.pickApply;
  q('[data-pick-apply]').click();await wait(150);
  const built=JSON.parse(w.localStorage.getItem('pn-builder'));
  ok(built.length===1&&built[0].name===target,'плагин добавлен в цепочку');
  ok(built[0].task==='Reverb / пространство','этап подставлен по карточке: '+built[0].task);
  ok(built[0].lane==='send','реверб ушёл в send: '+built[0].lane);
  // ---- 5. Инструмент и охват ----
  change('#skeletonSource','Lead Vocal');await wait(120);click('#simpleAddToggle');await wait(120);
  const scopes=[...d.querySelectorAll('[data-picker-scope]')].map(b=>b.textContent.trim());
  ok(scopes.length===3&&/На этом инструменте · \d+/.test(scopes[0]),'ступени охвата: '+scopes.join(' / '));
  const onSource=+scopes[0].match(/(\d+)$/)[1];ok(onSource>100,'на Lead Vocal проверено много плагинов: '+onSource);
  click('#pickerReset');await wait(120);
  ok(found()===onSource,'после сброса видны все проверенные на инструменте: '+found()+' / '+onSource);
  ok([...d.querySelectorAll('.pick-row .badge')].some(b=>b.textContent==='проверен на этом инструменте'),'честный бейдж проверки');
  ok(w.eval("DB.plugins.filter(p=>p.uses.some(u=>u.source==='Lead Vocal')).length")>=onSource,'охват не больше привязанных карточек');
  click('[data-picker-scope="all"]');await wait(120);
  ok(found()===total,'«весь каталог» не режет список');
  // ---- 6. Замена в шаге ----
  w.eval("state.view='builder';render()");await wait(120);
  const swapBtn=q('[data-pick-swap]');ok(swapBtn,'кнопка замены в шаге');
  ok(swapBtn.textContent.includes('Заменить плагин'),'подпись кнопки замены');
  swapBtn.click();await wait(150);
  ok(text().includes('Заменить плагин в шаге'),'окно в режиме замены');
  ok(text().includes('сейчас '+target),'показывает текущий плагин');
  ok(![...d.querySelectorAll('.pick-row b')].some(x=>x.textContent===target),'текущий плагин не предлагается');
  const newName=q('[data-pick-apply]').dataset.pickApply;
  q('[data-pick-apply]').click();await wait(150);
  const after=JSON.parse(w.localStorage.getItem('pn-builder'));
  ok(after[0].name===newName,'замена применена');
  ok(after[0].task==='Reverb / пространство','этап шага сохранён');
  ok(!d.querySelector('#pluginPicker'),'окно закрылось после замены');
  // ---- 7. Простой режим ----
  w.eval("state.mode='simple';render()");await wait(120);
  click('#simpleAddToggle');await wait(150);
  ok(q('#pluginPicker'),'окно открывается в простом режиме');
  ok(text().includes('Весь каталог'),'ступени охвата в простом режиме');
  click('#pickerClose');await wait(120);
  ok(!d.querySelector('#pluginPicker'),'окно закрывается');
  // ---- 8. Визард ----
  w.eval("state.view='wizard';state.wizardStep=4;state.wizardPreset=DB.chains[0].id;state.wizardSource=DB.chains[0].source;render()");await wait(150);
  const wizSwap=q('[data-wizard-swap]');ok(wizSwap,'кнопка замены в визарде');
  wizSwap.click();await wait(150);
  ok(text().includes('Заменить плагин в шаге'),'окно визарда');
  const wizPick=q('[data-pick-apply]').dataset.pickApply;
  q('[data-pick-apply]').click();await wait(150);
  ok(w.eval('state.wizardSwaps[0]')===wizPick,'замена визарда сохранена');
  ok(!errors.length,'ошибки JS: '+errors.slice(0,2).join(' | '));
  console.log(JSON.stringify({status:'PASS',version:version,catalog:total,stages:22,scopeOnSource:onSource,roleCompressors:comp}));
}
run().catch(e=>{console.error('FAIL',e.stack||e);if(errors.length)console.error(errors);process.exitCode=1}).finally(()=>setTimeout(()=>dom.window.close(),20));
