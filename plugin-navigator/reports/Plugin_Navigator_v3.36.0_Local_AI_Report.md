# Plugin Navigator 3.36.0 — список любимых плагинов

Дата: 17.10.2026. Предыдущая версия: 3.35.0.

## Что сделано

Проверен список из 151 уникального плагина (180 строк в 18 папках 00.00–00.18).
Каждая позиция сверена с каталогом навигатора, а для отсутствующих написана
полноценная карточка: категория, семейство, понятное описание, ручки,
стартовые настройки, источники и место в цепочке.

### Итог сверки

| Статус | Уникальных |
|---|---:|
| Уже было в базе | 85 |
| Было под другим именем | 28 |
| Добавлено в 3.36.0 | 28 |
| Исключено — инструменты | 10 |

Итого: **151** уникальное имя, все 141 эффект присутствуют в навигаторе.

Полная таблица по папкам: `reports/Plugins_Check_151_2026-10-17.md` и
`reports/Plugins_Check_151_2026-10-17.csv`.

### Что исключено и почему

По решению пользователя инструменты не добавлялись: Kontakt 8, Serum 2, Vital,
Analog Lab V, EZkeys, SE-CHOIIR, Falcon, UVI Player, Superior Drummer 3.
Плеер моделей TONE3000 тоже исключён — это не обработка. Навигатор описывает
плагины обработки, поэтому эти позиции остаются вне каталога.

## Новые карточки (28)

### iZotope RX 12 — 15 модулей

De-click, De-crackle, De-clip, De-hum, De-ess, De-plosive, De-bleed,
Breath Control, Mouth De-click, Voice De-noise, De-reverb, Dialogue Isolate,
Music Rebalance, Guitar De-noise, Repair Assistant.

Spectral De-noise уже был отдельной карточкой и не дублировался.

Ручки сверены с официальным руководством RX 12: De-click — Algorithm,
Sensitivity, Frequency Skew, Click Widening; De-hum — Static/Dynamic, Base
Frequency, Harmonics, Filter Q, Adaptive; De-ess — Classic/Spectral, Cutoff,
Spectral Flattening, Spectral Tilt, Speed; De-plosive — Sensitivity, Strength,
Frequency Limit; Guitar De-noise — Amp, Squeak и Pick с отдельными
Sensitivity/Reduction; Music Rebalance — Voice, Bass, Drums, Other, Sensitivity,
Quality. У De-plosive и Mouth De-click в панели три реальные ручки, поэтому в
карточке их ровно три плюс сравнение с bypass — ничего не выдумано.

### Sonible — 4

- **smart:EQ 4** — профили, Learn, Impact, Track/Group/Track & Group,
  Smoothing, Adaptive, обычные фильтры и Dynamic Range.
- **smart:limit** — Gain, Limit, Attack, Release, Style, Saturation, Balance,
  Bass Control, контроль LUFS и true peak.
- **smart:reverb 2** — Room/Hall/Spring/Plate, Distance, Width, Color,
  Source Adaptation, Group mode.
- **true:balance** — референсы, средний спектр, Balance Check, Mono Check.

### Soundtheory — 2

- **Gullfoss** — Recover, Tame, Bias, Brighten, Boost, ограничители диапазона,
  выходной уровень.
- **Gullfoss Master** — та же модель с расширенной слуховой моделью для
  мастеринга; набор ручек тот же, характер мягче.

### oeksound — 2

- **soothe2** — Depth, Sharpness, Selectivity, Attack, Release, частотные узлы,
  Delta, Mix.
- **spiff** — Cut/Boost, Depth, Sensitivity, Sharpness, Decay, Decay LF/HF,
  sidechain EQ, Trim, Mix.

### Остальные — 5

- **LimitOne** (Leapwing) — Input, Drive, Ceiling, Clipping, Stereo Link, Tilt,
  Dither, Noise Shaping.
- **UltraVox 2** (Leapwing) — Input, Compression, Gate, De-esser, Reverb,
  Harmonics, Air, Output.
- **True Iron** (Kazrog) — Transformer, Crush, Crush x2, Strength, Morph,
  Unity/Boost, DNA, Mix.
- **TUVI Multiband Harmonic Enhancer** (TUVI Audio) — Pentode, два кроссовера,
  три триодные полосы, Anode, Mix по полосам, Mid/Side, HPF/LPF.
- **VocAlign** (Synchro Arts) — пресеты, Max Difference, Flexibility, Max Shift,
  Match Pitch, Smart Pitch, Formant Shift, Protected Areas.

## Каталог

| Показатель | 3.35.0 | 3.36.0 |
|---|---:|---:|
| Плагинов | 1883 | **1911** |
| Семейств | 70 | 70 |
| Категорий | 13 | 13 |
| Источников | 33 | 33 |
| Цепочек | 114 | 114 |
| Этапов | 22 | 22 |

Вендорских полок по-прежнему нет: все 1911 карточек лежат в смысловых
семействах, категории означают только тип обработки.

Новые карточки разложены по существующим семействам:

- Cleanup: Noise, breath и de-reverb — 13 модулей RX;
- Cleanup: De-essers — RX De-ess;
- Creative FX: Stem separation и drum production — RX Music Rebalance;
- EQ: Чистый parametric и dynamic EQ — smart:EQ 4, Gullfoss, Gullfoss Master;
- Dynamics: Brickwall limiters — smart:limit, LimitOne;
- Dynamics: Broadband transient shaping — spiff;
- Saturation: Tube и transformer saturation — True Iron;
- Saturation: Harmonic enhancers — TUVI;
- Reverb: Algorithmic reverbs — smart:reverb 2;
- Metering: Reference, loudness и spectrum — true:balance;
- Channel strips: Vocal chains — UltraVox 2;
- Modulation: Phase и time alignment — VocAlign.

## Проверки

- Сборка: `plugins=1911 families=70 sources=33 chains=114`, `Unknown refs: 0`.
- Полный набор `build_and_test.py` — PASS.
- `npm test` (12 UI-тестов) — PASS.
- Новый `test_favorites_layer.py`: 28 карточек, 183 ручки, 110 стартовых
  значений, все карточки есть в HTML и в базе.
- Детерминированная сборка: SHA-256 HTML фиксирован и проверяется тестом.

## Ограничения

- Цены и маркетинговые обещания в карточки не переносились.
- Там, где производитель не публикует полный список ручек, карточка описывает
  реальные элементы панели и не добавляет несуществующих.
- TONE3000 и инструменты остаются вне каталога по решению пользователя.
