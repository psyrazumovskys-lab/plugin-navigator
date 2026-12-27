import json
from collections import Counter
from pathlib import Path

import re as _re
VERSION = _re.search(r"APP_VERSION='([0-9.]+)'", Path(__file__).resolve().parent.joinpath('build_plugin_navigator.py').read_text(encoding='utf-8')).group(1)
ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / 'plugin_navigator_database.json').read_text())
plugins = DB['plugins']
assert DB["version"] == VERSION
# Единое состояние: в данных нет autoCard/unified. Для проверок глубины
# отделяем исторический слой по стабильному id (auto-...), но карточки равны.
curated = [p for p in plugins if not p['id'].startswith('auto-')]
auto = [p for p in plugins if p['id'].startswith('auto-')]
assert len(curated) == 732
assert len(auto) == 1179
assert DB['coverage']['catalogCards'] == 1911
assert all('autoCard' not in p and 'unified' not in p for p in plugins)
# 3.5.0: карточки-гайды есть у всех 1816 плагинов (кампания «простым языком» завершена).
assert DB['coverage']['pluginGuides'] == 1911
assert DB['coverage']['productSpecificControlMaps'] >= 80
# 3.5.0: маркеры (сложность/статус/характеры) есть у всех 1816 плагинов.
MARKERS = json.loads((ROOT / 'plugin_markers.json').read_text(encoding='utf-8'))
mp = MARKERS['plugins']
assert len(mp) == 1911
assert set(mp) == {p['name'] for p in plugins}
assert DB['coverage']['markers'] == 1911
LEVELS = {'simple', 'medium', 'complex'}
STATUS = {'legend', 'golden', 'gem', 'workhorse'}
CHARS = {'pro', 'unusual', 'color', 'swiss'}
for p in plugins:
    m = p.get('markers')
    assert m, p['name']
    assert m['level'] in LEVELS, p['name']
    assert m['status'] in STATUS, p['name']
    assert isinstance(m['chars'], list) and len(m['chars']) <= 2 and set(m['chars']) <= CHARS, p['name']
    assert set(m) == {'level', 'status', 'chars'}, p['name']

status = Counter()
settings_status = Counter()
curated_occurrences = 0
for plugin in curated:
    guide = plugin.get('guide')
    assert guide, plugin['name']
    assert len(guide['fullDescription']) >= 280, plugin['name']
    simple = guide.get('simple') or ''
    assert len(simple) >= 80, plugin['name']
    cyr = sum(('а' <= ch.lower() <= 'я') or ch.lower() == 'ё' for ch in simple)
    assert cyr >= 35, (plugin['name'], cyr, simple[:140])
    assert 'Практическая роль:' not in guide['fullDescription'], plugin['name']
    if guide.get('compact'):
        assert guide.get('compactNote'), plugin['name']
        assert len(guide['controls']) >= 1, plugin['name']
    else:
        assert len(guide['controls']) >= 4, plugin['name']
    assert 3 <= len(guide['settings']) <= 4, plugin['name']
    assert len(guide['workflow']) >= (4 if guide.get('compact') else 6), plugin['name']
    assert len(guide['notFor']) >= 3, plugin['name']
    assert guide['useCases'], plugin['name']
    assert guide['evidence'], plugin['name']
    assert guide['controlStatus'] in {'Карта по конкретному продукту', 'Карта по данным производителя', 'Модель уровня семейства'}
    status[guide['controlStatus']] += 1
    if ' / ' in plugin['name']:
        assert len(guide['variants']) >= 2, plugin['name']
    for control in guide['controls']:
        assert all(control.get(k) for k in ('name', 'role', 'hear', 'start', 'evidence')), (plugin['name'], control)
    for recipe in guide['settings']:
        assert all(recipe.get(k) for k in ('title', 'source', 'task', 'goal', 'status', 'routing', 'values', 'order', 'listenFor', 'stopWhen')), (plugin['name'], recipe['title'])
        assert len(recipe['values']) >= 3, (plugin['name'], recipe['title'])
        assert len(recipe['order']) >= 4, (plugin['name'], recipe['title'])
        settings_status[recipe['status']] += 1
        curated_occurrences += recipe['status'] == 'Встречается в проверенных пресетах'

