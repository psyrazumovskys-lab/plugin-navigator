#!/usr/bin/env python3
"""Audit the M Media Bundle 26.10 layer added in 3.23.0."""

from __future__ import annotations

import json
from pathlib import Path

from mmedia_catalog import MMEDIA_PLUGINS
from mmedia_controls import MMEDIA_PRODUCT_CONTROLS
from mmedia_plain import MMEDIA_MARKERS, MMEDIA_PLAIN
from mmedia_starters import MMEDIA_STARTERS

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / 'plugin_navigator_database.json').read_text(encoding='utf-8'))
HTML = (ROOT / 'Plugin_Navigator_Full.html').read_text(encoding='utf-8')
PLAIN = json.loads((ROOT / 'plain_language_guide.json').read_text(encoding='utf-8'))
MARKERS = json.loads((ROOT / 'plugin_markers.json').read_text(encoding='utf-8'))
plugins = {p['name']: p for p in DB['plugins']}

ADDED = {
    'DUEL XT', 'AirXciter', 'HarXciter', 'HarXciter XL', 'Flint',
    'Super Awesome Drum Gate', 'Percussive', 'Lo-Fi', '808 AUTHORITY',
    'DARK AUTHORITY', 'MENACE', 'Emulsion', 'TIMBRAL BOX',
    'Ultimate Cymbals And Rooms', 'Ultimate Kick', 'Ultimate Toms',
}

assert len(MMEDIA_PLUGINS) == 16
assert {p['name'] for p in MMEDIA_PLUGINS} == ADDED
assert set(MMEDIA_PRODUCT_CONTROLS) == ADDED
assert set(MMEDIA_STARTERS) == ADDED
assert set(MMEDIA_PLAIN) == ADDED
assert set(MMEDIA_MARKERS) == ADDED
assert all(p['developer'] in {
    'Audiorift', 'Audiotoolshed', 'Canvas Audio', 'Gelbertone Audio',
    'Kura Plugins', 'Raytown Productions', 'ShaneRoss',
    'Smart Audio Solution', 'The Ultimate Production',
} for p in MMEDIA_PLUGINS)
assert len({p['link'] for p in MMEDIA_PLUGINS}) == 16
assert all(p['link'].startswith('https://www.audioloom.com/') for p in MMEDIA_PLUGINS)

# Box Of Color is already in the catalogue under its official name.
assert 'Box Of Color 1' in plugins
assert 'Box Of Color' not in plugins

controls = settings = 0
for src in MMEDIA_PLUGINS:
    name = src['name']
    p = plugins[name]
    assert p['id'] == src['id'] and not p['id'].startswith('auto-'), name
    assert p['developer'] == src['developer'], name
    assert p['official'].get('productPage') == src['link'], name
    assert p['official'].get('manualHub') and p['official'].get('verifiedOn'), name
    assert p['official']['verifiedOn'] == '2026-10-17', name
    assert 'конкретному продукту' in p['guide']['controlStatus'], name
    g = p['guide']
    assert g.get('plain') == PLAIN['plugins'][name], name
    assert len(g.get('controls') or []) >= 4, name
    assert len(g.get('settings') or []) == 4, name
    assert g.get('fullDescription') and g.get('whyChoose') and g.get('bestFor') and g.get('notFor'), name
    assert g.get('placement') and g.get('routing'), name
    assert len(p.get('uses') or []) == 4, name
    assert p.get('markers'), name
    assert {k: p['markers'][k] for k in ('level', 'status', 'chars')} == {
        k: MARKERS['plugins'][name][k] for k in ('level', 'status', 'chars')
    }, name
    official_controls = {c['name'] for c in MMEDIA_PRODUCT_CONTROLS[name]}
    for c in g['controls']:
        assert c['name'] in official_controls, (name, c['name'])
        assert c.get('role') and c.get('hear') and c.get('start'), (name, c['name'])
        assert c.get('evidence') == 'PS', (name, c['name'], c.get('evidence'))
        controls += 1
    for s in g['settings']:
        assert s.get('title') and s.get('settingsText'), (name, s.get('title'))
        starter = MMEDIA_STARTERS[name]
        assert [v['control'] for v in s['values']] == [a for a, _ in starter], (name, s['title'])
        assert [v['value'] for v in s['values']] == [b for _, b in starter], (name, s['title'])
        assert all(a in official_controls for a, _ in starter), name
        settings += 1
    plain_controls = {c['name'] for c in g['plain']['controls']}
    assert len(plain_controls) == 4 and plain_controls <= official_controls, name
    assert len(g['plain']['sources']) >= 2, name
    for field in ('what', 'why', 'hear', 'diff'):
        assert g['plain'].get(field), (name, field)
    assert name in HTML and src['link'] in HTML, name

assert controls == 152, controls
assert settings == 64, settings
assert sum(len(v) for v in MMEDIA_STARTERS.values()) == 64
assert DB['coverage']['plugins'] == 1883
assert DB['coverage']['catalogCards'] == 1883
assert DB['coverage']['plainCards'] == 1883
assert DB['coverage']['plainControls'] == 8809
assert DB['coverage']['markers'] == 1883
assert DB['coverage']['officialExactProductPages'] == 688
assert DB['coverage']['productSpecificControlMaps'] == 450
assert DB['coverage']['families'] == 168
print(json.dumps({
    'status': 'PASS',
    'products': 16,
    'controls': controls,
    'settings': settings,
    'starters': 64,
    'exactProductPages': DB['coverage']['officialExactProductPages'],
    'htmlBytes': len(HTML.encode('utf-8')),
}, ensure_ascii=False))
