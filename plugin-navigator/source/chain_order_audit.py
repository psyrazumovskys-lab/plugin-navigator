"""Order-of-operations audit for every chain, checked against published guidance.

The chains were already researched by ``chain_research_audit`` (routing, send
levels, starting ranges). This module checks the one thing a reader can verify
without hearing the mix: the order of the steps.

Hard rules come from sources where the recommendation is unambiguous:

* cleanup (denoise, gate, tuning) and phase alignment come before tone and
  dynamics — iZotope "Signal chain: order of operations", Waves vocal order;
* a true-peak limiter is the last processor, only meters follow — iZotope
  "Getting to know brickwall limiters", Audiospectra mastering order;
* a clipper sits before the limiter, never after it — Audiospectra;
* time effects used as sends are 100 % wet and post-fader — Sound On Sound;
* monitoring is a parallel path and must be marked as not exported.

Soft rules are documented alternatives, not defects: tonal EQ after
compression, de-esser after the compressor, saturation before compression,
amp sims before EQ and creative effects anywhere. They are reported so the
reader knows the choice was deliberate.
"""
import re

# Buckets describe the conventional audible order. A higher bucket normally
# comes later; steps outside the table (macro strips, creative effects, width
# tools) are deliberately unranked.
CLEANUP = {'Шумодав / denoise', 'Gate / expander', 'Тюнинг / pitch'}
TONE = {'EQ / тон', 'Убрать резкость / de-harsh', 'Де-эссер / sibilance'}
DYNAMICS = {'Компрессия / уровень', 'Транзиденты', 'Низ / фундамент'}
COLOR = {'Сатурация / цвет'}
TIME = {'Delay / echo', 'Reverb / пространство'}
PEAK = {'Limiter / clipper'}

BUCKET = {}
for task in CLEANUP:
    BUCKET[task] = 0
for task in TONE:
    BUCKET[task] = 1
for task in DYNAMICS:
    BUCKET[task] = 2
for task in COLOR:
    BUCKET[task] = 3
for task in TIME:
    BUCKET[task] = 4
for task in PEAK:
    BUCKET[task] = 5

PHASE_ALIGN_RE = re.compile(r'inphase|phase\s*align|polarity|поляр', re.I)
WIDTH_RE = re.compile(r'bx_control|imager|width|widener|panman|spread|stereo', re.I)
LIMITER_RE = re.compile(r'pro-l|maximizer|limitless|\bl-?[23]\b|limiter|invisible', re.I)
CLIPPER_RE = re.compile(r'kclip|clipper|standardclip|clip', re.I)

SOFT_RULES = {
    'eq-after-compression': 'Тональный эквалайзер после компрессора: так правится уже склеенный звук, источник это допускает.',
    'deess-after-compression': 'Де-эссер после компрессора: iZotope считает допустимыми и до, и после, и в двух местах.',
    'saturation-before-compression': 'Сатурация до компрессора: сознательный выбор плотности вместо прозрачности.',
    'amp-before-eq': 'Усилитель или кабинет до эквалайзера: так слышно, что именно правит EQ после перегруза.',
    'creative-anywhere': 'Творческий эффект вне общего порядка: решение по звуку, а не по схеме.',
    'width-at-end': 'Инструмент ширины в конце цепи: расширение после тона и динамики.',
}


def _is_limiter(step):
    return step['task'] in PEAK and LIMITER_RE.search(step['name'] or '') and not CLIPPER_RE.search(step['name'] or '')


def _is_clipper(step):
    return step['task'] in PEAK and CLIPPER_RE.search(step['name'] or '') and not LIMITER_RE.search(step['name'] or '')


def _is_phase_alignment(step):
    return step['task'] == 'Фаза / стерео' and PHASE_ALIGN_RE.search(step['name'] or '') and not WIDTH_RE.search(step['name'] or '')


def _is_width(step):
    return step['task'] in {'Фаза / стерео', 'Модуляция / ширина'} and bool(WIDTH_RE.search(step['name'] or ''))


def bucket_of(step):
    if _is_phase_alignment(step):
        return 0
    if _is_limiter(step):
        return 6
    return BUCKET.get(step['task'])


