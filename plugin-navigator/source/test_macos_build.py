#!/usr/bin/env python3
"""Проверки macOS-сборки: структура .app, ZIP, манифест и локальный сервер."""

from __future__ import annotations

import hashlib
import json
import plistlib
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT.parent / "current"
MAC_SRC = ROOT / "macos_app"
APP = "Plugin Navigator.app"
EXECUTABLE = "PluginNavigator"


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def check_templates() -> None:
    for name in ("launcher.sh", "server.pl", "README_MACOS_RU.txt",
                 "Start_Plugin_Navigator.command", "Stop_Plugin_Navigator.command"):
        if not (MAC_SRC / name).exists():
            fail(f"нет шаблона macos_app/{name}")
    subprocess.run(["bash", "-n", str(MAC_SRC / "launcher.sh")], check=True)
    subprocess.run(["bash", "-n", str(MAC_SRC / "Start_Plugin_Navigator.command")], check=True)
    subprocess.run(["bash", "-n", str(MAC_SRC / "Stop_Plugin_Navigator.command")], check=True)
    if shutil.which("perl"):
        subprocess.run(["perl", "-c", str(MAC_SRC / "server.pl")],
                       check=True, capture_output=True)
    source = (ROOT / "build_macos.py").read_text(encoding="utf-8")
    for marker in ("macOS_launcher", "macos", "launcher", "server.pl", "make_icns", "Info.plist"):
        if marker not in source:
            fail(f"build_macos.py: нет маркера {marker}")


def check_zip(version: str) -> zipfile.ZipFile:
    archive = DIST / f"Plugin_Navigator_Full_v{version}_macOS_launcher.zip"
    if not archive.exists():
        fail(f"нет macOS ZIP: {archive.name} — сначала выполните build_macos.py")
    handle = zipfile.ZipFile(archive)
    names = set(handle.namelist())
    required = {
        "README_MACOS_RU.txt",
        "CHECKSUMS_SHA256.txt",
        "THIRD_PARTY_LICENSES.txt",
        "Start_Plugin_Navigator.command",
        "Stop_Plugin_Navigator.command",
        f"{APP}/Contents/Info.plist",
        f"{APP}/Contents/MacOS/{EXECUTABLE}",
        f"{APP}/Contents/Resources/index.html",
        f"{APP}/Contents/Resources/server.pl",
        f"{APP}/Contents/Resources/ai/webllm.js",
        f"{APP}/Contents/Resources/ai/worker.js",
        f"{APP}/Contents/Resources/appIcon.icns",
    }
    missing = required - names
    if missing:
        fail("в ZIP нет: " + ", ".join(sorted(missing)))
    if any(name.lower().endswith(".exe") for name in names):
        fail("в macOS ZIP попал Windows EXE")
    for name in required:
        if not handle.read(name):
            fail(f"пустой файл в ZIP: {name}")

    info = plistlib.loads(handle.read(f"{APP}/Contents/Info.plist"))
    if info.get("CFBundleExecutable") != EXECUTABLE:
        fail("Info.plist: неверный CFBundleExecutable")
    if info.get("CFBundleShortVersionString") != version:
        fail("Info.plist: версия не совпадает с базой")
    if info.get("CFBundleIconFile") != "appIcon":
        fail("Info.plist: неверная иконка")
    if info.get("LSMinimumSystemVersion") != "11.0":
        fail("Info.plist: неверная минимальная версия macOS")
    if not info.get("LSUIElement"):
        fail("Info.plist: LSUIElement должен быть включён")

    for name in (f"{APP}/Contents/MacOS/{EXECUTABLE}", f"{APP}/Contents/Resources/server.pl",
                 "Start_Plugin_Navigator.command", "Stop_Plugin_Navigator.command"):
        mode = handle.getinfo(name).external_attr >> 16
        if not mode & 0o111:
            fail(f"нет права на запуск: {name}")

    html = (DIST / f"Plugin_Navigator_Full_v{version}.html").read_bytes()
    embedded = handle.read(f"{APP}/Contents/Resources/index.html")
    if sha256_bytes(html) != sha256_bytes(embedded):
        fail("встроенный HTML не совпадает с релизным")
    if not handle.read(f"{APP}/Contents/Resources/appIcon.icns").startswith(b"icns"):
        fail("appIcon.icns повреждён")
    return handle


