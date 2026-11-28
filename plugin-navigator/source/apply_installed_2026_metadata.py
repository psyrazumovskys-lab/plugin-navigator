#!/usr/bin/env python3
"""Merge the 24 installed-product cards (3.30.0) into the plain/marker layers."""

from __future__ import annotations

import json
import re
from pathlib import Path

from installed_2026_plain import INSTALLED_MARKERS, INSTALLED_PLAIN

ROOT = Path(__file__).resolve().parent
PLAIN_PATH = ROOT / 'plain_language_guide.json'
MARKERS_PATH = ROOT / 'plugin_markers.json'


def main() -> None:
    plain = json.loads(PLAIN_PATH.read_text(encoding='utf-8'))
    before = len(plain['plugins'])
    plain['plugins'].update(INSTALLED_PLAIN)
    target = len(plain['plugins'])
    plain['style'] = re.sub(r'ВСЕ \d+ плагинов', f'ВСЕ {target} плагинов', plain['style'])
    plain['style'] = re.sub(r'(?<!ВСЕ )\b\d+ плагинов', f'{target} плагинов', plain['style'])
    PLAIN_PATH.write_text(json.dumps(plain, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

    markers = json.loads(MARKERS_PATH.read_text(encoding='utf-8'))
    markers['plugins'].update(INSTALLED_MARKERS)
    MARKERS_PATH.write_text(json.dumps(markers, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f"plain: {before} -> {len(plain['plugins'])}, markers: {len(markers['plugins'])}")


if __name__ == '__main__':
    main()
