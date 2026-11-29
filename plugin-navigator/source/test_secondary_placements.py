"""Аудит смежных категорий (3.31.0).

Плагин может быть уместен в нескольких категориях, но только если он
действительно умеет эту функцию. Основная категория при этом не меняется:
в чужой категории карточка показывается отдельным блоком «Также подходит».
"""
import json
from pathlib import Path

SRC = Path(__file__).resolve().parent
DB = json.loads((SRC / 'plugin_navigator_database.json').read_text(encoding='utf-8'))
SEC = json.loads((SRC / 'secondary_placements.json').read_text(encoding='utf-8'))
P = {p['name']: p for p in DB['plugins']}
CATS = {f['category'] for f in DB['families']} | {p['category'] for p in DB['plugins']}

placements = SEC['placements']
links = sum(len(v) for v in placements.values())

# 1. Объём и синхронизация с базой.
assert len(placements) == 112, len(placements)
assert links == 149, links
db_with_also = {n: p for n, p in P.items() if p.get('also')}
assert set(db_with_also) == set(placements), 'БД и secondary_placements.json разошлись'

# 2. Ссылки только на существующие категории, без дублей и без основной категории.
for name, items in placements.items():
    assert name in P, name
    cats = [x['category'] for x in items]
    assert len(cats) == len(set(cats)), name
    assert P[name]['category'] not in cats, name
    assert len(cats) <= 3, name
    for x in items:
        assert x['category'] in CATS, (name, x['category'])
        assert x.get('why'), (name, x['category'])

# 3. В БД лежит только то, что в файле: категория и причина.
for name, p in db_with_also.items():
    assert [(a['category'], a['why']) for a in p['also']] == \
           [(x['category'], x['why']) for x in placements[name]], name

# 4. Ручные исключения: гитарные усилители не попадают в «Сатурацию»,
#    де-эссеры — в «Динамику» по шаблонному kind.
for name, p in P.items():
    if p['category'] == 'Guitar и bass rigs':
        assert all(a['category'] != 'Saturation и color' for a in p.get('also', [])), name
    if p['category'] == 'Cleanup и restoration' and any(
            w in name.casefold() for w in ('deess', 'de-ess', 'sibilance')):
        assert all(a['category'] != 'Dynamics' for a in p.get('also', [])), name

# 5. Известные многофункциональные продукты на месте.
bx = P['bx_masterdesk / Classic']
assert bx['category'] == 'Channel strips и macros'
assert {a['category'] for a in bx['also']} == {'Dynamics', 'EQ и tone shaping'}
assert {a['category'] for a in P['Ozone 12 suite']['also']} == {'Dynamics', 'EQ и tone shaping'}
assert 'Dynamics' in {a['category'] for a in P['Suhr Koji Comp']['also']}

# 6. Основные категории не переписаны: сумма остаётся 1883.
# 3.33.0: 5 плагинов Plugin Alliance ушли из Dynamics в свои категории.
assert sum(1 for p in DB['plugins'] if p['category'] == 'Dynamics') == 361
assert len(DB['plugins']) == 1883

# 7. В интерфейсе смежные категории отделены от основных.
html = (SRC.parent / 'current' / 'Plugin_Navigator_Full.html').read_text(encoding='utf-8')
for token in ('Также подходит', 'основное:', 'Полки производителей', 'Типы обработки', 'смежных'):
    assert token in html, token
assert 'function catCount' in html and 'function famOptionsHTML' in html
print(f'secondary placements OK: {len(placements)} плагинов, {links} связей')
