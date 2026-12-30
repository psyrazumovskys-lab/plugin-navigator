#!/usr/bin/env python3
"""Audit the 43 installed effects added in 3.28.0."""

from __future__ import annotations

import json
from pathlib import Path

from new_effects_catalog import (
    NEW_EFFECTS_PLUGINS,
    NEW_EFFECTS_CONTROLS,
    NEW_EFFECTS_STARTERS,
    NEW_EFFECTS_USES,
    NEW_EFFECTS_PLAIN,
)

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / 'plugin_navigator_database.json').read_text(encoding='utf-8'))
HTML = (ROOT / 'Plugin_Navigator_Full.html').read_text(encoding='utf-8')
PLAIN = json.loads((ROOT / 'plain_language_guide.json').read_text(encoding='utf-8'))
MARKERS = json.loads((ROOT / 'plugin_markers.json').read_text(encoding='utf-8'))

ADDED = {p['name'] for p in NEW_EFFECTS_PLUGINS}
assert len(NEW_EFFECTS_PLUGINS) == 43
assert len(ADDED) == 43
assert set(NEW_EFFECTS_CONTROLS) == ADDED
assert set(NEW_EFFECTS_STARTERS) == ADDED
assert set(NEW_EFFECTS_USES) == ADDED
assert set(NEW_EFFECTS_PLAIN) == ADDED
assert set(PLAIN['plugins']) >= ADDED
assert set(MARKERS['plugins']) >= ADDED

plugins = {p['name']: p for p in DB['plugins']}
controls = starters = 0
for src in NEW_EFFECTS_PLUGINS:
    name = src['name']
    p = plugins[name]
    assert p['id'] == src['id'] and not p['id'].startswith('auto-'), name
    assert p['developer'] == src['developer'], name
    assert p['version'] == src['version'], name
    assert src['version'] in p['note'], name
    assert p['category'] == src['category'] and p['family'] == src['family'], name
    assert p['priority'] == 'Основной', name
    assert p['official']['productPage'] == src['link'], name
    assert p['official']['productPage'].startswith('https://'), name
    assert p['official'].get('manualHub') and p['official'].get('verifiedOn'), name
    assert 'конкретному продукту' in p['guide']['controlStatus'], name
    g = p['guide']
    assert g.get('plain') == PLAIN['plugins'][name], name
    assert len(g.get('controls') or []) >= 4, name
    assert len(g.get('settings') or []) == 4, name
    assert len(g.get('fullDescription') or '') >= 280, name
    assert g.get('simple') and len(g['simple']) >= 80, name
    assert g.get('workflow') and g.get('notFor') and g.get('useCases'), name
    assert len(p.get('uses') or []) >= 1, name
    names = {x['name'] for x in NEW_EFFECTS_CONTROLS[name]}
    for c in g['controls']:
        assert c['name'] in names, (name, c['name'])
        assert all(c.get(k) for k in ('name', 'role', 'hear', 'start', 'evidence')), (name, c)
        controls += 1
    starter = NEW_EFFECTS_STARTERS[name]
    assert len(starter) >= 3, name
    for control, _ in starter:
        assert control in names, (name, control)
        starters += 1
    for s in g['settings']:
        assert [v['control'] for v in s['values']] == [a for a, _ in starter], (name, s['title'])
        assert [v['value'] for v in s['values']] == [b for _, b in starter], (name, s['title'])
    plain_controls = {c['name'] for c in g['plain']['controls']}
    assert plain_controls <= {c['name'] for c in g['controls']}, name
    assert len(g['plain']['sources']) >= 2, name
    assert name in HTML and src['link'] in HTML, name

assert controls == 227, controls
assert starters == 198, starters
assert DB['version'] == Path('build_plugin_navigator.py').read_text(encoding='utf-8').split("APP_VERSION='")[1].split("'")[0]
assert DB['coverage']['plugins'] == 1911
assert DB['coverage']['catalogCards'] == 1911
assert DB['coverage']['plainCards'] == 1911
assert DB['coverage']['markers'] == 1911
assert DB['coverage']['plainControls'] == 10136
assert DB['coverage']['officialExactProductPages'] == 716
assert DB['coverage']['productSpecificControlMaps'] >= 478
print(json.dumps({
    'status': 'PASS',
    'products': 43,
    'controls': controls,
    'starterEntries': starters,
    'exactProductPages': DB['coverage']['officialExactProductPages'],
    'htmlBytes': len(HTML.encode('utf-8')),
}, ensure_ascii=False))
