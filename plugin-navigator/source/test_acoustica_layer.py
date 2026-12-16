#!/usr/bin/env python3
"""Audit the Acon Digital Acoustica 8 Ultimate layer (30 individual products)."""

from __future__ import annotations

import json
from pathlib import Path

from acoustica_catalog import ACOUSTICA_PLUGINS
from acoustica_controls import ACOUSTICA_PRODUCT_CONTROLS
from acoustica_starters import ACOUSTICA_STARTERS

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / "plugin_navigator_database.json").read_text(encoding="utf-8"))
HTML = (ROOT / "Plugin_Navigator_Full.html").read_text(encoding="utf-8")
plugins = {p["name"]: p for p in DB["plugins"]}
expected = {p["name"] for p in ACOUSTICA_PLUGINS}

assert len(expected) == 30, len(expected)
assert set(ACOUSTICA_PRODUCT_CONTROLS) == expected
assert set(ACOUSTICA_STARTERS) == expected
assert all(p["developer"] == "Acon Digital" for p in ACOUSTICA_PLUGINS)
assert len({p["link"] for p in ACOUSTICA_PLUGINS}) == 30, "official links must be unique"

controls = 0
settings = 0
for src in ACOUSTICA_PLUGINS:
    name = src["name"]
    p = plugins[name]
    assert not p["id"].startswith("auto-"), name
    assert p["official"].get("productPage"), name
    assert p["official"].get("manualHub") and p["official"].get("verifiedOn"), name
    assert p["official"]["productPage"] == src["link"], name
    g = p["guide"]
    assert g.get("plain"), name
    assert len(g.get("controls") or []) >= 4, name
    assert len(g.get("settings") or []) == 4, name
    assert g.get("fullDescription") and g.get("whyChoose") and g.get("bestFor") and g.get("notFor"), name
    assert g.get("placement") and g.get("routing"), name
    assert p.get("uses"), f"{name}: no source/task placement"
    assert p.get("markers"), name
    official_controls = {c["name"] for c in ACOUSTICA_PRODUCT_CONTROLS[name]}
    for c in g["controls"]:
        assert c["name"] in official_controls, (name, c["name"])
        assert c.get("role") and c.get("hear") and c.get("start"), (name, c["name"])
        controls += 1
    for s in g["settings"]:
        assert s.get("title") and s.get("settingsText"), (name, s.get("title"))
        assert [v["control"] for v in s["values"]] == [a for a, _ in ACOUSTICA_STARTERS[name]], (name, s["title"])
        assert [v["value"] for v in s["values"]] == [b for _, b in ACOUSTICA_STARTERS[name]], (name, s["title"])
        assert all(a in official_controls for a, _ in ACOUSTICA_STARTERS[name]), name
        settings += 1
    assert name in HTML and src["link"] in HTML, name

assert controls == 214, controls
assert settings == 120, settings
assert DB["coverage"]["plugins"] == 1911
assert DB["coverage"]["catalogCards"] == 1911
assert DB["coverage"]["plainCards"] == 1911
assert DB["coverage"]["markers"] == 1911
assert DB["coverage"]["officialExactProductPages"] == 716
assert DB["coverage"]["officialVendorManualHubs"] == 16
print(json.dumps({
    "status": "PASS",
    "products": len(expected),
    "controls": controls,
    "settings": settings,
    "starters": sum(len(v) for v in ACOUSTICA_STARTERS.values()),
    "exactProductPages": DB["coverage"]["officialExactProductPages"],
}, ensure_ascii=False))
