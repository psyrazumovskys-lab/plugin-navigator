#!/usr/bin/env python3
"""Audit the Audiopunks Everything Bundle layer (8 products)."""

from __future__ import annotations

import json
from pathlib import Path

from audiopunks_catalog import AUDIOPUNKS_PLUGINS
from audiopunks_controls import AUDIOPUNKS_PRODUCT_CONTROLS
from audiopunks_starters import AUDIOPUNKS_STARTERS

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / "plugin_navigator_database.json").read_text(encoding="utf-8"))
HTML = (ROOT / "Plugin_Navigator_Full.html").read_text(encoding="utf-8")
plugins = {p["name"]: p for p in DB["plugins"]}
expected = {p["name"] for p in AUDIOPUNKS_PLUGINS}

assert len(expected) == 8, len(expected)
assert expected == {
    "Buenos", "Ecoplate Reverb", "Mongrel Rack", "SansAmp Rack",
    "Spectra 610 Complimiter", "Tape Eater", "Telefunken Echomixer",
    "The Great British Spring",
}
assert "EAR 660" not in plugins
assert set(AUDIOPUNKS_PRODUCT_CONTROLS) == expected
assert set(AUDIOPUNKS_STARTERS) == expected
assert all(p["developer"] == "Audiopunks" for p in AUDIOPUNKS_PLUGINS)
assert len({p["link"] for p in AUDIOPUNKS_PLUGINS}) == 8, "official links must be unique"

controls = 0
settings = 0
for src in AUDIOPUNKS_PLUGINS:
    name = src["name"]
    p = plugins[name]
    assert not p["id"].startswith("auto-"), name
    assert p["official"].get("productPage") == src["link"], name
    assert p["official"].get("manualHub") and p["official"].get("verifiedOn"), name
    assert p["guide"]["controlStatus"] == "Карта по конкретному продукту", name
    g = p["guide"]
    assert g.get("plain"), name
    assert len(g.get("controls") or []) >= 8, name
    assert len(g.get("settings") or []) == 4, name
    assert g.get("fullDescription") and g.get("whyChoose") and g.get("bestFor") and g.get("notFor"), name
    assert g.get("placement") and g.get("routing"), name
    assert len(p.get("uses") or []) == 4, name
    assert p.get("markers"), name
    official_controls = {c["name"] for c in AUDIOPUNKS_PRODUCT_CONTROLS[name]}
    for c in g["controls"]:
        assert c["name"] in official_controls, (name, c["name"])
        assert c.get("role") and c.get("hear") and c.get("start"), (name, c["name"])
        controls += 1
    for s in g["settings"]:
        assert s.get("title") and s.get("settingsText"), (name, s.get("title"))
        assert [v["control"] for v in s["values"]] == [a for a, _ in AUDIOPUNKS_STARTERS[name]], (name, s["title"])
        assert [v["value"] for v in s["values"]] == [b for _, b in AUDIOPUNKS_STARTERS[name]], (name, s["title"])
        assert all(a in official_controls for a, _ in AUDIOPUNKS_STARTERS[name]), name
        settings += 1
    assert name in HTML and src["link"] in HTML, name

assert controls == 106, controls
assert settings == 32, settings
assert sum(len(v) for v in AUDIOPUNKS_STARTERS.values()) == 32
assert DB["coverage"]["plugins"] == 1649
assert DB["coverage"]["catalogCards"] == 1649
assert DB["coverage"]["plainCards"] == 1649
assert DB["coverage"]["markers"] == 1649
assert DB["coverage"]["officialExactProductPages"] == 454
assert DB["coverage"]["families"] == 168
print(json.dumps({
    "status": "PASS",
    "products": len(expected),
    "controls": controls,
    "settings": settings,
    "starters": sum(len(v) for v in AUDIOPUNKS_STARTERS.values()),
    "exactProductPages": DB["coverage"]["officialExactProductPages"],
}, ensure_ascii=False))
