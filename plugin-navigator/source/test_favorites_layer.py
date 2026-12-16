#!/usr/bin/env python3
"""Audit the 28 favourite-product cards added in 3.36.0."""

from __future__ import annotations

import json
from pathlib import Path

from favorites_2026_catalog import (
    FAVORITES_CONTROLS,
    FAVORITES_PLUGINS,
    FAVORITES_STARTERS,
    FAVORITES_USES,
)
from favorites_2026_plain import FAVORITES_MARKERS, FAVORITES_PLAIN

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / 'plugin_navigator_database.json').read_text(encoding='utf-8'))
HTML = (ROOT / 'Plugin_Navigator_Full.html').read_text(encoding='utf-8')
PLAIN = json.loads((ROOT / 'plain_language_guide.json').read_text(encoding='utf-8'))
MARKERS = json.loads((ROOT / 'plugin_markers.json').read_text(encoding='utf-8'))

ADDED = {p['name'] for p in FAVORITES_PLUGINS}
assert len(FAVORITES_PLUGINS) == 28, len(FAVORITES_PLUGINS)
assert len(ADDED) == 28
assert set(FAVORITES_CONTROLS) == ADDED
assert set(FAVORITES_STARTERS) == ADDED
assert set(FAVORITES_USES) == ADDED
assert set(FAVORITES_PLAIN) == ADDED
assert set(PLAIN['plugins']) >= ADDED
assert set(MARKERS['plugins']) >= ADDED
assert not (ADDED & {'Kontakt 8', 'Serum 2', 'Vital', 'Analog Lab V', 'EZkeys',
                     'SE-CHOIIR', 'Falcon', 'UVI Player', 'Superior Drummer 3',
                     'TONE3000'}), 'инструменты и TONE3000 не добавляются'

plugins = {p['name']: p for p in DB['plugins']}
controls = starters = 0
for src in FAVORITES_PLUGINS:
    name = src['name']
    p = plugins[name]
    assert p['id'] == src['id'] and not p['id'].startswith('auto-'), name
    assert p['developer'] == src['developer'], name
    assert p['version'] == src['version'], name
    assert p['category'] == src['category'] and p['family'] == src['family'], name
    assert p['priority'] == 'Основной', name
    assert p['official']['productPage'] == src['link'], name
    assert p['official']['productPage'].startswith('https://'), name
    assert p['official'].get('manualHub') and p['official'].get('verifiedOn'), name
    assert p.get('uses'), name
    g = p['guide']
    assert 'конкретному продукту' in g['controlStatus'], name
    assert g.get('plain') == PLAIN['plugins'][name], name
    assert len(g.get('controls') or []) >= 4, name
    assert len(g.get('settings') or []) == 4, name
    assert len(g.get('fullDescription') or '') >= 280, name
    assert g.get('simple') and len(g['simple']) >= 80, name
    assert g.get('workflow') and g.get('notFor') and g.get('useCases'), name
    names = {x['name'] for x in FAVORITES_CONTROLS[name]}
    for c in g['controls']:
        assert c['name'] in names, (name, c['name'])
        assert all(c.get(k) for k in ('name', 'role', 'hear', 'start', 'evidence')), (name, c)
        controls += 1
    starter = FAVORITES_STARTERS[name]
    assert len(starter) >= 3, name
    for control, _ in starter:
        assert control in names, (name, control)
        starters += 1
    for s in g['settings']:
        assert [v['control'] for v in s['values']] == [a for a, _ in starter], (name, s['title'])
        assert [v['value'] for v in s['values']] == [b for _, b in starter], (name, s['title'])
    plain_controls = {c['name'] for c in g['plain']['controls']}
    assert plain_controls <= names, name
    assert len(g['plain']['sources']) >= 2, name
    assert name in HTML and src['link'] in HTML, name

assert DB['version'] == Path('build_plugin_navigator.py').read_text(encoding='utf-8').split("APP_VERSION='")[1].split("'")[0]
assert DB['coverage']['plugins'] == 1911
assert DB['coverage']['catalogCards'] == 1911
assert DB['coverage']['plainCards'] == 1911
assert DB['coverage']['markers'] == 1911
assert DB['coverage']['families'] == 70

# The eleven RX modules plus the four Sonible products carry real product maps.
assert len([n for n in ADDED if n.startswith('iZotope RX ')]) == 15
assert len([n for n in ADDED if n.startswith('smart:') or n == 'true:balance']) == 4

print(json.dumps({
    'status': 'PASS',
    'cards': len(ADDED),
    'controls': controls,
    'starters': starters,
    'catalogue': DB['coverage']['plugins'],
}, ensure_ascii=False))
