# Plugin Navigator 3.25.0 — отчёт о выпуске

Дата: 17 октября 2026  
Предыдущая версия: 3.24.0 (коммит `d1b0f99`, Google Drive `13dU75t0THCstefgUC0PxZCDto7EhfzpH`)

## Задача

Закрыть следующие пробелы после сверки установленного списка: добавить
Kilohearts и Analog Obsession, не переписывая и не удаляя существующие
карточки. Инструменты и плагины REAPER в этот выпуск не входят — только
эффекты, которые пользователь установил и которыми пользуется.

По списку `All_Installed_Plugins-3.txt` это **125 продуктов**:
44 Kilohearts (6 премиальных и 38 снапинов `kHs`) и 81 Analog Obsession.
В базе до выпуска не было ни одного из них.

## Что добавлено

### Kilohearts — 44 карточки

- **Премиальные:** Carve EQ, Disperser, Faturator, Multipass, Slice EQ,
  Snap Heap.
- **Снапины `kHs`:** 3-Band EQ, Bitcrush, Channel Mixer, Chorus, Clipper,
  Comb Filter, Compactor, Compressor, Convolver, Delay, Distortion,
  Dual Delay, Dynamics, Ensemble, Filter, Filter Table, Flanger, Formant
  Filter, Frequency Shifter, Gain, Gate, Haas, Ladder Filter, Limiter,
  Nonlinear Filter, Phase Distortion, Phaser, Pitch Shifter, Resonator,
  Reverb, Reverser, Ring Mod, Shaper, Shaper Table, Stereo, Tape Stop,
  Trance Gate, Transient Shaper.

Снапины описаны и как самостоятельные эффекты, и как модули внутри Phase
Plant, Multipass и Snap Heap. Цены, скидки и подписка в карточки не
переносились.

### Analog Obsession — 81 карточка

- **Преампы и канальные стрипы:** AHEAD, AMPER, ATONE, BritChannel,
  BritPre, CHANNEV, KONSOL, MPReq, MythPre, PREDD, PreBOX, SPre, STEQ,
  TUBA, TuPRE.
- **EQ:** BLENDEQ, BXQ, COMBOX, FIVER, Frank, FrankCS, G395a, GrapHack,
  Harqules, HLQSE, MASBAX, MAXBAX, MERICA, NEQME, OAQ, POORTEC, Rare,
  RareSE, SSQ, TILTA, TREQ, UREQ.
- **Динамика:** ATTRACTOR, Britpressor, BUSTER, BUSTERse, COMPER, dBComp,
  DrGate, DYNASAUR, EDComp, FetCB, FETish, FetSnap, Kolin, KolinMB, LALA,
  LOADES, OSS, ReLife, SPECOMP, TRAX, VariMoon, YALA.
- **Сатурация и педали:** Distox, DoDoD, FetDrive, GUNNER, LOADED,
  MoMa, OverDiver, PEDALz, PigPie, REALIZER, TRANSATURE, Zupaa.
- **Пространство и низ:** LOVEND, Room041, SweetDrums, SweetVox.
- **Гитарные усилители и кабинеты:** BlackShow, BlackVibe, JAMP, KABIN.

## Глубина карточек

У всех 125 новых карточек есть:

- официальная страница продукта, manual-хаб и дата проверки;
- описание, «почему выбрать», кому подходит и кому не подходит;
- место в цепочке и routing;
- маркеры сложности, статуса и характера;
- слой «простым языком»: what / why / hear / diff и четыре главные ручки;
- карта конкретного продукта, а не модель семейства;
- четыре стартовые настройки с названиями ручек;
- четыре use-тега из существующей таксономии 33 источников;
- ссылки на официальные источники.

Итого по слою: **761 контрол**, **500 стартовых значений**,
**500 plain-контролов** и **500 use-тегов**. Все 125 карточек получили
статус «Карта по конкретному продукту».

## Категории и семейства

Новые семейства не заводились. Все 125 карточек встали в существующие
183 пары `(category, family)` из базы 3.24.0, поэтому `familyKey`
совпадает с готовыми профилями, рекомендациями и маршрутами. Например,
Kilohearts EQ используют «Чистый parametric и dynamic EQ», снапины
модуляции — «Chorus, flanger и phaser», а педали Analog Obsession —
«Overdrive, distortion и fuzz».

## Источники

- Kilohearts: официальные страницы продуктов и документация
  `kilohearts.com/docs/...` и `kilohearts.com/products/...`.
- Analog Obsession: страницы продуктов на KVR Audio, официальный сайт
  `analogobsession.com`, публичные описания и мануалы Patreon.
- Для продуктов без отдельной страницы (AMPER, JAMP, LOADED) указан
  официальный сайт вендора, а не выдуманная ссылка.

Дата проверки — 17 октября 2026. Цены и маркетинговые обещания не
переносились.

## Состав базы

- плагинов: **1774** (было 1649);
- семейств и профилей: **168**;
- источников: **33**;
- цепочек: **99**;
- этапов: **22**;
- curated: **595**, auto: **1179**;
- точных официальных product-страниц: **579**;
- manual-хабов: **16**;
- карт конкретного продукта: **348**;
- plain-контролов: **8286**.

## Проверено

- `build_and_test.py` — **BUILD + ALL TESTS PASS**.
- Python: 17 тестов, включая новый `test_vendor_expansion_layer.py`
  (125 продуктов, 761 контрол, 500 рецептов, 500 use-тегов, официальные
  ссылки, plain-слой, маркеры и наличие карточек в HTML).
- node: 7 тестов — ui, picker, gemini, guides, stage-free,
  button-clarity, multi-select.
- `test_deterministic_build.py` — повторная сборка даёт тот же SHA-256.
- `test_design_audit.py` — HTML 42.8 МБ, лимит 52 МБ; контраст и
  статические ID в норме.
- `test_update_channel.py` — версия, размер, SHA-256 и ссылка совпадают
  с `latest.json`.

## Готовые файлы

Папка Google Drive `13dU75t0THCstefgUC0PxZCDto7EhfzpH`.

## Откат

Предыдущая версия 3.24.0 — коммит `d1b0f99`, папка Google Drive
`13dU75t0THCstefgUC0PxZCDto7EhfzpH`. Откат доступен в
«О программе → Мои данные».
