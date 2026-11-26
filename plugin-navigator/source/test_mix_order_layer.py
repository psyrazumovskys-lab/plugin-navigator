#!/usr/bin/env python3
"""Audit the practical mixing-order layer added in 3.28.0."""

from __future__ import annotations

import json
from pathlib import Path

from mix_order import MIX_ORDER_GUIDE, STAGE_ORDER

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / 'plugin_navigator_database.json').read_text(encoding='utf-8'))
HTML = (ROOT / 'Plugin_Navigator_Full.html').read_text(encoding='utf-8')

assert DB['mixOrderGuide'] == MIX_ORDER_GUIDE
assert len(DB['chains']) == 114
assert len(MIX_ORDER_GUIDE['questions']) == 3
assert len(MIX_ORDER_GUIDE['principles']) == 8
assert len(MIX_ORDER_GUIDE['prep']) == 6
assert len(MIX_ORDER_GUIDE['trackStrategies']) == 4
assert len(MIX_ORDER_GUIDE['stageRules']) == 8
assert len(MIX_ORDER_GUIDE['exceptions']) == 8
assert len(MIX_ORDER_GUIDE['masterChain']) == 7
assert len(MIX_ORDER_GUIDE['mistakes']) == 8
assert len(MIX_ORDER_GUIDE['cheatSheet']) == 10

ms = MIX_ORDER_GUIDE['masterStart']
assert ms['title'] == 'Мастер в начале: анализаторы, референс и фаза'
assert len(ms['questions']) == 4
assert [q['q'] for q in ms['questions']] == [
    'Что повесить на мастер при начале сведения?',
    'Какие анализаторы нужны?',
    'Какой плагин выбрать для референса?',
    'Как проверять фазу и какие плагины помогут?',
]
assert len(ms['questions'][1]['groups']) == 4
assert len(ms['questions'][2]['tools']) == 2
assert len(ms['questions'][3]['steps']) == 5
assert len(ms['questions'][3]['tools']) == 6
names = {p['name'] for p in DB['plugins']}
tools = []
for q in ms['questions']:
    tools += [t if isinstance(t, str) else t['name'] for t in q.get('tools', [])]
    for g in q.get('groups', []):
        tools += list(g.get('tools', []))
missing = [t for t in tools if t not in names]
assert not missing, missing

keys = {'entryPoint', 'prerequisites', 'hero', 'trackSequence', 'stageSequence', 'whyThisOrder', 'alternatives'}
for chain in DB['chains']:
    m = chain.get('mixOrder')
    assert m, chain['id']
    assert keys <= set(m), chain['id']
    assert m['entryPoint'].strip(), chain['id']
    assert len(m['prerequisites']) >= 2, chain['id']
    assert m['hero'].get('name'), chain['id']
    assert len(m['trackSequence']) >= 3, chain['id']
    assert m['trackSequence'][0]['source'], chain['id']
    assert len(m['stageSequence']) >= 1, chain['id']
    assert all(s['stage'] and s['why'] for s in m['stageSequence']), chain['id']
    assert m['whyThisOrder'].strip(), chain['id']
    assert len(m['alternatives']) >= 2, chain['id']
    present = {str(s.get('task', '')).strip().strip("'\"«»") for s in chain['steps']}
    ordered = {s['stage'] for s in m['stageSequence']}
    assert ordered <= present, (chain['id'], ordered - present)
    # stageSequence follows the canonical stage order where stages are known.
    known = [s['stage'] for s in m['stageSequence'] if s['stage'] in STAGE_ORDER]
    assert known == sorted(known, key=STAGE_ORDER.index), chain['id']

assert 'С чего начать сведение' in HTML
assert 'Теория и порядок сведения' in HTML
assert 'mixOrderGuide' in HTML
assert 'Порядок этапов внутри этой цепочки' in HTML
assert 'Восемь правил' in HTML and 'Порядок на мастере' in HTML

# The upgrade pass must actually reach the older chains, not only the new ones.
from collections import Counter
used = Counter(s['name'] for c in DB['chains'] for s in c['steps'])
assert used['FabFilter Pro-Q 3'] == 0
assert used['FabFilter Pro-Q 4'] >= 40
assert used['KClip 3'] >= 15
assert used['Magic Buss'] >= 3
assert used['Vanguard'] >= 2
assert used['Manta'] >= 2
assert used['Warm Repeats'] >= 2
assert used['Vast'] >= 2
assert used['Volume Dealer'] >= 3
assert used['Speaker Breaker'] >= 2
assert used['Velvet Crush'] >= 3
print(json.dumps({
    'status': 'PASS',
    'chains': len(DB['chains']),
    'questions': len(MIX_ORDER_GUIDE['questions']),
    'stageRules': len(MIX_ORDER_GUIDE['stageRules']),
    'cheatSheet': len(MIX_ORDER_GUIDE['cheatSheet']),
}, ensure_ascii=False))
