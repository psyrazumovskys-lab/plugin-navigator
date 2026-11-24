# Plugin Navigator 3.26.0 — 27 карточек Black Rooster Audio

Дата: 17.10.2026. Основание: пользовательский файл `All_Installed_Plugins-5.txt` (1810 строк, формат `VST3: Name (Vendor)`). Инструменты (`VST3i`/`VSTi`) и штатные плагины REAPER (`JS:`, `Video processor`, `Container`) в задачу не входили.

## Что сделано

После нормализации имён (суффиксы Mono/Stereo/5.1/7.1, апострофы, вендорные префиксы, словарь алиасов) в файле осталось 1541 эффект-строка. Из них 1084 сопоставлены с базой 3.25.1, 22 пропущены осознанно (21 штатный REAPER + `Acon Restoration Suite 3`), 31 строка выглядела отсутствующей. После проверки официального каталога Black Rooster Audio и алиасов (`Canary` → `The Canary`, `Edelweiss72` → `Edelweiss '72`) новых продуктов оказалось **27**. Все 27 получили полноценные карточки: категория, семейство, описание простым языком, `where`, заметка, официальная ссылка, use-привязки, Controls, стартовые настройки, guide и маркер. Ни одна карточка не является заглушкой.

Официальные названия, описания и характеристики сверены на `blackroosteraudio.com/en/products` 17.10.2026; product page каждой карточки ведёт на точную страницу продукта.

## Новые карточки (27)

VLA-2A, VLA-2A Mark II, VLA-3A, VLA-FET, VTC-2, OmniTec-436C, BlackAsh SC-5, BlueAsh SC-5, KH-COMP1, The Canary, VPRE-73, VPRE-73 Halloween Edition, OmniTec-67A, Magnetite, VEQ-1P, VEQ-5, VHL-3C, KH-EQ1, RO-GOLD, RO-140, RO-SPR, TD-201, Cypress TT-15, GA-GT2, Edelweiss '72, VWB-1X, PS-VC1.

Все 27 карточек имеют точную официальную страницу производителя и минимум 4 продукт-специфичные ручки (всего 155 новых Controls). Стартовые значения подставлены в каждый recipe.

## Фактическое состояние базы

- версия: **3.26.0**;
- карточек: **1801** (было 1774; +27);
- curated: **622** (было 595), auto: **1179** (без изменений);
- семейств: **168**, категорий: **13**, источников: **33**, цепочек: **99**, этапов: **22**;
- разработчиков: **85** (добавлен Black Rooster Audio);
- ручек в guide: **9299**, стартовых recipe: **6361**, шагов workflow: **11457**, use case: **6739**;
- карточек с use-привязкой: **1682**;
- точных официальных product pages: **606** (было 579; +27);
- manual-хабов: **16** (не изменилось: у всех новых карточек есть точная страница);
- product-specific Control maps: **375** (было 348; +27);
- manufacturer-informed: **215**, family-level: **32**;
- plain-language карточек: **1801**, plain Controls: **8441**;
- маркеров: **1801** (simple 884, medium 750, complex 167; legend 210, golden 240, gem 734, workhorse 617);
- `Unknown refs: 0`.

## Проверки

`PYTHONPATH=/tmp/pylibs python3 build_and_test.py` — PASS:

- `test_user_guide`: 26 секций, 171 077 байт;
- `test_design_audit`: 353 шага, contrast 17.11 / 7.64;
- `test_chain_research_audit`: 99 цепочек, 353 шага;
- `test_picker_coverage`: 1801 плагин, дублей имён нет;
- `test_plugin_guides`: 1801 плагин, 606 точных страниц, все curated-гайды полные;
- `test_plain_language`: 1801 карточка, 8441 Control;
- layer-тесты Acoustica / Audiopunks / Zynaptiq+Styx / M Media / Blue Cat / vendor expansion: PASS;
- `test_local_ai`: PASS;
- `test_deterministic_build`: sha256 HTML `af94eb3740a6fcb4e9be76e36baaa35edf1f1b2cd75b61eee14b1fee6ae39457`, 44 373 635 байт.

`npm test` в `source/test-runtime` — PASS: `ui-test-v2` (42 кнопки, 33 источника, 99 пресетов, каталог 1801), `picker-test` (1801, 22 этапа), `gemini-test`, `guides-test`, `stage-free-test`, `button-clarity-test`, `multi-select-test`.

## Артефакты

- `Plugin_Navigator_Full.html` — 44 373 635 байт, sha256 `af94eb3740a6fcb4e9be76e36baaa35edf1f1b2cd75b61eee14b1fee6ae39457`;
- `Plugin_Navigator_Full_v3.26.0.html` — та же копия;
- `plugin_navigator_database.json` — 52 762 270 байт, sha256 `5d4c5a85d4708b14d70a16af7564d3eeb35f2a6bc162ce4f57b0d66a35742af8`;
- `Plugin_Navigator_User_Guide_RU.html` — 171 077 байт, sha256 `31a69da669355796555a542420fa020465099b9412ad8b72792b7987a1e6a9f7`.

Финальные архивы и контрольная сумма:

- Windows x64 ZIP — 7 794 884 байт, sha256 `dfe99dc32f1e321652ce9ab176bd6140de619f3524dcff9e60f2887d3686c6d7`;
- Download ZIP — 12 109 826 байт, sha256 `80936b65556ae8811ad728f1c680069d05bb39bc6affc9cbe58f44784fa2ac56`;
- macOS universal ZIP — 8 556 483 байт, sha256 `f1da6371d33cb2bde0c56aa5a2a394c8b330dc6d8d59af0bf0f7d5f0bb850a0a`;
- macOS launcher ZIP — 6 672 772 байт, sha256 `bf9086bbaa7e0673f673e8dd02d608a2e7a2e5dbf180850b39a3373f87add6a4`;
- `latest.json` — 2 350 байт, sha256 `027717353cf9173d1661234647b5ac539b874ea8380be484161fa937d9b0c77c`;
- `CHECKSUMS_SHA256.txt` — все строки `OK`; сам файл перечисляет HTML, базу, руководство, отчёт, архивы Windows/macOS и `latest.json`.

## Публикация

Отдельная папка версии Google Drive: `https://drive.google.com/drive/folders/1DpldjqgTcF7iendAoewZbkTQQgP_nZqS` (внутри папки `v2.7.7` → `v3.26.0`). Линия 3.25.1 (`latest.json`, папка `13dU75t0…`) не изменяется.
