const fs=require('fs'),path=require('path'),{JSDOM,VirtualConsole}=require('jsdom');
const html=fs.readFileSync(path.join(__dirname,'..','Plugin_Navigator_Full.html'),'utf8');
const calls=[];
const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>errs.push(e.message));
const dom=new JSDOM(html,{runScripts:'dangerously',url:'http://pn-gemini.local/',pretendToBeVisual:true,virtualConsole:vc,beforeParse(w){
  w.localStorage.setItem('pn-ai-backend',JSON.stringify('gemini'));
  w.localStorage.setItem('pn-ai-gemini-key',JSON.stringify('AQ.Ab8RN6\u2060 test\n'));
  w.fetch=async(url,opts={})=>{calls.push({url:String(url),headers:opts.headers||{}});
    if(String(url).includes('/v1beta/models')){
      return {ok:true,status:200,json:async()=>({models:[
        {name:'models/gemini-3.8-flash',supportedGenerationMethods:['generateContent']},
        {name:'models/gemini-3.5-flash-lite',supportedGenerationMethods:['generateContent']},
        {name:'models/gemini-embedding-001',supportedGenerationMethods:['embedContent']},
        {name:'models/gemini-2.5-flash-tts',supportedGenerationMethods:['generateContent']}]})};
    }
    return {ok:true,status:200,json:async()=>({candidates:[{content:{parts:[{text:'Ответ Gemini.'}]}}]})};
  };
}});
const w=dom.window,d=w.document,wait=n=>new Promise(r=>setTimeout(r,n));
(async()=>{
 await wait(300);
 d.querySelector('[data-view="ai"]').click();
 await wait(300);
 const txt=d.querySelector('#content').textContent;
 if(!txt.includes('GOOGLE GEMINI · ОБЛАЧНЫЙ ДВИЖОК'))throw new Error('gemini panel missing');
 if(txt.includes('GROQ CLOUD · ОБЛАЧНЫЙ ДВИЖОК'))throw new Error('groq panel leaked');
 if(!txt.includes('gemini-3.8-flash'))throw new Error('model not selected');
 const call=calls.find(c=>c.url.includes('/v1beta/models'));
 if(!call)throw new Error('no models call');
 if(call.headers['x-goog-api-key']!=='AQ.Ab8RN6test')throw new Error('key not cleaned: '+JSON.stringify(call.headers));
 if(call.headers.Authorization)throw new Error('Bearer must not be sent');
 const sel=d.querySelector('#aiGeminiModel');
 if(!sel||[...sel.options].map(o=>o.value).join(',')!=='gemini-3.8-flash,gemini-3.5-flash-lite')throw new Error('model filter wrong: '+(sel&&[...sel.options].map(o=>o.value)));
 if(d.querySelector('#aiSend').disabled)throw new Error('send should be enabled with key');
 // чат через нативный generateContent
 const orig=w.fetch;
 w.fetch=async(url,opts={})=>{calls.push({url:String(url),headers:opts.headers||{},body:opts.body});
   return {ok:true,status:200,json:async()=>({candidates:[{content:{parts:[{text:'Ответ Gemini.'}]}}]})}};
 await w.aiGeminiChat('Привет',{content:''});
 const chat=calls.reverse().find(c=>c.url.includes(':generateContent'));
 if(!chat)throw new Error('no generateContent call');
 if(!chat.url.includes('/v1beta/models/gemini-3.8-flash:generateContent'))throw new Error('bad url '+chat.url);
 if(chat.headers['x-goog-api-key']!=='AQ.Ab8RN6test')throw new Error('chat key wrong');
 if(errs.length)throw new Error('jsdom errors: '+errs.join(' | '));
 console.log(JSON.stringify({status:'PASS',historySaved:w.localStorage.getItem('pn-ai-gemini-model'),calls:calls.length}));
})().catch(e=>{console.error('FAIL: '+e.message);process.exit(1)});
