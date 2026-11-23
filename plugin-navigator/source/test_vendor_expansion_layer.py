#!/usr/bin/env python3
"""Audit the Kilohearts + Analog Obsession layer added in 3.25.0."""

from __future__ import annotations

import json
from pathlib import Path

from vendor_expansion_data import (
    ANALOG_OBSESSION_PLUGINS, KILOHEARTS_PLUGINS, VENDOR_PLUGINS,
    VENDOR_PRODUCT_CONTROLS, VENDOR_STARTERS,
)
from vendor_plain import VENDOR_MARKERS, VENDOR_PLAIN
from vendor_uses import VENDOR_USES

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / 'plugin_navigator_database.json').read_text(encoding='utf-8'))
HTML = (ROOT / 'Plugin_Navigator_Full.html').read_text(encoding='utf-8')
PLAIN = json.loads((ROOT / 'plain_language_guide.json').read_text(encoding='utf-8'))
MARKERS = json.loads((ROOT / 'plugin_markers.json').read_text(encoding='utf-8'))
plugins = {p['name']: p for p in DB['plugins']}

ADDED = set(VENDOR_PRODUCT_CONTROLS)
assert len(KILOHEARTS_PLUGINS) == 44
assert len(ANALOG_OBSESSION_PLUGINS) == 81
assert len(VENDOR_PLUGINS) == 125
assert {p['name'] for p in VENDOR_PLUGINS} == ADDED
assert set(VENDOR_STARTERS) == ADDED
assert set(VENDOR_PLAIN) == ADDED
assert set(VENDOR_USES) == ADDED
assert set(VENDOR_MARKERS) == ADDED
assert all(p['developer'] == 'Kilohearts' for p in KILOHEARTS_PLUGINS)
assert all(p['developer'] == 'Analog Obsession' for p in ANALOG_OBSESSION_PLUGINS)
assert all(p['link'].startswith('https://kilohearts.com/') for p in KILOHEARTS_PLUGINS)
assert all(p['link'].startswith('https://') for p in ANALOG_OBSESSION_PLUGINS)
assert len({p['link'] for p in VENDOR_PLUGINS}) == 116  # pedals and legacy products share verified pages

controls = settings = 0
for src in VENDOR_PLUGINS:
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
    assert len({(u['source'], u['task']) for u in p['uses']}) == 4, name
    assert p.get('markers'), name
    assert {k: p['markers'][k] for k in ('level', 'status', 'chars')} == {
        k: MARKERS['plugins'][name][k] for k in ('level', 'status', 'chars')
    }, name
    official_controls = {c['name'] for c in VENDOR_PRODUCT_CONTROLS[name]}
    for c in g['controls']:
        assert c['name'] in official_controls, (name, c['name'])
        assert c.get('role') and c.get('hear') and c.get('start'), (name, c['name'])
        controls += 1
    for s in g['settings']:
        assert s.get('title') and s.get('settingsText'), (name, s.get('title'))
        starter = VENDOR_STARTERS[name]
        assert [v['control'] for v in s['values']] == [a for a, _ in starter], (name, s['title'])
        assert [v['value'] for v in s['values']] == [b for _, b in starter], (name, s['title'])
        assert all(a in official_controls for a, _ in starter), name
        settings += 1
    plain_controls = {c['name'] for c in g['plain']['controls']}
    assert len(plain_controls) == 4 and plain_controls <= official_controls, name
    assert len(g['plain']['sources']) >= 2, name
    assert name in HTML and src['link'] in HTML, name

assert controls == 761, controls
assert settings == 500, settings
assert sum(len(v) for v in VENDOR_STARTERS.values()) == 500
assert DB['coverage']['plugins'] == 1774
assert DB['coverage']['catalogCards'] == 1774
assert DB['coverage']['plainCards'] == 1774
assert DB['coverage']['markers'] == 1774
assert DB['coverage']['officialExactProductPages'] == 579
assert DB['coverage']['officialVendorManualHubs'] == 16
assert DB['coverage']['families'] == 168
assert DB['coverage']['productSpecificControlMaps'] == 348
assert DB['coverage']['plainControls'] == 8286
print(json.dumps({
    'status': 'PASS',
    'products': 125,
    'controls': controls,
    'settings': settings,
    'starters': 500,
    'uses': 500,
    'plainControls': 500,
    'exactProductPages': DB['coverage']['officialExactProductPages'],
}, ensure_ascii=False))
