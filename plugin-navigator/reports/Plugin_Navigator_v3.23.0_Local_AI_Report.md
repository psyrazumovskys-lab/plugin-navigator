# Plugin Navigator 3.23.0 — M Media Bundle: 16 плагинов Audioloom

**Дата:** 17 октября 2026  
**Версия:** 3.23.0  
**Предыдущая версия:** 3.22.0 (коммит `05f5e3d`)  
**Ветка:** `arena/3088bf19-arena-ai-plugin`

---

## 1. Что сделано

Пользователь прислал список **M Media Bundle** из 68 продуктов. Сверка с базой 3.22.0 по точному имени показала 51 совпадение. Ещё одна карточка — **Box Of Color** — уже присутствует под официальным именем **Box Of Color 1** (v2), поэтому дубль не создавался. Добавлены остальные **16 плагинов**:

- Audiorift **DUEL XT** 1.0.1;
- Audiotoolshed **AirXciter** 1.0.0, **HarXciter** 1.0.0, **HarXciter XL** 1.0.0;
- Canvas Audio **Flint** 1.0.0;
- Gelbertone Audio **Super Awesome Drum Gate** 1.0.7;
- Kura Plugins **Percussive** 1.0.4;
- Raytown Productions **Lo-Fi** 1.0.10;
- ShaneRoss **808 AUTHORITY** 1.0.2, **DARK AUTHORITY** 1.0.1, **MENACE** 1.0.0;
- Smart Audio Solution **Emulsion** 1.0.15, **TIMBRAL BOX** 1.0.6;
- The Ultimate Production **Ultimate Cymbals And Rooms** 1.0.1, **Ultimate Kick** 1.0.0, **Ultimate Toms** 1.0.0.

Каждый плагин получил тот же слой, что и остальные карточки:

- официальную страницу продукта Audioloom и manual hub;
- полное описание, «почему выбрать», «кому подходит», «кому не подходит»;
- место в цепочке, routing и применение по 33 источникам;
- маркеры сложности, статуса и характеров;
- карту конкретного продукта: **152 ручки** с ролью, «что слушать» и стартовым значением;
- **4 стартовые настройки** на плагин — 64 рецепта;
- слой «простым языком»: what / why / hear / diff и 4 ключевые ручки без жаргона;
- отдельные стартовые значения продукта — **64 пары «ручка: значение»**.

Итоговые счётчики сборки: **1619 плагинов, 168 семейств, 33 источника, 99 цепочек**. В интерфейсе — «N из 1619».

---

## 2. Состав: 16 плагинов

| Плагин | Категория | Семейство | Ручек | Рецептов |
|---|---|---|---:|---:|
| DUEL XT | Dynamics | Cinematic и multi-stage dynamics | 19 | 4 |
| AirXciter | EQ и tone shaping | Air, presence и high-frequency tone | 4 | 4 |
| HarXciter | Saturation и color | Harmonic enhancers | 8 | 4 |
| HarXciter XL | Saturation и color | Harmonic enhancers | 10 | 4 |
| Flint | Dynamics | Чистые и универсальные компрессоры | 11 | 4 |
| Super Awesome Drum Gate | Dynamics | Gate и expander | 9 | 4 |
| Percussive | Channel strips и macros | Drum, kick и snare macros | 15 | 4 |
| Lo-Fi | Saturation и color | Cassette и lo-fi | 6 | 4 |
| 808 AUTHORITY | Low-end processing | Kick, bass и body processors | 7 | 4 |
| DARK AUTHORITY | Creative FX и sound design | Modular и multi-FX | 7 | 4 |
| MENACE | Creative FX и sound design | Cinematic и lo-fi transformations | 4 | 4 |
| Emulsion | Saturation и color | Console, preamp и analog path | 8 | 4 |
| TIMBRAL BOX | Saturation и color | Harmonic enhancers | 20 | 4 |
| Ultimate Cymbals And Rooms | Channel strips и macros | Drum, kick и snare macros | 9 | 4 |
| Ultimate Kick | Channel strips и macros | Drum, kick и snare macros | 7 | 4 |
| Ultimate Toms | Channel strips и macros | Drum, kick и snare macros | 8 | 4 |

