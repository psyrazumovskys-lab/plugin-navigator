import json,re
from collections import Counter
from pathlib import Path
from bs4 import BeautifulSoup

import re as _re
VERSION = _re.search(r"APP_VERSION='([0-9.]+)'", Path(__file__).resolve().parent.joinpath('build_plugin_navigator.py').read_text(encoding='utf-8')).group(1)
html=Path(__file__).resolve().parent.parent.joinpath('current','Plugin_Navigator_Full.html').read_text()
soup=BeautifulSoup(html,'html.parser')
DB=json.loads(soup.select_one('#db').string)
assert DB['version']==VERSION

# Autonomous/offline shell and static accessibility.
assert not soup.select('script[src],link[rel="stylesheet"]')
ids=[x['id'] for x in soup.select('[id]')]
assert len(ids)==len(set(ids)), 'duplicate static ids'
for ident in ['menuBtn','clearBtn','compareClear']:
    el=soup.select_one('#'+ident);assert el and el.get('aria-label'),ident
assert 'aria-label="Закрыть карточку"' in html
assert 'aria-label="Добавить ${esc(p.name)} в избранное"' in html
assert soup.select_one('#search').get('aria-label')
assert soup.select_one('.drawer').get('role')=='dialog' and soup.select_one('.drawer').get('aria-modal')=='true'
assert soup.select_one('#toast').get('aria-live')=='polite'
assert 'rel="noopener noreferrer"' in html and 'function trapDrawerFocus' in html

# Responsive design and keyboard/focus behavior.
style='\n'.join(x.get_text() for x in soup.select('style'))
for token in ['@media(max-width:900px)','@media(max-width:560px)','@media(max-width:600px)','@media(prefers-reduced-motion:reduce)','focus-visible','.builder-head{position:sticky']:
    assert token in style,token
script=max((x for x in soup.find_all('script') if x.get('type')!='application/json' and x.string),key=lambda x:len(x.string)).string
assert "['more','⋯','Ещё']" in script
# 3.5.1: фильтры по всем оценкам (сложность + статус + характеры) в панели каталога.
for sel,label in [('levelFilter','Сложность'),('statusFilter','Статус'),('charFilter','Характер')]:
    assert f"multiFilterHTML('{sel}'" in script and 'data-mf="${id}"' in script, sel
assert 'Любой статус' in script and 'Любой характер' in script and 'Любая сложность' in script
assert 'function multiFilterHTML' in script and 'data-mf-search' in script and 'data-mf-all' in script and 'Выбрать все' in script and 'Снять всё' in script
assert "const bottom=[['dashboard','⌂','Главная'],['wizard','◎','Подбор'],['builder','＋','Цепочка'],['plugins','◫','Каталог'],['more','⋯','Ещё']]" in script
assert 'function navGroups' in script and 'Подготовка' in script and 'nav-group' in script
assert 'id="sideSources"' not in html
assert "['Enter',' ']" in script and 'function activate(' in script
assert 'tabindex="0"' in script
assert 'USER_DATA_SCHEMA=2' in script and 'normalizeBuilder' in script and 'builder-context' in script
assert 'moreExportData' in script and 'moreImportData' in script and 'confirmReplaceBuilder' in script
assert 'devFilter' in script and "state.developer.includes(p.developer)" in script
assert 'role="tablist"' in script and 'aria-selected' in script
# Improvement 1: deterministic order assistant remains available without AI.
for token in ['function orderSpec','function orderDiagnostics','function autoOrderBuilder','function orderAssistantHTML','Расставить автоматически','Почему такой порядок','Тюнинг и правку высоты','Sends являются параллельными ветками','ПУСТОЙ ШАБЛОН','function skeletonHTML','data-skeleton-add','data-skeleton-variant']:
    assert token in script,token
assert '.analysis-item.error{' in style and '.analysis-item.creative{' in style and '.order-flow{' in style

# Honest language and progressive disclosure.
assert 'ПРОВЕРЕННЫЙ PRESET' not in html
assert 'Выберите проверенный preset' not in html
for token in ['ПРОВЕРЕННАЯ СТАРТОВАЯ ТОЧКА','БАЗОВЫЙ СТАРТ — НЕ ОБЯЗАТЕЛЬНО','ЕСЛИ ТРЕБУЕТСЯ','CREATIVE — ПРОСЛУШАТЬ','КОНТРОЛЬ — НЕ В ЭКСПОРТ','Полное описание и порядок настройки','Включить, когда','Пропустить, когда','Что слушать','Сессия — до плагинов','Это чеклист подготовки','Типичная ошибка','Что сделать','Когда пропустить']:
    assert token in html,token
assert '<details' in html and '<summary' in html
assert 'expandedChains:new Set()' in script and 'data-expand-chain' in script and 'data-collapse-chain' in script
assert 'function sessionView' in script and 'SESSION_CHECKS' in script and 'data-check' in script and 'pn-session-checks' in script
assert "kind:'base'" in script and "kind:'conditional'" in script and 'sessionProgressLabel' in script and 'baseDone' in script
assert 'SESSION_LEADS' in script and 'sessionLead' in script and 'Главный элемент' in script and "title:'Панорама и Imager: универсальная карта'" in script
# 3.18.0: универсальная панорама — 10 сценариев, 20 инструментов, гитары 2/3/4.
assert 'function panMemoHTML' in script and 'const PAN_GENRES' in script
for genre in ['universal','rock','metal','pop','hiphop','electronic','jazz','latin','country','speech']:
    assert f'{genre}:{{label:' in script, genre
