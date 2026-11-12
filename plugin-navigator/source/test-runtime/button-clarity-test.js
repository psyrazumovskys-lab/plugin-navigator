const fs=require('fs');const {JSDOM,VirtualConsole}=require('jsdom');const path=require('path');
const html=fs.readFileSync(path.join(__dirname,'..','Plugin_Navigator_Full.html'),'utf8');
const errors=[],vc=new VirtualConsole();vc.on('jsdomError',e=>errors.push(e.message));vc.on('error',e=>errors.push(String(e)));
const dom=new JSDOM(html,{runScripts:'dangerously',resources:'usable',url:'http://pn-buttons.local/',pretendToBeVisual:true,virtualConsole:vc,beforeParse(w){w.prompt=()=>'';w.confirm=()=>true;w.navigator.clipboard={writeText:async()=>{}};}});
const w=dom.window,d=w.document,wait=(n=0)=>new Promise(r=>setTimeout(r,n));
function ok(v,m){if(!v)throw new Error(m)}function q(s){const x=d.querySelector(s);ok(x,'missing '+s);return x}
function click(s){q(s).click()}function change(s,v){const x=q(s);x.value=v;x.dispatchEvent(new w.Event('change',{bubbles:true}))}
const txt=s=>q(s).textContent.replace(/\s+/g,' ').trim();
async function run(){
  await wait(150);
  click('[data-view="builder"]');
  change('#skeletonSource','Lead Vocal');
  click('[data-skeleton-variant="character"]');
  await wait(40);

  // «Зачем эти этапы» стоит у заголовка этапов, а не рядом с «Вариант цепочки».
  ok(!d.querySelector('.bconfig-actions [data-skeleton-why]'),'old why button still sits near the variant selector');
  const why=q('.bcards [data-skeleton-why]');
  ok(why.textContent.trim()==='Зачем эти этапы','unexpected why button label: '+why.textContent.trim());
  ok(why.getAttribute('aria-expanded')==='false','why button is not collapsed');
  why.click();
  await wait(40);
  const plan=q('#planWhy');
  ok(plan.querySelectorAll('.plan-why-row').length===10,'plan must list all 10 stages');
  ok(plan.textContent.includes('Выставить уровни')&&plan.textContent.includes('Зачем:'),'plan does not explain gain staging');
  ok(plan.textContent.includes('Что слушать:'),'plan has no listening cue');
  ok(q('.bcards [data-skeleton-why]').textContent.trim()==='Скрыть объяснение','why button did not switch to hide');
  ok(q('.bcards [data-skeleton-why]').getAttribute('aria-expanded')==='true','why button aria state not updated');
  click('.bcards [data-skeleton-why]');
  await wait(40);
  ok(!d.querySelector('#planWhy'),'plan did not close');

  // Добавляем плагин, чтобы появилось объяснение порядка.
  q('[data-skeleton-add="1"]').click();
  await wait(120);
  q('[data-pick-apply]').click();
  await wait(160);
  ok(q('#orderAssistant').open===false,'order explanation must be collapsed before click');

  const order=q('#simpleExplainOrder');
  ok(order.textContent.trim()==='Почему такой порядок','unexpected order button label: '+order.textContent.trim());
  ok(order.getAttribute('aria-expanded')==='false','order button is not collapsed');
  order.click();
  await wait(80);
  const details=q('#orderAssistant');
  ok(details.open===true,'order details did not open');
  ok(details.querySelectorAll('.order-row').length===1,'order explanation must list the added plugin');
  ok(/Рекомендуемый|Гибкий|Творческий/.test(details.querySelector('.order-row').textContent),'order row has no recommendation mark');
  const orderBtn=q('#simpleExplainOrder');
  ok(orderBtn.textContent.trim()==='Скрыть объяснение порядка','order button did not switch to hide');
  ok(orderBtn.getAttribute('aria-expanded')==='true','order button aria state not updated');
  orderBtn.click();
  await wait(80);
  ok(q('#orderAssistant').open===false,'order details did not close');
  ok(q('#simpleExplainOrder').textContent.trim()==='Почему такой порядок','order button did not return to the question label');

  if(errors.length)throw new Error(errors.join(' | '));
  console.log(JSON.stringify({status:'PASS',stageRows:plan.querySelectorAll('.plan-why-row').length,orderRows:1}));
}
run().catch(e=>{console.error('FAIL',e.stack||e);if(errors.length)console.error(errors);process.exitCode=1}).finally(()=>setTimeout(()=>dom.window.close(),20));
