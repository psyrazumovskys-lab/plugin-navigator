#!/usr/bin/env python3
"""Проверки разделения «Очистки» и новых этапов (3.13).

Что проверяется:
- в цепочках больше нет общего этапа «Очистка / repair»;
- де-эссеры, тюнинг, de-harsh и шумодавы разложены по своим этапам;
- новые этапы есть в базе источников и в пояснениях;
- порядок этапов и подписи не потерялись в собранном HTML.
"""
from __future__ import annotations

import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / "plugin_navigator_database.json").read_text(encoding="utf-8"))
EXPLAIN = json.loads((ROOT / "builder_explanations.json").read_text(encoding="utf-8"))
SOURCE = (ROOT / "build_plugin_navigator.py").read_text(encoding="utf-8")
HTML = (ROOT.parent / "current" / "Plugin_Navigator_Full.html").read_text(encoding="utf-8")
STAGE_LIST = re.findall(r"'([^']+)'", re.search(r"STAGE_LIST=\[(.*?)\];", SOURCE, re.S).group(1))

NEW = {
    "Gain staging / уровни", "Тюнинг / pitch", "Шумодав / denoise",
    "Убрать резкость / de-harsh", "Де-эссер / sibilance",
    "Параллельная компрессия / parallel", "Dither / экспорт",
}


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def main() -> int:
    if len(STAGE_LIST) != 22:
        fail(f"в STAGE_LIST {len(STAGE_LIST)} этапов, ожидалось 22")
    steps = [s for c in DB["chains"] for s in c["steps"]]
    if any(s["task"] == "Очистка / repair" for s in steps):
        fail("в цепочках остался общий этап «Очистка / repair»")
    unknown = {s["task"] for s in steps} - set(STAGE_LIST)
    if unknown:
        fail(f"в цепочках неизвестные этапы: {sorted(unknown)}")

    expected = {
        "FabFilter Pro-DS": "Де-эссер / sibilance",
        "Waves Sibilance": "Де-эссер / sibilance",
        "Sssh": "Де-эссер / sibilance",
        "Celemony Melodyne": "Тюнинг / pitch",
        "bx_refinement / V3": "Убрать резкость / de-harsh",
        "Waves Clarity Vx": "Шумодав / denoise",
        "Waves Clarity Vx DeReverb": "Шумодав / denoise",
    }
    for step in steps:
        if step["name"] in expected and step["task"] != expected[step["name"]]:
            fail(f"{step['name']}: этап {step['task']}, ожидался {expected[step['name']]}")
    moved = [s for s in steps if s["name"] in expected]
    if len(moved) != 18:
        fail(f"перенесено {len(moved)} шагов, ожидалось 18")
    velvet = [s for s in steps if s["name"] == "Velvet Crush" and s["task"] == "Убрать резкость / de-harsh"]
    if len(velvet) < 2:
        fail(f"Velvet Crush не заменил de-harsh: {len(velvet)}")

    for task in NEW:
        if task not in set(STAGE_LIST):
            fail(f"этап {task} не описан в STAGE_LIST")
    missing_stage = NEW - set(EXPLAIN["stages"])
    if missing_stage:
        fail(f"нет пояснений для {sorted(missing_stage)}")

    vocal = next(s for s in DB["sources"] if s["name"] == "Lead Vocal")
    tasks = {t["task"] for t in vocal["tasks"]}
    if not {"Тюнинг / pitch", "Де-эссер / sibilance"} <= tasks:
        fail(f"у Lead Vocal нет новых этапов: {sorted(tasks)}")
    melodyne = next(p for p in DB["plugins"] if p["name"] == "Celemony Melodyne")
    if not any(u["task"] == "Тюнинг / pitch" for u in melodyne.get("uses", [])):
        fail("Melodyne не отмечен на этапе «Тюнинг / pitch»")

    for marker in ("Gain staging / уровни", "Тюнинг / pitch", "Шумодав / denoise",
                   "Убрать резкость / de-harsh", "Де-эссер / sibilance",
                   "Параллельная компрессия / parallel", "Dither / экспорт",
                   "Выставить уровни", "Dither при экспорте"):
        if marker not in HTML:
            fail(f"в HTML нет {marker}")
    for marker in ("function suitableForTask", "Параллельная компрессия / parallel",
                   "Точно подходит", "Может подойти, но это не"):
        if marker not in HTML:
            fail(f"в HTML нет группировки списка: {marker}")

    print(json.dumps({
        "status": "PASS", "stages": len(STAGE_LIST), "movedCleanupSteps": len(moved),
        "newStages": sorted(NEW), "leadVocalTasks": sorted(tasks),
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