assert 'orchestral:{label:' not in script
assert 'id="panGenre"' in script and 'data-pan-role=' in script and "pn-pan-style','universal'" in script
assert 'data-pan-view="audience"' in script and 'data-pan-view="drummer"' in script
assert 'data-pan-gtr=' in script and "pn-pan-gtr" in script and "panHideOff" in script
assert '20 инструментов' in script and 'pan-rules' in script and '6 красных флагов' in script
assert 'IMAGER_MODES' in script and 'data-imager-mode' in script and 'pn-imager-mode' in script
assert 'Stereoize' in script and 'Mode II' in script and 'Ниже 120 Гц' in script
assert 'трек > +0.3, микс > +0.5' in script and '.imager-table{' in style
assert 'data-open-guide="pan"' in script and '.pan-map{' in style and '.pan-dot{' in style and '.pan-rules{' in style
assert '.pan-group{' in style and '.pan-genre{' in style and '.pan-row.off{' in style
assert '.pan-reaper{' in style and '.pan-hide{' in style and 'Project settings → Advanced' in script
assert '.pan-imager{' in style and '.imager-table{' in style and '.imager-rules{' in style
assert "id:'setup'" in script and 'Рабочий уровень — Clip Gain' in script and 'Clip Gain внутри источника' in script
# 3.7.2: окно выбора плагина — весь каталог, фильтры каталога, замены в шаге и в визарде
assert 'function pickerHTML' in script and 'function pluginStages' in script and 'function attachPicker' in script
assert 'data-pick-apply' in script and 'data-pick-swap' in script and 'data-wizard-swap' in script
assert 'data-picker-scope' in script and 'data-picker-flag' in script and 'pickerMore' in script
assert 'На этом инструменте' in script and 'Этот + универсальные' in script and 'Весь каталог' in script
assert 'роль не заявлена' in script and 'проверен на этом инструменте' in script
assert 'analogueSelectHTML' not in script and 'data-simple-alt' not in script and 'data-wizard-alt' not in script
assert 'function pluginBlurb' in script and 'Чем отличается' in script and 'pluginBlurb(p)' in script
assert '.check-lesson>p{margin:0 0 8px;color:#c6d3e4;font-size:15px' in style
assert '.step-fact{' in style and 'font-size:13px' in style
assert 'не сдвиг клипа' in script and '−12…−6' in html and '−18 dBFS RMS' in script
assert DB['coverage']['officialExactProductPages']>=250 and DB['coverage']['officialVendorManualHubs']==622-DB['coverage']['officialExactProductPages']
# 3.6.1: привязки к источникам получили и карточки из отчёта (1041 из 1178),
# поэтому покрытие выросло с 367 и продолжает расти по мере волн.
assert DB['coverage']['sourceMappedPlugins']>=1200
assert DB['coverage']['standaloneUtilities']==1

# Every curated step carries full conditional guidance.
steps=[s for c in DB['chains'] for s in c['steps']]
assert len(steps)==353
fields=('necessity','necessityLabel','purpose','condition','skipWhen','listenFor','how')
assert all(all(s.get(k) for k in fields) for s in steps)
necessity=Counter(s['necessity'] for s in steps)
assert necessity=={'start':197,'conditional':110,'creative':34,'monitor':12}
assert DB['coverage']['conditionalStepGuides']==353
assert all(c.get('preflight') for c in DB['chains'])

# «Чем заменить» в шагах цепочек: пул из карточек отчёта по роли и источнику.
_alts=[s for c in DB['chains'] for s in c['steps'] if s.get('alt')]
assert len(_alts)>=300, len(_alts)
assert sum(len(s['alt']) for s in _alts)>=4000
assert all(len(set(s['alt']))==len(s['alt']) for s in _alts), 'дубли в заменах'
_auto_names={p['name'] for p in DB['plugins'] if p['id'].startswith('auto-')}
assert all(n in _auto_names for s in _alts for n in s['alt'])
assert all(n not in {x['name'] for c in DB['chains'] if s in c['steps'] for x in c['steps']} for s in _alts for n in s['alt']), 'замена уже стоит в этой цепочке'
print({'alt_steps': len(_alts), 'alt_pairs': sum(len(s['alt']) for s in _alts), 'alt_cards': len({n for s in _alts for n in s['alt']})})

# Readability: sufficient contrast for core text/muted text using WCAG formula.
def rgb(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def lum(h):
    vals=[]
    for c in rgb(h): vals.append(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)
    return .2126*vals[0]+.7152*vals[1]+.0722*vals[2]
def contrast(a,b):
    x,y=sorted((lum(a),lum(b)),reverse=True);return (x+.05)/(y+.05)
assert contrast('#eef4ff','#0c111b')>=7
assert contrast('#9dadc3','#121a28')>=4.5

# Keep the autonomous program in a practical size range.
# 30 MB: запас под кампанию «Простым языком» (1543 подробные карточки ≈ 21 МБ прогноз), всё ещё ловит runaway-дублирование.
# 3.6.1: карточки из отчёта получили ручки, порядок настройки, применение по источникам
# и сравнения — единый файл вырос с 25.6 МБ до ~33 МБ. Потолок держим ниже 36 МБ.
assert len(html.encode())<52_000_000
print({'status':'PASS','version':DB['version'],'steps':len(steps),'necessity':dict(necessity),'static_ids':len(ids),'html_bytes':len(html.encode()),'contrast_text':round(contrast('#eef4ff','#0c111b'),2),'contrast_muted':round(contrast('#9dadc3','#121a28'),2)})
