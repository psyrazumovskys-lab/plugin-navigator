# Plugin Navigator 3.22.0 — Zynaptiq ZAP VI и Styx Audio

**Дата:** 17 октября 2026  
**Версия:** 3.22.0  
**Предыдущая версия:** 3.21.0 (коммит `7e33845`)  
**Ветка:** `arena/3088bf19-arena-ai-plugin`

---

## 1. Что сделано

В каталог добавлена **21 карточка**:

- **16 плагинов Zynaptiq** из набора ZAP VI: LOUD, WIDE, INTENSITY 2, BALANCE, PUNCH, PITCHSHIFT PRO, MORPH 3 PRO, PITCHMAP::COLORS, ORANGE VOCODER IV, UNVEIL, UNFILTER, UNCHIRP, PITCHMAP, UNMIX::DRUMS, ADAPTIVERB, WORMHOLE;
- **5 недостающих плагинов Styx Audio:** Hall of Fame 1.0.2, Satori Channel 1.0.2, Slap Happy 1.0.2, Spring Time 1.0.2, Zen Stage 1.0.4.

BodyLift, Chakra, Portable Mono Speaker Check, Room Service и SPEAKMIX уже были в каталоге и не дублировались.

Каждый плагин получил тот же слой, что и остальные карточки:

- официальную страницу продукта и manual hub;
- полное описание, «почему выбрать», «кому подходит», «кому не подходит»;
- место в цепочке, routing и применение по 33 источникам;
- маркеры сложности, статуса и характеров;
- карту конкретного продукта: **223 ручки** с ролью, «что слушать» и стартовым значением;
- **4 стартовые настройки** на плагин — 84 рецепта;
- слой «простым языком»: what / why / hear / diff и 4 ключевые ручки без жаргона;
- отдельные стартовые значения продукта — **84 пары «ручка: значение»**.

Итоговые счётчики сборки: **1603 плагина, 168 семейств, 33 источника, 99 цепочек**. В интерфейсе — «N из 1603».

---

## 2. Состав: 21 плагин

| Плагин | Категория | Семейство | Ручек | Рецептов |
|---|---|---|---:|---:|
| LOUD | Dynamics | Multiband maximizers | 6 | 4 |
| WIDE | Modulation и stereo | Doubling и widening | 11 | 4 |
| INTENSITY 2 | Saturation и color | Harmonic enhancers | 9 | 4 |
| BALANCE | EQ и tone shaping | Shelving, BAX и broad tone | 8 | 4 |
| PUNCH | Dynamics | Frequency-dependent transient shaping | 8 | 4 |
| PITCHSHIFT PRO | Creative FX и sound design | Vocal pitch, formant и resynthesis | 12 | 4 |
| MORPH 3 PRO | Creative FX и sound design | Spectral, granular и glitch | 12 | 4 |
| WORMHOLE | Creative FX и sound design | Spectral, granular и glitch | 12 | 4 |
| UNMIX::DRUMS | Creative FX и sound design | Stem separation и drum production | 9 | 4 |
| ADAPTIVERB | Reverb | Algorithmic reverbs | 12 | 4 |
| PITCHMAP | Creative FX и sound design | Vocal pitch, formant и resynthesis | 12 | 4 |
| PITCHMAP::COLORS | Creative FX и sound design | Spectral, granular и glitch | 10 | 4 |
| ORANGE VOCODER IV | Creative FX и sound design | Vocal pitch, formant и resynthesis | 12 | 4 |
| UNVEIL | Cleanup и restoration | Noise, breath и de-reverb | 9 | 4 |
| UNFILTER | EQ и tone shaping | Чистый parametric и dynamic EQ | 8 | 4 |
| UNCHIRP | Cleanup и restoration | De-harsh и spectral repair | 12 | 4 |
| Hall of Fame | Reverb | Algorithmic reverbs | 6 | 4 |
| Satori Channel | Channel strips и macros | Современные универсальные strips | 34 | 4 |
| Slap Happy | Delay | Универсальные и character delays | 8 | 4 |
| Spring Time | Reverb | Spring reverbs | 7 | 4 |
| Zen Stage | Metering и utility | Workflow и session utilities | 6 | 4 |

---

