#!/usr/bin/env python3
"""Create and verify the portable Windows x64 release archive."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent
DIST = ROOT.parent / "current"      # готовые файлы: plugin-navigator/current
VERSIONS = ROOT.parent / "versions"  # архивные версии: plugin-navigator/versions
REPORTS = ROOT.parent / "reports"    # отчёты: plugin-navigator/reports
WIN = ROOT / "Plugin_Navigator_Windows_Source"
RELEASE_DATE = "2026-10-17"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(*args: str | Path) -> None:
    command = [str(arg) for arg in args]
    print("+", " ".join(command), flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def version_tuple(value: str) -> tuple[int, int, int]:
    return tuple(map(int, value.split(".")))  # type: ignore[return-value]


def find_base_zip(current: str) -> Path:
    choices: list[tuple[tuple[int, int, int], Path]] = []
    pattern = re.compile(r"Plugin_Navigator_Full_v(\d+\.\d+\.\d+)_Windows_x64\.zip$")
    for path in [*DIST.glob("Plugin_Navigator_Full_v*_Windows_x64.zip"), *VERSIONS.glob("Plugin_Navigator_Full_v*_Windows_x64.zip")]:
        match = pattern.match(path.name)
        if match and version_tuple(match.group(1)) < version_tuple(current):
            choices.append((version_tuple(match.group(1)), path))
    if not choices:
        raise SystemExit("Не найден предыдущий Windows ZIP. Передайте --base-exe.")
    return max(choices)[1]


UPDATE_NOTES = [
    "28 карточек из вашего списка любимых плагинов: 15 модулей iZotope RX 12 и 13 продуктов Sonible, Soundtheory, oeksound, Leapwing, Kazrog, TUVI Audio и Synchro Arts",
    "RX 12 добавлен отдельными модулями: De-click, De-crackle, De-clip, De-hum, De-ess, De-plosive, De-bleed, Breath Control, Mouth De-click, Voice De-noise, De-reverb, Dialogue Isolate, Music Rebalance, Guitar De-noise и Repair Assistant",
    "Новые карточки: smart:EQ 4, smart:limit, smart:reverb 2, true:balance, Gullfoss, Gullfoss Master, soothe2, spiff, LimitOne, UltraVox 2, True Iron, TUVI Multiband Harmonic Enhancer и VocAlign",
    "Каждая карточка сверена с официальной документацией: назначение, названия ручек, стартовые настройки и место в цепочке",
    "Инструменты (Kontakt 8, Serum 2, Vital, Analog Lab V, EZkeys, SE-CHOIIR, Falcon, UVI Player, Superior Drummer 3) и плеер моделей TONE3000 в навигатор не добавлялись — он про обработку",
    "Итог: 1911 плагинов, 70 семейств, 13 категорий, 33 источника, 114 цепочек, 22 этапа",
]


def make_manifest(version: str, exe_name: str, zip_path: Path, update_url: str, download_page: str) -> dict:
    existing = DIST / "latest.json"
    previous: dict = {}
    if existing.exists():
        try:
            previous = json.loads(existing.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            previous = {}
    if not update_url:
        update_url = ((previous.get("windows") or {}).get("zip") or {}).get("url", "")
    if not download_page:
        download_page = previous.get("downloadPage", "")
    manifest = {
        "schema": "plugin-navigator-update",
        "schemaVersion": 1,
        "version": version,
        "released": RELEASE_DATE,
        "notes": previous.get("notes") if previous.get("version") == version else UPDATE_NOTES,
        "windows": {
            "exe": exe_name,
            "zip": {
                "name": zip_path.name,
                "size": zip_path.stat().st_size,
                "sha256": sha256(zip_path),
                "url": update_url,
            },
        },
        "downloadPage": download_page,
    }
    # build_macos_native.py and build_macos.py add the macos section to the
    # same latest.json. Keep it when the Windows manifest is rebuilt.
    if previous.get("version") == version and previous.get("macos"):
        manifest["macos"] = previous["macos"]
    return manifest


def write_manifest(manifest: dict) -> Path:
    target = DIST / "latest.json"
    target.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Manifest: {target.name} v{manifest['version']} "
          f"{manifest['windows']['zip']['size']} bytes {manifest['windows']['zip']['sha256'][:16]}…")
    return target


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-exe", type=Path, help="Neutralino Windows x64 EXE from a previous release")
    parser.add_argument("--update-url", type=str, default="", help="Direct download URL of the release ZIP for the in-app updater")
    parser.add_argument("--download-page", type=str, default="", help="Human download page shown in the About screen")
    parser.add_argument("--manifest-only", action="store_true",
                        help="Пересобрать latest.json для уже готового Windows ZIP, не трогая EXE")
    args = parser.parse_args()

    data = json.loads((ROOT / "plugin_navigator_database.json").read_text(encoding="utf-8"))
    version = data["version"]
    if args.manifest_only:
        zip_path = DIST / f"Plugin_Navigator_Full_v{version}_Windows_x64.zip"
        if not zip_path.exists():
            raise SystemExit(f"Не найден Windows ZIP: {zip_path.name}")
        write_manifest(make_manifest(version, "Plugin_Navigator_Full.exe", zip_path,
                                     args.update_url, args.download_page))
        return 0
    html = DIST / f"Plugin_Navigator_Full_v{version}.html"
    generic_html = DIST / "Plugin_Navigator_Full.html"
    database = ROOT / "plugin_navigator_database.json"
    guide_html = DIST / "Plugin_Navigator_User_Guide_RU.html"
    guide_source = DIST / "Plugin_Navigator_User_Guide_RU.md"
    ai_report = REPORTS / f"Plugin_Navigator_v{version}_Local_AI_Report.md"
    if not guide_html.exists() or not guide_source.exists():
        raise SystemExit("Сначала выполните: python3 build_user_guide.py")
    if not ai_report.exists():
        raise SystemExit(f"Не найден отчёт локального ИИ: {ai_report.name}")
    config = json.loads((WIN / "neutralino.config.json").read_text(encoding="utf-8"))
    if config["version"] != version:
        raise SystemExit(f"neutralino.config.json={config['version']}, database={version}")
    if html.read_bytes() != generic_html.read_bytes() or html.read_bytes() != (WIN / "resources/index.html").read_bytes():
        raise SystemExit("HTML release copies differ")

    node = shutil.which("node")
    asar = WIN / "node_modules/.bin/asar"
    postject = WIN / "node_modules/.bin/postject"
    webllm_module = WIN / "node_modules/@mlc-ai/web-llm/lib/index.js"
    webllm_license = WIN / "node_modules/@mlc-ai/web-llm/LICENSE"
    ai_worker = WIN / "resources/ai/worker.js"
    if not node or not asar.exists() or not postject.exists() or not webllm_module.exists():
        raise SystemExit("Сначала выполните: cd Plugin_Navigator_Windows_Source && npm ci")
    if not webllm_license.exists() or not ai_worker.exists():
        raise SystemExit("Не найдены локальные ресурсы или лицензия WebLLM")
    icon_png = WIN / "resources" / "icons" / "appIcon.png"
    icon_ico = WIN / "resources" / "icons" / "appIcon.ico"
    if not icon_png.exists() or not icon_ico.exists():
        raise SystemExit("Не найден значок: resources/icons/appIcon.png/.ico (python3 make_app_icon.py)")

    output_zip = DIST / f"Plugin_Navigator_Full_v{version}_Windows_x64.zip"
    # Имя EXE постоянное: от него зависит папка профиля WebView2, а значит и
    # пользовательские данные (заметки, цепочки, кэш локальной модели).
    exe_name = "Plugin_Navigator_Full.exe"
    with tempfile.TemporaryDirectory(prefix="plugin-navigator-win-") as temp_raw:
        temp = Path(temp_raw)
        base_exe = args.base_exe
        if base_exe:
            shutil.copy2(base_exe, temp / "base.exe")
        else:
            base_zip = find_base_zip(version)
            print(f"Base shell: {base_zip.name}")
            with zipfile.ZipFile(base_zip) as archive:
                exe_members = [name for name in archive.namelist() if name.lower().endswith(".exe")]
                if len(exe_members) != 1:
                    raise SystemExit(f"Expected one EXE in {base_zip.name}")
                (temp / "base.exe").write_bytes(archive.read(exe_members[0]))

        # Neutralino expects neutralino.config.json at the ASAR root and the
        # document root below /resources/. Packing index.html alone makes the
        # framework fall back to its default neutralinojs.org page.
        bundle_root = temp / "bundle"
        resources = bundle_root / "resources"
        # Keep the UI and the WebLLM runtime inside the executable. The 1.1 GB
        # Qwen model itself is downloaded once by the user and remains in the
        # WebView2 cache, so normal application updates stay small.
        shutil.copytree(WIN / "resources", resources)
        shutil.copy2(html, resources / "index.html")
        shutil.copy2(webllm_module, resources / "ai/webllm.js")
        shutil.copy2(WIN / "neutralino.config.json", bundle_root / "neutralino.config.json")
        archive_neu = temp / "resources.neu"
        versioned_exe = temp / exe_name
        run(asar, "pack", bundle_root, archive_neu)
        run(node, WIN / "update-version.mjs", temp / "base.exe", versioned_exe, version)
        run(node, WIN / "update-icon.mjs", versioned_exe, versioned_exe, icon_ico)
        run(postject, versioned_exe, "NEUTRALINOJS_RESOURCES_NEU", archive_neu, "--overwrite")
        run(node, WIN / "verify-windows.mjs", versioned_exe, html, version)

        exe_hash = sha256(versioned_exe)
        html_hash = sha256(html)
        readme = f"""Plugin Navigator {version} — portable Windows x64\nПолная автономная версия, без Trial и ключей.\nНужен Microsoft Edge WebView2 Runtime.\nЦифровой подписи нет — SmartScreen может показать предупреждение.\n\nНовое в {version}:
