"""Every chain is checked against published order-of-operations guidance."""
import copy
import json
from pathlib import Path

import chain_order_audit as audit

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / 'plugin_navigator_database.json').read_text(encoding='utf-8'))
CHAINS = DB['chains']
SOURCES = {s['id']: s for s in DB['researchSources']}

report = audit.audit_chains(CHAINS)
assert report['chains'] == 114, report['chains']
assert report['passed'] == 114, [h for h in report['hard']]
assert not report['hard'], report['hard']

for result in report['results']:
    assert result['sources'], result['id']
    assert len(result['sources']) >= 3, (result['id'], result['sources'])
    assert set(result['sources']) <= set(SOURCES), (result['id'], set(result['sources']) - set(SOURCES))
    for key in result['soft']:
        assert key in audit.SOFT_RULES, key

# Mastering and mix-bus chains must cite the clipper-before-limiter rule.
for chain in CHAINS:
    if chain['source'] in {'Premaster / Mastering', 'Mix Bus / Stereo Bus'}:
        assert 'clipper-limiter' in chain['webAudit']['sourceKeys'], chain['id']
    if any(x in chain['source'].casefold() for x in ['vocal', 'speech', 'podcast', 'dialog']):
        assert 'deess-order' in chain['webAudit']['sourceKeys'], chain['id']

# The audit must fail a chain that actually breaks a hard rule, otherwise a
# green result would prove nothing.
source_chain = next(c for c in CHAINS if c['id'] == 'curated-master-clean')
broken = copy.deepcopy(source_chain)
limiter = next(s for s in broken['steps'] if s['name'] == 'Ozone Maximizer')
broken['steps'].remove(limiter)
broken['steps'].insert(0, limiter)
verdict = audit.audit_chain(broken)
assert verdict['status'] == 'FAIL', verdict
assert any(h['rule'] == 'limiter-last' for h in verdict['hard']), verdict['hard']

# Sends and monitoring are audited too, so the checks are not decorative.
assert any(s['lane'] == 'send' for c in CHAINS for s in c['steps'])
assert any(s['lane'] == 'monitor' for c in CHAINS for s in c['steps'])

print(json.dumps({
    'status': 'PASS',
    'chains': report['chains'],
    'hard': len(report['hard']),
    'soft': report['soft'],
    'sources': len(SOURCES),
}, ensure_ascii=False))
