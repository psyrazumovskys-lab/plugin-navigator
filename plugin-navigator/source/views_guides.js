/* Основы сведения: сетка гайдов и карточка гайда */
const GUIDE_LEVELS=['Новичок','Средний','Продвинутый'];
const GUIDE_TOPICS=['Тон','Динамика','Пространство','Уровни','Финиш'];
function guideById(id){return DB.guides.find(g=>g.id===id)||null}
function guideRead(g){return state.guidesRead.has(g.id)}
function guidesFiltered(){
  const q=state.guideQuery.trim().toLocaleLowerCase('ru');
  return DB.guides.filter(g=>{
    if(state.guideLevel&&g.level!==state.guideLevel)return false;
    if(state.guideTopic&&g.topic!==state.guideTopic)return false;
    if(!q)return true;
    const hay=[g.title,g.summary,g.topic,g.level,(g.terms||[]).join(' '),(g.steps||[]).map(s=>s[0]+' '+s[1]).join(' ')].join(' ').toLocaleLowerCase('ru');
    return q.split(/\s+/).filter(Boolean).every(t=>hay.includes(t))
  })
}
function guideCard(g,i){
  const done=guideRead(g);
  return `<article class="guide-card${done?' done':''}" tabindex="0" role="button" data-open-guide="${esc(g.id)}" aria-label="Открыть гайд: ${esc(g.title)}">
    <div class="guide-card-top"><span class="guide-num">${String(i+1).padStart(2,'0')}</span><span class="badge lv-${g.level==='Новичок'?'simple':g.level==='Средний'?'medium':'complex'}">${esc(g.level)}</span><span class="badge">${esc(g.topic)}</span>${done?'<span class="badge st-main">прочитано</span>':''}</div>
    <h3>${esc(g.title)}</h3>
    <p>${esc(g.summary)}</p>
    <div class="guide-card-foot"><span class="muted">${g.minutes} мин</span><span class="guide-open">Открыть →</span></div>
  </article>`
}
function guidesView(){
  const items=guidesFiltered(),total=DB.guides.length,read=DB.guides.filter(guideRead).length;
  const levels=['',...GUIDE_LEVELS].map(l=>`<button class="chip${state.guideLevel===l?' on':''}" data-guide-level="${esc(l)}">${l?esc(l):'Все уровни'}</button>`).join('');
  const topics=['',...GUIDE_TOPICS].map(t=>`<button class="chip${state.guideTopic===t?' on':''}" data-guide-topic="${esc(t)}">${t?esc(t):'Все темы'}</button>`).join('');
  const route=[['Вечер 1','eq','Эквалайзер и чистка'],['Вечер 2','compression','Динамика'],['Вечер 3','space','Пространство'],['Вечер 4','bass','Бас и вокал'],['Вечер 5','finishing','Финиш и референсы']];
  return `<div class="section-head"><div><h2>Основы сведения</h2><p>Четырнадцать коротких гайдов по одному шаблону: зачем, что слушать, как делать, где ошибаются и как проверить себя. Без привязки к конкретным плагинам — только роли и порядок.</p></div><div class="section-head-side"><span class="badge main">${read} / ${total} прочитано</span></div></div>
  <div class="guide-toolbar"><input id="guideSearch" type="search" placeholder="Поиск: компрессия, бас, реверб, автоматизация…" value="${esc(state.guideQuery)}" aria-label="Поиск по основам сведения"><div class="chip-row">${levels}</div><div class="chip-row">${topics}</div></div>
  <section class="guide-route"><h3>Маршрут на пять вечеров</h3><p class="muted">Если не знаете, с чего начать: по одному вечеру на тему, от простого к финишу.</p><div class="route-row">${route.map(([day,id,label])=>{const g=guideById(id);return g?`<button class="route-step" data-open-guide="${esc(id)}"><span class="route-day">${day}</span><span>${esc(label)}</span><span class="muted">${g.minutes} мин</span></button>`:''}).join('')}</div></section>
  <div class="guide-grid">${items.map(guideCard).join('')||'<p class="empty">Ничего не найдено — измените запрос или сбросьте фильтр.</p>'}</div>`
}
function guideChips(items,cls){
  return `<div class="${cls||'chip-row'}">${items.map(x=>`<span class="badge">${esc(x)}</span>`).join('')}</div>`
}
function guideCatsHTML(g){
  const cats=(g.categories||[]).filter(c=>DB.plugins.some(p=>p.category===c));
  if(!cats.length)return '';
  return `<section class="guide-block"><h3>Плагины для этой темы</h3><p class="muted">Подборка строится по категориям базы — без жёсткого списка имён.</p><div class="chip-row">${cats.map(c=>`<button class="chip" data-guide-cat="${esc(c)}">${esc(catLabel(c))} · ${DB.plugins.filter(p=>p.category===c).length}</button>`).join('')}</div></section>`
}
function guideView(){
  const g=guideById(state.guideId);
  if(!g)return `<div class="section-head"><div><h2>Гайд не найден</h2><p>Вернитесь к списку основ сведения.</p></div></div><button class="btn" id="guideBack">← К основам</button>`;
  const idx=DB.guides.findIndex(x=>x.id===g.id),prev=DB.guides[idx-1],next=DB.guides[idx+1];
  const steps=g.steps.map((s,i)=>`<li><div><b>${esc(s[0])}</b><p>${esc(s[1])}</p></div></li>`).join('');
  const controls=g.controls.map(c=>`<div class="guide-ctl"><b>${esc(c[0])}</b><p>${esc(c[1])}</p></div>`).join('');
  const rows=g.table.map(r=>`<tr>${r.map(c=>`<td>${esc(c)}</td>`).join('')}</tr>`).join('');
  const mistakes=g.mistakes.map(m=>`<li><b>${esc(m[0])}</b><p>${esc(m[1])}</p><p class="fix">Как проверить: ${esc(m[2])}</p></li>`).join('');
  const quiz=g.quiz.map((q,i)=>`<details class="quiz"><summary>${i+1}. ${esc(q[0])}</summary><p>${esc(q[1])}</p></details>`).join('');
  return `<div class="guide-head"><button class="btn ghost" id="guideBack">← Основы сведения</button><div class="badges"><span class="badge lv-${g.level==='Новичок'?'simple':g.level==='Средний'?'medium':'complex'}">${esc(g.level)}</span><span class="badge">${esc(g.topic)}</span><span class="badge">${g.minutes} мин</span>${guideRead(g)?'<span class="badge st-main">прочитано</span>':''}</div></div>
  <h2 class="guide-title">${esc(g.title)}</h2><p class="guide-lead">${esc(g.summary)}</p>
  <p class="guide-howto">Как читать: включите дорожку в миксе, сравните с выключенным плагином и отметьте, что изменилось. Частоты, уровни и время — отправные точки, а не правила: проверяйте на своём материале.</p>
  <section class="guide-block"><h3>Зачем это нужно</h3><p>${esc(g.why)}</p></section>
  <section class="guide-block"><h3>Что слушать</h3><ul class="listen">${g.hear.map(h=>`<li>${esc(h)}</li>`).join('')}</ul></section>
  <section class="guide-block"><h3>Порядок действий</h3><ol class="steps">${steps}</ol></section>
  <section class="guide-block"><h3>Ручки и что они делают</h3><div class="ctl-grid">${controls}</div></section>
  <section class="guide-block"><h3>Слышу → причина → действие</h3><div class="table-wrap"><table class="guide-table"><thead><tr><th>Что слышно</th><th>Вероятная причина</th><th>Что сделать</th></tr></thead><tbody>${rows}</tbody></table></div></section>
  <section class="guide-block"><h3>Частые ошибки</h3><ul class="mistakes">${mistakes}</ul></section>
  <section class="guide-block"><h3>Проверьте себя</h3>${quiz}</section>
  <section class="guide-block"><h3>Термины</h3>${g.terms.map(t=>termChip(t)).join(' ')}</section>
  ${guideCatsHTML(g)}
  <nav class="guide-nav">${prev?`<button class="btn ghost" data-open-guide="${esc(prev.id)}">← ${esc(prev.title)}</button>`:'<span></span>'}${next?`<button class="btn ghost" data-open-guide="${esc(next.id)}">${esc(next.title)} →</button>`:'<span></span>'}</nav>
  <p class="muted small">Гайд описывает роль и порядок действий. Конкретные плагины — в каталоге по ссылкам выше; стартовые настройки есть в карточках.</p>`
}
function attachGuideControls(){
  const s=$('#guideSearch');
  if(s){s.oninput=e=>{state.guideQuery=e.target.value;renderContent()}}
  $$('[data-guide-level]').forEach(b=>b.onclick=()=>{const v=b.dataset.guideLevel;state.guideLevel=state.guideLevel===v?'':v;renderContent()});
  $$('[data-guide-topic]').forEach(b=>b.onclick=()=>{const v=b.dataset.guideTopic;state.guideTopic=state.guideTopic===v?'':v;renderContent()});
  $$('[data-open-guide]').forEach(b=>{const open=()=>{state.guideId=b.dataset.openGuide;state.guidesRead.add(state.guideId);safeStore.set('pn-guides-read',[...state.guidesRead]);state.view='guide';render();window.scrollTo(0,0)};b.onclick=open;b.onkeydown=e=>{if(e.target!==b)return;if(['Enter',' '].includes(e.key)){e.preventDefault();open()}}});
  $$('[data-guide-cat]').forEach(b=>b.onclick=()=>{state.view='plugins';state.category=b.dataset.guideCat;state.query='';state.source='';state.family='';state.developer='';state.levelFilter='';state.statusFilter='';state.charFilter='';state.action='';state.guideId='';render()});
  const back=$('#guideBack');
  if(back)back.onclick=()=>{state.view='guides';state.guideId='';render()};
}
/* Инструмент для ИИ: get_guide(topic) — ищет гайд по id, названию, теме или термину */
function getGuide(topic){
  const q=String(topic||'').trim().toLocaleLowerCase('ru');
  if(!q)return null;
  const hit=DB.guides.find(g=>g.id===q)||DB.guides.find(g=>g.title.toLocaleLowerCase('ru')===q)||DB.guides.find(g=>g.title.toLocaleLowerCase('ru').includes(q))||DB.guides.find(g=>[g.topic,(g.terms||[]).join(' '),g.summary].join(' ').toLocaleLowerCase('ru').includes(q));
  return hit?{id:hit.id,title:hit.title,level:hit.level,topic:hit.topic,summary:hit.summary,steps:hit.steps.map(s=>s[0]+': '+s[1]),controls:hit.controls.map(c=>c[0]+' — '+c[1]),quiz:hit.quiz}:null
}
function guideContext(question){
  const low=String(question||'').toLocaleLowerCase('ru');
  const stems=low.split(/[^a-zа-яё0-9]+/).filter(w=>w.length>4).map(w=>w.slice(0,5));
  let hit=null,best=0;
  for(const g of DB.guides){
    const title=g.title.toLocaleLowerCase('ru'),hay=[g.id,title,g.topic,(g.terms||[]).join(' '),g.summary].join(' ').toLocaleLowerCase('ru');
    const score=stems.filter(w=>hay.includes(w)).length+2*stems.filter(w=>title.includes(w)).length;
    if(score>best){hit=g;best=score}
  }
  if(!hit)return {hint:'',text:''};
  const d=getGuide(hit.id);
  return {hint:`Вопрос близок к гайду «${hit.title}».`,text:`ОСНОВЫ СВЕДЕНИЯ — «${hit.title}» (${hit.level}, ${hit.topic}): ${hit.summary}\nПорядок: ${d.steps.join(' | ')}\nРучки: ${d.controls.join(' | ')}`};
}
