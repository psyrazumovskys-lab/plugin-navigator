# -*- coding: utf-8 -*-
"""Проверка контента «Основы сведения» в данных сборки."""
import json
from pathlib import Path
from guide_content import GUIDES, LEVELS, TOPICS

db = json.loads((Path(__file__).parent / 'plugin_navigator_database.json').read_text(encoding='utf-8'))
assert len(GUIDES) == 14, len(GUIDES)
assert db['guides'] == GUIDES
assert db['guideLevels'] == list(LEVELS) and db['guideTopics'] == list(TOPICS)
cats = {p['category'] for p in db['plugins']}
for g in GUIDES:
    assert g['categories'] and all(c in cats for c in g['categories']), g['id']
    assert g['minutes'] >= 5
    assert len(g['why']) >= 150, g['id']
    assert all(len(s) == 2 and all(s) for s in g['steps'])
    assert all(len(c) == 2 for c in g['controls'])
    assert all(len(r) == 3 for r in g['table'])
    assert all(len(m) == 3 for m in g['mistakes'])
    assert all(len(q) == 2 for q in g['quiz'])
print({'status': 'PASS', 'guides': len(GUIDES), 'levels': list(LEVELS), 'topics': list(TOPICS),
       'blocks': 10, 'steps': sum(len(g['steps']) for g in GUIDES),
       'terms': len({t for g in GUIDES for t in g['terms']})})
