const fs=require('fs');const {JSDOM,VirtualConsole}=require('jsdom');const path=require('path');
const html=fs.readFileSync(path.join(__dirname,'..','Plugin_Navigator_Full.html'),'utf8');
const errors=[],vc=new VirtualConsole();vc.on('jsdomError',e=>errors.push(e.message));vc.on('error',e=>errors.push(String(e)));
const dom=new JSDOM(html,{runScripts:'dangerously',resources:'usable',url:'http://pn-stage-free.local/',pretendToBeVisual:true,virtualConsole:vc,beforeParse(w){w.prompt=()=>'';w.confirm=()=>true;w.navigator.clipboard={writeText:async()=>{}};}});
const w=dom.window,d=w.document,wait=(n=0)=>new Promise(r=>setTimeout(r,n));
function ok(v,m){if(!v)throw new Error(m)}function q(s){const x=d.querySelector(s);ok(x,'missing '+s);return x}
function click(s){q(s).click()}function change(s,v){const x=q(s);x.value=v;x.dispatchEvent(new w.Event('change',{bubbles:true}))}
async function run(){
  await wait(120);
  click('[data-view="builder"]');
  change('#skeletonSource','Lead Vocal');
  click('[data-skeleton-variant="character"]');
  await wait(20);
  const cards=[...d.querySelectorAll('.bstage')];
  ok(cards.length===10,'expected 10 stages, got '+cards.length);
  const card=cards[0];
  ok(card.classList.contains('daw'),'gain staging card is not marked plugin-free');
  ok(card.textContent.includes('Выставить уровни'),'stage label missing');
  ok(card.textContent.includes('Плагины не нужны'),'plugin-free badge missing');
  ok(card.textContent.includes('Плагин не нужен'),'inline explanation missing');
  ok(card.textContent.includes('фейдерами канала')&&card.textContent.includes('Clip Gain / trim')&&card.textContent.includes('meters'),'DAW tools not explained');
  ok(!card.querySelector('[data-skeleton-add]'),'plugin button must be hidden before opening');
  const headCount=q('.bcards .canvas-head .badge').textContent.trim();
  ok(headCount==='1 из 10','stage progress should count DAW step: '+headCount);
  ok(q('.builder-aside .bscore').textContent.includes('1'),'aside progress not updated');
  ok(q('.builder-aside .bdaw-note').textContent.includes('делается в DAW'),'aside DAW note missing');

  click('[data-stage-toggle="0"]');
  await wait(20);
  const body=d.querySelector('#bstage-0 .bstage-body');
  ok(body&&body.querySelector('.daw-note'),'DAW explanation does not open');
  ok(body.querySelectorAll('.daw-steps li').length>=4,'DAW steps missing');
  ok(body.textContent.includes('Проверка:'),'DAW check missing');
  const manual=body.querySelector('.daw-manual');
  ok(manual&&manual.textContent.includes('необязательно'),'manual plugin option missing');

  manual.click();
  await wait(40);
  const picker=q('#pluginPicker');
  ok(picker.textContent.includes('Плагины не нужны'),'picker has no plugin-free notice');
  ok(picker.textContent.includes('Плагин не требуется'),'picker count still says 0 из 1543');
  ok(picker.textContent.includes('Для этого этапа плагин не нужен')||picker.querySelectorAll('[data-pick-apply]').length>0,'picker empty state does not explain DAW step');
  click('#pickerClose');
  await wait(20);

  click('#modeToggle');
  await wait(30);
  const row=d.querySelector('.skeleton-step');
  ok(row&&row.textContent.includes('Плагины не нужны'),'expert skeleton row is not plugin-free');
  ok(row.querySelector('.daw-note.compact'),'expert skeleton row has no DAW explanation');
  ok(!row.querySelector('.skeleton-act [data-skeleton-add]'),'expert skeleton row still asks for a plugin');

  if(errors.length)throw new Error(errors.join(' | '));
  console.log(JSON.stringify({status:'PASS',stage:'Gain staging',stages:cards.length,progress:headCount,dawSteps:body.querySelectorAll('.daw-steps li').length}));
}
run().catch(e=>{console.error('FAIL',e.stack||e);if(errors.length)console.error(errors);process.exitCode=1}).finally(()=>setTimeout(()=>dom.window.close(),20));