def audit_chain(chain):
    """Return {'id', 'status', 'hard': [...], 'soft': [...], 'checked': n}."""
    steps = chain['steps']
    inserts = [s for s in steps if s['lane'] == 'insert']
    hard, soft = [], []

    for index, step in enumerate(inserts):
        earlier = inserts[:index]
        later = inserts[index + 1:]
        bucket = bucket_of(step)

        # H1: cleanup and phase alignment belong to the front of the chain.
        if bucket == 0:
            blockers = [s for s in earlier if (bucket_of(s) or 0) >= 1]
            if blockers:
                hard.append({
                    'rule': 'cleanup-first',
                    'step': step['name'],
                    'detail': f"{step['task']} стоит после {blockers[0]['task']} ({blockers[0]['name']})",
                })

        # H2: nothing audible may follow a true-peak limiter.
        if _is_limiter(step):
            after = [s for s in later if s['task'] != 'Контроль / анализ']
            if after:
                hard.append({
                    'rule': 'limiter-last',
                    'step': step['name'],
                    'detail': f"после лимитера стоит {after[0]['task']} ({after[0]['name']})",
                })

        # H3: a clipper may only be followed by the limiter.
        if _is_clipper(step):
            after = [s for s in later if s['task'] != 'Контроль / анализ' and not _is_limiter(s)]
            if after:
                hard.append({
                    'rule': 'clipper-before-limiter',
                    'step': step['name'],
                    'detail': f"после клиппера до лимитера стоит {after[0]['task']} ({after[0]['name']})",
                })

        # Soft: documented alternatives, reported but never failed.
        if step['task'] == 'EQ / тон' and any(s['task'] == 'Компрессия / уровень' for s in earlier):
            soft.append('eq-after-compression')
        if step['task'] == 'Де-эссер / sibilance' and any(s['task'] == 'Компрессия / уровень' for s in earlier):
            soft.append('deess-after-compression')
        if step['task'] == 'Сатурация / цвет' and any(s['task'] == 'Компрессия / уровень' for s in later):
            soft.append('saturation-before-compression')
        if step['task'] == 'EQ / тон' and any(s['task'] == 'Amp / cabinet / pedal' for s in earlier):
            soft.append('amp-before-eq')
        if step['task'] in {'Creative FX', 'Amp / cabinet / pedal'}:
            soft.append('creative-anywhere')
        if _is_width(step) and any(bucket_of(s) is not None and bucket_of(s) < 3 for s in earlier):
            soft.append('width-at-end')

    # H4: monitoring is a parallel path, so it must never be exported.
    for step in steps:
        if step['lane'] == 'monitor' and 'не экспорт' not in step.get('settings', '').casefold():
            hard.append({'rule': 'monitor-not-export', 'step': step['name'], 'detail': 'контроль не помечен как не экспорт'})

    # H5: a time effect used as a send is 100 % wet and post-fader.
    for step in steps:
        if step['lane'] == 'send' and step['task'] in TIME:
            text = step.get('settings', '').casefold()
            if not ('100% wet' in text or '100% обработанного' in text):
                hard.append({'rule': 'send-wet', 'step': step['name'], 'detail': 'посыл без 100% обработанного'})
            if not ('post-fader' in text or 'после фейдера' in text):
                hard.append({'rule': 'send-postfader', 'step': step['name'], 'detail': 'посыл не после фейдера'})

    return {
        'id': chain['id'],
        'source': chain['source'],
        'goal': chain['goal'],
        'steps': len(steps),
        'status': 'PASS' if not hard else 'FAIL',
        'hard': hard,
        'soft': sorted(set(soft)),
        'sources': list(chain.get('webAudit', {}).get('sourceKeys', [])),
    }


def audit_chains(chains):
    results = [audit_chain(chain) for chain in chains]
    hard = [h for r in results for h in [dict(h, chain=r['id']) for h in r['hard']]]
    soft = {}
    for result in results:
        for key in result['soft']:
            soft[key] = soft.get(key, 0) + 1
    return {
        'chains': len(results),
        'passed': sum(1 for r in results if r['status'] == 'PASS'),
        'hard': hard,
        'soft': soft,
        'results': results,
    }


def format_summary(report):
    return {
        'chains': report['chains'],
        'passed': report['passed'],
        'hard': len(report['hard']),
        'soft': report['soft'],
    }