## 3. Что сверено с официальными источниками

**Zynaptiq — официальные страницы продуктов, overview, in-depth и Quick Start:**

- **LOUD.** Feedback-мультибэнд-лимитер, MODE CLEAN/WARM, TONE, DRIVE, AGC, 16 каналов, версия 1.0.0 от 25.09.2026.
- **WIDE.** Спектральный синтез вместо M/S (патент US 11,079,418), четыре алгоритма, WIDTH в минус, DECORRELATE, BIAS CURVE, mono-cancel, mono-to-stereo.
- **INTENSITY 2.** Trackball, BIAS с 22 кривыми, SATURATE, алгоритмы SMOOTH/CRYSTAL/BRONZE, AGC.
- **BALANCE.** SLOPE, WEIGHTING, BASS, AIR, EQ AMOUNT, WET GAIN, фильтры 12 dB/oct, задержка три сэмпла.
- **PUNCH.** CRYSTAL (10 полос) / SMOOTH (100+), RELEASE snap→impact→expansion, BIAS, выходной clipper, MIX.
- **PITCHSHIFT PRO.** Шесть алгоритмов, ±12 полутонов (±24 форманты в PRO), CONFORM, GRANULAR, DISPERSION, JITTER, MIDI, 16 каналов.
- **MORPH 3 PRO.** X/Y, два морфа и кроссфейд, 11 алгоритмов, MODELER, TRANSIENT BYPASS/BOOST, DETAIL, форманты ±24.
- **WORMHOLE.** WARP, SHIFT ±4 октавы / ±4 кГц, DECAY TIME, два random hall, DELAY, FX BLEND.
- **UNMIX::DRUMS.** DRUM LEVEL, THRESHOLD, SMOOTH/PUNCHY, CURVES, BASS SYNTH, M/S, limiter, level compensation.
- **ADAPTIVERB.** Bionic Sustain, SIMPLIFY, RICHNESS, INTERVAL+DETUNE, PITCH RANDOMIZE, HCF/KEYBOARD+HOLD, RAY TRACING, FREEZE, PRE AIR.
- **PITCHMAP.** Manual v1.6.2: NATURAL/MEDIUM/LINEAR, THRESHOLD, FEEL, PURIFY, GLIDE, ELECTRIFY, Input Ref. Pitch, Xclude, Mute-фильтры, Low/High-Cut, KEY TRANSFORM, Strict, 8 снапшотов, MIDI.
- **PITCHMAP::COLORS.** SICK/NSANE/WTF, SCALE SHIFT, форманты ±2 октавы, FORMANT GAMMA, TRANSIENT BYPASS/BOOST, HP/LP.
- **ORANGE VOCODER IV.** Quick Start: 24 алгоритма, вокодер-вью, 64-голосный синт, FREEZER, PITCH-Q в пяти режимах, трёхканальный миксер, REVERB MIX, CHORUS, AUX/SC, QUICK SETUP.
- **UNVEIL.** FOCUS, FOCUS BIAS (10 полос), t/ƒ LOCALIZE, t[REFRACT], t[ADAPTATION], PRESENCE, TRANSIENT THRESH, GAIN, I/O DIFF, PK LINK, NORM.
- **UNFILTER.** Blind de-convolution, LEARN, INTENSITY в минус, BIAS/CURVES + 7-полосный и free-form EQ, LEVEL COMPENSATION, сатурация, экспорт/импорт IR, HP 96 dB/oct, limiter.
- **UNCHIRP.** MUSICAL NOISE (REDUCTION, WINDOW), DECHIRPING (AMOUNT, WINDOW), TRANSIENTS (THRESHOLD, ORIG/SYNTH), TREBLE BOOST ENHANCE/EXCITE, SYNC, SIDE, WARMTH, LIMIT, HD, буфер 4096.

**Styx Audio — официальные страницы Audioloom:**

