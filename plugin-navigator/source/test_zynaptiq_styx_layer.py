#!/usr/bin/env python3
"""Audit the Zynaptiq ZAP VI and Styx Audio layer added in 3.22.0."""

from __future__ import annotations

import json
from pathlib import Path

from zynaptiq_catalog import ZYNAPTIQ_PLUGINS
from zynaptiq_controls import ZYNAPTIQ_PRODUCT_CONTROLS
from zynaptiq_starters import ZYNAPTIQ_STARTERS
from styx_catalog import STYX_PLUGINS
from styx_controls import STYX_PRODUCT_CONTROLS
from styx_starters import STYX_STARTERS

ROOT = Path(__file__).resolve().parent
DB = json.loads((ROOT / "plugin_navigator_database.json").read_text(encoding="utf-8"))
HTML = (ROOT / "Plugin_Navigator_Full.html").read_text(encoding="utf-8")
PLAIN = json.loads((ROOT / "plain_language_guide.json").read_text(encoding="utf-8"))
MARKERS = json.loads((ROOT / "plugin_markers.json").read_text(encoding="utf-8"))
plugins = {p["name"]: p for p in DB["plugins"]}

ZAP = {
    "LOUD", "WIDE", "INTENSITY 2", "BALANCE", "PUNCH", "PITCHSHIFT PRO",
    "MORPH 3 PRO", "PITCHMAP::COLORS", "ORANGE VOCODER IV", "UNVEIL",
    "UNFILTER", "UNCHIRP", "PITCHMAP", "UNMIX::DRUMS", "ADAPTIVERB", "WORMHOLE",
    "SUBSPACE", "ORANGE VOCODER NANO",
}
STYX = {"Hall of Fame", "Satori Channel", "Slap Happy", "Spring Time", "Zen Stage"}

assert len(ZYNAPTIQ_PLUGINS) == 18
assert len(STYX_PLUGINS) == 5
assert {p["name"] for p in ZYNAPTIQ_PLUGINS} == ZAP
assert {p["name"] for p in STYX_PLUGINS} == STYX
assert set(ZYNAPTIQ_PRODUCT_CONTROLS) == ZAP
assert set(STYX_PRODUCT_CONTROLS) == STYX
assert set(ZYNAPTIQ_STARTERS) == ZAP
assert set(STYX_STARTERS) == STYX
assert all(p["developer"] == "Zynaptiq" for p in ZYNAPTIQ_PLUGINS)
assert all(p["developer"] == "Styx Audio" for p in STYX_PLUGINS)
assert len({p["link"] for p in ZYNAPTIQ_PLUGINS}) == 18
assert len({p["link"] for p in STYX_PLUGINS}) == 5
assert all(p["link"].startswith("https://www.zynaptiq.com/") for p in ZYNAPTIQ_PLUGINS)
assert all(p["link"].startswith("https://www.audioloom.com/styx-audio/") for p in STYX_PLUGINS)

controls = settings = 0
for src in ZYNAPTIQ_PLUGINS + STYX_PLUGINS:
    name = src["name"]
    p = plugins[name]
    assert not p["id"].startswith("auto-"), name
    assert p["official"].get("productPage") == src["link"], name
    assert p["official"].get("manualHub") and p["official"].get("verifiedOn"), name
    assert p["official"]["verifiedOn"] == "2026-10-17", name
    assert p["guide"]["controlStatus"] == "Карта по конкретному продукту", name
    g = p["guide"]
    assert g.get("plain"), name
    assert g["plain"] == PLAIN["plugins"][name], name
    assert len(g.get("controls") or []) >= 6, name
    assert len(g.get("settings") or []) == 4, name
    assert g.get("fullDescription") and g.get("whyChoose") and g.get("bestFor") and g.get("notFor"), name
    assert g.get("placement") and g.get("routing"), name
    assert len(p.get("uses") or []) == 4, name
    assert p.get("markers"), name
    assert {k: p["markers"][k] for k in ("level", "status", "chars")} == {k: MARKERS["plugins"][name][k] for k in ("level", "status", "chars")}, name
    official_controls = {c["name"] for c in (ZYNAPTIQ_PRODUCT_CONTROLS.get(name) or STYX_PRODUCT_CONTROLS[name])}
    for c in g["controls"]:
        assert c["name"] in official_controls, (name, c["name"])
        assert c.get("role") and c.get("hear") and c.get("start"), (name, c["name"])
        controls += 1
    for s in g["settings"]:
        assert s.get("title") and s.get("settingsText"), (name, s.get("title"))
        starter = ZYNAPTIQ_STARTERS.get(name) or STYX_STARTERS[name]
        assert [v["control"] for v in s["values"]] == [a for a, _ in starter], (name, s["title"])
        assert [v["value"] for v in s["values"]] == [b for _, b in starter], (name, s["title"])
        assert all(a in official_controls for a, _ in starter), name
        settings += 1
    plain_controls = {c["name"] for c in g["plain"]["controls"]}
    assert len(plain_controls) == 4 and plain_controls <= official_controls, name
    assert len(g["plain"]["sources"]) >= 2, name
    assert name in HTML and src["link"] in HTML, name

assert controls == 239, controls
assert settings == 92, settings
assert sum(len(v) for v in ZYNAPTIQ_STARTERS.values()) == 72
assert sum(len(v) for v in STYX_STARTERS.values()) == 20
assert DB["coverage"]["plugins"] == 1883
assert DB["coverage"]["catalogCards"] == 1883
assert DB["coverage"]["plainCards"] == 1883
assert DB["coverage"]["markers"] == 1883
assert DB["coverage"]["officialExactProductPages"] == 688
assert DB["coverage"]["officialVendorManualHubs"] == 16
assert DB["coverage"]["families"] == 156
print(json.dumps({
    "status": "PASS",
    "products": 23,
    "controls": controls,
    "settings": settings,
    "starters": 92,
    "exactProductPages": DB["coverage"]["officialExactProductPages"],
}, ensure_ascii=False))
