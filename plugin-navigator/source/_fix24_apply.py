import json, sys
sys.path.insert(0, '/tmp/fix')
exec(open('/tmp/fix/data.py').read())
cur = json.load(open('user_list_curation.json'))
pl = json.load(open('plain_language_guide.json'))
for name, g, T in OUT:
    cur['plugins'][name] = {'guide': g}
    pl['plugins'][name] = {'what': T['what'], 'why': T['why'], 'hear': T['hear'], 'diff': T['diff'],
                           'sources': T['sources'],
                           'controls': [dict(name=c['name'], plain=c['role'], turn=c['hear'],
                                             start=c['start'], tooFar=c['tooFar']) for c in g['controls']]}
json.dump(cur, open('user_list_curation.json', 'w'), ensure_ascii=False, indent=2)
json.dump(pl, open('plain_language_guide.json', 'w'), ensure_ascii=False, indent=2)
print('fixed', len(OUT))
for name, g, T in OUT:
    cyr = sum(('а' <= ch.lower() <= 'я') or ch.lower() == 'ё' for ch in T['what'])
    assert len(T['what']) >= 80 and cyr >= 35, (name, len(T['what']), cyr)
    assert len(g['workflow']) >= 6 and len(g['quickStart']) >= 2 and len(g['mistakes']) >= 2, name
print('text checks ok')
