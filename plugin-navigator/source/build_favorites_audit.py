#!/usr/bin/env python3
"""Audit the user's 151-name favourites list against the 3.36.0 catalogue.

Writes reports/Plugins_Check_151_2026-10-17.md and a CSV next to it.
Status values:

* "был в базе"          — exact card name (or official spelling difference);
* "был под другим именем" — same product under a vendor-prefixed card name;
* "добавлен в 3.36.0"   — new card written for this release;
* "исключён — инструмент" — instruments and the TONE3000 model player,
  excluded by the user's decision (the navigator covers processing).
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPORTS = ROOT.parent / "reports"
DB = json.loads((ROOT / "plugin_navigator_database.json").read_text(encoding="utf-8"))
BY_NAME = {p["name"]: p for p in DB["plugins"]}

GROUPS = {
    "00.00 Старт": "Pro-Q 4, smartEQ4, DSEQ3, Pro-C 3, Comp FET-76, Vertigo VSC-2, SPL Transient Designer Plus, Pro-G, Pro-DS, UltraVox2, Melodyne, Decapitator, LTL SILVER BULLET mk2, Tape J-37, Disperser, ValhallaVintageVerb, ValhallaDelay, Pro-L 2, KClip3, BASSROOM, smartlimit, Youlean Loudness Meter 2, MetricAB, SPAN Plus, Gullfoss, Gullfoss Master, Superior Drummer 3",
    "00.01 EQ-Хирургия": "Pro-Q 4, smartEQ4, DSEQ3, TEOTE, Kirchhoff-EQ, Carve EQ, Gullfoss Master, Gullfoss, RESO, soothe2",
    "00.02 EQ-Красящие": "Maag EQ4, SPL Passeq, EQ SITRAL-295, AMEK EQ 200, Natalus DSCEQ, LTL Chop Shop EQ, Knif Audio Soma, Dangerous BAX EQ Mix",
    "00.03 Comp": "NEOLD U2A, Pro-C 3, Purple Audio MC 77, Comp FET-76, Kiive XTComp, Comp VCA-65, Bettermaker Mastering Compressor, Acme Opticom XLA-3",
    "00.04 Bus и Glue": "Vertigo VSC-2, bx_townhouse, SPL IRON, Bettermaker Bus Compressor, Bettermaker Mastering Compressor, OmniTec-436C, Magic Buss, AP Spectra 610 Complimiter",
    "00.05 Multi-Comp": "Pro-MB, DynOne3, Ozone 12 Dynamics, MultibandDynamics, Multipass",
    "00.06 Limiters и Clippers": "LimitOne, Elephant, KClip3, OVC-128, Pro-L 2, smartlimit",
    "00.07 Transients и Gates": "SPL Transient Designer Plus, Pro-G, elysia nvelope, PUNCH 1, Unfiltered Audio G8, SPL DrumXchanger, Peakbuster, spiff, Trinity Shaper",
    "00.08 Sat и Tape": "Decapitator, Tape J-37, Kiive Tape Face, LTL SILVER BULLET mk2, Magnetite, VariSaturator, Black Box HG-2MS, Iron Deck, True Iron, TUVI Multiband Harmonic Enhancer",
    "00.09 Synths и Keys": "Kontakt 8, Serum 2, Vital, Analog Lab V, EZkeys, SE-CHOOIR, Falcon, UVI Player",
    "00.10 Vocal и Питч": "Melodyne, PITCHMAP, Pro-DS, SPL De-Esser Dual-Band, UNVEIL, UltraVox2, Ozone 12 Clarity, Mantra, VocAlign",
    "00.11 Guitars и Bass": "IRDX Core, Archetype Nolly X, Archetype Plini, Soldano SLO-100 X, Parallax X, Archetype Rabea X, Archetype Gojira, BASSROOM, Unfiltered Audio Bass Mint, Unfiltered Audio Indent 2, TONE3000",
    "00.12 Dist и Grit": "Unfiltered Audio Dent 2, Unfiltered Audio Indent 2, Dist TUBE-CULTURE, Dist OPAMP-21, Warmifier, VariSaturator, DevilLocDeluxe",
    "00.13 Reverbs": "ValhallaVintageVerb, ValhallaPlate, Pro-R 2, smartreverb2, Rev SPRING-636, Rev LX-24, RO-SPR, Convolve, ValhallaSupermassive",
    "00.14 Delays": "EchoBoy, ValhallaDelay, Timeless 3, ValhallaFreqEcho, Delay TAPE-201, Delay BRIGADE",
    "00.15 Stereo/Фаза/Mod": "WIDE 1, Spatifier, MSED, PHA-979, StageOne2, Neutron 5 Phase, Rotary CLS-222, ValhallaSpaceModulator, kHs Chorus, kHs Ensemble, Chorus JUN-6, Flanger BL-20, Disperser",
    "00.16 Meters": "SPAN Plus, Youlean Loudness Meter 2, MetricAB, Tonal Balance Control 3, truebalance, ISOL8, ABLM2, Correlometer",
    "00.17 Repair": "RX 12 De-click, De-clip, De-crackle, De-hum, De-ess, De-plosive, De-bleed, Breath Control, Mouth De-click, Voice De-noise, Spectral De-noise, De-reverb, Dialogue Isolate, Music Rebalance, Guitar De-noise, Repair Assistant",
    "00.18 Multitool": "Violet Crown, Thunderbuss Mix",
}

INSTRUMENTS = {
    "Kontakt 8", "Serum 2", "Vital", "Analog Lab V", "EZkeys", "SE-CHOOIR",
    "Falcon", "UVI Player", "Superior Drummer 3", "TONE3000",
}

# Same product under another official spelling / vendor-prefixed card name.
ALIASES = {
    "Pro-Q 4": "FabFilter Pro-Q 4",
    "Pro-G": "FabFilter Pro-G",
    "Pro-DS": "FabFilter Pro-DS",
    "Pro-L 2": "FabFilter Pro-L 2",
    "Pro-MB": "FabFilter Pro-MB",
    "Melodyne": "Celemony Melodyne",
    "Decapitator": "Soundtoys Decapitator",
    "MetricAB": "ADPTR Metric AB",
    "PUNCH 1": "PUNCH",
    "WIDE 1": "WIDE",
    "Trinity Shaper": "TBTECH Trinity Shaper",
    "Kirchhoff-EQ": "TBTECH Kirchhoff-EQ",
    "DevilLocDeluxe": "Soundtoys Devil-Loc Deluxe",
    "bx_townhouse": "bx_townhouse Buss Compressor",
    "Bettermaker Bus Compressor": "Bettermaker Bus Compressor DSP",
    "Bettermaker Mastering Compressor": "Bettermaker Mastering Compressor DS",
    "Natalus DSCEQ": "Harris Doyle Natalus DSCEQ",
    "EchoBoy": "Soundtoys EchoBoy",
    "Timeless 3": "FabFilter Timeless 3",
    "AP Spectra 610 Complimiter": "Spectra 610 Complimiter",
    "RX 12 De-click": "iZotope RX De-click",
    "De-clip": "iZotope RX De-clip",
    "De-crackle": "iZotope RX De-crackle",
    "De-hum": "iZotope RX De-hum",
    "De-ess": "iZotope RX De-ess",
    "De-plosive": "iZotope RX De-plosive",
    "De-bleed": "iZotope RX De-bleed",
    "Breath Control": "iZotope RX Breath Control",
    "Mouth De-click": "iZotope RX Mouth De-click",
    "Voice De-noise": "iZotope RX Voice De-noise",
    "Spectral De-noise": "iZotope RX Spectral De-noise",
    "De-reverb": "iZotope RX De-reverb",
    "Dialogue Isolate": "iZotope RX Dialogue Isolate",
    "Music Rebalance": "iZotope RX Music Rebalance",
    "Guitar De-noise": "iZotope RX Guitar De-noise",
    "Repair Assistant": "iZotope RX Repair Assistant",
    "smartEQ4": "smart:EQ 4",
    "smartlimit": "smart:limit",
    "smartreverb2": "smart:reverb 2",
    "truebalance": "true:balance",
    "UltraVox2": "UltraVox 2",
    "Black Box HG-2MS": "Black Box Analog Design HG-2MS",
}

NEW_NAMES = {
    "iZotope RX De-click", "iZotope RX De-crackle", "iZotope RX De-clip",
    "iZotope RX De-hum", "iZotope RX De-ess", "iZotope RX De-plosive",
    "iZotope RX De-bleed", "iZotope RX Breath Control",
    "iZotope RX Mouth De-click", "iZotope RX Voice De-noise",
    "iZotope RX De-reverb", "iZotope RX Dialogue Isolate",
    "iZotope RX Music Rebalance", "iZotope RX Guitar De-noise",
    "iZotope RX Repair Assistant", "smart:EQ 4", "smart:limit",
    "smart:reverb 2", "true:balance", "Gullfoss", "Gullfoss Master",
    "soothe2", "spiff", "LimitOne", "UltraVox 2", "True Iron",
    "TUVI Multiband Harmonic Enhancer", "VocAlign",
}


def norm(value: str) -> str:
    return re.sub(r"[^a-z0-9а-я]+", "", value.lower().replace("ё", "е"))


NORM = {norm(name): name for name in BY_NAME}


def resolve(raw: str):
    if raw in INSTRUMENTS:
        return None, "исключён — инструмент", ""
    name = ALIASES.get(raw, raw)
    if name in BY_NAME:
        return name, ("был в базе" if raw == name else "был под другим именем"), ""
    hit = NORM.get(norm(name))
    if hit:
        return hit, "был под другим именем", f"в базе: {hit}"
    # Containment only when unambiguous.
    candidates = [n for n in BY_NAME if norm(name) and norm(name) in norm(n)]
    if len(candidates) == 1:
        return candidates[0], "был под другим именем", f"в базе: {candidates[0]}"
    return None, "НЕ НАЙДЕН", ""


def main() -> None:
    rows = []
    seen = set()
    unresolved = []
    for group, text in GROUPS.items():
        for raw in (part.strip() for part in text.split(",")):
            key = (group, raw)
            assert key not in seen, key
            seen.add(key)
            card, status, comment = resolve(raw)
            if card is None and status != "исключён — инструмент":
                unresolved.append((group, raw))
            if card:
                p = BY_NAME[card]
                category, family = p["category"], p["family"]
                if status == "был в базе" and card in NEW_NAMES:
                    status = "добавлен в 3.36.0"
            else:
                category = family = "—"
            if card in NEW_NAMES and status == "был под другим именем":
                status = "добавлен в 3.36.0"
            rows.append({
                "Папка": group,
                "Плагин из списка": raw,
                "Статус": status,
                "Карточка в навигаторе": card or "—",
                "Категория": category,
                "Семейство": family,
                "Комментарий": comment,
            })
    assert not unresolved, unresolved

    unique = {row["Плагин из списка"] for row in rows}
    counts: dict[str, int] = {}
    for row in rows:
        unique_row = row
    for name in unique:
        st = next(r["Статус"] for r in rows if r["Плагин из списка"] == name)
        counts[st] = counts.get(st, 0) + 1

    REPORTS.mkdir(exist_ok=True)
    md = REPORTS / "Plugins_Check_151_2026-10-17.md"
    csv_path = REPORTS / "Plugins_Check_151_2026-10-17.csv"
    with csv_path.open("w", newline="", encoding="utf-8-sig") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    lines = [
        "# Сверка списка любимых плагинов с Plugin Navigator 3.36.0",
        "",
        "Дата сверки: 17.10.2026. Список: 180 строк, 151 уникальное имя.",
        "",
        "## Итог",
        "",
        "| Статус | Уникальных |",
        "|---|---:|",
    ]
    for status in ("был в базе", "был под другим именем", "добавлен в 3.36.0",
                   "исключён — инструмент"):
        lines.append(f"| {status} | {counts.get(status, 0)} |")
    lines += [
        "",
        f"Всего в каталоге: **{DB['coverage']['plugins']}** карточек, "
        f"{DB['coverage']['families']} семейств.",
        "",
        "Инструменты и плеер моделей TONE3000 не добавлялись: навигатор описывает "
        "обработку, а не инструменты. Это решение пользователя.",
        "",
        "## По папкам",
        "",
    ]
    for group in GROUPS:
        group_rows = [r for r in rows if r["Папка"] == group]
        lines += [f"### {group}", "",
                  "| Плагин | Статус | В навигаторе | Категория | Семейство |",
                  "|---|---|---|---|---|"]
        for row in group_rows:
            lines.append("| {Плагин из списка} | {Статус} | {Карточка в навигаторе} | "
                         "{Категория} | {Семейство} |".format(**row))
        lines.append("")

    lines += [
        "## Что добавлено в 3.36.0",
        "",
        "28 карточек: 15 модулей iZotope RX 12 и 13 продуктов — smart:EQ 4, "
        "smart:limit, smart:reverb 2, true:balance, Gullfoss, Gullfoss Master, "
        "soothe2, spiff, LimitOne, UltraVox 2, True Iron, "
        "TUVI Multiband Harmonic Enhancer, VocAlign.",
        "",
        "Каждая карточка сверена с официальной документацией: назначение, "
        "названия ручек, стартовые настройки и место в цепочке.",
        "",
    ]
    md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"rows": len(rows), "unique": len(unique), "counts": counts,
                      "report": str(md)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
