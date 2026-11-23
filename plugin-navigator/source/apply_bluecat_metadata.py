#!/usr/bin/env python3
"""Merge the Blue Cat Audio plain-language and marker entries into JSON layers."""

from __future__ import annotations

import json
from pathlib import Path

from bluecat_plain import BLUECAT_MARKERS, BLUECAT_PLAIN
from zynaptiq_additions_plain import ZYNAPTIQ_ADDITIONS_MARKERS, ZYNAPTIQ_ADDITIONS_PLAIN

ROOT = Path(__file__).resolve().parent
PLAIN_PATH = ROOT / 'plain_language_guide.json'
MARKERS_PATH = ROOT / 'plugin_markers.json'


def main() -> None:
    plain = json.loads(PLAIN_PATH.read_text(encoding='utf-8'))
    plain['style'] = plain['style'].replace('ВСЕ 1619 плагинов', 'ВСЕ 1649 плагинов')
    plain['style'] = plain['style'].replace('1619 плагинов', '1649 плагинов')
    for name, entry in {**BLUECAT_PLAIN, **ZYNAPTIQ_ADDITIONS_PLAIN}.items():
        entry = dict(entry)
        entry['controls'] = [
            {'name': n, 'plain': p, 'turn': h, 'start': st, 'tooFar': far}
            for n, p, h, st, far in entry.get('controls', [])
        ]
        plain['plugins'][name] = entry
    PLAIN_PATH.write_text(json.dumps(plain, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

    markers = json.loads(MARKERS_PATH.read_text(encoding='utf-8'))
    for name, (level, status, chars) in {**BLUECAT_MARKERS, **ZYNAPTIQ_ADDITIONS_MARKERS}.items():
        markers['plugins'][name] = {
            'level': level,
            'status': status,
            'chars': chars,
            'basis': 'Официальные страницы и мануалы Blue Cat Audio: назначение, элементы управления и рабочий сценарий; сложность и статус — оценка по источнику.',
        }
    MARKERS_PATH.write_text(json.dumps(markers, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'plain entries: {len(plain["plugins"])}, marker entries: {len(markers["plugins"])}')


if __name__ == '__main__':
    main()
