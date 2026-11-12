#!/usr/bin/env python3
"""Проверки канала обновлений и файлового хранилища данных.

Что проверяется:
- в Windows-сборке включён нативный API с узким allowlist и списком разрешённых программ;
- EXE называется постоянно (от этого зависит папка профиля WebView2, а значит данные);
- в собранном HTML есть рантайм обновлений, экран «О программе» и нет незаполненных заглушек;
- манифест latest.json содержит версию, размер, sha256 и ссылку на архив;
- сценарии рантайма проходят в Node (test_runtime.js).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
DIST = ROOT.parent / "current"
WIN = ROOT / "Plugin_Navigator_Windows_Source"
RUNTIME = ROOT / "app_runtime.js"
APP_VERSION = re.search(r"APP_VERSION='([0-9.]+)'", (ROOT / "build_plugin_navigator.py").read_text(encoding="utf-8")).group(1)


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def check_windows_config() -> dict:
    config = json.loads((WIN / "neutralino.config.json").read_text(encoding="utf-8"))
    if not config.get("enableNativeAPI"):
        fail("neutralino.config.json: enableNativeAPI выключен")
    allow = config.get("nativeAllowList") or []
    for needed in ("filesystem.*", "os.execCommand", "os.spawnProcess", "app.*"):
        if needed not in allow:
            fail(f"neutralino.config.json: в nativeAllowList нет {needed}")
    commands = config.get("commandAllowList") or []
    for needed in ("curl.exe", "tar.exe", "Plugin_Navigator_Full.exe"):
        if needed not in commands:
            fail(f"neutralino.config.json: в commandAllowList нет {needed}")
    if config.get("version") != APP_VERSION:
        fail(f"neutralino.config.json: версия {config.get('version')}, ожидалась {APP_VERSION}")
    if not (config.get("modes", {}).get("window", {}).get("injectGlobals")):
        fail("neutralino.config.json: выключен modes.window.injectGlobals — Windows-режим снова станет браузерным")
    return config


def check_build_script() -> None:
    source = (ROOT / "build_windows.py").read_text(encoding="utf-8")
    if 'exe_name = "Plugin_Navigator_Full.exe"' not in source:
        fail("build_windows.py: имя EXE должно быть постоянным, без версии")
    if "latest.json" not in source:
        fail("build_windows.py: не формируется latest.json")
    versioned = re.search(r'exe_name = f"Plugin_Navigator_Full_v\{version\}_Windows_x64\.exe"', source)
    if versioned:
        fail("build_windows.py: осталось версионное имя EXE")


def check_runtime_source() -> None:
    source = RUNTIME.read_text(encoding="utf-8")
    for marker in ("USER_SCHEMA = 2", "USER_FILE = 'userdata.json'", "checkForUpdates", "installUpdate", "swapExecutable", "backupNow"):
        if marker not in source:
            fail(f"app_runtime.js: нет {marker}")
    if "NL_TOKEN" not in source:
        fail("app_runtime.js: нет определения, что приложение запущено внутри Neutralino")
    if "hasNativeToken" not in source or "sessionStorage.getItem('NL_TOKEN')" not in source:
        fail("app_runtime.js: не учитывается токен Neutralino из sessionStorage")


def check_html() -> None:
    html_path = DIST / "Plugin_Navigator_Full.html"
    if not html_path.exists():
        fail("нет собранного HTML — сначала build_plugin_navigator.py")
    html = html_path.read_text(encoding="utf-8")
    for marker in ("function aboutView", "attachAbout()", "PN_CHECK_UPDATES", "userdata.json", "function hasNativeToken"):
        if marker not in html:
            fail(f"в HTML нет {marker}")
    for placeholder in ("__APP_RUNTIME__", "__NEUTRALINO_LIB__", "__UPDATE_MANIFEST_URL__", "__UPDATE_PAGE_URL__", "__DATA__"):
        if placeholder in html:
            fail(f"в HTML осталась заглушка {placeholder}")
    if "NL_APPID" not in html and "NL_TOKEN" not in html:
        fail("в HTML не встроена клиентская библиотека Neutralino")
    if f'"version":"{APP_VERSION}"' not in html and f'"version": "{APP_VERSION}"' not in html:
        fail("в HTML неверная версия базы")


def check_manifest() -> None:
    manifest_path = DIST / "latest.json"
    if not manifest_path.exists():
        return
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("schema") != "plugin-navigator-update":
        fail("latest.json: неверная схема")
    if manifest.get("version") != APP_VERSION:
        fail("latest.json: версия не совпадает со сборкой")
    zip_info = (manifest.get("windows") or {}).get("zip") or {}
    for field in ("name", "size", "sha256"):
        if not zip_info.get(field):
            fail(f"latest.json: нет поля zip.{field}")
    if not re.fullmatch(r"[0-9a-f]{64}", str(zip_info.get("sha256", ""))):
        fail("latest.json: sha256 не похож на sha256")
    config = json.loads((ROOT / "update_config.json").read_text(encoding="utf-8"))
    manifest_url = config.get("manifestUrl") or ""
    if manifest_url:
        if not manifest_url.startswith("https://"):
            fail("update_config.json: manifestUrl должен быть https-ссылкой")
        if not zip_info.get("url"):
            fail("latest.json: канал опубликован, но zip.url пуст")
        if not (manifest.get("downloadPage") or ""):
            fail("latest.json: не заполнена страница загрузки")
    archive = DIST / str(zip_info.get("name"))
    if archive.exists() and zip_info.get("url"):
        config = json.loads((ROOT / "update_config.json").read_text(encoding="utf-8"))
        page = config.get("downloadPage") or ""
        if page and page != manifest.get("downloadPage"):
            fail("latest.json: downloadPage не совпадает с update_config.json")
    if archive.exists():
        digest = hashlib.sha256(archive.read_bytes()).hexdigest()
        if digest != zip_info["sha256"]:
            fail("latest.json: sha256 не совпадает с архивом")
        if archive.stat().st_size != zip_info["size"]:
            fail("latest.json: размер не совпадает с архивом")


def run_node_tests() -> str:
    syntax = subprocess.run(["node", "--check", str(RUNTIME)], capture_output=True, text=True)
    if syntax.returncode != 0:
        fail("app_runtime.js не разбирается Node: " + syntax.stderr.strip()[:300])
    result = subprocess.run(["node", str(ROOT / "test_runtime.js")], capture_output=True, text=True)
    if result.returncode != 0:
        fail("сценарии рантайма не прошли: " + (result.stderr or result.stdout).strip()[:600])
    report = json.loads(result.stdout.strip().splitlines()[-1])
    if report.get("status") != "PASS":
        fail("сценарии рантайма вернули не PASS")
    return ", ".join(report.get("checks", []))


def main() -> int:
    check_windows_config()
    check_build_script()
    check_runtime_source()
    check_html()
    check_manifest()
    checks = run_node_tests()
    print(json.dumps({
        "status": "PASS",
        "nativeAPI": True,
        "exeName": "Plugin_Navigator_Full.exe",
        "version": APP_VERSION,
        "dataFile": "%APPDATA%\\PluginNavigator\\userdata.json",
        "runtimeChecks": checks,
        "manifest": (DIST / "latest.json").exists(),
        "manifestUrl": bool(json.loads((ROOT / "update_config.json").read_text(encoding="utf-8")).get("manifestUrl")),
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
