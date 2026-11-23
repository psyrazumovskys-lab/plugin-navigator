#!/usr/bin/env python3
"""Сборка нативной macOS-версии Plugin Navigator (Neutralinojs 6.10.0).

Собирает универсальный `.app` (arm64 + x86_64) из официального
`neutralino-mac_universal`. Внутри — тот же автономный HTML, WebLLM и AI worker,
что и в Windows-сборке. Для обновлений контента отдельно публикуется
`resources.neu`: приложение скачивает полный ZIP (~8 МБ), распаковывает из него
`Contents/MacOS/resources.neu`, заменяет файл и перезапускается — без прав
администратора и без переустановки `.app`.

Результат:
  current/Plugin_Navigator_Full_v{version}_macOS_universal.zip
  current/latest.json (секция macos.zip)
  current/CHECKSUMS_SHA256.txt
"""

from __future__ import annotations

import argparse
import hashlib
import json
import plistlib
import shutil
import stat
import struct
import subprocess
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT.parent / "current"
WIN = ROOT / "Plugin_Navigator_Windows_Source"
MAC = ROOT / "Plugin_Navigator_MacOS_Source"
MAC_BIN = MAC / "bin" / "neutralino-mac_universal"
MAC_BIN_SHA = "14edc29d1d7452724073d1221e5ea0fa1d867f37ec9fed53428063562c648668"
MAC_BIN_VERSION = "6.10.0"
APP_NAME = "Plugin Navigator.app"
EXECUTABLE = "Plugin_Navigator_Full"
BUNDLE_ID = "app.pluginnavigator.full"
MIN_MACOS = "14.0"
ZIP_DATE = (2026, 10, 17, 12, 0, 0)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def version() -> str:
    data = json.loads((ROOT / "plugin_navigator_database.json").read_text(encoding="utf-8"))
    return str(data["version"])


def run(*args: str | Path) -> None:
    subprocess.run([str(arg) for arg in args], check=True)


def check_binary() -> None:
    if not MAC_BIN.exists():
        raise SystemExit(f"Нет Neutralino macOS shell: {MAC_BIN}")
    if sha256(MAC_BIN) != MAC_BIN_SHA:
        raise SystemExit("neutralino-mac_universal не совпадает с закреплённым SHA-256")
    data = MAC_BIN.read_bytes()[:8]
    if data[:4] != b"\xca\xfe\xba\xbe":
        raise SystemExit("neutralino-mac_universal не является universal Mach-O")
    count = struct.unpack(">I", data[4:8])[0]
    if count < 2:
        raise SystemExit("в neutralino-mac_universal меньше двух архитектур")


def make_icns(destination: Path, icons: Path) -> None:
    entries = [
        ("icp4", icons / "appIcon_16.png"),
        ("icp5", icons / "appIcon_32.png"),
        ("icp6", icons / "appIcon_64.png"),
        ("ic07", icons / "appIcon_128.png"),
        ("ic08", icons / "appIcon.png"),
    ]
    chunks: list[bytes] = []
    for kind, source in entries:
        if not source.exists():
            raise SystemExit(f"Не найден значок: {source}")
        payload = source.read_bytes()
        chunks.append(kind.encode("ascii") + struct.pack(">I", len(payload) + 8) + payload)
    body = b"".join(chunks)
    destination.write_bytes(b"icns" + struct.pack(">I", len(body) + 8) + body)


def make_info_plist(destination: Path, app_version: str) -> None:
    info = {
        "CFBundleDevelopmentRegion": "ru",
        "CFBundleDisplayName": "Plugin Navigator",
        "CFBundleExecutable": EXECUTABLE,
        "CFBundleIconFile": "appIcon",
        "CFBundleIdentifier": BUNDLE_ID,
        "CFBundleInfoDictionaryVersion": "6.0",
        "CFBundleName": "Plugin Navigator",
        "CFBundlePackageType": "APPL",
        "CFBundleShortVersionString": app_version,
        "CFBundleVersion": app_version,
        "LSApplicationCategoryType": "public.app-category.music",
        "LSMinimumSystemVersion": MIN_MACOS,
        # WKWebView загружает локальный сервер по http://127.0.0.1:<port>.
        # ATS на macOS 14+ иначе может показать пустое окно; исключение
        # действует только для web-view, а не для сетевых запросов приложения.
        "NSAppTransportSecurity": {
            "NSAllowsArbitraryLoadsInWebContent": True,
            "NSAllowsLocalNetworking": True,
        },
        "NSHighResolutionCapable": True,
        "NSHumanReadableCopyright": "Plugin Navigator. Справочник и конструктор цепочек аудиоплагинов.",
    }
    with destination.open("wb") as handle:
        plistlib.dump(info, handle, fmt=plistlib.FMT_XML, sort_keys=False)


