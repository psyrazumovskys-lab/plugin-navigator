#!/usr/bin/env python3
"""3.24.0 — профиль установленных VST из отчёта REAPER."""
import json
from pathlib import Path

from installed_vst_profile import build_profile

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / "plugin_navigator_database.json").read_text(encoding="utf-8"))
P = DB["installedVst"]
PLUGINS = DB["plugins"]
BY_NAME = {p["name"]: p for p in PLUGINS}


def fail(message):
    raise SystemExit(f"FAIL: {message}")


if not P:
    fail("installedVst отсутствует в базе")
if P["totalVst"] != 976:
    fail(f"VST-строк: {P['totalVst']}, ожидалось 976")
if P["matchedLines"] != 871:
    fail(f"распознано строк: {P['matchedLines']}, ожидалось 871")
if len(P["matched"]) != 817:
    fail(f"карточек в коллекции: {len(P['matched'])}, ожидалось 817")
if len(P["unmatched"]) != 104:
    fail(f"VST без карточки: {len(P['unmatched'])}, ожидалось 104")
if P["excluded"] != {"reaperJs": 185, "reaperVst": 23, "nonPlugin": 2}:
    fail(f"исключения: {P['excluded']}")
if P["formats"] != {"VST3": 829, "VST3i": 67, "VSTi": 9, "VST": 71}:
    fail(f"форматы: {P['formats']}")
if len(set(P["matched"])) != len(P["matched"]):
    fail("дубли в matched")
for name in P["matched"]:
    if name not in BY_NAME:
        fail(f"нет карточки для совпадения: {name}")
    if name.casefold().startswith("rea"):
        fail(f"ReaPlug попал в коллекцию: {name}")
for item in P["unmatched"]:
    if not item.get("name"):
        fail("пустое имя в unmatched")
    if "cockos" in (item.get("vendor") or "").casefold():
        fail(f"Cockos попал в unmatched: {item['name']}")
    if item.get("format") not in {"VST", "VST3", "VSTi", "VST3i"}:
        fail(f"неверный формат: {item}")
if not any("MetricAB" in name or "Metric AB" in name for name in P["matched"]):
    fail("ADPTR MetricAB не распознан")
if "8K" not in P["matched"] or "MENACE" not in P["matched"]:
    fail("новые M Media карточки не попали в коллекцию")

rebuilt = build_profile(ROOT / "installed_vst_list.txt", PLUGINS)
for key in ("totalVst", "matchedLines", "matched", "unmatched", "excluded", "formats"):
    if rebuilt[key] != P[key]:
        fail(f"детерминированная сверка профиля: {key}")

html = (ROOT / "Plugin_Navigator_Full.html").read_text(encoding="utf-8")
for needle in ("Мои плагины VST", "Только мои VST", "installedVst", "ReaPlugs", "ownedImportFile"):
    if needle not in html:
        fail(f"в HTML нет: {needle}")

print(json.dumps({
    "status": "PASS",
    "version": DB["version"],
    "totalVst": P["totalVst"],
    "matchedLines": P["matchedLines"],
    "cards": len(P["matched"]),
    "unmatched": len(P["unmatched"]),
    "excluded": P["excluded"],
    "formats": P["formats"],
}, ensure_ascii=False))
