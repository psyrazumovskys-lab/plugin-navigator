# Plugin Navigator 3.1.0 — каталог дополнен эффектами из отчёта Cubase пользователя

**Дата:** 27 октября 2026
**Статус:** база обновлена, сборки и аудиты пройдены; живая проверка — на целевой машине.

## Мотивация

Пользователь выгрузил на Google Drive полный отчёт Cubase Pro 15 (Plug-in report, 27.10.2026, 1392 плагина) и попросил дополнить каталог приложения теми, которых нет, кроме инструментов.

## Исходные данные

- Отчёт Cubase Pro 15.0.30: 1392 плагина, из них 1315 эффектов и 77 инструментов (VST3 1374 + VST2 18; 18 x86-дубликатов SoundToys в blocklist — отсеяны).
- Разбор локальный, полный (1311 эффектов в таблицах, 1308 уникальных по имени+вендору; 3 строки не разобраны из-за переноса — незначимо).

## Что сделано

**1. Сверка с каталогом (365):** 130 плагинов уже есть; 7 спорных пар разрешены вручную: Pro-C 3, Pro-R 2, Dent 2 — реальные новые версии (наследуют семейство курированных карточек); bx_console AMEK 200, H-Reverb 5.0/5.1, LoAir 5.1 — отдельные продукты (авто-карточки).

**2. 1178 авто-карточек** (1175 новых + 3 новых версии): поля id/category/family/name/developer/kind/where/description/priority/note/familyKey/uses/analogues/search/standalone + флаг autoCard и поля cubaseType/cubaseVersion. Категория определена по типу Cubase (EQ→EQ и tone shaping, Dynamics→Dynamics, Distortion→Saturation и color, Surround/Spatial→Modulation и stereo, Mastering/Vocals/Drums→Channel strips и macros, Tools/Analyzer→Metering и utility, прочее→Creative FX). Описание честно помечает Family-level.

**3. 87 авто-семейств** (вендор × категория) с main-списком по числу использований из отчёта и **87 профилей** Family-level — карточки без гайда рендерятся через профиль семейства, как и раньше.

**4. Интерфейс:** бейдж «АВТО» в каталоге; плашки в карточке (Быстрый старт и Controls) с честным объяснением и подсказкой спросить ИИ; в контекст ИИ добавлена строка «АВТО-КАРТОЧКА … данные Family-level».

**5. Аудит перестроен:** test_plugin_guides теперь разделяет курированные (365, полный гайд обязателен — без послаблений) и авто (1178: честный минимум — описание, категория, семейство, пометка автовнесения, гайда быть НЕ должно).

## Ограничения (честно)

- Auto-плагины не входят в curated-кандидаты этапов конструктора (списки задач источников курированы); их добавляет ИИ через ДЕЙСТВИЕ apply_chain, а также они доступны в каталоге/избранном/сравнении. Поиск-пикер для авто-плагинов в конструкторе — в бэклоге.
- Данные Controls/Starting Settings авто-карточек не курированы (Family-level); наполнение — только через агента с проверкой официальных источников, как решено ранее.
- 3 строки отчёта не разобраны парсером; 130 совпавших плагинов перечислены в приложении ниже (кандидаты на отметку «у меня есть»).

## Совместимость

- ИИ (WebLLM и Ollama) видит авто-карточки с пометкой; инструментальный цикл 3.0.0 работает и по ним (search_plugins, plugin_card, family_plugins, category_plugins).
- Сканер (2.8.0) сопоставляет новые имена; импорт списка «у меня есть» — без изменений.
- Windows-сборка: требует Ollama ≥ 0.9 только для Ollama-движка (как раньше).

## Проверки

Замены по якорям с assert; сборка HTML (1543 плагина, 155 семейств, unknown refs 0); `node --check`; 6 аудитов PASS; Windows-сборка verify PASS.

## Приложение: 130 плагинов отчёта, уже бывших в каталоге

