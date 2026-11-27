const fs=require('fs');const {JSDOM,VirtualConsole}=require('jsdom');const path=require('path');
const html=fs.readFileSync(path.join(__dirname,'..','Plugin_Navigator_Full.html'),'utf8');
const errors=[],vc=new VirtualConsole();vc.on('jsdomError',e=>errors.push(e.message));vc.on('error',e=>errors.push(String(e)));
const dom=new JSDOM(html,{runScripts:'dangerously',resources:'usable',url:'http://pn-bpm.local/',pretendToBeVisual:true,virtualConsole:vc,beforeParse(w){w.confirm=()=>true;w.URL.createObjectURL=()=>'blob:test';w.URL.revokeObjectURL=()=>{};w.scrollTo=()=>{};}});
const w=dom.window,d=w.document,wait=(n=0)=>new Promise(r=>setTimeout(r,n));
function ok(v,m){if(!v)throw new Error(m)}function q(s){const x=d.querySelector(s);ok(x,'missing '+s);return x}
function change(s,v){const x=q(s);x.value=v;x.dispatchEvent(new w.Event('change',{bubbles:true}))}
function cells(){return [...d.querySelectorAll('[data-bpm-cell]')].map(x=>x.textContent)}
async function run(){
  await wait(200);ok(!errors.length,'js errors: '+errors.join(' | '));
  q('[data-view="session"]').click();await wait(40);
  const card=q('[data-check="tempo"]').closest('.check-item');
  ok(card,'tempo checklist card');
  ok(card.textContent.includes('Темп песни выставлен и записан'),'tempo title');
  ok(card.querySelector('.badge.start')&&card.textContent.includes('БАЗА'),'tempo is a base item');
  ok(q('#bpmInput'),'bpm input');
  ok(q('#bpmTap')&&q('#bpmTap').textContent.includes('Тап'),'tap button');
  ok(d.querySelectorAll('[data-bpm-cell]').length===6,'six note divisions');
  ok(cells().every(t=>t==='—'),'empty table without bpm');
  ok(q('#content').textContent.includes('Темп'),'session order chip');
  ok(q('#content').textContent.includes('База 0 из 6'),'six base items');
  change('#bpmInput','92');await wait(20);
  const v92=cells();
  ok(v92[0]==='652 мс'&&v92[1]==='978 мс'&&v92[2]==='326 мс'&&v92[3]==='489 мс'&&v92[4]==='217 мс'&&v92[5]==='163 мс','ms at 92 BPM: '+v92.join(','));
  ok(JSON.parse(w.localStorage.getItem('pn-session-bpm'))===92,'bpm persisted');
  ok(q('#bpmNow').textContent==='92 BPM','current bpm label');
  // tap tempo: four taps 500 ms apart -> 120 BPM
  let fake=1000;Object.defineProperty(w.performance,'now',{value:()=>fake,configurable:true});
  for(let i=0;i<4;i+=1){q('#bpmTap').click();fake+=500}
  await wait(20);
  ok(JSON.parse(w.localStorage.getItem('pn-session-bpm'))===120,'tap tempo persisted: '+w.localStorage.getItem('pn-session-bpm'));
  ok(q('#bpmInput').value==='120','tap tempo fills input');
  ok(cells()[0]==='500 мс'&&cells()[2]==='250 мс','tap tempo recalculates table');
  // out-of-range input is ignored, clear resets
  change('#bpmInput','1000');await wait(20);
  ok(JSON.parse(w.localStorage.getItem('pn-session-bpm'))===120,'out-of-range bpm rejected');
  q('#bpmClear').click();await wait(20);
  ok(cells().every(t=>t==='—'),'clear empties table');
  ok(JSON.parse(w.localStorage.getItem('pn-session-bpm'))===0,'clear persists zero');
  // marking the item done still works and persists
  q('[data-check="tempo"]').click();await wait(20);
  ok(JSON.parse(w.localStorage.getItem('pn-session-checks')).tempo==='done','tempo check persisted');
  ok(!errors.length,'js errors at end: '+errors.join(' | '));
  console.log('BPM TEST PASS');
}
run().catch(e=>{console.error('BPM TEST FAIL:',e.message);if(errors.length)console.error(errors.join('\n'));process.exit(1)});
