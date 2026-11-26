# Plugin Navigator 3.28.0 — отчёт выпуска

Дата: 17 октября 2026.

## Что сделано

- Добавлены 43 установленных эффекта, которых не было в 3.27.1. Инструменты и плагины Cockos/Reaper (`Rea*`, `JS:`) исключены.
- Каталог: 1859 карточек, 680 curated, 1179 auto, 168 семейств, 33 источника.
- У всех 106 цепочек появился блок `mixOrder`; добавлен отдельный раздел «Порядок сведения»: 8 правил, 6 шагов подготовки, 4 стратегии, 8 этапов, 8 исключений, 7 шагов мастера, 8 ошибок и шпаргалка.
- Добавлены 7 цепочек: multi-tap delay, vocal pitch/formant, Pultec/passive EQ, console/preamp, monitoring/translation, drum-bus macro, bus/mastering finisher.
- Старые цепочки обновлены: Pro-Q 3 → Pro-Q 4 (48), Newfangled Saturate → KClip 3 (16), встроены Magic Buss, Vanguard, Manta, Warm Repeats, Vast, Volume Dealer, Speaker Breaker и Velvet Crush.
- 227 новых Controls, 198 стартовых значений, 43 plain-карточки, 43 маркера.
- 664 точные официальные страницы продуктов, 433 карты конкретного продукта.

## Проверка

`cd plugin-navigator/source && PYTHONPATH=/tmp/pylibs python3 build_and_test.py`

Результат: `BUILD + ALL TESTS PASS`. 21 Python-тест и 7 node-тестов, включая `test_new_effects_layer.py` и `test_mix_order_layer.py`.

## Ограничения

- Архивы Windows/macOS, `latest.json` и `CHECKSUMS_SHA256.txt` не пересобирались: это отдельный шаг выпуска.
- Старые папки выпусков не изменялись.