---

## 3. Что сверено с официальными источниками

Все факты и названия контролов взяты с официальных страниц Audioloom. Цены и временные акции не переносились.

- **DUEL XT.** Три стадии: сатурация, динамика, brickwall limiter. AMOUNT, CHARGE, ENERGY, Low/Mid/High; шесть режимов сатурации с Drive, Output и pre-saturation HP/LP; Input Gain Link, Auto Gain, Gain Match; limiter Safe/Modern/Punch с Gain, Ceiling, Release; oversampling до 16x; браузер пресетов. DUEL LT — бесплатная упрощённая версия.
- **AirXciter.** Одна ручка AIR; параллельная линейно-фазная высокочастотная полоса плюс ламповые гармоники; регулируемый Output; oversampling до 16x; бесплатный.
- **HarXciter.** Большая ручка DRIVE и слайдер частоты; параллельная ламповая сатурация; RMS-калибровка; HPF/LPF; Output; oversampling до 16x.
- **HarXciter XL.** Три режима сатурации; Mid/Side/Full Stereo; отдельная длина параллельного слоя; stereo width; HPF/LPF; Output; калибровка; oversampling.
- **Flint.** Dynamic Limiting Amplifier: фиксированно быстрая атака, регулируемый Release; Compression, Input, Output, Release Mod, Lookahead; sidechain HPF, Mix, Lo-Fi; 4x oversampling; metering; пресеты.
- **Super Awesome Drum Gate.** MAGIC для де-блидинга, HIT RECOVERY; многополосный gate с Threshold, Crossover и отдельными Release High/Low; внешний sidechain; Lookahead; анти-чаттер.
- **Percussive.** Tone: low shelf 60/100 Гц, bell 200/500 Гц, bell 1/3 кГц, high shelf 5/10 кГц; при полном спаде low shelf становится low cut. Drive Mode I (трансформатор) и Mode II (лента); Attack-транзиент-шейпер, Sustain, Clipper, Make-Up.
- **Lo-Fi.** Большая ручка LO-FI управляет остальными параметрами; независимый CRACKLE; RESO (резонансный фильтр); DISTORT (аналоговая дисторшн-сатурация); Mix/Output.
- **808 AUTHORITY.** Семь контролов: SUB FOCUS, TRANSLATE, TAIL TIGHTEN, KICK SPACE, MONO LOCK, AUTHORITY, OUTPUT MATCH.
- **DARK AUTHORITY.** Пять движков: CORRUPT (гармоническое разрушение), MALFORM (фильтрация/движение/модуляция), DOMINION (сжатие и доминирование), ABYSS (тёмное пространство), POSSESS (низкая pitch/formant-тень); Mix/Output; фабричные пресеты.
- **MENACE.** Одна ручка MENACE: затемнение, сатурация, дестабилизация, расширение стерео и низкий pitch-shifted слой. Диапазоны характера: 0–25% тень, 25–50% гармоническая агрессия, 50–75% движение, 75–100% полное преображение.
- **Emulsion.** Пять моделей: GREEN, GOLD, GREY, OLD PCM, DIGITAL; A/D Circuit Mode; Drive Level; THD; Color Mix; Mix/Output; oversampling.
- **TIMBRAL BOX.** Input, VU −12 dBFS, Gain Link, Autogain + Analyze, Transformer 1970-х; Bass: Shape/Frequency/Phase/Sat Mode; Mid: Focus/Frequency/Shape/Blend/Sat Mode/3D/Phase; High: Shape/Sparkle/Sat Mode/Phase; Parallel Comp: Movement/Release, Instruments/Full Mix; Output.
- **Ultimate Cymbals And Rooms.** SMOOTH (динамическое подавление harsh-тарелок), SHINE, TAME, CRUSH, DIRT, DARK, BLOOM, TIGHTEN, Output.
- **Ultimate Kick.** SUB, IMPACT, CLICK, PUNCH, HEAT, Mix, Output.
- **Ultimate Toms.** FREQUENCY, CLEAN, ATTACK, HEAT, TIGHTEN, POLISH, BLEND, Output.

