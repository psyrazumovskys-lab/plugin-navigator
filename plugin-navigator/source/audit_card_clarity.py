#!/usr/bin/env python3
"""Полный аудит понятности карточек Plugin Navigator.

Проверяет все 1774 карточки, а не только слой «простым языком»:
  1) полноту обязательных полей;
  2) повторы названия и шаблонные хвосты;
  3) англоязычные предложения и «мусорные» англицизмы в русской прозе;
  4) длину предложений и среднюю длину быстрого описания;
  5) пустые/очень короткие объяснения ручек и отсутствие tooFar;
  6) служебные фразы, которые повторяются в сотнях карточек.

Выход: JSON с флагами + Markdown-отчёт для релиза.
"""
from __future__ import annotations

import json
import os
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB_PATH = Path(os.environ.get('PN_DB', ROOT / 'plugin_navigator_database.json'))
DB = json.loads(DB_PATH.read_text(encoding='utf-8'))
PLUGINS = DB['plugins']

NAMES = sorted({p['name'] for p in PLUGINS} | {p.get('developer','') for p in PLUGINS if p.get('developer')}, key=len, reverse=True)
CONTROL_NAMES = sorted({c.get('name', '') for p in PLUGINS for c in (p.get('guide', {}).get('controls') or []) if c.get('name')}, key=len, reverse=True)

# Технические сокращения и названия, которые допустимы в русском тексте.
ALLOW = {
    'eq', 'hpf', 'lpf', 'daw', 'ir', 'db', 'khz', 'hz', 'ms', 'lr', 'ab', 'vst', 'au', 'aax',
    'cpu', 'rms', 'lufs', 'vca', 'fet', 'lfo', 'midi', 'fx', 'di', 'id', 'ui', 'vu', 'thd',
    'm/s', 'l/r', 'a/b', 'st', 'mono', 'stereo', 'mid', 'side', 'lr', 'ms',
}
# Английские служебные слова: их наличие в русском предложении — почти всегда
# оставшийся англоязычный кусок, а не название плагина.
EN_STOP = {
    'the', 'and', 'with', 'from', 'that', 'this', 'these', 'those', 'for', 'inside',
    'between', 'combines', 'adds', 'is', 'are', 'was', 'were', 'of', 'to', 'in', 'on',
    'by', 'or', 'as', 'when', 'while', 'without', 'into', 'over', 'under', 'through',
    'your', 'you', 'it', 'its', 'can', 'will', 'has', 'have', 'be', 'at', 'an', 'a',
}
GENERIC_EN = {
    'finisher', 'premaster', 'instrument', 'buses', 'bus', 'stages', 'stage', 'broad',
    'macro', 'clean', 'tone', 'source', 'amount', 'level', 'match', 'bypass', 'routing',
    'preset', 'headroom', 'clipping', 'release', 'attack', 'threshold', 'ratio',
    'processing', 'repair', 'workflow', 'transfer', 'preview', 'dramatic', 'destruction',
    'finished', 'sound', 'chain', 'control', 'controls', 'input', 'output', 'mix',
    'drive', 'compression', 'compressor', 'saturation', 'limiter', 'reverb', 'delay',
    'width', 'stereo', 'mono', 'filter', 'filters', 'band', 'bands', 'gain', 'volume',
    'master', 'track', 'tracks', 'stem', 'stems', 'record', 'recording', 'vocal', 'drum',
    'drums', 'bass', 'guitar', 'piano', 'synth', 'kick', 'snare', 'room', 'send',
    'return', 'insert', 'dry', 'wet', 'parallel', 'feedback', 'modulation', 'chorus',
    'phaser', 'flanger', 'pitch', 'timing', 'character', 'density', 'transient',
    'envelope', 'dynamic', 'dynamics', 'frequency', 'frequencies', 'spectrum',
    'resonance', 'resonant', 'noise', 'hum', 'click', 'pop', 'breath', 'sibilance',
    'ducking', 'sidechain', 'glue', 'punch', 'body', 'air', 'warmth', 'depth',
}
CATALOG = 'В каталоге он встречается'
BOILER = 'Названия ручек оставляйте'
WRONG_HINTS = (
    'ритмично приседает по внешнему ключу',
    'сжимает быстро и напористо',
    'слегка склеивает группу',
    'мягко округляет и уплотняет по-ламповому',
)
GENERIC_PREFIX = re.compile(r'^(Стерео|Моно|Многоканальный|Surround)-компонент[^.]*\.\s*', re.I)
SENT_SPLIT = re.compile(r'(?<=[.!?])\s+')
WORD = re.compile(r"[A-Za-zА-Яа-яЁё][A-Za-zА-Яа-яЁё'\-]*")


def sentences(text: str) -> list[str]:
    return [s.strip() for s in SENT_SPLIT.split(text or '') if s.strip()]


def words(text: str) -> list[str]:
    return WORD.findall(text or '')