by_name = {p['name']: p for p in plugins}
assert 'держит пики у потолка' not in by_name['Busboy']['guide']['simple']
assert 'sidechain' in by_name['UltraPump']['guide']['simple'].casefold() or 'pump' in by_name['UltraPump']['guide']['simple'].casefold()
assert 'второй дубль' not in by_name['ExoDelay']['guide']['simple']
assert all('роль записана' not in p['guide']['simple'] for p in curated)
assert 'сатуратор' in by_name['Soundtoys Decapitator']['guide']['simple'].casefold() or 'характер' in by_name['Soundtoys Decapitator']['guide']['simple']
assert 'FabFilter Pro-Q 4' in by_name
assert 'Celemony Melodyne' in by_name
# 2.7.0 confirmed description/control fixes.
assert 'Soundtoys Sandman Pro' not in by_name and 'Unfiltered Audio Sandman Pro' in by_name
assert 'Ozone Spectral Denoiser' not in by_name and 'iZotope RX Spectral De-noise' in by_name
rx=by_name['iZotope RX Spectral De-noise']
assert rx['official']['productPage'].endswith('/products/rx.html')
assert rx['official']['manualHub']=='https://docs.izotope.com/rx12/en/spectral-de-noise.html'
assert {'Learn','Threshold: Noisy / Tonal','Reduction: Noisy / Tonal','Artifact Control'} <= {c['name'] for c in rx['guide']['controls']}
micro=by_name['FabFilter Micro']
assert micro['official']['productPage'].endswith('/micro-mini-filter-plug-in')
assert {'Filter Display / Cutoff','Envelope Follower','Input Gain','Output Gain'} <= {c['name'] for c in micro['guide']['controls']}
assert not any('Ratio' in c['name'] for c in micro['guide']['controls'])
dbx=by_name['dbx 160']
assert {'Input','SC-HP','Mix','Noise','Stereo / Duo / MS'} <= {c['name'] for c in dbx['guide']['controls']}
assert not any('Over Easy' in c['name'] for c in dbx['guide']['controls'])
assert by_name['Waves H-Reverb']['official']['productPage'].endswith('/h-reverb-hybrid-reverb')
for name in ['bx_control V2','bx_solo','The Util','Waves Center','Waves MS Matrix','Waves S1 Stereo Imager']:
    assert by_name[name]['guide']['controlStatus']=='Карта по конкретному продукту'
    assert not {'Rate','Depth','Delay / Detune','Feedback'} & {c['name'] for c in by_name[name]['guide']['controls']}
