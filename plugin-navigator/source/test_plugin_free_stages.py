#!/usr/bin/env python3
"""Проверки этапа «Выставить уровни» без подбора плагина (3.14.3).

Этап gain staging выполняется средствами DAW: фейдеры канала, Clip Gain /
trim, meters и запас уровня. В конструкторе он не должен показывать пустой
поиск плагинов или кнопку «＋ Плагин» — вместо этого карточка объясняет, как
сделать шаг в DAW, и сразу считается пройденной.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / "plugin_navigator_database.json").read_text(encoding="utf-8"))
EXPLAIN = json.loads((ROOT / "builder_explanations.json").read_text(encoding="utf-8"))
SKELETONS = json.loads((ROOT / "chain_skeletons.json").read_text(encoding="utf-8"))
SOURCE = (ROOT / "build_plugin_navigator.py").read_text(encoding="utf-8")
HTML = (ROOT.parent / "current" / "Plugin_Navigator_Full.html").read_text(encoding="utf-8")
TASK = "Gain staging / уровни"


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def main() -> int:
    stages = [s for src in SKELETONS["sources"].values() for v in src["variants"] for s in v["stages"]]
    gain = [s for s in stages if s["task"] == TASK]
    if not gain:
        fail("в скелетах нет этапа gain staging")
    if any(s.get("need") != "required" for s in gain):
        fail("этап gain staging перестал быть обязательным по смыслу")

    for name, src in SKELETONS["sources"].items():
        for variant in src["variants"]:
            found = [s for s in variant["stages"] if s["task"] == TASK]
            if len(found) != 1:
                fail(f"{name}/{variant['id']}: ожидался ровно один этап gain staging, найдено {len(found)}")
            if variant["stages"][0]["task"] != TASK:
                fail(f"{name}/{variant['id']}: gain staging должен быть первым этапом")

    daw = EXPLAIN["stages"].get(TASK, {}).get("daw")
    if not daw:
        fail("нет DAW-пояснения для gain staging")
    for key in ("badge", "lead", "why", "steps", "check"):
        if not daw.get(key):
            fail(f"в DAW-пояснении нет поля {key}")
    if len(daw["steps"]) < 4:
        fail(f"в DAW-пояснении {len(daw['steps'])} шагов, нужно минимум 4")
    if daw["badge"] != "Плагины не нужны":
        fail(f"неожиданный бейдж: {daw['badge']}")

    if "const PLUGIN_FREE_STAGES=new Set(['Gain staging / уровни'])" not in SOURCE:
        fail("в коде нет списка этапов без плагина")
    for token in (
        "function stageNeedsPlugin", "function stageDawInfo", "function stageDawInfoHTML",
        "function stageDawBadge", "stageDawInfoHTML(s.task,{index:i})",
        "filled||free?'':", "!stageNeedsPlugin(k.task)?stageDawInfoHTML(k.task,{compact:true})",
        "bdaw-note",
    ):
        if token not in SOURCE:
            fail(f"в коде нет {token}")
    if SOURCE.count("'Gain staging / уровни'") < 1:
        fail("этап gain staging пропал из кода")

    for token in (
        "PLUGIN_FREE_STAGES", "Плагины не нужны", "Плагин не нужен",
        "Clip Gain / trim", "фейдерами канала", "bdaw-note", "daw-steps",
        "Плагин не требуется", "можно добавить вручную",
    ):
        if token not in HTML:
            fail(f"в собранном HTML нет {token}")
    if "1 из 10" in HTML and "stageNeedsPlugin" not in HTML:
        fail("счётчик этапов обновлён без логики этапов без плагина")

    print(json.dumps({
        "status": "PASS",
        "sources": len(SKELETONS["sources"]),
        "variants": sum(len(v["variants"]) for v in SKELETONS["sources"].values()),
        "gainStages": len(gain),
        "dawSteps": len(daw["steps"]),
        "task": TASK,
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
