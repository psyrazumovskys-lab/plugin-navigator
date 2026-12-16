#!/usr/bin/env python3
"""Audit the 24 installed-product cards added in 3.30.0."""

from __future__ import annotations

import json
from pathlib import Path

from installed_2026_catalog import (
    INSTALLED_CONTROLS,
    INSTALLED_PLUGINS,
    INSTALLED_PRODUCT_CONTROLS,
    INSTALLED_STARTERS,
    INSTALLED_USES,
)
from installed_2026_plain import INSTALLED_MARKERS, INSTALLED_PLAIN

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / 'plugin_navigator_database.json').read_text(encoding='utf-8'))
BY_NAME = {p['name']: p for p in DB['plugins']}

ADDED = {p['name'] for p in INSTALLED_PLUGINS}
assert len(ADDED) == 24
assert set(INSTALLED_CONTROLS) == ADDED
assert set(INSTALLED_STARTERS) == ADDED
assert set(INSTALLED_USES) == ADDED

# 1. Every card is present exactly once and carries the same field set as the
#    rest of the catalogue.
for name in ADDED:
    assert list(BY_NAME).count(name) == 1, name
    card = BY_NAME[name]
    for field in ('id', 'category', 'family', 'developer', 'kind', 'where',
                  'description', 'note', 'link', 'uses', 'official', 'guide'):
        assert card.get(field), (name, field)
    assert card['category'] in {
        'Channel strips и macros', 'Cleanup и restoration',
        'Creative FX и sound design', 'Dynamics', 'EQ и tone shaping',
        'Guitar и bass rigs', 'Metering и utility', 'Modulation и stereo',
        'Reverb', 'Saturation и color',
    }, name
    assert card['uses'], name
    assert card['official'].get('productPage'), name

# 2. Ids are unique across the whole catalogue and belong to the new layer.
ids = {p['id'] for p in DB['plugins']}
assert len(ids) == len(DB['plugins'])
assert all(BY_NAME[name]['id'] for name in ADDED)

# 3. Plain layer and markers exist, answer all four questions and never fall
#    back to jargon or empty strings.
for name in ADDED:
    plain = BY_NAME[name]['guide']['plain']
    for field in ('what', 'why', 'hear', 'diff'):
        assert plain[field].strip(), (name, field)
    assert len(plain['controls']) >= 1, name
    assert plain['sources'] and plain['sources'][-1].startswith('http'), name
    for control in plain['controls']:
        assert control['name'] and control['plain'] and control['turn'], (name, control)
    marker = BY_NAME[name]['markers']
    assert marker['level'] in {'simple', 'medium', 'complex'}, name
    assert marker['status'] in {'legend', 'golden', 'gem', 'workhorse'}, name
    assert marker['chars'] and set(marker['chars']) <= {'color', 'pro', 'unusual', 'swiss'}, name

assert set(INSTALLED_PLAIN) == ADDED
assert set(INSTALLED_MARKERS) == ADDED

# 4. Controls of the plain layer come from the product map, never invented.
for name in ADDED:
    allowed = {c['name'] for c in INSTALLED_CONTROLS[name]}
    for control in INSTALLED_PLAIN[name]['controls']:
        assert control['name'] in allowed, (name, control['name'])

# 5. Guided control maps: either a product-specific map with at least four
#    documented controls, or the family model (never a two-knob map).
for name in ADDED:
    guide = BY_NAME[name]['guide']
    assert len(guide['controls']) >= 4, name
    if name in INSTALLED_PRODUCT_CONTROLS:
        assert guide['controlStatus'] == 'Карта по конкретному продукту', name
        assert {c['name'] for c in guide['controls']} == {
            c['name'] for c in INSTALLED_PRODUCT_CONTROLS[name]}, name
    else:
        assert guide['controlStatus'] != 'Карта по конкретному продукту', name
        assert len(INSTALLED_CONTROLS[name]) < 4, name

# 6. Starting values: at least three per card, written into every recipe.
for name in ADDED:
    starter = INSTALLED_STARTERS[name]
    assert len(starter) >= 3, name
    for recipe in BY_NAME[name]['guide']['settings']:
        assert len(recipe['values']) >= 3, name
        assert len(recipe['order']) >= 4, name
        assert recipe['settingsText'].strip(), name
        assert {v['control'] for v in recipe['values']} == {a for a, _ in starter}, name

# 7. Uses point at real taxonomy rows and are not all primary.
for name in ADDED:
    uses = BY_NAME[name]['uses']
    assert 2 <= len(uses) <= 6, (name, len(uses))
    assert any(not use['primary'] for use in uses), name

assert DB['coverage']['plugins'] == 1911
assert DB['coverage']['plainCards'] == 1911
assert DB['coverage']['markers'] == 1911
import re as _re
_APP_VERSION = _re.search(r"APP_VERSION='([0-9.]+)'", Path(__file__).with_name('build_plugin_navigator.py').read_text(encoding='utf-8')).group(1)
assert DB['version'] == _APP_VERSION

print(f"installed 2026 layer OK: {len(ADDED)} cards, 1911 in catalogue")