standalone=by_name['Session Inspector']
assert standalone['standalone'] and not standalone['uses'] and 'не является vst' in standalone['guide']['routing'].casefold()
assert {'Mode: Sharp / Balanced / Smooth','Detection Filter','Gain / Auto Gain'} <= {c['name'] for c in by_name['Ozone Vintage Compressor']['guide']['controls']}
assert {'Chakra','Tone EQ','THD','Delta'} <= {c['name'] for c in by_name['Chakra']['guide']['controls']}
assert {'Heat','Body','Crack','Air','Punch','Plate','Bomb'} == {c['name'] for c in by_name['Ultimate Snare']['guide']['controls']}
assert by_name['Archetype: Gojira']['guide']['controlStatus']=='Карта по данным производителя'
assert by_name['bx_console AMEK 9099']['guide']['controlStatus']=='Карта по данным производителя'
melodyne=by_name['Celemony Melodyne']
assert melodyne['developer']=='Celemony' and melodyne['family']=='Pitch correction'
assert melodyne['guide']['controlStatus']=='Карта по конкретному продукту'
assert {'ARA / Transfer','Algorithm / Note Assignment','Correct Pitch Macro','Quantize Time Macro'} <= {c['name'] for c in melodyne['guide']['controls']}
assert {'Lead Vocal','Backing Vocals'} <= {u['source'] for u in melodyne['uses']}
assert {'Waves Tune','Waves Tune Real-Time'} <= set(melodyne['analogues'])
assert melodyne['official']['productPage']=='https://www.celemony.com/en/melodyne/what-is-melodyne'
assert 'первым insert' in melodyne['guide']['workflow'][1] and 'EQ, compression' in melodyne['guide']['workflow'][-1]
assert 'указан для' not in by_name['FabFilter Pro-Q 3']['guide']['simple']
assert 'эквалайзер' in by_name['FabFilter Pro-Q 3']['guide']['simple'].casefold()
q4s = by_name['FabFilter Pro-Q 4']['guide']['simple'].casefold()
assert 'spectral' in q4s or 'sketch' in q4s or 'pro-q 4' in q4s
assert by_name['FabFilter Pro-Q 4']['official']['productPage'].endswith('pro-q-4-equalizer-plug-in')
assert 'audioloom' not in (by_name['FabFilter Pro-Q 4']['official'].get('vendorSite') or '')
assert by_name['bx_rockrack V3']['official']['productPage'].endswith('/products/bx_rockrack-v3')
assert by_name['ADPTR Sculpt']['official']['productPage'].endswith('/products/sculpt')
assert not by_name['bx_rockrack V3']['official']['productPage'].endswith('.html')
assert by_name['Friedman Dirty Shirley']['official']['productPage'].endswith('/products/ds-40')
assert by_name['Ampeg SVT-VR Classic']['official']['productPage'].endswith('/products/svt-vr-classic')
assert not by_name['bx_pultec / bx_pultec Pro']['official']['productPage']
assert not by_name['Shadow Hills Dual Vandergraph']['official']['productPage']
assert DB['coverage']['officialExactProductPages'] == 716
assert DB['coverage']['officialVendorManualHubs'] == 16
assert 'EQ Sketch' not in by_name['Ozone Spectral Shaper']['guide']['simple']
assert 'EQ Sketch' not in by_name['ADPTR Sculpt']['guide']['simple']
assert 'удар начала' not in by_name['Overloud Gem Dopamine']['guide']['simple']
assert 'тише делает то, что ниже порога' not in by_name['Renaissance Vox']['guide']['simple']
assert 'маленькой акустике' not in by_name['Waves LoAir']['guide']['simple']
assert 'sub' in by_name['Waves LoAir']['guide']['simple'].casefold() or 'ниже' in by_name['Waves LoAir']['guide']['simple']
assert 'boost+cut низа' not in by_name['PuigTec MEQ-5']['guide']['simple']
assert 'кабинета' not in by_name['Waves H-Reverb']['guide']['simple']
assert 'классическая редакция' in (by_name['bx_masterdesk / Classic']['guide']['variants'][1]['note'] if by_name['bx_masterdesk / Classic']['guide']['variants'] else '')

assert curated_occurrences > 200
assert status['Карта по конкретному продукту'] == DB['coverage']['productSpecificControlMaps']
assert status['Карта по данным производителя'] == DB['coverage']['productInformedControlMaps']
assert status['Карта по конкретному продукту'] >= 80
assert all(p.get('official', {}).get('manualHub') and p['official'].get('verifiedOn') for p in curated)
assert sum(bool(p['official']['productPage']) for p in curated) >= 250
assert sum(bool(p['official']['productPage']) for p in curated) == DB['coverage']['officialExactProductPages']
assert all(p['uses'] or p.get('standalone') for p in curated)
html_bytes = (ROOT.parent / 'current' / 'Plugin_Navigator_Full.html').read_bytes()
assert html_bytes == (ROOT / 'Plugin_Navigator_Windows_Source' / 'resources' / 'index.html').read_bytes()
assert html_bytes == (ROOT.parent / 'current' / f"Plugin_Navigator_Full_v{DB['version'].split('-',1)[0]}.html").read_bytes()
print({
    'status': 'PASS',
    'version': DB['version'],
    'plugins': len(plugins),
    'control_status': dict(status),
    'settings_status': dict(settings_status),
    'curated_occurrence_recipes': curated_occurrences,
    'exact_product_pages': DB['coverage']['officialExactProductPages'],
})

# Авто-карточки (3.1.0-3.2.0): из отчёта Cubase пользователя.
# 3.5.0: каждая получила полный гайд «простым языком» (guide.plain — what/why/hear/diff/
# sources/controls), но НЕ курированные поля: авто-карточка не выдаёт себя за курированную.
# Единая глубина (решение пользователя 10.11.2026): карта, прошедшая уравнивание
# (unified=True), получает полный курированный гайд из unified_curation.json.
known_categories = {p['category'] for p in curated}
UNI_GUIDE_KEYS = {'plain', 'fullDescription', 'whyChoose', 'bestFor', 'notFor',
                  'placement', 'routing', 'controlStatus', 'controlNote', 'settings', 'techniques'}