- Threepeat (Audio Issues)
- 8K (Canvas Audio)
- Cactus Clipper (Canvas Audio)
- Honeycomb Bass OD (Canvas Audio)
- Mixtape (Canvas Audio)
- Monarch Tape Machine (Canvas Audio)
- Oak Dynamic Tone Shaper (Canvas Audio)
- Prickly Clip (Canvas Audio)
- SubTec (Canvas Audio)
- Violet Fuzz (Canvas Audio)
- Zenbox (Canvas Audio)
- Busboy (Carve Audio)
- Gas Can Amp (Carve Audio)
- Slapshot (Carve Audio)
- Smashburger Compressor (Carve Audio)
- Melodyne (Celemony)
- The Compressor Code (Cr8ive Audio)
- The Util (Cr8ive Audio)
- ExoDelay (DSPTone)
- POLYRESONATOR (DSPTone)
- Micro (FabFilter)
- Pro-DS (FabFilter)
- Pro-G (FabFilter)
- Pro-L 2 (FabFilter)
- Pro-MB (FabFilter)
- Pro-Q 4 (FabFilter)
- Saturn 2 (FabFilter)
- Simplon (FabFilter)
- Timeless 3 (FabFilter)
- Volcano 3 (FabFilter)
- GilderComp (Gilder Audio)
- GilderVox (Gilder Audio)
- Kick Slammer (JVAL Audio)
- Stereoize (JVAL Audio)
- Deux Clipper (Maciel Audio)
- Archetype Gojira (Neural DSP)
- Archetype Plini (Neural DSP)
- Darkglass Ultra (Neural DSP)
- Sssh (No Work On Monday)
- Gem Comp LA (Overloud)
- Gem Comp670 (Overloud)
- Gem Comp76 (Overloud)
- Gem Dopamine (Overloud)
- Gem EQ550 (Overloud)
- Gem EQ84 (Overloud)
- Gem TAPEDESK (Overloud)
- Gem Voice (Overloud)
- CINEFELT (Pat George)
- ADPTR MetricAB (Plugin Alliance)
- ADPTR Sculpt (Plugin Alliance)
- AMEK EQ 200 (Plugin Alliance)
- Ampeg B15N (Plugin Alliance)
- Ampeg SVT3Pro (Plugin Alliance)
- Ampeg SVTVR Classic (Plugin Alliance)
- Ampeg V4B (Plugin Alliance)
- Black Box Analog Design HG-2 (Plugin Alliance)
- bx_console AMEK 9099 (Plugin Alliance)
- bx_console Focusrite SC (Plugin Alliance)
- bx_console N (Plugin Alliance)
- bx_console SSL 4000 E (Plugin Alliance)
- bx_console SSL 4000 G (Plugin Alliance)
- bx_console SSL 9000 J (Plugin Alliance)
- bx_control V2 (Plugin Alliance)
- bx_digital V3 (Plugin Alliance)
- bx_greenscreamer (Plugin Alliance)
- bx_limiter (Plugin Alliance)
- bx_masterdesk Classic (Plugin Alliance)
- bx_opto (Plugin Alliance)
- bx_refinement V3 (Plugin Alliance)
- bx_rockrack V3 (Plugin Alliance)
- bx_saturator V2 (Plugin Alliance)
- bx_solo (Plugin Alliance)
- bx_subfilter (Plugin Alliance)
- bx_townhouse Buss Compressor (Plugin Alliance)
- Diezel Herbert (Plugin Alliance)
- Diezel VH4 (Plugin Alliance)
- elysia mpressor (Plugin Alliance)
- elysia nvelope (Plugin Alliance)
- ENGL E646 VS (Plugin Alliance)
- Friedman BE100 (Plugin Alliance)
- Friedman Buxom Betty (Plugin Alliance)
- Lindell 6X-500 (Plugin Alliance)
- Lindell 7X-500 (Plugin Alliance)
- Lindell MU-66 (Plugin Alliance)
- Lindell SBC (Plugin Alliance)
- Maag EQ4 (Plugin Alliance)
- Millennia TCL-2 (Plugin Alliance)
- Purple Audio MC 77 (Plugin Alliance)
- Shadow Hills Mastering Compressor (Plugin Alliance)
- SPL De-Esser (Plugin Alliance)
- SPL HawkEye (Plugin Alliance)
- SPL IRON (Plugin Alliance)
- SPL Passeq (Plugin Alliance)
- SPL TwinTube (Plugin Alliance)
- Suhr PT100 (Plugin Alliance)
- Unfiltered Audio Byome (Plugin Alliance)
- Unfiltered Audio Fault (Plugin Alliance)
- Unfiltered Audio G8 (Plugin Alliance)
- Unfiltered Audio Sandman Pro (Plugin Alliance)
- Unfiltered Audio Silo (Plugin Alliance)
- Unfiltered Audio SpecOps (Plugin Alliance)
- Unfiltered Audio Triad (Plugin Alliance)
- Unfiltered Audio Zip (Plugin Alliance)
- Vertigo VSC-2 (Plugin Alliance)
- Vertigo VSM-3 (Plugin Alliance)
- SA1057 (Sage Audio)
- SA1064 (Sage Audio)
- Sage Velvet (Sage Audio)
- Compressor (Steinberg Media Technologies)
- DeEsser (Steinberg Media Technologies)
- Chakra (Styx Audio)
- Portable Mono Speaker Check (Styx Audio)
- RoundTrip (Tokyo Speirs)
- Epicizer (Tommee Profitt)
- Crystallizer (SoundToys)
- Decapitator (SoundToys)
- DevilLoc (SoundToys)
- DevilLocDeluxe (SoundToys)
- EchoBoy (SoundToys)
- EffectRack (SoundToys)
- FilterFreak1 (SoundToys)
- FilterFreak2 (SoundToys)
- LittleAlterBoy (SoundToys)
- LittlePrimalTap (SoundToys)
- MicroShift (SoundToys)
- PanMan (SoundToys)
- PhaseMistress (SoundToys)
- PrimalTap (SoundToys)
- Radiator (SoundToys)
- Tremolator (SoundToys)
