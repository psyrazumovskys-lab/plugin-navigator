#!/usr/bin/env python3
"""Аудит слоя «простым языком»: структура, полнота полей и никаких выдуманных ручек.

Каждая запись в plain_language_guide.json должна:
- ссылаться на реальный плагин базы;
- иметь непустые what/why/hear;
- для каждой ручки: name/plain/turn непусты, name совпадает с реальным Control
  из guide.controls этого плагина (семейные записи — без строгой проверки);
- счётчики coverage в собранной базе сходиться с файлом.
"""

from __future__ import annotations

import json
from pathlib import Path

from installed_2026_catalog import INSTALLED_CONTROLS

ROOT = Path(__file__).resolve().parent
PLAIN = json.loads((ROOT / "plain_language_guide.json").read_text(encoding="utf-8"))
DB = json.loads((ROOT / "plugin_navigator_database.json").read_text(encoding="utf-8"))

plugins = {p["name"]: p for p in DB["plugins"]}
n_ctl = 0
for name, entry in (PLAIN.get("plugins") or {}).items():
    p = plugins.get(name)
    assert p, f"плагина нет в базе: {name}"
    for field in ("what", "why", "hear", "diff"):
        value = entry.get(field)
        assert isinstance(value, str) and value.strip(), f"{name}: пустое поле {field}"
    assert isinstance(entry.get("sources"), list), f"{name}: sources должен быть списком"
    real_controls = {c["name"] for c in ((p.get("guide") or {}).get("controls") or [])}
    real_controls |= {c["name"] for c in INSTALLED_CONTROLS.get(name, [])}
    for c in entry.get("controls") or []:
        for field in ("name", "plain", "turn"):
            value = c.get(field)
            assert isinstance(value, str) and value.strip(), f"{name}/{c.get('name')}: пустое {field}"
        if real_controls:
            assert c["name"] in real_controls, f"{name}: выдуманная ручка {c['name']}"
        n_ctl += 1

families = {f["key"] for f in DB["families"]}
for key in (PLAIN.get("families") or {}):
    assert key in families, f"семейства нет в базе: {key}"

cov = DB.get("coverage", {})
assert cov.get("plainCards") == len(PLAIN.get("plugins") or {}), "plainCards расходится с файлом"
assert cov.get("plainControls") == n_ctl, "plainControls расходится с файлом"

print(
    json.dumps(
        {
            "status": "PASS",
            "plainCards": len(PLAIN.get("plugins") or {}),
            "plainControls": n_ctl,
            "plainFamilies": len(PLAIN.get("families") or {}),
        },
        ensure_ascii=False,
    )
)