def latin_tokens(text: str) -> list[str]:
    return [w.lower() for w in words(text) if re.fullmatch(r"[A-Za-z'\-]+", w)]


def quick_text(p: dict) -> str:
    g = p.get('guide') or {}
    return (g.get('simple') or p.get('description') or '').strip()


_PROTECT = sorted({n for n in (NAMES + CONTROL_NAMES) if len(n) >= 3}, key=len, reverse=True)
_PROTECT_RE = re.compile('|'.join(re.escape(n) for n in _PROTECT), re.I) if _PROTECT else None


def _without_names(s: str) -> str:
    return _PROTECT_RE.sub(' ', s) if _PROTECT_RE else s


def is_english_sentence(s: str) -> bool:
    clean = _without_names(s)
    ws = words(clean)
    lt = [w.lower() for w in ws if re.fullmatch(r"[A-Za-z'\-]+", w)]
    cyr = [w for w in ws if re.search(r'[А-Яа-яЁё]', w)]
    if len(lt) < 4:
        return False
    stop = sum(1 for w in lt if w in EN_STOP)
    if cyr:
        return False
    return stop >= 1 or len(lt) >= 5


def has_english_run(s: str) -> bool:
    """Английская фраза, а не имя/название из 2–3 слов без служебных слов."""
    clean = _without_names(s)
    for m in re.finditer(r"[A-Za-z][A-Za-z'\-]*(?:\s+[A-Za-z][A-Za-z'\-]*){2,}", clean):
        run = m.group(0)
        ws = [w.lower() for w in run.split()]
        if len(ws) >= 4 or any(w in EN_STOP for w in ws):
            return True
    return False


def audit() -> dict:
    flags: dict[str, list] = defaultdict(list)
    quick_lengths: list[int] = []
    quick_sentence_lengths: list[int] = []
    all_sentence_lengths: list[int] = []
    jargon = Counter()
    per_card = []

    for p in PLUGINS:
        name = p['name']
        g = p.get('guide') or {}
        q = quick_text(p)
        full = (g.get('fullDescription') or '').strip()
        qs = sentences(q)
        card_flags = []

        if len(q) < 70:
            flags['short_quick'].append({'plugin': name, 'len': len(q), 'text': q})
            card_flags.append('short_quick')
        if len(qs) >= 2 and qs[0].casefold().startswith(name.casefold()) and name.casefold() in qs[1].casefold():
            flags['name_twice'].append({'plugin': name, 'text': q[:220]})
            card_flags.append('name_twice')
        if CATALOG in q:
            flags['catalog_boilerplate'].append(name)
            card_flags.append('catalog_boilerplate')
        if GENERIC_PREFIX.match(p.get('description') or ''):
            flags['generic_prefix'].append(name)
            card_flags.append('generic_prefix')
        for h in WRONG_HINTS:
            if h in q:
                flags['wrong_hint'].append({'plugin': name, 'hint': h})
                card_flags.append('wrong_hint')
                break
        if BOILER in full:
            flags['full_boilerplate'].append(name)
            card_flags.append('full_boilerplate')
        if 'Именно у ' in (g.get('sound') or ''):
            flags['sound_template'].append(name)
            card_flags.append('sound_template')

        # Английские предложения и англицизмы — по быстрому тексту и полному описанию.
        for fld, txt in (('quick', q), ('full', full)):
            for s in sentences(txt):
                if is_english_sentence(s):
                    flags['english_sentence'].append({'plugin': name, 'field': fld, 'text': s[:180]})
                    card_flags.append('english_sentence')
                    break
                if has_english_run(s):
                    flags['mixed_language'].append({'plugin': name, 'field': fld, 'text': s[:180]})
                    card_flags.append('mixed_language')
                    break
        for fld, txt in (('quick', q), ('why', g.get('whyChoose') or '')):
            for tok in latin_tokens(txt):
                if tok not in ALLOW and tok not in EN_STOP and tok not in GENERIC_EN:
                    jargon[tok] += 1
        if has_english_run(q) and not is_english_sentence(q):
            flags['generic_english'].append(name)
            card_flags.append('generic_english')

        # Длина и читаемость.
        quick_lengths.append(len(q))
        for s in qs:
            n = len(words(s))
            quick_sentence_lengths.append(n)
            if n > 32:
                flags['long_quick_sentence'].append({'plugin': name, 'words': n, 'text': s[:180]})
                card_flags.append('long_quick_sentence')
        for s in sentences(full):
            n = len(words(s))
            all_sentence_lengths.append(n)
            if n > 42:
                flags['long_full_sentence'].append({'plugin': name, 'words': n, 'text': s[:180]})
                card_flags.append('long_full_sentence')

        # Руки: пустые tooFar, слишком короткие объяснения.
        for c in (g.get('controls') or []):
            cname = c.get('name') or '?'
            for fld in ('role', 'hear', 'start'):
                _v = (c.get(fld) or '').strip()
                if not _v or _v in ('—', '-', '–'):
                    flags['thin_control'].append({'plugin': name, 'control': cname, 'field': fld})
                    card_flags.append('thin_control')
            if not (c.get('tooFar') or '').strip():
                flags['missing_toofar'].append({'plugin': name, 'control': cname})
                card_flags.append('missing_toofar')

        # Простым языком: пустые поля и пустые tooFar.
        pl = g.get('plain') or {}
        for fld in ('what', 'why', 'hear', 'diff'):
            if len((pl.get(fld) or '').strip()) < 20:
                flags['thin_plain'].append({'plugin': name, 'field': fld})
                card_flags.append('thin_plain')
        for c in (pl.get('controls') or []):
            for fld in ('plain', 'turn', 'start', 'tooFar'):
                if not (c.get(fld) or '').strip():
                    flags['plain_control_empty'].append({'plugin': name, 'control': c.get('name'), 'field': fld})
                    card_flags.append('plain_control_empty')

        per_card.append({
            'plugin': name,
            'flags': sorted(set(card_flags)),
            'quick_chars': len(q),
            'quick_words': len(words(q)),
            'quick_sentences': len(qs),
            'avg_sentence_words': round(sum(len(words(s)) for s in qs) / max(1, len(qs)), 1),
        })

    per_card.sort(key=lambda r: (-len(r['flags']), -r['quick_words']))
    counts = {k: len(v) for k, v in sorted(flags.items())}
    return {
        'version': DB.get('version'),
        'cards': len(PLUGINS),
        'quick_chars_avg': round(statistics.mean(quick_lengths), 1),
        'quick_chars_median': statistics.median(quick_lengths),
        'quick_words_avg': round(statistics.mean([len(words(quick_text(p))) for p in PLUGINS]), 1),
        'quick_sentence_words_avg': round(statistics.mean(quick_sentence_lengths), 1),
        'quick_sentence_words_p95': sorted(quick_sentence_lengths)[int(len(quick_sentence_lengths) * 0.95)],
        'full_sentence_words_avg': round(statistics.mean(all_sentence_lengths), 1),
        'counts': counts,
        'top_jargon': jargon.most_common(60),
        'worst_cards': per_card[:40],
        'flags': dict(flags),
    }


