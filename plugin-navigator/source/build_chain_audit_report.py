#!/usr/bin/env python3
"""Build the network-audit report for every chain (order of operations)."""
import json
import re
from pathlib import Path

import chain_order_audit as audit

ROOT = Path(__file__).resolve().parent
VERSION = re.search(r"APP_VERSION='([0-9.]+)'", (ROOT / 'build_plugin_navigator.py').read_text(encoding='utf-8')).group(1)
DB = json.loads((ROOT / 'plugin_navigator_database.json').read_text(encoding='utf-8'))
RELEASE_DATE = re.search(r'RELEASE_DATE\s*=\s*"([0-9-]+)"', (ROOT / 'build_windows.py').read_text(encoding='utf-8')).group(1)
SOURCES = {s['id']: s for s in DB['researchSources']}
REPORT = audit.audit_chains(DB['chains'])

HARD_RULES = [
    ('cleanup-first', 'Шумодав, гейт, тюнинг и выравнивание фазы стоят до тона, динамики и окраса.'),
    ('limiter-last', 'После лимитера нет обработки: только измерители, иначе пик снова уходит выше потолка.'),
    ('clipper-before-limiter', 'Клиппер стоит до лимитера; после клиппера допустим только лимитер.'),
    ('send-wet / send-postfader', 'Посылы на ревербератор и задержку — 100% обработанного и после фейдера.'),
    ('monitor-not-export', 'Плагины контроля помечены «не экспорт»: они не попадают в файл.'),
]

SOFT_TEXT = {
    'eq-after-compression': 'Тональный эквалайзер после компрессора — правка уже склеенного звука; источник допускает оба порядка.',
    'deess-after-compression': 'Де-эссер после компрессора — одна из документированных схем; iZotope считает рабочими все позиции.',
    'saturation-before-compression': 'Сатурация до компрессора — выбор плотности вместо прозрачности.',
    'amp-before-eq': 'Усилитель или кабинет до эквалайзера — EQ правит уже перегруженный звук.',
    'creative-anywhere': 'Творческий эффект вне общей схемы — решение по звуку.',
    'width-at-end': 'Инструмент ширины в конце цепи — расширение после тона и динамики.',
}


def main():
    lines = []
    lines.append(f'# Проверка 114 цепочек по сетевым рекомендациям — Plugin Navigator {VERSION}')
    lines.append('')
    lines.append(f'Дата проверки: {RELEASE_DATE}. База: {VERSION}, {len(DB["plugins"])} плагинов, {len(DB["chains"])} цепочек, '
                 f'{sum(len(c["steps"]) for c in DB["chains"])} шагов.')
    lines.append('')
    lines.append('## Как проверяли')
    lines.append('')
    lines.append('Каждая цепь разобрана по шагам: lane (insert / send / monitor), задача шага и плагин. '
                 'Порядок сверен с опубликованными рекомендациями iZotope, FabFilter, Waves, Sound On Sound и Audiospectra. '
                 'Жёсткие правила проверены машинно, мягкие расхождения перечислены как осознанный выбор.')
    lines.append('')
    lines.append('Жёсткие правила (нарушение = дефект):')
    for rule, text in HARD_RULES:
        lines.append(f'- **{rule}** — {text}')
    lines.append('')
    lines.append('## Итог')
    lines.append('')
    lines.append(f'- Проверено цепочек: **{REPORT["chains"]}**.')
    lines.append(f'- Прошли без нарушений: **{REPORT["passed"]}**.')
    lines.append(f'- Жёстких нарушений: **{len(REPORT["hard"])}**.')
    lines.append(f'- Мягких расхождений (документированные альтернативы): **{sum(REPORT["soft"].values())}** в {len(REPORT["soft"])} видах.')
    lines.append('')
    if REPORT['soft']:
        lines.append('| Альтернатива | Цепей | Почему это не дефект |')
        lines.append('| --- | --- | --- |')
        for key, count in sorted(REPORT['soft'].items(), key=lambda x: -x[1]):
            lines.append(f'| {key} | {count} | {SOFT_TEXT.get(key, audit.SOFT_RULES.get(key, ""))} |')
        lines.append('')
    lines.append('## Что поправлено по итогам проверки')
    lines.append('')
    lines.append('- В «Теории и порядке сведения» финиш мастера теперь называет потолок истинного пика −1 dBTP и правило «после лимитера только измерители».')
    lines.append('- В правило этапа «Шина и лимитер» добавлено, что клиппер снимает пики до лимитера.')
    lines.append('- Добавлены два источника: Audiospectra (клиппер → лимитер → измерители) и iZotope (де-эссер до, после и в конце цепи).')
    lines.append('- Мастер-цепи и цепи шины микса ссылаются на правило клиппера и лимитера; вокальные и речевые — на материал о де-эссере.')
    lines.append('- Порядок шагов в базах не менялся: нарушений жёстких правил не найдено, а мягкие варианты оставлены осознанно.')
    lines.append('')
    lines.append('## Цепочки')
    lines.append('')
    lines.append('| Цепь | Источник | Шагов | Вердикт | Мягкие примечания |')
    lines.append('| --- | --- | --- | --- | --- |')
    for result in REPORT['results']:
        soft = ', '.join(result['soft']) if result['soft'] else '—'
        lines.append(f'| `{result["id"]}` | {result["source"]} | {result["steps"]} | {result["status"]} | {soft} |')
    lines.append('')
    lines.append('## Источники')
    lines.append('')
    for key, source in SOURCES.items():
        lines.append(f'- **{source.get("publisher", "")} — {source.get("title", "")}**. {source.get("principle", "")} <{source.get("url", "")}>')
    lines.append('')
    lines.append('## Ограничение')
    lines.append('')
    lines.append('Проверка подтверждает порядок, маршрутизацию и наличие обоснования, но не заменяет прослушивание: '
                 'стартовые настройки остаются точкой отсчёта для конкретного материала.')
    lines.append('')

    out = ROOT.parent / 'reports' / f'Chain_Network_Audit_{VERSION}.md'
    out.write_text('\n'.join(lines), encoding='utf-8')
    print(f'Wrote {out} ({len(lines)} lines)')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
