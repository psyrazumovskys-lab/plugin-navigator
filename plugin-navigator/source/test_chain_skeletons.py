#!/usr/bin/env python3
"""Проверки пустых шаблонов: этапы без плагинов, варианты и внешние ссылки.

Что проверяется:
- на каждый из 33 источников есть скелет, и это ровно те источники, что в базе;
- у каждого источника 2–3 варианта, минимальный короче обычного, обычный не длиннее «с характером»;
- в скелете только этапы из общего списка, без названий плагинов и настроек;
- у каждого источника 2–4 внешних источника, у каждого варианта есть пояснения и спорные места;
- собранный HTML содержит панель «Пустой шаблон» и обработчики выбора варианта/этапа.
"""

from __future__ import annotations

import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
DIST = ROOT.parent / "current" / "Plugin_Navigator_Full.html"
SKELETONS = json.loads((ROOT / "chain_skeletons.json").read_text(encoding="utf-8"))
DB = json.loads((ROOT / "plugin_navigator_database.json").read_text(encoding="utf-8"))
SOURCE = (ROOT / "build_plugin_navigator.py").read_text(encoding="utf-8")


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def stage_list() -> list[str]:
    match = re.search(r"STAGE_LIST=\[(.*?)\];", SOURCE, re.S)
    if not match:
        fail("build_plugin_navigator.py: не найден STAGE_LIST")
    return re.findall(r"'([^']+)'", match.group(1))


def main() -> int:
    stages = stage_list()
    if len(stages) != 22:
        fail(f"STAGE_LIST: ожидалось 22 этапа, найдено {len(stages)}")

    data = SKELETONS.get("sources") or {}
    names = [s["name"] for s in DB["sources"]]
    missing = [n for n in names if n not in data]
    extra = [n for n in data if n not in names]
    if missing or extra:
        fail(f"источники не совпадают с базой: нет {missing}, лишние {extra}")
    if len(data) != 33:
        fail(f"скелетов {len(data)}, ожидалось 33")

    generic = {
        "limiter", "clipper", "compressor", "compressors", "equalizer", "eq", "reverb", "delay",
        "chorus", "saturation", "saturator", "gate", "expander", "de-esser", "deesser",
        "filter", "meter", "analyzer", "analyser", "tape", "drive", "distortion", "phaser",
        "dither", "dynamics", "limit", "convolve", "remix", "vitalize", "equalize",
    }
    plugin_names = {
        p["name"].casefold() for p in DB["plugins"]
        if len(p["name"]) >= 5 and p["name"].casefold() not in generic
    }
    brand_pattern = re.compile(
        r"(?<![\w-])(" + "|".join(re.escape(n) for n in sorted(plugin_names, key=len, reverse=True)) + r")(?![\w-])",
        re.I,
    )
    stage_counts: dict[str, int] = {s: 0 for s in stages}

    for name, item in data.items():
        variants = item.get("variants") or []
        if len(variants) != 3 or [v.get("id") for v in variants] != ["min", "normal", "character"]:
            fail(f"{name}: ожидались варианты min/normal/character, получено {[v.get('id') for v in variants]}")
        counts = []
        for variant in variants:
            steps = variant.get("stages") or []
            counts.append(len(steps))
            if not steps:
                fail(f"{name}/{variant['id']}: нет этапов")
            seen: set[str] = set()
            for step in steps:
                task = step.get("task")
                if task not in stages:
                    fail(f"{name}/{variant['id']}: этап «{task}» не из STAGE_LIST")
                key = f"{task}|{step.get('label','')}"
                if key in seen:
                    fail(f"{name}/{variant['id']}: этап «{task}» повторяется")
                seen.add(key)
                if step.get("need") not in {"required", "conditional", "optional"}:
                    fail(f"{name}/{variant['id']}: неверная пометка «{step.get('need')}»")
                if not (step.get("label") or "").strip() or not (step.get("note") or "").strip():
                    fail(f"{name}/{variant['id']}/{task}: пустая подпись или пояснение")
                text = f"{step.get('label','')} {step.get('note','')}".casefold()
                hits = brand_pattern.findall(text)
                if hits:
                    fail(f"{name}/{variant['id']}/{task}: в скелете упомянут плагин {sorted(set(hits))[:3]}")
                if variant["id"] == "min":
                    stage_counts[task] += 1
        if not (2 <= counts[0] < counts[1] <= counts[2] <= 11):
            fail(f"{name}: варианты должны расти: {counts}")
        if "EQ / тон" not in {s["task"] for s in variants[0]["stages"]}:
            fail(f"{name}: в минимальном варианте нет этапа EQ")
        refs = item.get("refs") or []
        if not (2 <= len(refs) <= 4):
            fail(f"{name}: внешних источников {len(refs)}, нужно 2–4")
        for ref in refs:
            if not str(ref.get("url", "")).startswith("https://"):
                fail(f"{name}: ссылка не https — {ref.get('url')}")
            if not ref.get("title") or not ref.get("what"):
                fail(f"{name}: у ссылки нет названия или пояснения")
        if not item.get("disputes"):
            fail(f"{name}: не отмечены спорные места")

    if not DIST.exists():
        fail("нет собранного HTML — сначала build_plugin_navigator.py")
    html = DIST.read_text(encoding="utf-8")
    for marker in (
        "function skeletonHTML", "function skeletonForSource", "function skeletonStageRowHTML",
        "ПУСТОЙ ШАБЛОН", "этапы без плагинов", "Почему так", "Очистить цепочку",
        "data-skeleton-variant", "data-skeleton-add", "data-skeleton-why", "DB.skeletons",
    ):
        if marker not in html:
            fail(f"в HTML нет {marker}")
    if "SKELETON_CSS=" in html:
        fail("в HTML попал служебный текст SKELETON_CSS")

    print(json.dumps({
        "status": "PASS",
        "sources": len(data),
        "variants": sum(len(v["variants"]) for v in data.values()),
        "stages": sum(len(v["stages"]) for item in data.values() for v in item["variants"]),
        "references": len({r["url"] for item in data.values() for r in item["refs"]}),
        "minStageCoverage": stage_counts,
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