- **Hall of Fame.** Space, Drive, SC Comp, Abbey Road trick, разные EQ/сатурации L/R, низ отфильтрован и сужен.
- **Satori Channel.** Low/High Cut; Gate (sensitivity, три release, Mix); девять сатураций Ed/Bruce/Bob/Jack/Dave/Andrew/Andy/Joey/Terry; двойной компрессор с Amount/Mix, sidechain-фильтром, Transient Punch и Slam; EQ Low/Mid/High + Air + De-Mud/De-Res + Mix; De-Esser с frequency/sensitivity/Mix/Listen; Width/Stereoize/LF mono/Phase Flip/L-R Swap/Haas Panner; Clipper; Limiter; Level Match; 500+ пресетов.
- **Slap Happy.** Delay 60–120 мс, основное количество, Ambience, Width, сатурация/EQ/resonance, sidechain ducking.
- **Spring Time.** Две пружины, Width, tube-preamp, короткий pre-delay, SC Comp, tempo-synced Pan Rate/Depth.
- **Zen Stage.** SUSTAINED −18 dBFS RMS / PERCUSSIVE −25 dBFS RMS, Gain Stage 4 секунды, safety limiter −0.3 dBFS, красные LED, настройка сохраняется с сессией.

Требования из скриншота пользователя подтверждены: VST3, 64-bit, iLok, Windows 10+. Версии Styx Audio перенесены из комплекта. Цены в карточки не вносились.

---

## 4. Изменённые файлы

- `source/zynaptiq_catalog.py` — 16 карточек и применения по источникам;
- `source/zynaptiq_controls.py` — 162 ручки;
- `source/zynaptiq_starters.py` — 64 стартовых значения;
- `source/styx_catalog.py` — 5 карточек;
- `source/styx_controls.py` — 61 ручка;
- `source/styx_starters.py` — 20 стартовых значений;
- `source/test_zynaptiq_styx_layer.py` — новый аудит слоя;
- `source/build_plugin_navigator.py` — импорт слоёв, версия 3.22.0;
- `source/product_control_maps.py` — карты ручек;
- `source/official_plugin_references.py` — вендоры Zynaptiq и Styx Audio;
- `source/plain_language_guide.json` — 21 новая запись слоя «простым языком»;
- `source/plugin_markers.json` — 21 новый набор маркеров;
- `source/build_windows.py`, `neutralino.config.json`, `README_RU.txt`, `README.md` — версия, счётчики и заметки выпуска;
- обновлены счётчики в Python- и node-тестах.

---

## 5. Проверки

- Python: **18/18** — включая `test_zynaptiq_styx_layer.py` (21 карточка, 223 ручки, 84 рецепта, 84 стартовых значения, официальные ссылки уникальны, маркеры совпадают).
- Node: **6/6** — каталог 1603, 168 семейств, 22 этапа, маркеры 1603, пустой шаблон, гайды, кнопки.
- Сборка: `plugins=1603 families=168 profiles=168 sources=33 chains=99`, `Unknown refs: 0`.
- HTML: 37 774 879 байт (бюджет < 38 000 000).
- Детерминированная сборка: повторный запуск даёт тот же SHA-256.
- `test_update_channel.py` — после записи `latest.json`.

---

## 6. Откат и публикация

- **Откат на 3.21.0:** коммит `7e33845`; папка Google Drive `1Ec8EnMHdt_r0pRXV3XmsUwOLEM_KqVcM`.
- Новая версия публикуется в `01 · Продукт — Plugin Navigator` (`104hZ6oBpmDMFl7k8O4IHYDAKXIMqTtcS`), в отдельную подпапку 3.22.0.
- Файлы релиза, `latest.json`, `CHECKSUMS_SHA256.txt` и отчёт открываются по ссылке «Читатель».
- Точные размеры и SHA-256 — в `current/CHECKSUMS_SHA256.txt` и `latest.json`.

---

## 7. Ограничения

- Zynaptiq не публикует отдельные PDF-мануалы с полным списком диапазонов на своём сайте. Названия ручек взяты с официальных страниц overview/in-depth и Quick Start; для PITCHMAP использован официальный manual v1.6.2. Стартовые значения — практическая точка входа, а не заводские пресеты.
- Для Styx Audio официальные страницы короче: часть модулей Satori Channel описана по названиям и назначению, без опубликованных числовых диапазонов.
- Плагины не проверялись на слух в этой сессии; карточки описывают назначение и безопасный старт, а не гарантируют результат на любом материале.
- Цены и временная акция «Everything Repair» не переносились.
