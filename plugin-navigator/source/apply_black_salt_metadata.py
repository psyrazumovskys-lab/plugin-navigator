#!/usr/bin/env python3
"""Merge the Black Salt Audio plain-language and marker layers into the JSON guide."""

from __future__ import annotations

import json
from pathlib import Path

from black_salt_plain import BLACK_SALT_MARKERS, BLACK_SALT_PLAIN

ROOT = Path(__file__).resolve().parent
PLAIN_PATH = ROOT / 'plain_language_guide.json'
MARKERS_PATH = ROOT / 'plugin_markers.json'


def main() -> None:
    plain = json.loads(PLAIN_PATH.read_text(encoding='utf-8'))
    for old, new in (('1801', '1816'), ('1774', '1816'), ('1619', '1816'), ('1649', '1816')):
        plain['style'] = plain['style'].replace(f'ВСЕ {old} плагинов', f'ВСЕ {new} плагинов')
        plain['style'] = plain['style'].replace(f'{old} плагинов', f'{new} плагинов')
    plain['plugins'].update(BLACK_SALT_PLAIN)
    PLAIN_PATH.write_text(json.dumps(plain, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

    markers = json.loads(MARKERS_PATH.read_text(encoding='utf-8'))
    markers['plugins'].update(BLACK_SALT_MARKERS)
    MARKERS_PATH.write_text(json.dumps(markers, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f"plain entries: {len(plain['plugins'])}, marker entries: {len(markers['plugins'])}")


if __name__ == '__main__':
    main()
