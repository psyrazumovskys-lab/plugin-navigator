#!/usr/bin/env python3
"""Merge the M Media plain-language and marker entries into the JSON layers."""

from __future__ import annotations

import json
from pathlib import Path

from mmedia_plain import MMEDIA_PLAIN, MMEDIA_MARKERS

ROOT = Path(__file__).resolve().parent
PLAIN_PATH = ROOT / 'plain_language_guide.json'
MARKERS_PATH = ROOT / 'plugin_markers.json'


def main() -> None:
    plain = json.loads(PLAIN_PATH.read_text(encoding='utf-8'))
    plain['style'] = plain['style'].replace('ВСЕ 1603 плагина', 'ВСЕ 1619 плагинов')
    plain['style'] = plain['style'].replace('1603 плагина', '1619 плагинов')
    for name, entry in MMEDIA_PLAIN.items():
        entry = dict(entry)
        entry['controls'] = [
            {'name': n, 'plain': p, 'turn': h, 'start': st, 'tooFar': far}
            for n, p, h, st, far in entry.get('controls', [])
        ]
        plain['plugins'][name] = entry
    PLAIN_PATH.write_text(json.dumps(plain, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

    markers = json.loads(MARKERS_PATH.read_text(encoding='utf-8'))
    for name, (level, status, chars) in MMEDIA_MARKERS.items():
        markers['plugins'][name] = {
            'level': level,
            'status': status,
            'chars': chars,
            'basis': 'Официальная страница продукта Audioloom: назначение, элементы управления и рекомендуемый рабочий сценарий; сложность и статус — оценка по источнику.',
        }
    MARKERS_PATH.write_text(json.dumps(markers, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'plain entries: {len(plain["plugins"])}, marker entries: {len(markers["plugins"])}')


if __name__ == '__main__':
    main()
