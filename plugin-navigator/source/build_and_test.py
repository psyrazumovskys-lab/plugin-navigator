#!/usr/bin/env python3
"""Build Plugin Navigator and run the complete reproducible audit suite."""

from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def run(*command: str, cwd: Path = ROOT) -> None:
    print("+", " ".join(command), flush=True)
    subprocess.run(command, cwd=cwd, check=True)


def main() -> int:
    run(sys.executable, "build_user_guide.py")
    run(sys.executable, "build_plugin_navigator.py")
    for test in (
        "test_user_guide.py",
        "test_design_audit.py",
        "test_chain_research_audit.py",
        "test_chain_order_audit.py",
        "test_chain_skeletons.py",
        "test_stage_split.py", "test_picker_coverage.py", "test_builder_layout.py",
        "test_plugin_guides.py",
        "test_acoustica_layer.py",
        "test_audiopunks_layer.py",
        "test_zynaptiq_styx_layer.py",
        "test_mmedia_layer.py",
        "test_bluecat_layer.py",
        "test_vendor_expansion_layer.py",
        "test_black_rooster_layer.py",
        "test_black_salt_layer.py",
        "test_new_effects_layer.py",
        "test_installed_2026_layer.py",
        "test_favorites_layer.py",
        "test_mix_order_layer.py",
        "test_plain_language.py",
        "test_language_clarity.py",
        "test_local_ai.py",
        "test_deterministic_build.py",
        "test_update_manifest.py",
        "test_session_tempo.py",
    ):
        run(sys.executable, test)

    npm = shutil.which("npm")
    node_modules = ROOT / "test-runtime" / "node_modules"
    if not npm:
        raise SystemExit("Node.js/npm не найден: UI-тест не может быть запущен.")
    if not node_modules.exists():
        raise SystemExit("Сначала выполните: cd test-runtime && npm ci")
    run(npm, "test", cwd=ROOT / "test-runtime")
    print("\nPlugin Navigator: BUILD + ALL TESTS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
