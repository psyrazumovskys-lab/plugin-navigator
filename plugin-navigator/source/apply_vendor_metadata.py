#!/usr/bin/env python3
"""Merge the 3.25.0 plain-language and marker layers into the JSON guide."""

from __future__ import annotations

import json
from pathlib import Path

from vendor_plain import VENDOR_MARKERS, VENDOR_PLAIN

ROOT = Path(__file__).resolve().parent
PLAIN_PATH = ROOT / 'plain_language_guide.json'
MARKERS_PATH = ROOT / 'plugin_markers.json'


def main() -> None:
    plain = json.loads(PLAIN_PATH.read_text(encoding='utf-8'))
    for old, new in (('1619', '1774'), ('1649', '1774')):
        plain['style'] = plain['style'].replace(f'ВСЕ {old} плагинов', f'ВСЕ {new} плагинов')
        plain['style'] = plain['style'].replace(f'{old} плагинов', f'{new} плагинов')
    plain['plugins'].update(VENDOR_PLAIN)
    PLAIN_PATH.write_text(json.dumps(plain, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

    markers = json.loads(MARKERS_PATH.read_text(encoding='utf-8'))
    for name, marker in VENDOR_MARKERS.items():
        vendor = 'Kilohearts' if name.startswith('kHs ') or name in {
            'Carve EQ', 'Disperser', 'Faturator', 'Multipass', 'Slice EQ', 'Snap Heap',
        } else 'Analog Obsession'
        markers['plugins'][name] = {
            **marker,
            'basis': (f'Официальные страницы и документация {vendor}: назначение, '
                      'элементы управления и рабочий сценарий; сложность и статус — '
                      'оценка по источнику.'),
        }
    MARKERS_PATH.write_text(json.dumps(markers, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'plain entries: {len(plain["plugins"])}, marker entries: {len(markers["plugins"])}')


if __name__ == '__main__':
    main()
