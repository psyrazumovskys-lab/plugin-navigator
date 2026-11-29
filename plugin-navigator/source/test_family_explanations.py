"""Аудит пояснений к фильтрам: 13 категорий и 70 смысловых семейств.

Пояснение отвечает на четыре вопроса: что это, зачем, что услышишь,
чем отличается от соседей. Полки производителей пояснений не получают —
для них в интерфейсе отдельная честная подпись.
"""
import json
from pathlib import Path

SRC = Path(__file__).resolve().parent
DB = json.loads((SRC / 'plugin_navigator_database.json').read_text(encoding='utf-8'))
EX = json.loads((SRC / 'family_explanations_ru.json').read_text(encoding='utf-8'))
FIELDS = ('what', 'why', 'hear', 'diff')

semantic = {f['key']: f for f in DB['families'] if ' — ' not in f['name']}
categories = {f['category'] for f in DB['families']}

# 1. Полнота: все смысловые семейства и все категории, без полок и лишних ключей.
assert len(EX['families']) == 70, len(EX['families'])
assert set(EX['families']) == set(semantic), sorted(set(EX['families']) ^ set(semantic))[:5]
assert len(EX['categories']) == 13, len(EX['categories'])
assert set(EX['categories']) == categories, set(EX['categories']) ^ categories
assert not [k for k in EX['families'] if ' — ' in k], 'у полки производителя не должно быть пояснения'

# 2. Все четыре блока заполнены и достаточно содержательны.
for key, item in list(EX['families'].items()) + list(EX['categories'].items()):
    for field in FIELDS:
        text = item.get(field, '')
        assert text and len(text) >= 30, (key, field, len(text))
        assert not text.lower().startswith(('todo', 'tbd')), (key, field)

# 3. БД отдаёт те же тексты, что файл.
assert DB['familyPlain'] == EX['families']
assert DB['categoryPlain'] == EX['categories']

# 4. Тон и содержание на примере opto: объяснён оптический элемент и сравнение с FET/VCA.
opto = DB['familyPlain']['Dynamics||Opto-компрессоры']
assert 'оптическ' in opto['what'].lower()
assert 'fet' in opto['diff'].lower() and 'vca' in opto['diff'].lower()
assert 'вокал' in opto['why'].lower()

# 5. Полки не объясняются как тип: в тексте категорий нет названий вендоров.
for cat, item in EX['categories'].items():
    joined = ' '.join(item[f] for f in FIELDS).lower()
    assert 'waves' not in joined and 'plugin alliance' not in joined, cat

# 6. Интерфейс: панель, четыре блока и честная подпись полки.
html = (SRC.parent / 'current' / 'Plugin_Navigator_Full.html').read_text(encoding='utf-8')
for token in ('function explainHTML', 'Что это.', 'Зачем.', 'Что услышишь.', 'Чем отличается.',
              'полка производителя', 'Не тип обработки'):
    assert token in html, token
assert 'explainPanelHTML' in html and 'familyPlain' in html and 'categoryPlain' in html
print(f'family explanations OK: {len(EX["families"])} семейств, {len(EX["categories"])} категорий')
