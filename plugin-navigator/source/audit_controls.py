#!/usr/bin/env python3
"""Аудит достоверности названий ручек во всех карточках (без сети).

Категории:
  A — названия совпадают с проверенным набором производителя (фикстура);
  B — карточка по конкретному продукту/документации, набор уникален;
  C — набор похож на шаблон (только универсальные имена или копия у многих);
  D — ручки помечены как взятые из описания.
"""
import json, sys, collections, re
sys.path.insert(0, '.')

import mmedia_controls as M, zynaptiq_controls as Z, styx_controls as S, acoustica_controls as A
import black_salt_catalog as B, new_effects_catalog as N, vendor_expansion_data as V

DB = json.load(open('plugin_navigator_database.json'))
PLUGINS = DB['plugins']

catalogs = {}
for mod, attr in [(M, 'MMEDIA_PRODUCT_CONTROLS'), (Z, 'ZYNAPTIQ_PRODUCT_CONTROLS'),
                  (S, 'STYX_PRODUCT_CONTROLS'), (A, 'ACOUSTICA_PRODUCT_CONTROLS'),
                  (B, 'BLACK_SALT_CONTROLS'), (N, 'NEW_EFFECTS_CONTROLS')]:
    d = getattr(mod, attr, {}) or {}
    for k, v in d.items():
        catalogs[k] = [c['name'] for c in v]

for key in ('ANALOG_OBSESSION_PLUGINS', 'KILOHEARTS_PLUGINS'):
    for p in getattr(V, key, []) or []:
        if p.get('controls'):
            catalogs[p['name']] = [c['name'] for c in p['controls']]

GENERIC = {'input','output','gain','drive','tone','mix','bypass','amount','threshold',
           'ratio','attack','release','makeup','wet','dry','rate','depth','width',
           'feedback','time','level','output gain','input gain','auto gain','trim',
           'low','mid','high','freq','frequency','q','delay','reverb','boost','cut'}

def norm(s):
    return re.sub(r'\s+', ' ', (s or '').strip().lower())

rows = []
sig = collections.defaultdict(list)
for p in PLUGINS:
    g = p.get('guide') or {}
    names = [c.get('name', '') for c in g.get('controls') or []]
    ev = collections.Counter(c.get('evidence') for c in g.get('controls') or [])
    cat = catalogs.get(p['name'])
    hit = bool(cat) and [norm(x) for x in cat] == [norm(x) for x in names]
    generic_only = bool(names) and all(norm(n) in GENERIC for n in names) and len(names) <= 5
    sig[tuple(sorted(norm(n) for n in names))].append(p['name'])
    rows.append({'name': p['name'], 'developer': p['developer'], 'status': g.get('controlStatus'),
                 'refType': (p.get('official') or {}).get('referenceType'),
                 'page': (p.get('official') or {}).get('productPage') or p.get('link'),
                 'controls': names, 'n': len(names), 'fixture': hit,
                 'generic_only': generic_only, 'evidence': dict(ev),
                 'desc_evidence': ev.get('По описанию производителя', 0)})

dupe = {k: v for k, v in sig.items() if len(v) >= 3 and k}
dup_names = set()
for k, v in dupe.items():
    for n in v:
        dup_names.add(n)

def base(n):
    return re.sub(r'\s+(live\s+)?(mono|stereo|m|s)$', '', n.lower()).strip()
def variant(a, b):
    return base(a) == base(b) or base(a).startswith(base(b)) or base(b).startswith(base(a))

for r in rows:
    ev = r['evidence']
    if r['fixture']:
        r['cat'] = 'A'
    elif ev.get('PS') or ev.get('Проверено по мануалу') or ev.get('Проверено по официальной странице и мануалу') \
            or ev.get('Проверено по странице продукта') or ev.get('Проверено по справке'):
        r['cat'] = 'B'
    elif r['desc_evidence']:
        r['cat'] = 'D'
    else:
        r['cat'] = 'B'
    if r['cat'] in ('B', 'D') and (r['generic_only'] or r['name'] in dup_names):
        r['cat'] = 'C'
    r['template_dup'] = r['name'] in dup_names
    if r['cat'] == 'C' and r['name'] in dup_names:
        peers = [n for k in sig if r['name'] in sig[k] for n in sig[k]]
        if peers and all(variant(r['name'], n) for n in peers):
            r['cat'] = 'B'
            r['template_dup'] = False
    if r['status'] == 'Модель уровня семейства':
        r['cat'] = 'E'

cnt = collections.Counter(r['cat'] for r in rows)
report = {'total': len(rows), 'categories': dict(cnt),
          'fixture_matched': sum(r['fixture'] for r in rows),
          'duplicate_groups': [{'names': v, 'controls': list(k)} for k, v in dupe.items()],
          'rows': rows}
json.dump(report, open('../reports/control_audit.json', 'w'), ensure_ascii=False, indent=1)

print('total', len(rows), 'categories', dict(sorted(cnt.items())))
print('fixture matched', report['fixture_matched'], 'duplicate groups', len(dupe),
      'plugins in duplicates', len(dup_names))
for c in 'ABCDE':
    ex = [r['name'] for r in rows if r['cat'] == c][:8]
    print(c, cnt.get(c, 0), '|', ', '.join(ex))