- новый пункт чеклиста «Темп»: BPM до плагинов, запись в сессию;
- калькулятор задержек от темпа (1/4, 1/8, точка, триоль, 1/16);
- тап по доле и сохранение BPM в резервной копии данных;
- 1911 плагинов, 70 семейств, 33 источника, 114 цепочек, 22 этапа.\n\n"""
        inner_checks = f"{exe_hash}  {exe_name}\n{html_hash}  {html.name} (embedded)\n"
        third_party_licenses = (
            "NEUTRALINOJS\n============\n".encode()
            + (WIN / "LICENSE").read_bytes()
            + "\n\nWEBLLM — APACHE LICENSE 2.0\n===========================\n".encode()
            + webllm_license.read_bytes()
        )
        files = {
            exe_name: versioned_exe.read_bytes(),
            "README_RU.txt": readme.encode(),
            "CHECKSUMS_SHA256.txt": inner_checks.encode(),
            "THIRD_PARTY_LICENSES.txt": third_party_licenses,
        }

        with zipfile.ZipFile(output_zip, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
            for name, content in files.items():
                info = zipfile.ZipInfo(name, date_time=(2026, 8, 15, 16, 15, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                archive.writestr(info, content, compresslevel=9)

    write_manifest(make_manifest(version, exe_name, output_zip,
                                 args.update_url, args.download_page))

    old_checks = ""
    if (DIST / "CHECKSUMS_SHA256.txt").exists():
        old_checks = (DIST / "CHECKSUMS_SHA256.txt").read_text(encoding="utf-8")
    mac_lines = [
        line for line in old_checks.splitlines()
        if f"_v{version}_macOS" in line or line.startswith("# macOS")
    ]
    if not any(f"_v{version}_macOS" in line for line in mac_lines):
        mac_lines = []

    checksums = (
        f"{sha256(generic_html)}  {generic_html.name}\n"
        f"{sha256(html)}  {html.name}\n"
        f"{sha256(WIN / 'resources/index.html')}  Plugin_Navigator_Windows_Source/resources/index.html\n"
        f"{sha256(database)}  {database.name}\n"
        f"{sha256(guide_html)}  {guide_html.name}\n"
        f"{sha256(guide_source)}  {guide_source.name}\n"
        f"{sha256(ai_report)}  {ai_report.name}\n"
        f"{sha256(output_zip)}  {output_zip.name}\n"
        f"# EXE inside ZIP SHA-256: {exe_hash}  {exe_name}\n"
    )
    checks_path = DIST / "CHECKSUMS_SHA256.txt"
    checks_path.write_text(checksums, encoding="utf-8")

    download_zip = DIST / f"Plugin_Navigator_v{version}_Download.zip"
    download_files = {
        html.name: html.read_bytes(),
        output_zip.name: output_zip.read_bytes(),
        checks_path.name: checks_path.read_bytes(),
        "README.md": (ROOT.parent / "README.md").read_bytes(),
        guide_html.name: guide_html.read_bytes(),
        guide_source.name: guide_source.read_bytes(),
        ai_report.name: ai_report.read_bytes(),
    }
    with zipfile.ZipFile(download_zip, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, content in download_files.items():
            info = zipfile.ZipInfo(name, date_time=(2026, 8, 15, 16, 30, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, content, compresslevel=9)
    checksums += f"{sha256(download_zip)}  {download_zip.name}\n"
    if mac_lines:
        checksums += "\n".join(mac_lines) + "\n"
    checks_path.write_text(checksums, encoding="utf-8")

    print(f"Built {output_zip.name} ({output_zip.stat().st_size} bytes)")
    print(f"Built {download_zip.name} ({download_zip.stat().st_size} bytes)")
    print(checksums)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
