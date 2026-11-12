#!/usr/bin/env python3
"""Проверяет компактный конструктор 3.14.0: одна лента этапов, липкая шапка, панель сбоку."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = (ROOT / "build_plugin_navigator.py").read_text(encoding="utf-8")
HTML = (ROOT.parent / "current" / "Plugin_Navigator_Full.html").read_text(encoding="utf-8")


def function_body(name: str) -> str:
    start = SOURCE.index(f"function {name}(")
    end = SOURCE.index("\nfunction ", start + 10)
    return SOURCE[start:end]


simple = function_body("simpleBuilderView")
problems: list[str] = []

for token in (
    "builderStageCardHTML",
    "builderAsideHTML",
    "builderSourceBarHTML",
    "builderExtraHTML",
    "builder-map",
):
    if token not in simple:
        problems.append(f"в simpleBuilderView нет {token}")
for stale in ("skeletonHTML()", "simple-step", "simple-chain"):
    if stale in simple:
        problems.append(f"в simpleBuilderView остался старый блок {stale}")

for token in (
    "function builderStageCardHTML",
    "function builderAsideHTML",
    "function builderOpenStage",
    "state.builderStageOpen",
    "data-stage-jump",
    "data-stage-toggle",
    "builder-head",
):
    if token not in SOURCE:
        problems.append(f"нет {token}")
if "simpleBuilderView(){const items=builderEntryList()" not in SOURCE:
    problems.append("simpleBuilderView не переведён на builderEntryList")

for token in (
    "builderPlanWhyHTML",
    "plan-why-row",
    "Скрыть объяснение порядка",
    'id="orderAssistant"',
    ".builder-head{position:sticky",
    ".builder-shell{display:grid",
    "#pluginPicker{position:fixed",
    ".picker-backdrop{position:fixed",
    "body.picker-open{overflow:hidden}",
    ".bstage-list{display:grid",
):
    if token not in SOURCE:
        problems.append(f"нет стиля {token}")

version = re.search(r"APP_VERSION='([^']+)'", SOURCE).group(1)
if f'"version": "{version}"' not in (ROOT / "plugin_navigator_database.json").read_text(encoding="utf-8"):
    problems.append("версия базы не совпадает с APP_VERSION")
if version not in HTML:
    problems.append("версии нет в собранном HTML")
for stale in ("Почему так<", "Скрыть пояснения<"):
    if stale in SOURCE:
        problems.append(f"остался старый текст кнопки {stale}")
if 'data-skeleton-why' not in simple:
    problems.append("в шапке этапов нет кнопки «Зачем эти этапы»")
if 'id="planWhy"' not in SOURCE:
    problems.append("нет панели плана этапов")

print({"status": "PASS" if not problems else "FAIL", "version": version, "problems": problems})
raise SystemExit(0 if not problems else 1)
