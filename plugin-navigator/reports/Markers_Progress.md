# Маркеры плагинов — прогресс кампании

**Задача:** каждому из 1543 плагинов — паспорт маркеров по трём осям:
- **Сложность** (ровно одна): simple / medium / complex
- **Статус** (ровно один): legend / golden / gem / workhorse
- **Характеры** (0–2): pro / unusual / color / swiss

**Артефакт:** `source/plugin_markers.json` (schema v1). Mono/Stereo-варианты наследуют маркеры базового продукта. Каждый неочевидный маркер — с фактом в `basis` (источник карточки кампании «Простым языком» или живой поиск).

**План:** ~1543 плагина ≈ 1218 продуктов, партии по 50–80, всего ~20–25 партий. Пробная партия 60 — на проверку пользователю, дальше без подтверждений.

## Партия 1 (ПРОБНАЯ, 60) — 31.10.2026

Состав: преднамеренно нерепрезентативный (пересэмплированы знаменитые — для калибровки определений).

- Записей: 60 (legend 16 / golden 18 / gem 7 / workhorse 19)
- Сложность: simple 32 / medium 16 / complex 12
- Характеры: color 23 / pro 17 / swiss 9 / unusual 4
- QA: имена против db, словари осей, CJK/смешанные скрипты — ЧИСТО
- Флаги на калибровку (обсудить с пользователем):
  1. FabFilter Pro-R — golden или gem? (популярен, но не «тот самый стандарт» ревербов)
  2. RCompressor Stereo — считать ли «вездесущность через бандлы Waves» золотым стандартом?
  3. ValhallaSupermassive — gem или golden? (бесплатный + культ + списки «недооценённых»)

Калибровочные поиски партии: Plugin Alliance/PluginBoutique (SILO), Sweetwater/Gearspace/Dubspot (BAX EQ), Tape Op/SOS/Equipboard (Scheps Omni Channel), KVR/Sweetwater (Kramer Master Tape).

## Партия 2 (77) — 31.10.2026

Abbey Road (Chambers/Plates/REDD.37.51/RS56/TG12345/J37-варианты), API (550B/560 + все Mono/Stereo), Soundtoys (весь каталог, 20), Valhalla (7), FabFilter (остаток, 10), Ozone 12 (главный + 13 модулей). Поиск-калибровка: Reddit/MusicProductionWiki/Sinesquares (Soundtoys), PluginDrop/GhostNote (Valhalla), mixinggpt/HomeStudioToday (Timeless 3), RA/Sweetwater (Plates/Chambers). Ключевые решения: Little AlterBoy → golden («industry standard» хит-парадов), ValhallaRoom/Plate → golden, Timeless 3 → gem (стандарт дилэя остаётся за EchoBoy), модули Ozone наследуют golden комплекта. Коммит 4054b16.

## Партия 3 (128) — 31.10.2026

Весь iZotope (13 старых модулей Ozone + 7 недостающих Ozone 12 + 12 Neutron 5 + 4 Abbey Road Vinyl) и весь Steinberg (92 стоковых Cubase/Nuendo). Решения: Neutron 5 → gem (хвалим, но не стандарт), модули Ozone (оба поколения) → golden, Steinberg EQ-P1A/EQ-M5 → legend (нелицензированные оммажи Pultec EQP-1A/MEQ-5), Frequency → gem (лучший стоковый EQ), остальной Steinberg → workhorse (сток: вездесущ в DAW, вне её не цитируется). Коммит 9a809b1.

## ИТОГО на конец захода: 265/1543 (17.2%)

Сложность: simple 154 / medium 88 / complex 23. Статус: legend 52 / golden 57 / gem 38 / workhorse 118. Характеры: color 89 / unusual 29 / swiss 17 / pro 19. Пропорции пока искажены пересэмплированием знаменитых; работа продолжается партиями по 50–130.

## ПРОХОД ВЕРИФИКАЦИИ 1 (все 265 размеченных) — 31.10.2026

По команде пользователя: проверка точности деления по сети. 14 живых поиск-волн по кластерам + источники, собранные в карточках кампании «Простым языком» (у каждого плагина они есть с тех пор).

