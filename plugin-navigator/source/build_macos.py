#!/usr/bin/env python3
"""Сборка macOS-версии Plugin Navigator.

В песочнице нет macOS SDK и подписанного Neutralino-бинарника, поэтому
macOS-сборка делается как настоящий .app-бандл с лаунчером на bash и
локальным HTTP-сервером на системном Perl.  Внутри — тот же автономный
HTML 3.25.1, что и в Windows-сборке; сервер даёт странице устойчивый
http://127.0.0.1:PORT origin, чтобы localStorage сохранял данные.

Результат:
  current/Plugin_Navigator_Full_v{version}_macOS_launcher.zip
  current/latest.json  (секция macos.launcher)
  current/CHECKSUMS_SHA256.txt (строки macOS)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import plistlib
import shutil
import stat
import struct
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT.parent / "current"
WIN = ROOT / "Plugin_Navigator_Windows_Source"
MAC_SRC = ROOT / "macos_app"

APP_NAME = "Plugin Navigator.app"
EXECUTABLE = "PluginNavigator"
BUNDLE_ID = "app.pluginnavigator.full"
MIN_MACOS = "11.0"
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


def make_icns(destination: Path, icons: Path) -> None:
    """Собрать .icns из готовых PNG, не требуя macOS-утилиты iconutil."""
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
        "LSUIElement": True,
        "NSHighResolutionCapable": True,
        "NSHumanReadableCopyright": "Plugin Navigator. Справочник и конструктор цепочек аудиоплагинов.",
    }
    with destination.open("wb") as handle:
        plistlib.dump(info, handle, fmt=plistlib.FMT_XML, sort_keys=False)


def write_zip_entry(archive: zipfile.ZipFile, name: str, data: bytes, mode: int) -> None:
    info = zipfile.ZipInfo(name, date_time=ZIP_DATE)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = (stat.S_IFREG | mode) << 16
    info.create_system = 3  # Unix, чтобы распаковщик сохранил права на запуск
    archive.writestr(info, data, compresslevel=9)


def build_app(temp: Path, app_version: str, html: Path, webllm: Path) -> Path:
    app = temp / APP_NAME
    contents = app / "Contents"
    macos = contents / "MacOS"
    resources = contents / "Resources"
    macos.mkdir(parents=True)
    resources.mkdir(parents=True)

    launcher = macos / EXECUTABLE
    shutil.copy2(MAC_SRC / "launcher.sh", launcher)
    launcher.chmod(0o755)

    # Копируем все ресурсы Windows-сборки (иконки, AI worker), затем кладём
    # актуальный HTML и WebLLM runtime.
    shutil.copytree(WIN / "resources", resources, dirs_exist_ok=True)
    shutil.copy2(html, resources / "index.html")
    shutil.copy2(webllm, resources / "ai/webllm.js")
    shutil.copy2(MAC_SRC / "server.pl", resources / "server.pl")
    (resources / "server.pl").chmod(0o755)
    shutil.copy2(MAC_SRC / "README_MACOS_RU.txt", resources / "README_MACOS_RU.txt")

    make_icns(resources / "appIcon.icns", WIN / "resources" / "icons")
    make_info_plist(contents / "Info.plist", app_version)
    (contents / "PkgInfo").write_bytes(b"APPL????")

    return app


def build_zip(output: Path, app: Path, app_version: str, html: Path, webllm: Path,
              license_file: Path, release_html_hash: str, webllm_hash: str) -> None:
    readme = (MAC_SRC / "README_MACOS_RU.txt").read_text(encoding="utf-8")
    inner_checks = (
        f"{release_html_hash}  Plugin Navigator.app/Contents/Resources/index.html (embedded)\n"
        f"{webllm_hash}  ai/webllm.js (embedded)\n"
        "# macOS app launcher: bash + system Perl, no native Neutralino binary\n"
    )
    licenses = (
        "PLUGIN NAVIGATOR — macOS launcher\n"
        "=================================\n"
        "The launcher is a bash/Perl wrapper around the self-contained HTML build.\n"
        "It uses the Perl interpreter that ships with macOS; Perl is not redistributed.\n\n"
        "WEBLLM — APACHE LICENSE 2.0\n"
        "===========================\n"
    ).encode("utf-8") + license_file.read_bytes()

    top_files = {
        "README_MACOS_RU.txt": readme.encode("utf-8"),
        "CHECKSUMS_SHA256.txt": inner_checks.encode("utf-8"),
        "THIRD_PARTY_LICENSES.txt": licenses,
        "Start_Plugin_Navigator.command": (MAC_SRC / "Start_Plugin_Navigator.command").read_bytes(),
        "Stop_Plugin_Navigator.command": (MAC_SRC / "Stop_Plugin_Navigator.command").read_bytes(),
    }

    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in top_files.items():
            mode = 0o755 if name.endswith(".command") else 0o644
            write_zip_entry(archive, name, data, mode)

        for path in sorted(app.rglob("*")):
            if not path.is_file():
                continue
            relative = path.relative_to(app.parent).as_posix()
            mode = 0o755 if (path.stat().st_mode & stat.S_IXUSR) else 0o644
            write_zip_entry(archive, relative, path.read_bytes(), mode)


def merge_manifest(app_version: str, zip_path: Path, download_url: str, download_page: str) -> dict:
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
    existing_macos = manifest.get("macos") or {}
    existing_launcher = existing_macos.get("launcher") or {}
    existing_macos["launcher"] = {
        "app": APP_NAME,
        "executable": f"Contents/MacOS/{EXECUTABLE}",
        "arch": "universal",
        "minOS": MIN_MACOS,
        "format": "app-zip-launcher",
        "zip": {
            "name": zip_path.name,
            "size": zip_path.stat().st_size,
            "sha256": sha256(zip_path),
            "url": download_url or (existing_launcher.get("zip") or {}).get("url", ""),
        },
        "downloadPage": page,
    }
    manifest["macos"] = existing_macos
    if page:
        manifest["downloadPage"] = page
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return manifest


def add_checksums(zip_path: Path, release_html_hash: str, app_version: str) -> None:
    checks_path = DIST / "CHECKSUMS_SHA256.txt"
    lines: list[str] = []
    if checks_path.exists():
        lines = [
            line for line in checks_path.read_text(encoding="utf-8").splitlines()
            if zip_path.name not in line
            and "macOS app inside ZIP" not in line
            and "macOS legacy launcher" not in line
            and not line.startswith("# macOS embedded HTML SHA-256:")
            and not line.startswith("# macOS resources.neu inside ZIP SHA-256:")
            and not line.startswith("# macOS Neutralino")
        ]
    lines.append("# macOS legacy launcher ZIP (browser wrapper, fallback only)")
    lines.append(f"{sha256(zip_path)}  {zip_path.name}")
    checks_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--download-url", default="", help="Прямая ссылка на macOS ZIP на Google Drive")
    parser.add_argument("--download-page", default="", help="Страница загрузки релиза")
    parser.add_argument("--manifest-only", action="store_true",
                        help="Обновить latest.json и контрольные суммы для готового ZIP")
    parser.add_argument("--skip-checksums", action="store_true",
                        help="Не трогать current/CHECKSUMS_SHA256.txt")
    args = parser.parse_args()

    app_version = version()
    output_zip = DIST / f"Plugin_Navigator_Full_v{app_version}_macOS_launcher.zip"
    html = DIST / f"Plugin_Navigator_Full_v{app_version}.html"
    generic_html = DIST / "Plugin_Navigator_Full.html"
    webllm = WIN / "node_modules/@mlc-ai/web-llm/lib/index.js"
    webllm_license = WIN / "node_modules/@mlc-ai/web-llm/LICENSE"

    if not html.exists() or not generic_html.exists():
        raise SystemExit("Сначала соберите HTML: python3 build_plugin_navigator.py")
    if html.read_bytes() != generic_html.read_bytes():
        raise SystemExit("Plugin_Navigator_Full.html и версионный HTML различаются")
    if not webllm.exists() or not webllm_license.exists():
        raise SystemExit("Сначала выполните: cd Plugin_Navigator_Windows_Source && npm ci")
    for template in ("launcher.sh", "server.pl", "README_MACOS_RU.txt",
                     "Start_Plugin_Navigator.command", "Stop_Plugin_Navigator.command"):
        if not (MAC_SRC / template).exists():
            raise SystemExit(f"Не найден шаблон macos_app/{template}")

    html_hash = sha256(html)
    webllm_hash = sha256(webllm)

    if not args.manifest_only:
        with tempfile.TemporaryDirectory(prefix="plugin-navigator-mac-") as temp_raw:
            temp = Path(temp_raw)
            app = build_app(temp, app_version, html, webllm)
            build_zip(output_zip, app, app_version, html, webllm, webllm_license,
                      html_hash, webllm_hash)
        print(f"Built {output_zip.name} ({output_zip.stat().st_size} bytes)")

    if not output_zip.exists():
        raise SystemExit(f"Нет готового ZIP: {output_zip.name}")

    manifest = merge_manifest(app_version, output_zip, args.download_url, args.download_page)
    if not args.skip_checksums:
        add_checksums(output_zip, html_hash, app_version)

    macos = manifest["macos"]["launcher"]
    print(json.dumps({
        "status": "PASS",
        "version": app_version,
        "archive": output_zip.name,
        "size": output_zip.stat().st_size,
        "sha256": macos["zip"]["sha256"],
        "url": macos["zip"]["url"],
        "htmlSha256": html_hash,
        "minOS": MIN_MACOS,
        "arch": macos["arch"],
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
