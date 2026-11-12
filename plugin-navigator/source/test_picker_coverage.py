#!/usr/bin/env python3
"""Проверяет, что окно выбора показывает весь каталог и объясняет фильтры."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
HTML = ROOT.parent / "current" / "Plugin_Navigator_Full.html"
DB = ROOT / "plugin_navigator_database.json"

html = HTML.read_text(encoding="utf-8")
db = json.loads(DB.read_text(encoding="utf-8"))

markers = {
    "offstage helper": "function pickerOffStage",
    "show all button": 'id="pickerShowAll"',
    "show all handler": "const showAll=$('#pickerShowAll')",
    "count of total": "из ${DB.plugins.length}",
    "offstage group": "Есть в каталоге, но не для этого этапа",
    "offstage badge": "вне этапа",
    "search whole catalog": "nameHit",
    "reset clears stage": "task:'',scope:state.builderSource",
    "expert picker": "${skeletonHTML()}${pickerHTMLWhenOpen()}",
    "topbar update": 'id="updateBtn"',
    "browser download": 'id="updateOpenPage"',
    "scroll to picker": "el.scrollIntoView",
}
missing = [name for name, token in markers.items() if token not in html]
assert not missing, "нет маркеров: " + ", ".join(missing)
app_version = re.search(r"APP_VERSION='([^']+)'", (ROOT / "build_plugin_navigator.py").read_text(encoding="utf-8")).group(1)
assert db["version"] == app_version, (db["version"], app_version)
assert len(db["plugins"]) == 1543, len(db["plugins"])
names = [p["name"] for p in db["plugins"]]
assert len(set(names)) == 1543, "дубли имён в каталоге"
print(json.dumps({"status": "PASS", "version": db["version"], "plugins": len(names), "markers": len(markers)}, ensure_ascii=False))
