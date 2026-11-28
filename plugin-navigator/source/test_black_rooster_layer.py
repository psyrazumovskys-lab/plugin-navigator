#!/usr/bin/env python3
"""Audit the 27 Black Rooster Audio cards added in 3.26.0."""

from __future__ import annotations

import json
from pathlib import Path

from black_rooster_catalog import (
    BLACK_ROOSTER_PLUGINS,
    BLACK_ROOSTER_CONTROLS,
    BLACK_ROOSTER_STARTERS,
)

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / 'plugin_navigator_database.json').read_text(encoding='utf-8'))
HTML = (ROOT / 'Plugin_Navigator_Full.html').read_text(encoding='utf-8')
PLAIN = json.loads((ROOT / 'plain_language_guide.json').read_text(encoding='utf-8'))
MARKERS = json.loads((ROOT / 'plugin_markers.json').read_text(encoding='utf-8'))

ADDED = {
    'VLA-2A', 'VLA-2A Mark II', 'VLA-3A', 'VLA-FET', 'VTC-2',
    'OmniTec-436C', 'BlackAsh SC-5', 'BlueAsh SC-5', 'KH-COMP1',
    'The Canary', 'VPRE-73', 'VPRE-73 Halloween Edition', 'OmniTec-67A',
    'Magnetite', 'VEQ-1P', 'VEQ-5', 'VHL-3C', 'KH-EQ1', 'RO-GOLD',
    'RO-140', 'RO-SPR', 'TD-201', 'Cypress TT-15', 'GA-GT2',
    "Edelweiss '72", 'VWB-1X', 'PS-VC1',
}
assert len(BLACK_ROOSTER_PLUGINS) == 27
assert {p['name'] for p in BLACK_ROOSTER_PLUGINS} == ADDED
assert set(BLACK_ROOSTER_CONTROLS) == ADDED
assert set(BLACK_ROOSTER_STARTERS) == ADDED
assert set(PLAIN['plugins']) >= ADDED
assert set(MARKERS['plugins']) >= ADDED

plugins = {p['name']: p for p in DB['plugins']}
controls = settings = 0
for src in BLACK_ROOSTER_PLUGINS:
    name = src['name']
    p = plugins[name]
    assert p['id'] == src['id'] and not p['id'].startswith('auto-'), name
    assert p['developer'] == 'Black Rooster Audio', name
    assert p['category'] == src['category'] and p['family'] == src['family'], name
    assert p['official']['productPage'] == src['link'], name
    assert p['official'].get('manualHub') and p['official'].get('verifiedOn'), name
    assert 'конкретному продукту' in p['guide']['controlStatus'], name
    g = p['guide']
    assert g.get('plain') == PLAIN['plugins'][name], name
    assert len(g.get('controls') or []) >= 4, name
    assert len(g.get('settings') or []) == 4, name
    assert len(g.get('fullDescription') or '') >= 280, name
    assert g.get('simple') and len(g['simple']) >= 80, name
    assert g.get('workflow') and g.get('notFor') and g.get('useCases'), name
    assert len(p.get('uses') or []) >= 2, name
    for c in g['controls']:
        assert c['name'] in {x['name'] for x in BLACK_ROOSTER_CONTROLS[name]}, (name, c['name'])
        assert all(c.get(k) for k in ('name', 'role', 'hear', 'start', 'evidence')), (name, c)
        controls += 1
    starter = BLACK_ROOSTER_STARTERS[name]
    assert len(starter) >= 4, name
    for s in g['settings']:
        assert [v['control'] for v in s['values']] == [a for a, _ in starter], (name, s['title'])
        assert [v['value'] for v in s['values']] == [b for _, b in starter], (name, s['title'])
        settings += len(starter)
    plain_controls = {c['name'] for c in g['plain']['controls']}
    assert plain_controls == {c['name'] for c in g['controls']}, name
    assert len(g['plain']['sources']) >= 2, name
    assert name in HTML and src['link'] in HTML, name

assert controls == 155, controls
assert settings == 604, settings
assert sum(len(v) for v in BLACK_ROOSTER_STARTERS.values()) == 151
assert DB['coverage']['plugins'] == 1883
assert DB['coverage']['catalogCards'] == 1883
assert DB['coverage']['plainCards'] == 1883
assert DB['coverage']['markers'] == 1883
assert DB['coverage']['officialExactProductPages'] == 688
assert DB['coverage']['productSpecificControlMaps'] == 450
print(json.dumps({
    'status': 'PASS',
    'products': 27,
    'controls': controls,
    'settings': settings,
    'starters': 151,
    'exactProductPages': DB['coverage']['officialExactProductPages'],
    'htmlBytes': len(HTML.encode('utf-8')),
}, ensure_ascii=False))
