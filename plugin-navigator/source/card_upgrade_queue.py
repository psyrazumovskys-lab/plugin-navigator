#!/usr/bin/env python3
"""Очередь доработки карточек: группировка по продукту (одна страница = один ресёрч).

Печатает сводку по волнам и пишет reports/Auto_Cards_Queue.csv со всеми
карточками, которым нужна доработка, с номером волны и партии.
"""
from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / 'plugin_navigator_database.json').read_text(encoding='utf-8'))

CURATED = {'Black Box Analog Design HG-2', 'FabFilter Pro-Q 4', 'smart:EQ 4', 'Gullfoss',
           'Gullfoss Master', 'soothe2', 'Maag EQ4', 'Dangerous BAX EQ Master',
           'Dangerous BAX EQ Mix', 'Looptrotter SA2RATE2', 'SPL PQ', 'Millennia NSEQ-2',
           'TBTECH Kirchhoff-EQ', 'EQ SITRAL-295'}


def quality(p: dict) -> str:
    g = p.get('guide') or {}
    evs = {c.get('evidence') for c in g.get('controls') or []}
    if 'FL' in evs:
        return 'FL'
    if 'PD' in evs:
        return 'PD'
    if 'PS' in evs:
        return 'PS'
    return 'PI'


def page(p: dict) -> str:
    o = p.get('official') or {}
    return o.get('productPage') or p.get('link') or ''


def needs_work(p: dict) -> bool:
    g = p.get('guide') or {}
    if p['name'] in CURATED:
        return False
    blocks = ('flow', 'structure', 'quickStart', 'mistakes', 'sourceUrl')
    return any(not g.get(k) for k in blocks) or quality(p) in ('FL', 'PD')


WAVES_GROUPS = {
    'EQ': ('EQ и tone shaping', 'Pultec и passive EQ', 'Neve и British EQ', 'Console, preamp и analog path',
           'Shelving, BAX и broad tone', 'Linear-phase и mastering EQ'),
    'DYN': ('Чистые и универсальные компрессоры', 'FET-компрессоры', 'Opto-компрессоры', 'VCA-компрессоры',
            'Bus-компрессоры', 'Multiband и spectral dynamics', 'Brickwall limiters', 'Clippers',
            'Multiband maximizers', 'Gate и expander'),
    'FX': ('Algorithmic reverbs', 'Convolution и hybrid reverbs', 'Универсальные и character delays',
           'Chorus, flanger и phaser', 'Doubling и widening', 'Modulation и stereo', 'Harmonic enhancers',
           'Overdrive, distortion и fuzz', 'Tube и transformer saturation'),
}


def wave_of(p: dict) -> str:
    dev = p.get('developer') or ''
    q = quality(p)
    fam = p.get('family') or ''
    if q == 'FL':
        return 'W1 · шаблон категории'
    if dev == 'Steinberg Media Technologies':
        return 'W2 · Steinberg (один хаб)'
    if dev in ('Voxengo', 'Arturia', 'TBProAudio'):
        return 'W3 · Voxengo / Arturia / TBProAudio'
    if dev == 'iZotope':
        return 'W4 · iZotope'
    if q == 'PD':
        return 'W5 · ручки из описания'
    if dev == 'Plugin Alliance':
        return 'W6 · Plugin Alliance'
    if dev == 'Waves':
        for code, fams in WAVES_GROUPS.items():
            if fam in fams:
                return f'W7 · Waves {code}'
        return 'W7 · Waves прочее'
    if dev in ('Analog Obsession', 'Kilohearts', 'Acon Digital', 'Blue Cat Audio',
               'Black Rooster Audio', 'Zynaptiq'):
        return 'W8 · AO / Kilohearts / Acon / Blue Cat / BSA / Zynaptiq'
    return 'W9 · остальные вендоры'


def main() -> None:
    rows = []
    for p in DB['plugins']:
        if not needs_work(p):
            continue
        rows.append({
            'wave': wave_of(p),
            'developer': p.get('developer') or '',
            'family': p.get('family') or '',
            'name': p['name'],
            'id': p['id'],
            'quality': quality(p),
            'controls': len((p.get('guide') or {}).get('controls') or []),
            'product': page(p),
        })
    rows.sort(key=lambda r: (r['wave'], r['product'], r['name']))

    # нумерация партий по 25 карточек, но без разрыва группы одного продукта
    batch = 0
    current = None
    count = 0
    product_of_batch = None
    for r in rows:
        if r['product'] != product_of_batch and count >= 25:
            batch += 1
            count = 0
        product_of_batch = r['product']
        r['batch'] = batch
        count += 1

    out = ROOT.parent / 'reports' / 'Auto_Cards_Queue.csv'
    with out.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['wave', 'batch', 'name', 'developer', 'family', 'quality', 'controls', 'product', 'id'])
        w.writeheader()
        w.writerows(rows)

    by_wave = Counter(r['wave'] for r in rows)
    print('всего карточек к доработке:', len(rows))
    print('уникальных продуктов:', len({r['product'] for r in rows}))
    print('партий:', max(r['batch'] for r in rows) + 1)
    for wv, n in sorted(by_wave.items()):
        prods = len({r['product'] for r in rows if r['wave'] == wv})
        print(f'  {wv}: {n} карточек / {prods} продуктов')
    q = Counter(r['quality'] for r in rows)
    print('по качеству:', dict(q))
    print('csv:', out)


if __name__ == '__main__':
    main()
