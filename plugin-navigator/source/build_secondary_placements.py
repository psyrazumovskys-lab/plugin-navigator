#!/usr/bin/env python3
"""Собирает secondary_placements.json — категории, где плагин тоже уместен.

Правило: смежная категория добавляется только если в коротком поле `kind`
явно названа функция (компрессия, EQ, сатурация, M/S, метр, чистка),
а не просто упомянуто слово. Исключения — ниже, они проверены руками.
Файл пересобирается при каждом билде и попадает в БД как поле `also`.
"""
import json
import re
from pathlib import Path

SRC = Path(__file__).with_name('plugin_navigator_database.json')
OUT = Path(__file__).with_name('secondary_placements.json')

RULES = [
    ('Dynamics', r'компресс|лимитер|\bгейт|экспандер|transient (?:shap|design)|шейпер транзиент'),
    ('EQ и tone shaping', r'\beq\b|эквалайзер'),
    ('Saturation и color', r'сатурац|дисторшн|overdrive|fuzz|лент\b|tape|лампов|tube|преамп|preamp|хармоник|harmonic|драйв'),
    ('Modulation и stereo', r'mid/side|\bm/s\b|\bimager|widener|chorus|хорус|флэнджер|flanger|фейзер|phaser|модуляц|ротацион|doppler'),
    ('Metering и utility', r'анализатор|analyzer|\bметр|meter|loudness|спектро'),
    ('Cleanup и restoration', r'де-эсс|de-ess|реставрац|восстановлен|restoration|шумоподав|noise reduc|declick|denois'),
]

WHY = {
    'Dynamics': 'умеет компрессию и лимитирование',
    'EQ и tone shaping': 'умеет эквалайзер и работу с тоном',
    'Saturation и color': 'даёт насыщение и окраску',
    'Modulation и stereo': 'работает с mid/side и шириной',
    'Metering и utility': 'есть измеритель и анализ',
    'Cleanup и restoration': 'умеет чистку и восстановление',
}

# Ручные дополнения: продукты, у которых в kind не названы функции,
# хотя они их умеют. Проверено по описанию продукта.
MANUAL = {
    'Ozone 12 suite': ['Dynamics', 'EQ и tone shaping'],
    'bx_masterdesk / Classic': ['Dynamics', 'EQ и tone shaping'],
    'bx_masterdesk': ['Dynamics', 'EQ и tone shaping'],
    'bx_masterdesk Pro': ['Dynamics', 'EQ и tone shaping'],
    'Abbey Road TG Mastering Chain': ['Dynamics', 'EQ и tone shaping'],
    'Maserati VX1': ['EQ и tone shaping'],
    'FabFilter Pro-Q 4': ['Dynamics'],
}

# Исключения: правило срабатывает по слову, но функция не та.
SKIP = {
    # Гитарные усилители: «сатурация» — это характер усилка, а не отдельный инструмент окраски.
    ('Guitar и bass rigs', 'Saturation и color'),
    # Анализаторы не являются эквалайзерами.
    ('Metering и utility', 'EQ и tone shaping'),
    # Реверб с фильтром/преампом — это реверб, а не EQ и не сатуратор.
    ('Reverb', 'EQ и tone shaping'),
    ('Reverb', 'Saturation и color'),
}
NAME_SKIP = [
    # У де-эссеров в kind стоит общий шаблон «Компрессор / лимитер / гейт».
    ('Dynamics', re.compile(r'de-?ess|sibilance|rdeess', re.I)),
    # Ошибочный kind: это клиппер и плотность, а не восстановление.
    ('Cleanup и restoration', re.compile(r'^Neutron 5 (Clipper|Density)$', re.I)),
]
# Гитарные усилители: встроенные компрессор/гейт — не повод попадать в «Динамику»;
# педальные компрессоры (Suhr Koji Comp) — повод.
KIND_SKIP = {
    ('Guitar и bass rigs', 'Dynamics'): re.compile(r'^компрессор\s*/\s*лимитер\s*/\s*гейт$', re.I),
}


def build():
    db = json.loads(SRC.read_text(encoding='utf-8'))
    categories = {f['category'] for f in db['families']}
    placements = {}
    for p in db['plugins']:
        kind = (p.get('kind') or '').lower()
        primary = p['category']
        got, seen = [], set()
        for cat, pattern in RULES:
            if cat == primary or cat in seen:
                continue
            if (primary, cat) in SKIP:
                continue
            if any(c == cat and rx.search(p['name']) for c, rx in NAME_SKIP):
                continue
            if (primary, cat) in KIND_SKIP and KIND_SKIP[(primary, cat)].search((p.get('kind') or '').strip()):
                continue
            if re.search(pattern, kind):
                got.append({'category': cat, 'why': WHY[cat], 'src': 'rule'})
                seen.add(cat)
        for cat in MANUAL.get(p['name'], []):
            if cat != primary and cat not in seen:
                got.append({'category': cat, 'why': WHY[cat], 'src': 'manual'})
                seen.add(cat)
        if got:
            placements[p['name']] = got[:3]

    bad = {n: [x['category'] for x in v if x['category'] not in categories] for n, v in placements.items()}
    bad = {n: v for n, v in bad.items() if v}
    assert not bad, f'неизвестные категории: {bad}'
    missing = [n for n in MANUAL if n not in {p['name'] for p in db['plugins']}]
    assert not missing, f'ручные дополнения ссылаются на отсутствующие плагины: {missing}'

    data = {
        'version': 1,
        'generated': db.get('generated'),
        'note': 'Категории, где плагин тоже уместен. Показываются отдельным блоком «Также подходит».',
        'placements': dict(sorted(placements.items(), key=lambda kv: kv[0].casefold())),
    }
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    from collections import Counter
    c = Counter(x['category'] for v in placements.values() for x in v)
    print(f'secondary placements: {len(placements)} плагинов, {sum(c.values())} связей')
    for cat, n in c.most_common():
        print(f'  {cat}: {n}')


if __name__ == '__main__':
    build()
