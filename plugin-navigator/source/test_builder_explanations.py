"""Проверка пояснений в местах выбора плагина (этап + источник)."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPLAIN = json.loads((ROOT / "builder_explanations.json").read_text(encoding="utf-8"))
DB = json.loads((ROOT / "plugin_navigator_database.json").read_text(encoding="utf-8"))

STAGES = EXPLAIN["stages"]
SOURCES = EXPLAIN["sources"]
TIERS = EXPLAIN["tiers"]

# бытовые слова: технические сокращения допустимы только в скобках
FORBIDDEN = re.compile(r"(?<![(\w])(GR|HPF|LPF|Q-фактор|bypass|sidechain|glue)(?![\w)])", re.I)


def main() -> int:
    problems: list[str] = []

    # 1. Все этапы из базы описаны одинаковым набором полей.
    source = (ROOT / "build_plugin_navigator.py").read_text(encoding="utf-8")
    stage_list = re.findall(r"'([^']+)'", re.search(r"STAGE_LIST=\[(.*?)\];", source, re.S).group(1))
    if set(stage_list) != set(STAGES):
        problems.append(f"этапы не совпадают со STAGE_LIST: {sorted(set(stage_list) ^ set(STAGES))}")
    for task, e in STAGES.items():
        for key in ("what", "when", "listen", "mistake"):
            text = (e.get(key) or "").strip()
            if len(text) < 30:
                problems.append(f"{task}: поле {key} слишком короткое")
            if not text.endswith((".", "!", "?")):
                problems.append(f"{task}: поле {key} без точки в конце")
        for key in ("what", "when", "listen", "mistake"):
            if FORBIDDEN.search(e.get(key, "")):
                problems.append(f"{task}: жаргон в поле {key}")

    # 2. У каждого шага каждой цепочки есть уточнение под источник.
    db_sources = {c["source"] for c in DB["chains"]}
    if db_sources != set(SOURCES):
        problems.append(f"источники не совпадают с базой: {sorted(db_sources ^ set(SOURCES))}")
    missing = [(c["source"], s["task"]) for c in DB["chains"] for s in c["steps"]
               if not (SOURCES.get(c["source"]) or {}).get(s["task"])]
    if missing:
        problems.append(f"нет уточнений для {len(missing)} шагов: {missing[:5]}")

    # 3. Тексты уточнений одинаковой глубины и без жаргона.
    lengths = []
    for source, notes in SOURCES.items():
        unknown = set(notes) - set(STAGES)
        if unknown:
            problems.append(f"{source}: уточнения для неизвестных этапов {sorted(unknown)}")
        for task, text in notes.items():
            lengths.append(len(text))
            if not 60 <= len(text) <= 260:
                problems.append(f"{source} / {task}: длина {len(text)} вне 60–260")
            if not text.endswith((".", "!", "?")):
                problems.append(f"{source} / {task}: нет точки в конце")
            if FORBIDDEN.search(text):
                problems.append(f"{source} / {task}: жаргон без расшифровки")
            if text.count("(") != text.count(")"):
                problems.append(f"{source} / {task}: несбалансированные скобки")

    # 4. Метки тиров расшифрованы.
    for label in ("Основной", "Чистый", "Характер", "Быстрый", "Ещё"):
        if len((TIERS.get(label) or "").strip()) < 20:
            problems.append(f"тир {label}: нет расшифровки")

    # 5. Готовый HTML содержит пояснения и не содержит заглушек.
    html = (ROOT.parent / "current" / "Plugin_Navigator_Full.html").read_text(encoding="utf-8")
    if "__BUILDER_EXPLAIN__" in html:
        problems.append("в HTML осталась заглушка __BUILDER_EXPLAIN__")
    for needle in ("stageExplainHTML", "pickerExplainHTML", "pickerRowDiff", "Типичная ошибка"):
        if needle not in html:
            problems.append(f"в HTML нет {needle}")
    if "Зачем этот этап" not in html:
        problems.append("в HTML нет пояснения этапа для списка плагинов")

    status = "PASS" if not problems else "FAIL"
    print(json.dumps({
        "status": status,
        "stages": len(STAGES),
        "sources": len(SOURCES),
        "notes": sum(len(v) for v in SOURCES.values()),
        "min_len": min(lengths),
        "max_len": max(lengths),
        "problems": problems[:10],
    }, ensure_ascii=False, indent=1))
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
