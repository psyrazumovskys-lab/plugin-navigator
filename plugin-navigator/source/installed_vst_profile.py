"""Профиль установленных VST-плагинов из отчёта REAPER.

REAPER сохраняет «All_Installed_Plugins.txt» строками вида
    VST3: 8K (Canvas Audio)
    VSTi: Ample Bass TR6 (Ample Sound)
    JS: Gain Reduction Scope (Cockos)
    Video processor
Нужны только VST/VST3/VSTi/VST3i. Встроенные JS, Video processor,
Container и ReaPlugs (Cockos) отбрасываются: это не сторонние VST.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

VST_PREFIXES = ("VST3i", "VST3", "VSTi", "VST2", "VST")
_CHANNEL_SUFFIX = re.compile(
    r"\s*\((?:[^()]*?(?:->|\bout\b|x86|x64|\d+\s*ch|mono|stereo|quad|ambix|fuma)[^()]*?)\)\s*$",
    re.I,
)
_TRAILING_VARIANT = re.compile(r"\s+(?:8ch|16ch|dualmonoin|mono\s+to\s+stereo)$", re.I)


def _norm(value: str) -> str:
    value = str(value or "").casefold().replace("ё", "е")
    value = re.sub(r"[^a-z0-9а-я]+", " ", value)
    return " ".join(value.split())


def _compact(value: str) -> str:
    return re.sub(r"[^a-z0-9а-я]+", "", str(value or "").casefold().replace("ё", "е"))


def _strip_suffix(text: str) -> str:
    text = text.strip()
    while True:
        match = _CHANNEL_SUFFIX.search(text)
        if not match:
            break
        text = text[: match.start()].strip()
    return _TRAILING_VARIANT.sub("", text).strip()


def parse_line(line: str):
    """Разобрать строку REAPER. Вернуть запись VST или None."""
    line = line.strip()
    match = re.match(r"^(%s):\s*(.*)$" % "|".join(VST_PREFIXES), line, re.I)
    if not match:
        return None
    fmt, rest = match.group(1).upper(), match.group(2).strip()
    fmt = {"VST3I": "VST3i", "VSTI": "VSTi", "VST2": "VST"}.get(fmt, fmt)
    rest = _strip_suffix(rest)
    name, vendor = rest, ""
    vendor_match = re.match(r"^(.*?)\s*\(([^()]*)\)\s*$", rest)
    if vendor_match:
        name, vendor = vendor_match.group(1).strip(), vendor_match.group(2).strip()
    name = _strip_suffix(name)
    if vendor.casefold() in {"cockos", "reaper"} or name.casefold().startswith("rea"):
        return None
    return {"format": fmt, "name": name, "vendor": vendor, "line": line}


def _excluded_kind(line: str) -> str:
    line = line.strip()
    if not line:
        return "empty"
    if re.match(r"^JS:", line, re.I):
        return "reaperJs"
    if re.match(r"^VST(?:2|3|i|3i)?:", line, re.I) and "cockos" in line.casefold():
        return "reaperVst"
    return "nonPlugin"


def _catalog_index(plugins):
    entries = []
    for plugin in plugins:
        name = _norm(plugin["name"])
        developer = _norm(plugin.get("developer", ""))
        keys = {name, _compact(name)}
        if developer:
            if name.startswith(developer + " "):
                tail = name[len(developer) + 1 :]
                keys.update({tail, _compact(tail)})
            first = developer.split()[0]
            if first and name.startswith(first + " "):
                tail = name[len(first) + 1 :]
                keys.update({tail, _compact(tail)})
        for vendor in ("soundtoys", "waves", "fabfilter", "izotope", "plugin alliance", "audiopunks", "overloud"):
            if name.startswith(vendor + " "):
                tail = name[len(vendor) + 1 :]
                keys.update({tail, _compact(tail)})
        entries.append((plugin, keys, developer, name))
    index = {}
    for entry in entries:
        for key in entry[1]:
            index.setdefault(key, []).append(entry)
    return entries, index


def _item_keys(item):
    name = _norm(item["name"])
    keys = [name, _compact(name)]
    vendor = _norm(item["vendor"])
    if vendor:
        for token in [vendor] + vendor.split():
            if token and name.startswith(token + " "):
                tail = name[len(token) + 1 :]
                keys.extend([tail, _compact(tail)])
    if vendor.startswith("audiopunks") and name.startswith("ap "):
        tail = name[3:]
        keys.extend([tail, _compact(tail)])
    base = re.sub(r"\s+\d+$", "", name)
    if base != name:
        keys.extend([base, _compact(base)])
    return list(dict.fromkeys(keys)), name


def match_catalog(raw: str, plugins):
    items, excluded = [], {"reaperJs": 0, "reaperVst": 0, "nonPlugin": 0}
    for line in raw.splitlines():
        parsed = parse_line(line)
        if parsed:
            items.append(parsed)
        elif line.strip():
            excluded[_excluded_kind(line)] = excluded.get(_excluded_kind(line), 0) + 1

    entries, index = _catalog_index(plugins)
    matched, unmatched = [], []
    for item in items:
        keys, _ = _item_keys(item)
        candidates = []
        for key in keys:
            candidates.extend(index.get(key, []))
        for entry in entries:
            plugin, _, _, catalog_name = entry
            if len(plugin["name"]) >= 31:
                for key in keys:
                    if len(key) >= 12 and (key.startswith(catalog_name) or catalog_name.startswith(key)):
                        candidates.append(entry)
        unique, seen = [], set()
        for candidate in candidates:
            name = candidate[0]["name"]
            if name in seen:
                continue
            seen.add(name)
            unique.append(candidate)
        if not unique:
            unmatched.append(item)
            continue
        vendor = _norm(item["vendor"])

        def score(candidate):
            plugin, _, developer, _ = candidate
            same_vendor = 0 if (vendor and (vendor in developer or developer in vendor)) else 1
            return (same_vendor, abs(len(_compact(plugin["name"])) - len(_compact(item["name"]))))

        unique.sort(key=score)
        matched.append((item, unique[0][0]))

    formats = {}
    for item in items:
        formats[item["format"]] = formats.get(item["format"], 0) + 1
    unmatched_unique = []
    seen = set()
    for item in unmatched:
        key = (_norm(item["name"]), _norm(item["vendor"]))
        if key in seen:
            continue
        seen.add(key)
        unmatched_unique.append(
            {"name": item["name"], "vendor": item["vendor"], "format": item["format"]}
        )
    return {
        "items": items,
        "matched": matched,
        "unmatched": unmatched,
        "excluded": excluded,
        "formats": formats,
        "unmatchedUnique": unmatched_unique,
    }


def build_profile(path, plugins):
    path = Path(path)
    if not path.exists():
        return None
    raw = path.read_text(encoding="utf-8-sig")
    result = match_catalog(raw, plugins)
    matched_names = []
    for _, plugin in result["matched"]:
        if plugin["name"] not in matched_names:
            matched_names.append(plugin["name"])
    return {
        "schema": "plugin-navigator-installed-vst",
        "schemaVersion": 1,
        "source": path.name,
        "totalVst": len(result["items"]),
        "matchedLines": len(result["matched"]),
        "matched": sorted(matched_names),
        "unmatched": result["unmatchedUnique"],
        "excluded": result["excluded"],
        "formats": result["formats"],
        "note": "Только VST/VST3/VSTi/VST3i. JS, Video processor, Container и ReaPlugs (Cockos) не входят.",
    }


if __name__ == "__main__":
    database = json.loads((Path(__file__).with_name("plugin_navigator_database.json")).read_text(encoding="utf-8"))
    profile = build_profile(Path(__file__).with_name("installed_vst_list.txt"), database["plugins"])
    print(json.dumps({k: profile[k] for k in ("totalVst", "matchedLines", "excluded", "formats")}, ensure_ascii=False, indent=2))
    print("matched cards:", len(profile["matched"]), "unmatched lines:", len(profile["unmatched"]))
