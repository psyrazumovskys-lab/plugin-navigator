#!/usr/bin/env python3
"""Audit the 15 Black Salt Audio cards added in 3.27.0."""

from __future__ import annotations

import json
from pathlib import Path

from black_salt_catalog import (
    BLACK_SALT_PLUGINS,
    BLACK_SALT_CONTROLS,
    BLACK_SALT_STARTERS,
)

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / 'plugin_navigator_database.json').read_text(encoding='utf-8'))
HTML = (ROOT / 'Plugin_Navigator_Full.html').read_text(encoding='utf-8')
PLAIN = json.loads((ROOT / 'plain_language_guide.json').read_text(encoding='utf-8'))
MARKERS = json.loads((ROOT / 'plugin_markers.json').read_text(encoding='utf-8'))

VERSIONS = {
    'BSA Clipper': '1.2.4',
    'BSA Delays': '1.0.12',
    'BSA Drum Bus': '1.0.1',
    'CR-1': '1.0.1',
    'DSR': '1.0.6',
    'Escalator': '1.4.2',
    'Low Control': '1.3.2',
    'Oxygen': '1.3.2',
    'Reviver': '1.2.2',
    'Silencer': '1.1.4',
    'TeloFi': '1.2.3',
    'Telos - Bass': '1.1.0',
    'Telos - Drums': '1.1.2',
    'Telos - Guitars': '1.1.3',
    'Telos - Vocals': '1.1.2',
}
ADDED = set(VERSIONS)
assert len(BLACK_SALT_PLUGINS) == 15
assert {p['name'] for p in BLACK_SALT_PLUGINS} == ADDED
assert set(BLACK_SALT_CONTROLS) == ADDED
assert set(BLACK_SALT_STARTERS) == ADDED
assert set(PLAIN['plugins']) >= ADDED
assert set(MARKERS['plugins']) >= ADDED

plugins = {p['name']: p for p in DB['plugins']}
controls = settings = 0
for src in BLACK_SALT_PLUGINS:
    name = src['name']
    p = plugins[name]
    assert p['id'] == src['id'] and not p['id'].startswith('auto-'), name
    assert p['id'].startswith('bsa-'), name
    assert p['developer'] == 'Black Salt Audio', name
    assert p['version'] == VERSIONS[name], name
    assert VERSIONS[name] in p['note'], name
    assert p['category'] == src['category'] and p['family'] == src['family'], name
    assert p['official']['productPage'] == src['link'], name
    assert p['official']['productPage'].startswith('https://blacksaltaudio.com/'), name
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
        assert c['name'] in {x['name'] for x in BLACK_SALT_CONTROLS[name]}, (name, c['name'])
        assert all(c.get(k) for k in ('name', 'role', 'hear', 'start', 'evidence')), (name, c)
        controls += 1
    starter = BLACK_SALT_STARTERS[name]
    assert len(starter) >= 4, name
    assert [a for a, _ in starter] == [c['name'] for c in BLACK_SALT_CONTROLS[name]], name
    for s in g['settings']:
        assert [v['control'] for v in s['values']] == [a for a, _ in starter], (name, s['title'])
        assert [v['value'] for v in s['values']] == [b for _, b in starter], (name, s['title'])
        settings += len(starter)
    plain_controls = {c['name'] for c in g['plain']['controls']}
    assert plain_controls == {c['name'] for c in g['controls'][:4]}, name
    assert len(g['plain']['sources']) >= 2, name
    assert 'Black Salt Audio' in g['plain']['sources'][0], name
    assert name in HTML and src['link'] in HTML, name
    assert name in HTML and VERSIONS[name] in HTML, name

assert controls == 103, controls
assert settings == 412, settings
assert sum(len(v) for v in BLACK_SALT_STARTERS.values()) == 103
assert DB['version'] == Path('build_plugin_navigator.py').read_text(encoding='utf-8').split("APP_VERSION='")[1].split("'")[0]
assert DB['coverage']['plugins'] == 1911
assert DB['coverage']['catalogCards'] == 1911
assert DB['coverage']['plainCards'] == 1911
assert DB['coverage']['markers'] == 1911
assert DB['coverage']['plainControls'] == 10267
assert DB['coverage']['officialExactProductPages'] == 716
assert DB['coverage']['productSpecificControlMaps'] >= 478
assert set(BLACK_SALT_CONTROLS) == {p['name'] for p in BLACK_SALT_PLUGINS}
print(json.dumps({
    'status': 'PASS',
    'products': 15,
    'controls': controls,
    'settings': settings,
    'starters': 103,
    'exactProductPages': DB['coverage']['officialExactProductPages'],
    'htmlBytes': len(HTML.encode('utf-8')),
}, ensure_ascii=False))