def check_manifest(version: str, archive: zipfile.ZipFile) -> None:
    manifest = json.loads((DIST / "latest.json").read_text(encoding="utf-8"))
    macos = (manifest.get("macos") or {}).get("launcher") or {}
    if not macos:
        fail("latest.json: нет секции macos.launcher")
    if macos.get("arch") != "universal":
        fail("latest.json: macOS launcher должна быть universal")
    if macos.get("minOS") != "11.0":
        fail("latest.json: неверный minOS")
    zip_info = macos.get("zip") or {}
    for field in ("name", "size", "sha256"):
        if not zip_info.get(field):
            fail(f"latest.json: нет macos.zip.{field}")
    archive_path = DIST / zip_info["name"]
    data = archive_path.read_bytes()
    if len(data) != zip_info["size"]:
        fail("latest.json: размер macOS ZIP не совпадает")
    if sha256_bytes(data) != zip_info["sha256"]:
        fail("latest.json: sha256 macOS ZIP не совпадает")
    if zip_info["sha256"] not in (DIST / "CHECKSUMS_SHA256.txt").read_text(encoding="utf-8"):
        fail("CHECKSUMS_SHA256.txt: нет хеша macOS ZIP")
    if not zip_info.get("url"):
        print("WARN: latest.json macos.launcher.zip.url пока пуст (будет заполнен после загрузки)")
    if not (macos.get("downloadPage") or "").startswith("https://"):
        fail("latest.json: не заполнена downloadPage для macOS")


def check_server(zf: zipfile.ZipFile) -> None:
    perl = shutil.which("perl")
    if not perl:
        print("WARN: perl не найден, функциональная проверка сервера пропущена")
        return
    with tempfile.TemporaryDirectory(prefix="pn-mac-test-") as temp_raw:
        temp = Path(temp_raw)
        root = temp / "root"
        state = temp / "state"
        root.mkdir()
        state.mkdir()
        (root / "index.html").write_text("<html>Plugin Navigator test</html>", encoding="utf-8")
        (root / "ai").mkdir()
        (root / "ai/worker.js").write_text("console.log(1);", encoding="utf-8")
        (temp / "server.pl").write_bytes(zf.read(f"{APP}/Contents/Resources/server.pl"))
        process = subprocess.Popen(
            [perl, str(temp / "server.pl"), str(root), str(state)],
            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True,
        )
        try:
            port_file = state / "mac-server.port"
            for _ in range(50):
                if port_file.exists() and port_file.read_text().strip():
                    break
                time.sleep(0.1)
            if not port_file.exists():
                fail("сервер не записал порт")
            port = port_file.read_text().strip()
            ping = urllib.request.urlopen(f"http://127.0.0.1:{port}/__pn_ping", timeout=2).read()
            if ping != b"plugin-navigator-mac":
                fail("сервер вернул неверный ping")
            page = urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=2).read()
            if b"Plugin Navigator test" not in page:
                fail("сервер не отдал index.html")
            worker = urllib.request.urlopen(f"http://127.0.0.1:{port}/ai/worker.js", timeout=2)
            if worker.headers.get_content_type() != "text/javascript":
                fail("сервер вернул неверный Content-Type для JS")
        finally:
            process.terminate()
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                process.kill()
        if (state / "mac-server.port").exists():
            fail("сервер не удалил port-файл при остановке")


def main() -> int:
    version = json.loads((ROOT / "plugin_navigator_database.json").read_text(encoding="utf-8"))["version"]
    check_templates()
    handle = check_zip(version)
    check_manifest(version, handle)
    check_server(handle)
    archive = DIST / f"Plugin_Navigator_Full_v{version}_macOS_launcher.zip"
    print(json.dumps({
        "status": "PASS",
        "version": version,
        "archive": archive.name,
        "size": archive.stat().st_size,
        "sha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
        "html": "same as release",
        "server": "loopback + localStorage origin",
        "gatekeeper": "unsigned; right-click Open or xattr -dr com.apple.quarantine",
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