# 3.6.1, шаги 1+2: к гайду добавлены блоки карточки — ручки с ролями, порядок настройки,
# проверки, происхождение, применение по источникам и сравнения. Они не обязательны
# у каждой карточки (у универсальных инструментов нет привязки к источнику), но
# других ключей быть не должно.
UNI_EXTRA_KEYS = {'controls', 'workflow', 'evidence', 'checks', 'useCases', 'comparisons', 'simple', 'sound',
                  'flow', 'structure', 'quickStart', 'mistakes', 'sourceUrl', 'compact', 'compactNote'}
for plugin in auto:
    _gk = set(plugin.get('guide', {}).keys())
    assert UNI_GUIDE_KEYS <= _gk <= (UNI_GUIDE_KEYS | UNI_EXTRA_KEYS), plugin['name']
    _pl = plugin['guide']['plain']
    for _k in ('what', 'why', 'hear', 'diff', 'sources', 'controls'):
        assert _pl.get(_k), (plugin['name'], _k)
    # минимум 2 ручки: простые утилиты (метры, клипер) честно имеют 2–3;
    # стандарт кампании — 4+ (среднее по слою 7373/1543 ≈ 4.8)
    assert len(_pl['controls']) >= 2, plugin['name']
    assert len(_pl['sources']) >= 1, plugin['name']
    assert plugin['description'] and len(plugin['description']) >= (40 if plugin.get('descSource') else 60), plugin['name']
    assert plugin['note'] and 'авто-карточка' not in plugin['note'].lower(), plugin['name']
    assert plugin['category'] in known_categories, plugin['name']
    assert plugin['familyKey'] in {f['key'] for f in DB['families']}, plugin['name']
    assert plugin['kind'] and plugin['search'], plugin['name']
print('auto cards OK:', len(auto))
# 3.2.0: индивидуальные описания авто-карточек (все вендоры, кроме Waves и Plugin Alliance).
pending_vendors = {'Waves', 'Plugin Alliance'}
with_desc = [p for p in auto if p.get('descSource')]
for p in auto:
    if p['developer'] not in pending_vendors:
        assert p.get('descSource') in ('vendor', 'knowledge'), p['name']
        assert len(p['description']) >= 40, p['name']
        assert 'desc' not in p, p['name']
        tokens = {w.strip('.,;:!?()«»—') for w in p['search'].casefold().split()}
        dtoks = {w.strip('.,;:!?()«»—') for w in p['description'].casefold().split()}
        assert any(len(w) > 3 and w in tokens for w in dtoks), p['name']
descs = [p['description'] for p in with_desc]
assert len(set(descs)) == len(descs), 'описания должны быть уникальными'
vendor_n = sum(1 for p in auto if p.get('descSource') == 'vendor')
assert vendor_n >= 130, vendor_n
assert DB['coverage']['autoDesc'] == len(with_desc)
assert 'индивидуальным описанием' in DB['coverage']['mode'], DB['coverage']['mode'][:200]
print('auto descriptions OK:', len(with_desc), '(vendor:', vendor_n, ')')


# Единая глубина (решение пользователя 10.11.2026): уравнивание всех 1816 плагинов.
uni = plugins
assert len(uni) == 1911
for p in uni:
    g = p['guide']
    assert len(g['settings']) >= 3, p['name']
    assert g['fullDescription'] and g['whyChoose'] and g['bestFor'] and g['notFor'], p['name']
    for s in g['settings']:
        assert s['title'] and s['settingsText'] and s['values'], (p['name'], s['title'])
for p in auto:
    assert p['official']['productPage'] and p['official']['manualHub'], p['name']
print('unified depth OK:', len(uni))

# Универсальные инструменты (3.6.1): EQ, канальные стрипы, чистка и
# кросс-источниковые эффекты работают на любой дорожке, поэтому у них стоит
# anySource вместо выдуманной привязки. Многоканальные и служебные остаются
# без привязки — их источник не «вокал» и не «бочка».
_any_src = [p for p in auto if p.get('anySource')]
_service = [p for p in auto if not p.get('uses') and not p.get('anySource')]
# 3.34.0: 92 плагина Steinberg переехали в смысловые семейства и получили
# источник из семейства; универсальных карточек стало 64.
assert len(_any_src) >= 60, len(_any_src)
assert not any(p.get('uses') for p in _any_src), 'anySource не совмещается с привязкой'
assert len(_service) >= 40, len(_service)
print('source routing OK: anySource', len(_any_src), '| service/no-source', len(_service))
