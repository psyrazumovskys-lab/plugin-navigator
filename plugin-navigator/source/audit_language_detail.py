#!/usr/bin/env python3
"""Аудит слоя «простым языком»: полнота, подробность, понятность. Кампания 3.6.

Проверяет все 1574 плагина по описаниям и инструкциям:
  A. Полнота   — все поля заполнены (what/why/hear/diff, controls: plain/turn/start/tooFar);
  B. Подробность — глубина карточки, самые тонкие места;
  C. Понятность — машинные эвристики ясности русского текста.

Выход: сводка в консоль + JSON с флагами для ручной разборки.
Соответствие сети проверяется отдельными волнами (web-верификация).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLAIN = json.loads((ROOT / "plain_language_guide.json").read_text(encoding="utf-8"))
DB = json.loads((ROOT / "plugin_navigator_database.json").read_text(encoding="utf-8"))

# --- эвристики понятности ---
RE_MIXED = re.compile(r"\b\w*[A-Za-z]\w*[А-Яа-яЁё]\w*\b|\b\w*[А-Яа-яЁё]\w*[A-Za-z]\w*\b")
RE_DOUBLE_SPACE = re.compile(r"\S  +\S")
RE_SPACE_BEFORE_PUNCT = re.compile(r" [\.,;:!?](\s|$)")
RE_NO_SPACE_AFTER = re.compile(r"[а-яё],[а-яё]")
RE_DUP_WORD = re.compile(r"\b([А-Яа-яЁёA-Za-z]{1,3})\s+\1\b", re.I)
RE_LONG_PUNCT = re.compile(r"[!?]{2,}")
RE_ENGLISH_RUN = re.compile(r"[A-Za-z]+(?:[ '-][A-Za-z]+){3,}")

def sentences(text: str):
    return [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]

def audit() -> dict:
    flags: dict[str, list] = {k: [] for k in (
        "empty_field", "thin_what", "few_controls", "thin_control",
        "thin_desc", "mixed_alpha", "double_space", "space_punct",
        "no_space_comma", "dup_word", "long_sentence", "english_run",
        "repeat_punct", "empty_diff",
    )}
    detail_scores: list[tuple[float, str]] = []
    stats = {"controls_total": 0, "sentences_long": 0, "sentences_total": 0}

    for p in DB["plugins"]:
        name = p["name"]
        g = PLAIN["plugins"].get(name)
        if not g:
            flags["empty_field"].append({"plugin": name, "field": "plain-гайд отсутствует"})
            continue
        auto = bool(p.get("autoCard"))
        texts = {k: (g.get(k) or "").strip() for k in ("what", "why", "hear")}
        diff = (g.get("diff") or "").strip()
        desc = (p.get("description") or "").strip()

        # A. Полнота
        for k, v in texts.items():
            if not v:
                flags["empty_field"].append({"plugin": name, "field": k})
        if not diff:
            flags["empty_diff"].append(name)
        if not desc:
            flags["empty_field"].append({"plugin": name, "field": "description"})

        # B. Подробность
        body = " ".join(texts.values())
        detail = sum(len(v) for v in texts.values()) + len(diff)
        ctrls = g.get("controls") or []
        stats["controls_total"] += len(ctrls)
        detail_scores.append((detail + 40 * len(ctrls), name))
        if len(texts["what"]) < 80:
            flags["thin_what"].append({"plugin": name, "len": len(texts["what"]), "auto": auto})
        if len(ctrls) < 3 and not auto:
            flags["few_controls"].append({"plugin": name, "n": len(ctrls)})
        for c in ctrls:
            if len((c.get("plain") or "").strip()) < 25:
                flags["thin_control"].append({"plugin": name, "control": c.get("name")})
        if auto and len(desc) < 60:
            flags["thin_desc"].append({"plugin": name, "len": len(desc)})

        # C. Понятность (по русскоязычным полям)
        fields = {"what": texts["what"], "why": texts["why"], "hear": texts["hear"], "diff": diff}
        if auto:
            fields["description"] = desc
        # Полное описание карточки (guide.fullDescription) тоже видно пользователю —
        # проверяем и его, иначе длинные предложения уходят из-под аудита.
        _full = ((p.get("guide") or {}).get("fullDescription") or "").strip()
        if _full:
            fields["fullDescription"] = _full
        for fld, txt in fields.items():
            if not txt:
                continue
            for m in RE_MIXED.finditer(txt):
                flags["mixed_alpha"].append({"plugin": name, "field": fld, "token": m.group(0)})
            if RE_DOUBLE_SPACE.search(txt):
                flags["double_space"].append({"plugin": name, "field": fld})
            if RE_SPACE_BEFORE_PUNCT.search(txt):
                flags["space_punct"].append({"plugin": name, "field": fld})
            if RE_NO_SPACE_AFTER.search(txt):
                flags["no_space_comma"].append({"plugin": name, "field": fld})
            for m in RE_DUP_WORD.findall(txt):
                flags["dup_word"].append({"plugin": name, "field": fld, "word": m})
            if RE_LONG_PUNCT.search(txt):
                flags["repeat_punct"].append({"plugin": name, "field": fld})
            for m in RE_ENGLISH_RUN.finditer(txt):
                run = m.group(0)
                if len(run.split()) >= 4 or len(run) > 28:
                    flags["english_run"].append({"plugin": name, "field": fld, "run": run[:60]})
            for s in sentences(txt):
                stats["sentences_total"] += 1
                if len(s.split()) > 32:
                    stats["sentences_long"] += 1
                    flags["long_sentence"].append({"plugin": name, "field": fld, "n": len(s.split()), "head": s[:70]})
        for c in ctrls:
            for fld in ("plain", "turn", "start", "tooFar"):
                txt = (c.get(fld) or "").strip()
                if not txt:
                    flags["empty_field"].append({"plugin": name, "field": f"controls.{c.get('name')}.{fld}"})
                    continue
                for m in RE_MIXED.finditer(txt):
                    flags["mixed_alpha"].append({"plugin": name, "field": f"ctl:{c.get('name')}.{fld}", "token": m.group(0)})
                if RE_DOUBLE_SPACE.search(txt):
                    flags["double_space"].append({"plugin": name, "field": f"ctl:{c.get('name')}.{fld}"})
                for m in RE_DUP_WORD.findall(txt):
                    flags["dup_word"].append({"plugin": name, "field": f"ctl:{c.get('name')}.{fld}", "word": m})

    detail_scores.sort()
    return {
        "flags": flags,
        "stats": stats,
        "thinnest": [{"plugin": n, "score": int(s)} for s, n in detail_scores[:40]],
    }


if __name__ == "__main__":
    report = audit()
    fl = report["flags"]
    print("=== АУДИТ «ПРОСТЫМ ЯЗЫКОМ» (все 1574) ===")
    print(f"контролов всего: {report['stats']['controls_total']}")
    print(f"предложений: {report['stats']['sentences_total']} | длиннее 32 слов: {report['stats']['sentences_long']}")
    print()
    for k, v in fl.items():
        print(f"{k}: {len(v)}")
    print()
    print("=== 15 самых тонких карточек (очки = знаки + 40/контрол) ===")
    for row in report["thinnest"][:15]:
        print(f"  {row['score']:5d}  {row['plugin']}")
    out = ROOT.parent / "reports" / "guides_audit_flags.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nполный отчёт: {out}")
