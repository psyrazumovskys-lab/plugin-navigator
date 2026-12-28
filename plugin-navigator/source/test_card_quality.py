#!/usr/bin/env python3
"""Контроль качества карточек: эталонные блоки и происхождение ручек.

Правило миграции: любая карточка, которой ещё нет эталона, перечислена в
reports/auto_cards_remaining.json. Список только уменьшается. Как только
карточку переписали — имя удаляется из списка, и тест начинает её проверять.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / 'plugin_navigator_database.json').read_text(encoding='utf-8'))
ALLOW = json.loads((ROOT.parent / 'reports' / 'auto_cards_remaining.json').read_text(encoding='utf-8'))

CARDS = {p['name']: p for p in DB['plugins']}
REMAINING = set(ALLOW['cards'])

assert REMAINING <= set(CARDS), sorted(REMAINING - set(CARDS))[:5]
assert len(REMAINING) == len(set(REMAINING))

BLOCKS = ('flow', 'structure', 'quickStart', 'mistakes', 'sourceUrl')
MIN_CONTROLS = 4
COMPACT_MIN = 1
# Плагины, у которых на панели физически меньше четырёх органов.
FEW_CONTROLS = {'DaTube': 3}
BAD_EVIDENCE = {'FL', 'PD'}


def check(name: str, p: dict) -> list[str]:
    g = p.get('guide') or {}
    errs = []
    for b in BLOCKS:
        if not g.get(b):
            errs.append(f'{name}: нет блока {b}')
    controls = g.get('controls') or []
    need = FEW_CONTROLS.get(name, COMPACT_MIN if g.get('compact') else MIN_CONTROLS)
    if g.get('compact') and not g.get('compactNote'):
        errs.append(f'{name}: compact без compactNote')
    if len(controls) < need:
        errs.append(f'{name}: ручек {len(controls)} < {need}')
    for c in controls:
        if not c.get('name') or not c.get('role') or not c.get('hear') or not c.get('start'):
            errs.append(f'{name}: неполная ручка {c.get("name")}')
        if c.get('evidence') in BAD_EVIDENCE:
            errs.append(f'{name}: ручка {c.get("name")} из шаблона категории/описания')
    if not str(g.get('sourceUrl', '')).startswith('http'):
        errs.append(f'{name}: нет ссылки на источник')
    plain = g.get('plain') or {}
    if not plain.get('controls'):
        errs.append(f'{name}: пустой слой простого языка')
    return errs


errors = []
checked = 0
for name, p in CARDS.items():
    if name in REMAINING:
        continue
    checked += 1
    errors += check(name, p)

if errors:
    print('\n'.join(errors[:25]))
    print(f'... всего ошибок: {len(errors)}')
    raise SystemExit(1)

print(json.dumps({
    'status': 'PASS',
    'cards_total': len(CARDS),
    'cards_standard': checked,
    'remaining': len(REMAINING),
    'min_controls': MIN_CONTROLS,
}, ensure_ascii=False))
