# Plugin Navigator 3.27.0 — 15 карточек Black Salt Audio

Дата выпуска: 17 октября 2026. База: 3.26.0 (коммит `fd63ecb`). Новый слой: 15 продуктов Black Salt Audio из списка пользователя.

## Что сделано

Добавлены полноценные карточки, а не отчёт о матчинге установщиков. У каждой карточки есть категория и семейство, простое описание, практическая заметка, точная официальная страница продукта, четыре привязки к источникам, карта ручек, четыре рецепта со стартовыми значениями, guide-слой, запись в `plain_language_guide.json` и маркер сложности/статуса/характера. Версия из списка пользователя записана в поле `version` и в `note`.

| Плагин | Версия | Категория | Семейство | Ручек |
|---|---:|---|---|---:|
| BSA Clipper | 1.2.4 | Dynamics | Clippers | 4 |
| BSA Delays | 1.0.12 | Delay | Универсальные и character delays | 7 |
| BSA Drum Bus | 1.0.1 | Channel strips и macros | Drum, kick и snare macros | 8 |
| CR-1 | 1.0.1 | Dynamics | Creative и extreme compression | 4 |
| DSR | 1.0.6 | Cleanup и restoration | De-essers | 4 |
| Escalator | 1.4.2 | Saturation и color | Harmonic enhancers | 4 |
| Low Control | 1.3.2 | Low-end processing | Kick, bass и body processors | 7 |
| Oxygen | 1.3.2 | EQ и tone shaping | Air, presence и high-frequency tone | 6 |
| Reviver | 1.2.2 | Dynamics | Frequency-dependent transient shaping | 7 |
| Silencer | 1.1.4 | Dynamics | Gate и expander | 8 |
| TeloFi | 1.2.3 | Saturation и color | Cassette и lo-fi | 5 |
| Telos - Bass | 1.1.0 | Channel strips и macros | Instrument-specific macros | 9 |
| Telos - Drums | 1.1.2 | Channel strips и macros | Drum, kick и snare macros | 11 |
| Telos - Guitars | 1.1.3 | Channel strips и macros | Instrument-specific macros | 9 |
| Telos - Vocals | 1.1.2 | Channel strips и macros | Vocal chains | 10 |

Итого: **103 Control**, **103 стартовых значения**, **412 рецепта** (четыре рецепта на карточку). Все 15 карточек получили статус «Карта по конкретному продукту».

## Официальные источники

Страницы проверены 17.10.2026 на `blacksaltaudio.com`:

- `https://blacksaltaudio.com/clipper`, `/delays`, `/drum-bus`, `/cr-1`, `/dsr`, `/escalator`;
- `/low-control`, `/oxygen`, `/reviver`, `/silencer`, `/telofi`;
- `/telos-bass`, `/telos-drums`, `/telos-guitars`, `/telos-vocals`.

Названия ручек сверены с описанием интерфейса на продуктовых страницах. Для однокнопочных Escalator и Clipper в карту включены реальные элементы панели (Output, Meter, Bypass), а не выдуманные регуляторы. У Clipper официально описаны Input и порог клиппинга; у Escalator — одна большая ручка Amount и Output.

## Что изменилось в базе

- плагинов, карточек каталога, plain-карточек и маркеров: **1816** (было 1801);
- curated: **637** (было 622), auto: **1179** (без изменений);
- точных официальных product pages: **621** (было 606; +15);
- product-specific Control maps: **390** (было 375; +15);
- plain Controls: **8501** (было 8441; +60 — по четыре ручки на карточку);
- семейств: **168**, источников: **33**, цепочек: **99**, этапов: **22**; `Unknown refs: 0`;
- маркеры: simple **888**, medium **757**, complex **171**; legend **212**, golden **244**, gem **738**, workhorse **622**.

Новых семейств не понадобилось: все 15 карточек встали в существующие пары `(category, family)`, поэтому профили, рекомендации и маршруты не перестраивались.

## Проверка

`build_and_test.py` — **BUILD + ALL TESTS PASS**: 19 Python-тестов и 7 node-тестов.

- новый `test_black_salt_layer.py`: 15 продуктов, 103 Control, 412 рецепта, 103 стартера; проверены id, разработчик, версии, категории, официальные ссылки, plain-слой, маркеры, наличие названий и ссылок в HTML;
- `test_plugin_guides.py`: 1816 плагинов, 637 curated, 621 точная страница, все curated-гайды полные;
- `test_plain_language.py`: 1816 карточек, 8501 Control, нет выдуманных ручек;
- `test_black_rooster_layer.py`: слой 3.26.0 не сломан — 27 продуктов, 155 Control, 604 рецепта;
- `test_deterministic_build.py`: повторная сборка даёт тот же SHA-256;
- node-тесты: каталог 1816, 22 этапа, поиск, пикер, гайды, каналы обновлений.

## Артефакты

Папка Google Drive: `11FllQwc3M00ksFHRyhzxGP4dIPwxiLPR` (`v2.7.7` → `v3.27.0`). Внутри — HTML, база, guide HTML/MD, Windows x64, Download ZIP, macOS universal, macOS launcher, этот отчёт, `CHECKSUMS_SHA256.txt` и `latest.json`. Контрольные суммы проверяются командой `sha256sum -c CHECKSUMS_SHA256.txt` из папки `current/`.

## Откат

Предыдущая версия 3.26.0 — коммит `fd63ecb` и папка Drive `1DpldjqgTcF7iendAoewZbkTQQgP_nZqS`. Линия 3.26.0 и более ранние папки не изменяются.
