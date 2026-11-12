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

# --- понятность текста ---
import re as _re

def _sentences(text):
    return [x.strip() for x in _re.split(r'(?<=[.!?])\s+', text) if x.strip()]

glossary_html = (Path(__file__).parent / 'Plugin_Navigator_Full.html').read_text(encoding='utf-8')
gi = glossary_html.index('const GLOSSARY=[')
gj = glossary_html.index('\n];', gi)
glossary = {t.lower() for t in _re.findall(r"\['([^']+)'", glossary_html[gi:gj])}
assert len(glossary) >= 120, len(glossary)

longest = 0
for g in GUIDES:
    texts = [g['summary'], g['why']] + g['hear'] + [d for _, d in g['steps']] + [d for _, d in g['controls']]
    texts += [c for row in g['table'] for c in row] + [m for row in g['mistakes'] for m in row] + [a for _, a in g['quiz']]
    sentences = [s for t in texts for s in _sentences(t)]
    assert sentences, g['id']
    words = sum(len(s.split()) for s in sentences) / len(sentences)
    assert words <= 16, (g['id'], round(words, 1))
    for s in sentences:
        assert len(s) <= 170, (g['id'], len(s), s)
        longest = max(longest, len(s))
    for t in g['terms']:
        assert t.lower() in glossary, (g['id'], t)
    for t in texts:
        assert '  ' not in t, (g['id'], t)
print({'clarity': 'PASS', 'max_sentence_chars': longest, 'terms_linked': sum(len(g['terms']) for g in GUIDES)})
