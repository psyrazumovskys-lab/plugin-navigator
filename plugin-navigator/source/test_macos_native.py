#!/usr/bin/env python3
"""Проверки нативной macOS-сборки без запуска на Mac.

Проверяет ZIP, `.app`, universal-бинарник Neutralino, ASAR `resources.neu`,
совпадение HTML с релизным, `latest.json`, CHECKSUMS и README.
"""

from __future__ import annotations

import hashlib
import json
import plistlib
import struct
import subprocess
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT.parent / "current"
WIN = ROOT / "Plugin_Navigator_Windows_Source"
APP = "Plugin Navigator.app"
EXECUTABLE = "Plugin_Navigator_Full"
BINARY_SHA = "14edc29d1d7452724073d1221e5ea0fa1d867f37ec9fed53428063562c648668"


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    version = json.loads(
        (ROOT / "plugin_navigator_database.json").read_text(encoding="utf-8")
    )["version"]
    archive_path = DIST / f"Plugin_Navigator_Full_v{version}_macOS_universal.zip"
    if not archive_path.exists():
        fail(f"нет ZIP: {archive_path.name} — сначала выполните build_macos_native.py")
    data = archive_path.read_bytes()
    manifest = json.loads((DIST / "latest.json").read_text(encoding="utf-8"))
    macos = manifest.get("macos") or {}
    zip_info = macos.get("zip") or {}
    if macos.get("arch") != "universal":
        fail("latest.json: macOS должна быть universal")
    if macos.get("executable") != f"Contents/MacOS/{EXECUTABLE}":
        fail("latest.json: неверный executable")
    if macos.get("neutralino") != "6.10.0":
        fail("latest.json: неверная версия Neutralino")
    if not zip_info:
        fail("latest.json: нет macos.zip")
    if zip_info.get("name") != archive_path.name:
        fail("latest.json: имя macOS ZIP не совпадает")
    if zip_info.get("size") != len(data):
        fail("latest.json: размер macOS ZIP не совпадает")
    if zip_info.get("sha256") != sha256_bytes(data):
        fail("latest.json: sha256 macOS ZIP не совпадает")
    if not str(zip_info.get("url", "")).startswith("https://"):
        fail("latest.json: macos.zip.url не заполнен")
    if not (macos.get("downloadPage") or "").startswith("https://"):
        fail("latest.json: нет downloadPage")
    if "resources" in macos:
        fail("latest.json: лишняя секция macos.resources (обновление идёт через ZIP)")

    handle = zipfile.ZipFile(archive_path)
    names = set(handle.namelist())
    required = {
        "README_MACOS_RU.txt",
        "CHECKSUMS_SHA256.txt",
        "THIRD_PARTY_LICENSES.txt",
        f"{APP}/Contents/Info.plist",
        f"{APP}/Contents/PkgInfo",
        f"{APP}/Contents/MacOS/{EXECUTABLE}",
        f"{APP}/Contents/MacOS/resources.neu",
        f"{APP}/Contents/Resources/appIcon.icns",
        f"{APP}/Contents/Resources/README_MACOS_RU.txt",
        f"{APP}/Contents/Resources/THIRD_PARTY_LICENSES.txt",
    }
    missing = required - names
    if missing:
        fail("в ZIP нет: " + ", ".join(sorted(missing)))
    if any(name.lower().endswith(".exe") for name in names):
        fail("в macOS ZIP попал Windows EXE")
    if any("Start_Plugin_Navigator" in name or "server.pl" in name for name in names):
        fail("в нативном ZIP остались файлы веб-обёртки")
    if handle.getinfo(f"{APP}/Contents/MacOS/{EXECUTABLE}").external_attr >> 16 & 0o111 == 0:
        fail("бинарник без права на запуск")

    info = plistlib.loads(handle.read(f"{APP}/Contents/Info.plist"))
    expected_info = {
        "CFBundleExecutable": EXECUTABLE,
        "CFBundleIdentifier": "app.pluginnavigator.full",
        "CFBundleShortVersionString": version,
        "CFBundleIconFile": "appIcon",
        "LSMinimumSystemVersion": "14.0",
        "NSHighResolutionCapable": True,
        "NSAppTransportSecurity": {
            "NSAllowsArbitraryLoadsInWebContent": True,
            "NSAllowsLocalNetworking": True,
        },
    }
    for key, value in expected_info.items():
        if info.get(key) != value:
            fail(f"Info.plist: {key}={info.get(key)!r}, ожидалось {value!r}")
    if handle.read(f"{APP}/Contents/PkgInfo") != b"APPL????":
        fail("PkgInfo повреждён")

    binary = handle.read(f"{APP}/Contents/MacOS/{EXECUTABLE}")
    if sha256_bytes(binary) != BINARY_SHA:
        fail("бинарник Neutralino не совпадает с закреплённым SHA-256")
    if binary[:4] != b"\xca\xfe\xba\xbe":
        fail("бинарник не universal Mach-O")
    if struct.unpack(">I", binary[4:8])[0] < 2:
        fail("в бинарнике меньше двух архитектур")

    html = (DIST / f"Plugin_Navigator_Full_v{version}.html").read_bytes()
    generic = (DIST / "Plugin_Navigator_Full.html").read_bytes()
    if html != generic:
        fail("версионный и общий HTML различаются")
    resources = handle.read(f"{APP}/Contents/MacOS/resources.neu")
    if resources[:4] != b"\x04\x00\x00\x00":
        fail("resources.neu не похож на ASAR")

    asar = WIN / "node_modules/.bin/asar"
    if not asar.exists():
        fail("нет asar: cd Plugin_Navigator_Windows_Source && npm ci")
    with tempfile.TemporaryDirectory(prefix="pn-mac-native-test-") as temp_raw:
        temp = Path(temp_raw)
        neu = temp / "resources.neu"
        neu.write_bytes(resources)
        listing = subprocess.run(
            [str(asar), "list", str(neu)], check=True, capture_output=True, text=True
        ).stdout
        for required_path in ("/neutralino.config.json", "/resources/index.html",
                              "/resources/ai/webllm.js", "/resources/ai/worker.js"):
            if required_path not in listing:
                fail(f"в resources.neu нет {required_path}")
        extracted = subprocess.run(
            [str(asar), "extract-file", str(neu), "resources/index.html"],
            check=True, capture_output=True, cwd=temp,
        )
        embedded = (temp / "index.html").read_bytes()
        if embedded != html:
            fail("HTML внутри resources.neu не совпадает с релизным")
        subprocess.run(
            [str(asar), "extract-file", str(neu), "neutralino.config.json"],
            check=True, capture_output=True, cwd=temp,
        )
        config = json.loads((temp / "neutralino.config.json").read_text(encoding="utf-8"))
        if config.get("version") != version:
            fail("neutralino.config.json: версия не совпадает")
        if config.get("applicationId") != "app.pluginnavigator.full":
            fail("neutralino.config.json: неверный applicationId")
        if config.get("dataLocation") != "system" or config.get("storageLocation") != "system":
            fail("neutralino.config.json: данные должны быть в system")
        if config.get("cli", {}).get("binaryVersion") != "6.10.0":
            fail("neutralino.config.json: binaryVersion")
        if config.get("port") != 49491:
            fail("neutralino.config.json: порт")

    readme = handle.read("README_MACOS_RU.txt").decode("utf-8")
    for marker in ("xattr -dr com.apple.quarantine", "~/Library/Application Support/PluginNavigator",
                   "resources.neu.previous", "WebLLM", "не подписано"):
        if marker not in readme:
            fail(f"README: нет {marker!r}")
    if handle.read("README_MACOS_RU.txt") != handle.read(f"{APP}/Contents/Resources/README_MACOS_RU.txt"):
        fail("README в корне и внутри .app различаются")

    checks = (DIST / "CHECKSUMS_SHA256.txt").read_text(encoding="utf-8")
    if zip_info["sha256"] not in checks:
        fail("CHECKSUMS: нет хеша ZIP")
    if BINARY_SHA not in checks:
        fail("CHECKSUMS: нет хеша бинарника")
    if sha256_bytes(html) not in checks:
        fail("CHECKSUMS: нет хеша HTML")
    if sha256_bytes(resources) not in checks:
        fail("CHECKSUMS: нет хеша resources.neu")

    inner = handle.read("CHECKSUMS_SHA256.txt").decode("utf-8")
    if sha256_bytes(resources) not in inner or sha256_bytes(html) not in inner:
        fail("CHECKSUMS внутри ZIP неполные")

    print(json.dumps({
        "status": "PASS",
        "version": version,
        "archive": archive_path.name,
        "size": len(data),
        "sha256": zip_info["sha256"],
        "resourcesSha256": sha256_bytes(resources),
        "html": "same as release",
        "binary": "universal 6.10.0",
        "manifest": "macos.zip",
        "gatekeeper": "unsigned; right-click Open or xattr -dr com.apple.quarantine",
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