def write_zip_entry(archive: zipfile.ZipFile, name: str, data: bytes, mode: int) -> None:
    info = zipfile.ZipInfo(name, date_time=ZIP_DATE)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = (stat.S_IFREG | mode) << 16
    info.create_system = 3
    archive.writestr(info, data, compresslevel=9)


def build_resources(temp: Path, app_version: str, html: Path, webllm: Path) -> Path:
    bundle = temp / "bundle"
    resources = bundle / "resources"
    resources.mkdir(parents=True)
    shutil.copytree(WIN / "resources", resources, dirs_exist_ok=True)
    shutil.copy2(html, resources / "index.html")
    shutil.copy2(webllm, resources / "ai/webllm.js")

    config = json.loads((MAC / "neutralino.config.json").read_text(encoding="utf-8"))
    config["version"] = app_version
    config["cli"]["binaryVersion"] = MAC_BIN_VERSION
    config["cli"]["clientVersion"] = MAC_BIN_VERSION
    (bundle / "neutralino.config.json").write_text(
        json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    asar = WIN / "node_modules/.bin/asar"
    if not asar.exists():
        raise SystemExit("Нет asar: cd Plugin_Navigator_Windows_Source && npm ci")
    output = temp / "resources.neu"
    run(asar, "pack", bundle, output)
    if not output.exists() or output.stat().st_size < 1024:
        raise SystemExit("resources.neu не собрался")
    return output


def build_app(temp: Path, app_version: str, resources_neu: Path,
              license_file: Path) -> Path:
    app = temp / APP_NAME
    contents = app / "Contents"
    macos = contents / "MacOS"
    resources = contents / "Resources"
    macos.mkdir(parents=True)
    resources.mkdir(parents=True)

    binary = macos / EXECUTABLE
    shutil.copy2(MAC_BIN, binary)
    binary.chmod(0o755)
    shutil.copy2(resources_neu, macos / "resources.neu")

    make_icns(resources / "appIcon.icns", WIN / "resources" / "icons")
    shutil.copy2(MAC / "README_MACOS_RU.txt", resources / "README_MACOS_RU.txt")
    shutil.copy2(license_file, resources / "THIRD_PARTY_LICENSES.txt")
    make_info_plist(contents / "Info.plist", app_version)
    (contents / "PkgInfo").write_bytes(b"APPL????")
    return app


def build_zip(output: Path, app: Path, app_version: str, html_hash: str,
              resources_path: Path, binary_sha: str, license_file: Path) -> str:
    readme = (MAC / "README_MACOS_RU.txt").read_text(encoding="utf-8")
    inner_checks = (
        f"{html_hash}  Plugin Navigator.app/Contents/MacOS/resources.neu (embedded HTML)\n"
        f"{sha256(resources_path)}  resources.neu\n"
        f"{binary_sha}  Contents/MacOS/{EXECUTABLE} (Neutralinojs {MAC_BIN_VERSION})\n"
    )
    licenses = (
        "NEUTRALINOJS — MIT\n"
        "==================\n"
        "https://github.com/neutralinojs/neutralinojs\n\n"
        + license_file.read_text(encoding="utf-8")
        + "\n\nWEBLLM — APACHE LICENSE 2.0\n"
        "===========================\n"
    ).encode("utf-8") + (WIN / "node_modules/@mlc-ai/web-llm/LICENSE").read_bytes()

    top_files = {
        "README_MACOS_RU.txt": readme.encode("utf-8"),
        "CHECKSUMS_SHA256.txt": inner_checks.encode("utf-8"),
        "THIRD_PARTY_LICENSES.txt": licenses,
    }
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in top_files.items():
            write_zip_entry(archive, name, data, 0o644)
        for path in sorted(app.rglob("*")):
            if not path.is_file():
                continue
            relative = path.relative_to(app.parent).as_posix()
            mode = 0o755 if (path.stat().st_mode & stat.S_IXUSR) else 0o644
            write_zip_entry(archive, relative, path.read_bytes(), mode)
    return sha256(resources_path)


def merge_manifest(app_version: str, zip_path: Path,
                   download_url: str, download_page: str) -> dict:
    manifest_path = DIST / "latest.json"
    manifest: dict = {}
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("version") and manifest["version"] != app_version:
        raise SystemExit(
            f"latest.json уже указывает на {manifest['version']}, а сборка {app_version}. "
            "Сначала пересоберите Windows-манифест."
        )
    if not manifest:
        manifest = {
            "schema": "plugin-navigator-update",
            "schemaVersion": 1,
            "version": app_version,
            "released": "2026-10-17",
            "notes": [],
        }
    page = download_page or manifest.get("downloadPage", "")
    existing = manifest.get("macos") or {}
    macos = {
        "app": APP_NAME,
        "executable": f"Contents/MacOS/{EXECUTABLE}",
        "arch": "universal",
        "minOS": MIN_MACOS,
        "format": "app-zip",
        "neutralino": MAC_BIN_VERSION,
        "zip": {
            "name": zip_path.name,
            "size": zip_path.stat().st_size,
            "sha256": sha256(zip_path),
            "url": download_url or (existing.get("zip") or {}).get("url", ""),
        },
        "downloadPage": page,
    }
    # Сохраняем ссылку на старую обёртку-лаунчер, если она уже опубликована.
    if existing.get("launcher"):
        macos["launcher"] = existing["launcher"]
    manifest["macos"] = macos
    if page:
        manifest["downloadPage"] = page
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return manifest


def add_checksums(zip_path: Path, html_hash: str, binary_sha: str,
                  resources_hash: str) -> None:
    checks_path = DIST / "CHECKSUMS_SHA256.txt"
    lines: list[str] = []
    if checks_path.exists():
        lines = [
            line for line in checks_path.read_text(encoding="utf-8").splitlines()
            if zip_path.name not in line
            and "macOS_universal_resources.neu" not in line
            and "# macOS app inside ZIP" not in line
            and not line.startswith("# macOS embedded HTML SHA-256:")
            and not line.startswith("# macOS resources.neu inside ZIP SHA-256:")
            and not line.startswith("# macOS Neutralino")
        ]
    lines.append(f"{sha256(zip_path)}  {zip_path.name}")
    lines.append(f"# macOS app inside ZIP: {APP_NAME} (universal, macOS {MIN_MACOS}+)")
    lines.append(f"# macOS resources.neu inside ZIP SHA-256: {resources_hash}")
    lines.append(f"# macOS Neutralino shell SHA-256: {binary_sha}  {EXECUTABLE} ({MAC_BIN_VERSION})")
    lines.append(f"# macOS embedded HTML SHA-256: {html_hash}")
    checks_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--download-url", default="", help="Ссылка на macOS ZIP")
    parser.add_argument("--download-page", default="", help="Страница загрузки")
    parser.add_argument("--manifest-only", action="store_true",
                        help="Обновить latest.json и CHECKSUMS для готовых файлов")
    parser.add_argument("--skip-checksums", action="store_true")
    args = parser.parse_args()

    app_version = version()
    output_zip = DIST / f"Plugin_Navigator_Full_v{app_version}_macOS_universal.zip"
    html = DIST / f"Plugin_Navigator_Full_v{app_version}.html"
    generic_html = DIST / "Plugin_Navigator_Full.html"
    webllm = WIN / "node_modules/@mlc-ai/web-llm/lib/index.js"
    webllm_license = WIN / "node_modules/@mlc-ai/web-llm/LICENSE"

    check_binary()
    if not html.exists() or not generic_html.exists():
        raise SystemExit("Сначала соберите HTML: python3 build_plugin_navigator.py")
    if html.read_bytes() != generic_html.read_bytes():
        raise SystemExit("Plugin_Navigator_Full.html и версионный HTML различаются")
    if not webllm.exists():
        raise SystemExit("Сначала выполните: cd Plugin_Navigator_Windows_Source && npm ci")
    if not (MAC / "README_MACOS_RU.txt").exists():
        raise SystemExit("Нет Plugin_Navigator_MacOS_Source/README_MACOS_RU.txt")
    if not (MAC / "neutralino.config.json").exists():
        raise SystemExit("Нет Plugin_Navigator_MacOS_Source/neutralino.config.json")

    html_hash = sha256(html)
    binary_sha = sha256(MAC_BIN)
    resources_hash = ""

    if not args.manifest_only:
        with tempfile.TemporaryDirectory(prefix="plugin-navigator-mac-native-") as temp_raw:
            temp = Path(temp_raw)
            resources_neu = build_resources(temp, app_version, html, webllm)
            app = build_app(temp, app_version, resources_neu, MAC / "LICENSE")
            resources_hash = build_zip(output_zip, app, app_version, html_hash, resources_neu,
                                       binary_sha, MAC / "LICENSE")
        print(f"Built {output_zip.name} ({output_zip.stat().st_size} bytes)")

    if not output_zip.exists():
        raise SystemExit("Нет готового macOS ZIP")
    if not resources_hash:
        # Для --manifest-only хеш resources.neu читаем из ZIP.
        with zipfile.ZipFile(output_zip) as archive:
            resources_hash = hashlib.sha256(
                archive.read(f"{APP_NAME}/Contents/MacOS/resources.neu")
            ).hexdigest()

    manifest = merge_manifest(app_version, output_zip,
                              args.download_url, args.download_page)
    if not args.skip_checksums:
        add_checksums(output_zip, html_hash, binary_sha, resources_hash)

    print(json.dumps({
        "status": "PASS",
        "version": app_version,
        "archive": output_zip.name,
        "archiveSize": output_zip.stat().st_size,
        "archiveSha256": manifest["macos"]["zip"]["sha256"],
        "resourcesSha256": resources_hash,
        "zipUrl": manifest["macos"]["zip"]["url"],
        "neutralino": MAC_BIN_VERSION,
        "htmlSha256": html_hash,
        "minOS": MIN_MACOS,
        "arch": "universal",
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
