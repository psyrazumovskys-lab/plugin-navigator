#!/usr/bin/env python3
"""Проверки понятности интерфейса и отсутствия служебных дублей.

Тест не переписывает данные: он фиксирует правила, из-за которых в 3.28.0
появились повторяющиеся «Контроль/Пропустить» в настройках шагов и
английские подписи в интерфейсе.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / "plugin_navigator_database.json").read_text(encoding="utf-8"))
HTML = (ROOT / "Plugin_Navigator_Full.html").read_text(encoding="utf-8")

steps = [s for c in DB["chains"] for s in c["steps"]]
assert len(DB["chains"]) == 114 and len(steps) == 411


def displayed_settings(value: str) -> str:
    """Повторяет plainSettings() из интерфейса: без полей «Контроль» и «Пропустить»."""
    text = re.sub(r"\s*Контроль:[\s\S]*?(?=Пропустить/ослабить|$)", " ", value)
    text = re.sub(r"\s*Пропустить/ослабить[^.]*\.\s*$", " ", text)
    return re.sub(r"\s+", " ", text).strip() or value.strip()


for s in steps:
    text = displayed_settings(s["settings"])
    assert "Контроль:" not in text, (s["name"], text)
    assert "Пропустить/ослабить" not in text, (s["name"], text)
    assert len(text) >= 10, (s["name"], text)
    assert s.get("purpose") and s.get("listenFor") and s.get("skipWhen")

one_step = [c for c in DB["chains"] if len(c["steps"]) == 1]
assert len(one_step) == 5
assert all(c["goal"].startswith("Проверенная стартовая точка") for c in one_step)

# В интерфейсе не должно быть старых английских подписей.
for forbidden in ("GUI/manual", ">Controls<", ">Control<", "Preset загружен", "Curated минимальная"):
    assert forbidden not in HTML, forbidden

# Подсказки к терминам должны быть общим механизмом, а не одним разделом.
assert "data-tip=" in HTML and "tabindex=\"0\"" in HTML
assert "function plainSettings" in HTML
assert "s.how&&s.how!==s.settings" in HTML

# Ответы про мастер в начале и плагины фазы должны быть в самой программе.
assert "Мастер в начале: анализаторы, референс и фаза" in HTML
assert "Плагины для проверки фазы" in HTML
assert HTML.count('master-q') >= 4
for phase_tool in ("Waves InPhase", "Neutron 5 Phase", "Correlometer",
                   "Oscilloscope Multi 2", "StereoScope Pro 2"):
    assert phase_tool in HTML, phase_tool
    assert any(p["name"] == phase_tool for p in DB["plugins"]), phase_tool

# Меню мультифильтров раскрывается внутри страницы, а не поверх неё:
# иначе в узком окне список обрезается и выбрать значение нельзя.
assert ".multi-filter[open]>.mf-menu{position:static" in HTML
assert "addEventListener('toggle'" in HTML

print(json.dumps({
    "status": "PASS",
    "chains": len(DB["chains"]),
    "steps": len(steps),
    "oneStepFinishers": len(one_step),
    "languageRules": 12,
}, ensure_ascii=False))