Требования из скриншота пользователя подтверждены: VST3, 64-bit, iLok, Windows 10+, версия комплекта 26.10. Версии продуктов перенесены из списка комплекта. Цены в карточки не вносились.

---

## 4. Изменённые файлы

- `source/mmedia_catalog.py` — 16 карточек и применения по источникам;
- `source/mmedia_controls.py` — 152 ручки;
- `source/mmedia_starters.py` — 64 стартовых значения;
- `source/mmedia_plain.py` — слой «простым языком» и маркеры;
- `source/apply_mmedia_metadata.py` — слияние записей в JSON-слои;
- `source/test_mmedia_layer.py` — новый аудит слоя;
- `source/build_plugin_navigator.py` — импорт слоя, версия 3.23.0, компактные коды evidence;
- `source/product_control_maps.py` — карты ручек;
- `source/official_plugin_references.py` — дата сверки новых продуктов;
- `source/plain_language_guide.json` — 16 новых записей;
- `source/plugin_markers.json` — 16 новых наборов маркеров;
- `source/build_windows.py`, `README.md`, `source/build_and_test.py` — версия, счётчики и заметки выпуска;
- обновлены счётчики в Python- и node-тестах.

---

## 5. Проверки

- Python: включая `test_mmedia_layer.py` (16 карточек, 152 ручки, 64 рецепта, 64 стартовых значения, официальные ссылки уникальны, маркеры совпадают, дубля Box Of Color нет).
- Node: 6/6 — каталог 1619, 168 семейств, 22 этапа, маркеры 1619, пустой шаблон, гайды, кнопки.
- Сборка: `plugins=1619 families=168 profiles=168 sources=33 chains=99`, `Unknown refs: 0`.
- HTML: **37 939 940 байт** (бюджет < 38 000 000).
- Детерминированная сборка: повторный запуск даёт тот же SHA-256.
- `test_update_channel.py` — после записи `latest.json`.

---

## 6. Откат и публикация

- **Откат на 3.22.0:** коммит `05f5e3d`; папка Google Drive `1A7uwR9L3447oxu271P8v0iTMz7CmE9Tk`.
- Новая версия публикуется в `01 · Продукт — Plugin Navigator` (`104hZ6oBpmDMFl7k8O4IHYDAKXIMqTtcS`), в отдельную подпапку 3.23.0.
- Файлы релиза, `latest.json`, `CHECKSUMS_SHA256.txt` и отчёт открываются по ссылке «Читатель».
- Точные размеры и SHA-256 — в `current/CHECKSUMS_SHA256.txt` и `latest.json`.

---

## 7. Ограничения

- Официальные страницы Audioloom не публикуют полный PDF-мануал с числовыми диапазонами для каждого контрола. Названия ручек взяты с product page; стартовые значения — практическая точка входа, а не заводские пресеты.
- У AirXciter и MENACE намеренно короткая карта: это one-knob продукты, и лишние ручки не выдумывались.
- Kura Percussive в комплекте v1.0.4, у вендора уже 1.1; состав контролов взят с актуальной официальной страницы, версия — из списка комплекта.
- Box Of Color в списке бандла соответствует официальному **Box Of Color 1**; отдельная карточка не создавалась.
- Плагины не проверялись на слух в этой сессии; карточки описывают назначение и безопасный старт, а не гарантируют результат на любом материале.
- Цены и временные акции не переносились.