def write_markdown(rep: dict, path: Path) -> None:
    c = rep['counts']
    lines = [
        '# Аудит понятности карточек Plugin Navigator',
        '',
        f"Версия базы: **{rep['version']}**. Проверено карточек: **{rep['cards']}**.",
        '',
        '## Сводка',
        '',
        '| Метрика | Значение |',
        '|---|---:|',
        f"| Средняя длина быстрого описания | {rep['quick_chars_avg']} символов |",
        f"| Медиана длины быстрого описания | {rep['quick_chars_median']} символов |",
        f"| Средняя длина предложения в быстром описании | {rep['quick_sentence_words_avg']} слов |",
        f"| 95-й перцентиль длины предложения | {rep['quick_sentence_words_p95']} слов |",
        f"| Средняя длина предложения в полном описании | {rep['full_sentence_words_avg']} слов |",
        '',
        '## Найденные проблемы',
        '',
        '| Флаг | Карточек / вхождений |',
        '|---|---:|',
    ]
    for k, v in c.items():
        lines.append(f'| `{k}` | {v} |')
    lines += ['', '## Самые проблемные карточки', '', '| Карточка | Флаги | Слов в быстром описании |', '|---|---|---:|']
    for row in rep['worst_cards'][:25]:
        lines.append(f"| {row['plugin']} | {', '.join(row['flags']) or '—'} | {row['quick_words']} |")
    lines += ['', '## Частые англицизмы в русской прозе', '', '| Слово | Вхождений |', '|---|---:|']
    for w, n in rep['top_jargon'][:30]:
        lines.append(f'| {w} | {n} |')
    lines += ['', '## Примеры', '']
    for key in ('english_sentence', 'wrong_hint', 'name_twice', 'catalog_boilerplate'):
        items = rep['flags'].get(key) or []
        lines.append(f'### {key} ({len(items)})')
        for item in items[:8]:
            if isinstance(item, dict):
                lines.append(f"- **{item.get('plugin')}**: {item.get('text') or item.get('hint') or ''}")
            else:
                lines.append(f'- {item}')
        lines.append('')
    path.write_text('\n'.join(lines) + '\n', encoding='utf-8')


if __name__ == '__main__':
    rep = audit()
    out_json = ROOT.parent / 'reports' / 'card_clarity_audit.json'
    out_md = ROOT.parent / 'reports' / 'card_clarity_audit.md'
    out_json.write_text(json.dumps(rep, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    write_markdown(rep, out_md)
    print(json.dumps({k: rep[k] for k in ('cards', 'quick_chars_avg', 'quick_sentence_words_avg', 'counts')}, ensure_ascii=False, indent=1))
    print('report:', out_md)