**Подтверждены (без изменений):** Pultec-происхождение EQ-P1A/EQ-M5 (MusicTech/AudioTechnology: «Pultec-style… не слышу разницы с UA»); модули Ozone 12 (MusicProductionWiki: Unlimiter/Stem EQ — standout; mixandmastermysong: Stem EQ «game changer»); Neutron 5 = gem (mixinggpt: «стоит своих денег», стандарт — не он); PrimalTap = legend (MusicRadar: «смоделирован на Lexicon Prime Time, game-changer»); MicroShift = legend (мануал Soundtoys: H910/H3000, основатели — выходцы из Eventide); Crystallizer = gem+unusual (MusicRadar: наследие H3000, оммаж, не эмуляция); Sie-Q/PhaseMistress/PanMan/Tremolator/FilterFreak = gem (Reddit/vi-control: «most underrated», «best analog-modeled phaser»); ValhallaPlate = golden (Computer Music 5/5), Shimmer = gem (икона эмбиента), UberMod = gem medium (KVR: «лучший продукт Valhalla» + «много неочевидных ручек»); Pro-DS = gem (Computer Music 10/10 — лучший в классе, но не устоявшийся стандарт), Volcano 3 = gem (MusicTech 10/10); TrueVerb/S1/OneKnob/NS1/PAZ/Dorrough = workhorse (подтверждено страницами Waves и обзорами: «simple», «doesn't get talked about much»); RVerb = workhorse (язык источников «классическая рабочая лошадка, never fails» — не «стандарт»); утилиты TBProAudio/Voxengo — по определению (страницы вендоров, живые источники в карточках).

**Исправлено (5 повышений + снят 1 флаг):**
1. SuperVision: workhorse → gem («заменил все мои плагины измерения»)
2. Quadrafuzz v2: workhorse → gem («всё ещё невероятен»)
3. Waves C4: workhorse → golden (Gearspace 2024: «степл, классика не зря»; топ-10 Waves-компрессоров)
4. Waves H-Delay: workhorse → golden («classic» во всех сводках, EDMProd/Hyperbits)
5. Abbey Road Vinyl (×4): workhorse → gem («лучшая винил-эмуляция из сделанных», 9/10)
6. RCompressor Stereo: флаг снят — «gold standard for years» (The Innovator)

**Остались флаги (решение за пользователем):** FabFilter Pro-R (golden/gem), ValhallaSupermassive (gem/golden).

Итог после верификации: legend 52 / golden 59 / gem 44 / workhorse 110. QA-батарея чисто.

## МЕГА-ЗАХОД: ПАРТИИ 4–6 (1278) — СЛОЙ ЗАВЕРШЁН 31.10.2026

Партия 4 (748): весь Waves семейственными правилами (Abbey Road Reel ADT/Plates/TG/King's Mics; сигнатуры CLA/JJP/Manny/Maserati/Greg Wells/Eddie Kramer/Butch Vig/Brauer; Renaissance; Q/C/L/H-семейства; SSL; NLS; V-серия; X-серия; иммерсивные утилиты; новые технологии Clarity/Curves/Space Rider).
Партия 5 (496): весь Plugin Alliance + Brainworx (консоли AMEK/Neve/SSL/Focusrite, bx-линейка), Voxengo (SPAN→golden, Elephant→gem), Arturia FX (легенды-оммажи + современная серия), Neural DSP (ядро Archetype→golden: «клиенты сами просят»; Darkglass→legend), Overloud (TH-U→golden, Gem-серия), TBProAudio, Bogren, MtM (REFERENCE→golden), SPL, Unfiltered, Ampeg, Lindell, малые бренды и синглы (Youlean→golden, Serum 2 FX→golden).
Партия 6 (34): точечное закрытие остатка (Canvas, Leapwing, Lindell-формы, bx-утилиты).

Калибровочные поиски мега-захода: PluginReviewLab/Reddit/Equipboard (Neural), KVR/Voxengo-отзывы (SPAN/Elephant), MusicRadar/Reddit (Arturia), Gearspace/KVR/Sweetwater (TH-U).

**СЛОЙ ПОЛОН: 1543/1543.**
Сложность: simple 786 / medium 631 / complex 126.
Статус: legend 196 / golden 193 / gem 568 / workhorse 586.
Характеры: color 408 / unusual 368 / pro 250 / swiss 53.
QA-батарея: 0 ошибок (пойманы и исправлены 3 дефекта «caracterой»).
45 спорных помечены flag=true — кандидаты на проход верификации по сети (следующий шаг по команде пользователя).

## ПРОХОД ВЕРИФИКАЦИИ 2 (флаги + спорные) — 31.10.2026

10 поиск-волн. Решения по сети:
- **Supermassive: gem → golden** («широко описывается как лучший бесплатный реверб», wavs.com) — отвечено на вопрос пользователя.
- **Pro-R: golden подтверждён** («должен быть на вершине списка» для 99 % задач, AudioPluginGuy) — вопрос пользователя закрыт.
- **Gem Modula: gem → legend** (реплика Roland Dimension D, Gearspace).
- **Bettermaker BM60: workhorse → legend** (оммаж Lexicon PCM60: «спасает классику», Mix).
- **HEARS Perfection: gem → workhorse** (нет следов репутации — честная лошадка).
- Подтверждены: Curves (gem: «лучше Soothe» — слишком молодые для golden), Gem FUSE/OTD-2 (восторги), Knif Soma (SOS купил железо), TOMO LISA («не копия копии»), Natalus («рядом с SOMA»), OptoMax, KORG Gadget (нишевые), бутики.
Все 45 флагов сняты. Финал: legend 197 / golden 194 / gem 566 / workhorse 586. QA: 0 ошибок.
Сложность после сдвига BM60 (workhorse→legend, medium→simple): simple 787 / medium 630 / complex 126 — сверено с coverage.markerLevels собранного HTML (билдер считает сам, числа в продукте верные).

## РЕЛИЗ 3.5.0 — 31.10.2026

Интеграция и выпуск:
- build_plugin_navigator.py: инъекция маркеров (плагин → markers{level,status,chars}), markerLabels в DATA, coverage.markers/Levels/Status, mode-строка; бейджи на карточках каталога (сложность+статус) и в детальной карточке (все три оси + подсказка LEVEL_HINT); фильтр сложности (levelFilter) в обеих ветках filters() + сбросы (clearBtn, ИИ-каталог, set_filter); CSS 8 новых классов бейджей; поиск понимает ключи legend/golden/gem/workhorse/simple и др.
- Тесты: test_plugin_guides (версия 3.5.0 + маркерные инварианты: 1543, словари, ровно один level/status, chars ≤2), ui-test-v2.js (маркеры в app data), test_user_guide (2 новых токена), версии во всех файлах побампаны.
- User Guide: подразделы «Фильтр по сложности (3.5.0)» (секция 8) и «Маркеры: сложность, статус, характеры (3.5.0)» (секция 9).
- README.md: версия, файлы, раздел «Новое в 3.5.0». README_RU.txt: версия + блок «НОВОЕ В 3.5.0». Отчёт Plugin_Navigator_v3.5.0_Local_AI_Report.md создан.
- Сборка: build_and_test.py ПОЛНОСТЬЮ PASS (html 16 581 658 б, sha256 aa8128b0…; markers 1543); build_windows.py: Windows x64 zip + Download.zip (7 358 350 б) + CHECKSUMS (все суммы сверены по трём корням).
- 3.4.0 архивирована git mv в versions/.
- Выкладка Drive: папка «Актуальная версия (3.5.0)» с обоими зипами; 3.4.0 перенесена в «Архив версий (2.7.3–3.4.0)». Каталог диска обновлён до v46 (сверка экспортом байт-в-байт).

## РЕЛИЗ 3.5.1 — фильтры по всем оценкам — 10.11.2026

Команда пользователя: «Нужны фильтры по всем добавленным оценкам». Ось сложности уже имела селект (3.5.0) — добавлены два остальных:

- build_plugin_navigator.py: селекты **statusFilter** (Статус: Легенда железа / Золотой стандарт / Скрытая жемчужина / Рабочая лошадка) и **charFilter** (Характер: Выбор профи / Необычное / Окрашивающий / Швейцарский нож) в обе ветки filters(); опции из DB.markerLabels; условия в filtered() (у характеров — вхождение, их до двух); state.statusFilter/charFilter + сбросы в clearBtn, ИИ-каталоге и set_filter; привязка в attachFilters. Версия 3.5.1.
- Тесты: ui-test-v2.js — наличие трёх селектов в простом режиме + функциональные проверки (level = числу в базе, status, char swiss, комбо status+level); test_design_audit — разметка трёх селектов и подписи «Любая сложность/статус/характер»; test_user_guide — токен «Фильтры по статусу и характерам»; версии во всех файлах побампаны в 3.5.1.
- Гайд: список фильтров §8 + подраздел «Фильтры по статусу и характерам (3.5.1)»; §9 — отбор фильтрами. README.md «Новое в 3.5.1» + исправлены числа уровней в разделе 3.5.0 (787/630 — сдвиг BM60 не был отражён); README_RU.txt (Windows). Отчёт Plugin_Navigator_v3.5.1_Local_AI_Report.md создан.
- Сборка: build_and_test.py ПОЛНОСТЬЮ PASS (html 16 582 627 б, sha256 e9f04686…; ui-test проверяет фильтры функционально: точные счёты level/status/char и комбо); build_windows.py: Windows_x64.zip 5 438 991 б (f77acedb…), Download.zip 7 360 132 б (7000643d…), EXE 9b1ddd67…; чексуммы сверены из трёх корней; 3.5.0 архивирована git mv в versions/.
