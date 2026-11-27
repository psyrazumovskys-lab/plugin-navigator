#!/usr/bin/env python3
"""BPM / tempo checklist item and delay-time helper (3.29.0).

Guards the answer to "где выставить темп?": the session checklist must contain a
base item about BPM, it must carry the tap-tempo + note-length calculator, and the
value must be stored, exported and restored with user data.
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
HTML = ROOT / "Plugin_Navigator_Full.html"


def main() -> int:
    html = HTML.read_text(encoding="utf-8")

    # 1. Base checklist item exists, right after "Сессия собрана".
    tempo = re.search(r"\{id:'tempo',kind:'base',short:'Темп',title:'([^']+)'", html)
    assert tempo, "нет базового пункта чеклиста про темп"
    assert "Темп песни" in tempo.group(1), tempo.group(1)
    assert html.index("{id:'setup'") < html.index("{id:'tempo'") < html.index("{id:'song'"), "темп должен идти после сборки сессии"

    # 2. Item explains why, how and what to listen for.
    for phrase in (
        "BPM — это не только метроном",
        "120 — значение по умолчанию в DAW",
        "Half-time — это тот же темп",
    ):
        assert phrase in html, phrase
    for field in ("why:", "lesson:", "blocks:", "listen:", "mistake:", "skipWhen:", "ready:"):
        assert field in html[html.index("{id:'tempo'"):html.index("{id:'song'")], field

    # 3. Calculator UI: input, tap, reset, six note divisions.
    for marker in (
        'id="bpmInput"',
        'id="bpmTap"',
        'id="bpmClear"',
        "data-bpm-cell",
        "Тап по доле",
        "Pre-delay реверба",
        "Half-time",
    ):
        assert html.count(marker) >= 1, marker
    assert html.count('data-bpm-cell="${mult}"') == 2, "таблица должна рисоваться в обеих копиях скрипта"
    for mult in ("1.5", "0.5", "0.75", "1/3", "0.25"):
        assert f"['" in html and mult in html, mult
    assert "60000/bpm*mult" in html, "формула мс от BPM"

    # 4. Persisted, exported and restored with the rest of user data.
    assert "pn-session-bpm" in html, "BPM не сохраняется в localStorage"
    assert "sessionBpm:state.sessionBpm" in html, "BPM не попадает в экспорт данных"
    assert "'sessionBpm'" in html, "BPM не входит в список восстанавливаемых полей"
    assert "sessionBpm:clampBpm(Number(safeStore.get('pn-session-bpm',0)))" in html, "BPM не читается при старте"

    # 5. The checklist intro tells the new order and the card is styled.
    assert "собрать → темп → послушать" in html, "порядок чеклиста не обновлён"
    assert ".bpm-tool{" in html, "нет стилей таблицы BPM"

    # 6. Markdown report keeps the answer for the user.
    report = ROOT.parent / "reports" / "BPM_Tempo_Checklist_3.29.0.md"
    assert report.exists(), "нет отчёта о добавленном пункте"
    assert "BPM" in report.read_text(encoding="utf-8")

    print("SESSION TEMPO TEST PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
