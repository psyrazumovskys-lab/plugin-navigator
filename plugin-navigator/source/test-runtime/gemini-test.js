const fs=require('fs'),path=require('path'),{JSDOM,VirtualConsole}=require('jsdom');
const html=fs.readFileSync(path.join(__dirname,'..','Plugin_Navigator_Full.html'),'utf8');
const calls=[];const errs=[];const vc=new VirtualConsole();vc.on('jsdomError',e=>errs.push(e.message));
const dom=new JSDOM(html,{runScripts:'dangerously',url:'http://pn-gemini.local/',pretendToBeVisual:true,virtualConsole:vc,beforeParse(w){
  w.localStorage.setItem('pn-ai-backend',JSON.stringify('gemini'));
  w.localStorage.setItem('pn-ai-gemini-key',JSON.stringify('AQ.Ab8RN6\u2060 test\n'));
  w.fetch=async(url,opts={})=>{calls.push({url:String(url),headers:opts.headers||{},body:opts.body});
    if(String(url).includes('/v1beta/models')){
      return {ok:true,status:200,json:async()=>({models:[
        {name:'models/gemini-3.8-flash',supportedGenerationMethods:['generateContent']},
        {name:'models/gemini-3.5-flash-lite',supportedGenerationMethods:['generateContent']},
        {name:'models/gemini-3.1-flash-lite',supportedGenerationMethods:['generateContent']},
        {name:'models/gemini-2.5-pro',supportedGenerationMethods:['generateContent']},
        {name:'models/gemini-3.5-flash',supportedGenerationMethods:['generateContent']},
        {name:'models/gemini-3.7-flash',supportedGenerationMethods:['generateContent']},
        {name:'models/gemini-nano-banana-2.1',supportedGenerationMethods:['generateContent']},
        {name:'models/gemini-omni-1.2-flash',supportedGenerationMethods:['generateContent']},
        {name:'models/gemini-2.5-computer-use-preview-10-2025',supportedGenerationMethods:['generateContent']},
        {name:'models/gemini-embedding-001',supportedGenerationMethods:['embedContent']}]})};
    }
    return {ok:true,status:200,json:async()=>({candidates:[{content:{parts:[{text:'Ответ Gemini.'}]}}]})};
  };
}});
const w=dom.window,d=w.document,wait=n=>new Promise(r=>setTimeout(r,n));
(async()=>{
 await wait(300);d.querySelector('[data-view="ai"]').click();await wait(300);
 const txt=d.querySelector('#content').textContent;
 if(!txt.includes('GOOGLE GEMINI · ОБЛАЧНЫЙ ДВИЖОК'))throw new Error('gemini panel missing');
 if(txt.includes('GROQ CLOUD · ОБЛАЧНЫЙ ДВИЖОК'))throw new Error('groq panel leaked');
 const call=calls.find(c=>c.url.includes('/v1beta/models'));
 if(!call)throw new Error('no models call');
 if(call.headers['x-goog-api-key']!=='AQ.Ab8RN6test')throw new Error('key not cleaned: '+JSON.stringify(call.headers));
 if(call.headers.Authorization)throw new Error('Bearer must not be sent');
 const sel=d.querySelector('#aiGeminiModel');
 const opts=[...sel.options].map(o=>o.value);
 if(opts.join(',')!=='gemini-3.5-flash-lite,gemini-3.1-flash-lite,gemini-3.8-flash')throw new Error('model list wrong: '+opts.join(','));
 if(sel.value!=='gemini-3.5-flash-lite')throw new Error('default model wrong: '+sel.value);
 if(![...sel.options][0].textContent.includes('≈500/день'))throw new Error('limits label missing');
 if(!txt.includes('Показать платные и служебные модели (1)'))throw new Error('show-all counter wrong');
 // пресет «Умный»
 [...d.querySelectorAll('[data-ai-gemini-preset]')].find(b=>b.dataset.aiGeminiPreset==='gemini-3.8-flash').click();
 await wait(120);
 if(d.querySelector('#aiGeminiModel').value!=='gemini-3.8-flash')throw new Error('preset does not switch model');
 if(!d.querySelector('#aiGeminiModel').textContent.includes('≈20/день'))throw new Error('smart limit label missing');
 if(d.querySelector('#aiSend').disabled)throw new Error('send should be enabled with key');
 // нативный чат
 w.fetch=async(url,opts={})=>{calls.push({url:String(url),headers:opts.headers||{}});return {ok:true,status:200,json:async()=>({candidates:[{content:{parts:[{text:'Ответ Gemini.'}]}}]})}};
 await w.aiGeminiChat('Привет',{content:''});
 const chat=calls.reverse().find(c=>c.url.includes(':generateContent'));
 if(!chat)throw new Error('no generateContent call');
 if(!chat.url.includes('/v1beta/models/gemini-3.8-flash:generateContent'))throw new Error('bad url '+chat.url);
 if(chat.headers['x-goog-api-key']!=='AQ.Ab8RN6test')throw new Error('chat key wrong');
 // 429 с quotaId FreeTier
 w.fetch=async()=>({ok:false,status:429,json:async()=>({error:{message:'Quota exceeded',details:[{metadata:{quotaId:'GenerateRequestsPerDayPerProjectPerModel-FreeTier'}}]}})});
 try{await w.aiGeminiChat('Ещё вопрос',{content:''})}catch(e){}
 const msg=String(w.aiGeminiError(new Error('Gemini HTTP 429: Quota exceeded [GenerateRequestsPerDayPerProjectPerModel-FreeTier]')));
 if(!msg.includes('бесплатном тарифе'))throw new Error('free tier message missing: '+msg);
 if(!msg.includes('Cloud Billing'))throw new Error('billing hint missing: '+msg);
 if(errs.length)throw new Error('jsdom errors: '+errs.join(' | '));
 console.log(JSON.stringify({status:'PASS',calls:calls.length,defaultModel:'gemini-3.5-flash-lite'}));
})().catch(e=>{console.error('FAIL: '+e.message);process.exit(1)});
