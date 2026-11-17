# Plugin Navigator 3.20.0 — Acon Digital Acoustica 8 Ultimate

**Дата:** 17 октября 2026  
**Версия:** 3.20.0  
**Предыдущая версия:** 3.19.0 (коммит `bef152b`)  
**Ветка:** `arena/3088bf19-arena-ai-plugin`

---

## 1. Что сделано

В каталог добавлена вся редакция **Acon Digital Acoustica 8 Ultimate** — 30 отдельных продуктов. Сводные бандлы (Restoration Suite 3, Mix & Mastering, Dialogue Cleaning) отдельными карточками не добавлялись: они состоят из тех же плагинов и дали бы дубли.

Каждый продукт получил тот же слой, что и остальные 1544 карточки:

- официальную страницу продукта Acon Digital и общий manual hub;
- полное описание, «почему выбрать», «кому подходит», «кому не подходит»;
- место в цепочке, routing и применение по 33 источникам;
- маркеры сложности, статуса и характеров;
- карту конкретного продукта: **214 ручек** с ролью, «что слушать» и стартовым значением;
- **4 стартовые настройки** на продукт — 120 рецептов;
- слой «простым языком»: what / why / hear / diff и 3–4 ключевые ручки без жаргона;
- отдельные стартовые значения продукта — **114 пар «ручка: значение»**.

Итоговые счётчики сборки: **1574 плагина, 167 семейств, 33 источника, 99 цепочек**. В интерфейсе — «N из 1574».

---

## 2. Состав: 30 продуктов

| Продукт | Категория | Семейство | Ручек | Рецептов |
|---|---|---|---:|---:|
| DeNoise 3 | Cleanup и restoration | Noise, breath и de-reverb | 9 | 4 |
| DeHum 3 | Cleanup и restoration | Noise, breath и de-reverb | 10 | 4 |
| DeClick 3 | Cleanup и restoration | Noise, breath и de-reverb | 8 | 4 |
| DeClip 3 | Cleanup и restoration | Noise, breath и de-reverb | 7 | 4 |
| DeVerberate 3 | Cleanup и restoration | Noise, breath и de-reverb | 11 | 4 |
| DeFilter | EQ и tone shaping | Чистый parametric и dynamic EQ | 8 | 4 |
| DeEss:Dialogue | Cleanup и restoration | De-essers | 6 | 4 |
| DePlosive:Dialogue | Cleanup и restoration | Noise, breath и de-reverb | 4 | 4 |
| DeWind:Dialogue | Cleanup и restoration | Noise, breath и de-reverb | 4 | 4 |
| DeRustle:Dialogue | Cleanup и restoration | Noise, breath и de-reverb | 4 | 4 |
| DeBuzz:Dialogue | Cleanup и restoration | Noise, breath и de-reverb | 4 | 4 |
| DeClick:Dialogue | Cleanup и restoration | Noise, breath и de-reverb | 5 | 4 |
| DeBird | Cleanup и restoration | Noise, breath и de-reverb | 4 | 4 |
| Extract:Dialogue 2 | Cleanup и restoration | Noise, breath и de-reverb | 6 | 4 |
| Remix | Creative FX и sound design | Stem separation и drum production | 4 | 4 |
| Remix:Drums | Creative FX и sound design | Stem separation и drum production | 5 | 4 |
| DeBleed:Drums | Cleanup и restoration | Noise, breath и de-reverb | 5 | 4 |
| Equalize 2 | EQ и tone shaping | Чистый parametric и dynamic EQ | 11 | 4 |
| Dynamics | Dynamics | Чистые и универсальные компрессоры | 12 | 4 |
| Multiband Dynamics | Dynamics | Multiband и spectral dynamics | 11 | 4 |
| Limit | Dynamics | Brickwall limiters | 9 | 4 |
| Dither | Metering и utility | Workflow и session utilities | 5 | 4 |
| Verberate 2 | Reverb | Algorithmic reverbs | 14 | 4 |
| Verberate Immersive 2 | Reverb | Algorithmic reverbs | 14 | 4 |
| Convolve | Reverb | Convolution, rooms и monitoring spaces | 5 | 4 |
| Multiply 2 | Modulation и stereo | Chorus, flanger и phaser | 10 | 4 |
| Vitalize | EQ и tone shaping | Air, presence и high-frequency tone | 4 | 4 |
| Phono Filter | EQ и tone shaping | Фильтры и resonators | 4 | 4 |
| Acoustica ARA2 | Metering и utility | Workflow и session utilities | 5 | 4 |
| Link | Metering и utility | Workflow и session utilities | 6 | 4 |

Распределение по категориям: Cleanup и restoration — 14, EQ и tone shaping — 4, Dynamics — 3, Reverb — 3, Metering и utility — 3, Creative FX и sound design — 2, Modulation и stereo — 1.

### Решения по спорным местам

- **DeBleed:Drums — не «разделение стемов», а чистка.** Плагин удаляет mic bleed из микрофона выбранного барабана, поэтому стоит в Cleanup и restoration / Noise, breath и de-reverb. Это не меняет его карточку и ручки.
- **Remix и Remix:Drums — Creative FX.** Это инструменты пересборки и sound design, а не восстановление.
- **Dither, ARA2, Link — Metering и utility.** Dither — экспортная утилита, ARA2 и Link — интеграция с DAW, а не обработка звука.
- **Редакторные модули Acoustica не добавлены.** Rotate Phase, Normalise, Echo, Chorus, Modulate, Time Stretch, Transpose и Harmonise — функции редактора, а не отдельные плагины.
- **Сводные бандлы не добавлены.** Иначе один и тот же DeNoise 3 попадал бы в каталог дважды — как продукт и как часть Restoration Suite 3.

---

## 3. Сверка с официальными источниками

Проверялись 30 страниц руководства Acoustica 8 и страница состава редакций. Для каждой карточки ссылка на свою страницу хранится в `source/acoustica_catalog.py`; общий hub — `https://acondigital.com/help/acoustica8/`.

| Что сверено | Официальный источник | Результат в программе |
|---|---|---|
| Состав Ultimate | `https://acondigital.com/help/acoustica8/included-plug-ins/` | 30 отдельных продуктов; бандлы не дублируются |
| DeNoise 3 | `/help/acoustica8/denoise3/` | Automatic (ML) и Manual, Noise Profile, Soft Knee, Reaction Time, Noise Floor, Reduction Curve, M/S, Solo Noise, Analyze |
| DeHum 3 | `/help/acoustica8/dehum3/` | Automatic / Precision / Notch, Frequency 50/60, Sensitivity, Adaptivity, Harmonics, Odd Harmonics, M/S, Solo Hum |
| DeClick 3 | `/help/acoustica8/declick3/` | Crackle / Click / Thump Sensitivity, Click Expand, Time Skew, Thump Cut-off, M/S, Solo |
| DeClip 3 | `/help/acoustica8/declip3/` | Positive / Negative Threshold, Link, Detect, Input / Output Gain, Quality |
| DeVerberate 3 | `/help/acoustica8/deverberate3/` | Voice / Other, Sensitivity, Reverb Time, Input Reverb Level, ER Learn, Dry / Reverb, Spectral Smoothing, Difference Monitoring |
| DeFilter | `/help/acoustica8/defilter/` | Learn, Filter Length, Signal Level Threshold, Target EQ Profile, Emphasis Curve, Master Gain, Save / Load Reference |
| Dialogue Cleaning | `/help/acoustica8/deessdialogue/`, `/deplosivedialogue/`, `/dewinddialogue/`, `/derustledialogue/`, `/debuzzdialogue/`, `/declickdialogue/`, `/debird/` | Threshold / Reduction / Tame, Sensitivity Curve, Noise Floor, Solo Noise, Detection Frequency, EQ Toggle |
| Extract:Dialogue 2 | `/help/acoustica8/extractdialogue2/` | Voice / Noise / Reverb, Solo / Mute, Sensitivity Curve, EQ Toggle, Filter Bands |
| Remix | `/help/acoustica8/remix/` | 5 стемов, Stem Gain, Solo / Mute, Sensitivity, Stem Level Meters |
| Remix:Drums | `/help/acoustica8/remixdrums/` | 6 стемов, Stem Gain / Pan, Sensitivity, Multi-channel Outputs |
| DeBleed:Drums | `/help/acoustica8/debleeddrums/` | Drum Type, Trigger Threshold, Floor, Sensitivity, Visualization |
| Equalize 2 | `/help/acoustica8/equalize2/` | до 12 полос, Frequency, Band Gain, Bandwidth, Resonance, Slope, Filter Type, Channel Mode, Master / Auto Gain, Phase Mode |
| Dynamics | `/help/acoustica8/dynamics/` | Threshold, Ratio, Range, Knee, Attack, Release, Auto-Release, Hold, Make-up, Latency, Linking, Mix |
| Multiband Dynamics | `/help/acoustica8/multibanddynamics/` | 4 полосы, 3 кроссовера, Slope, Phase Mode, Latency, Linking, Band Threshold / Ratio и per-band controls |
| Limit | `/help/acoustica8/limit/` | Pre-Compressor и Peak Suppression, Input / Output, Attack, Release, Look ahead, Linking, Oversampling 2x / 4x |
| Dither | `/help/acoustica8/dither/` | Target Resolution, Noise Shaping, Dither Level, Filter Length, Max. Noise Shaping |
| Verberate 2 | `/help/acoustica8/verberate2/` | Vivid / Legacy Hall, ER Boost, Room Size, Pre-Delay, Stereo Spread, Dispersion, Swirl / Bloom, Decay Editor, Output EQ |
| Verberate Immersive 2 | `/help/acoustica8/verberate2-immersive/` | 3D-паннеры Dry / ER / Reverb, до 9.1.6, Algorithm, Reverb Time, Pre-Delay, Stereo Spread, Decay Editor, Input / Output EQ |
| Convolve | `/help/acoustica8/convolve/` | IR File, Topology Mono / Parallel / Matrix, Dry / Reverb, Pre-Delay 0–1000 мс |
| Multiply 2 | `/help/acoustica8/multiply2/` | Dry / Effect, FM и AM rate / depth, Voice Count до 6, Stereo Spread, Pre-Delay, EQ |
| Vitalize | `/help/acoustica8/vitalize/` | Dry, Vitalize Level, Output EQ Low Cut / Low Shelf / High Shelf / High Cut |
| Phono Filter | `/help/acoustica8/phonofilter/` | Filter Mode, Standard RIAA / PCM, Output Level, Time Constants T1 / T2 / T3 |
| Acoustica ARA2 | `/help/acoustica8/the-acoustica-ara-plug-in/` | ARA2 Insert, Clip Editor, Render Changes, Host Assignment |
| Link | `/help/acoustica8/the-pro-tools-link-tool/` | AudioSuite > Other > Acoustica 8 Link, Send / Edit / Render |

### Что подтверждено и учтено в стартовых значениях

- **DeNoise 3:** Automatic не требует профиля; Manual использует Noise Profile, Soft Knee и Reaction Time. Старт — Automatic, Noise Floor поднимается до исчезновения artifacts.
- **DeHum 3:** три режима, 50/60 Гц, гармоники и Odd Harmonics. Старт — Automatic, частота по сети, гармоники по видимому спектру.
- **DeClick 3:** отдельные алгоритмы для треска, щелчков и низких хлопков. Старт — минимальная чувствительность, которая убирает треск.
- **DeClip 3:** Detect находит пороги и Output Gain; Link связывает верхний и нижний пороги. Старт — Detect + Link.
- **DeVerberate 3:** Voice — AI для речи, Other — ручная оценка реверба; ER Learn и Difference Monitoring. Старт — Voice, Sensitivity 0%, Reverb Level −48 dB для Other.
- **DeFilter:** Learn 15–30 секунд, Target EQ Profile (Speech / Music / Automatic), Emphasis Curve, Master Gain. Старт — Learn на busy material.
- **Extract:Dialogue 2:** три компонента и отдельные sensitivity / EQ. Старт — Voice 0 dB, Sensitivity 0%.
- **Remix / Remix:Drums:** 5 и 6 стемов, Sensitivity 0% — обученная сеть, выше — больше spill. Multi-channel outputs не зависят от внутренних фейдеров.
- **DeBleed:Drums:** Drum Type, Trigger Threshold по самым тихим полезным ударам, Floor −60 dB, Sensitivity 0%.
- **Equalize 2:** до 12 полос, Slope 3–120 дБ/окт, minimum / linear / mixed phase. Старт — 1–3 полосы, ±1–4 dB, Minimum для трека.
- **Dynamics / Multiband / Limit:** стартовые 2:1–4:1, Attack 10–40 мс, Release 150–300 мс; для Limit — 1–3 dB GR и oversampling на финале.
- **Verberate 2 / Immersive 2:** Vivid Hall, Pre-Delay 10–40 мс, Stereo Spread, ER и Decay Editor; в Immersive — 3D-паннеры. Старт — Dry −48 dB на send, Reverb 0 dB.
- **Convolve:** Matrix — true stereo; Pre-Delay 10–40 мс. Старт — Matrix.
- **Multiply 2:** до 6 голосов, FM / AM, Spread. Старт — 2–3 голоса, малая модуляция, Spread 30–70%.
- **Vitalize:** гармоническая добавка, а не EQ-подъём. Старт — Dry 0 dB, Vitalize −6 dB, Low Cut 100–200 Гц.
- **Phono Filter:** De-emphasis / Emphasis и PCM. Старт — De-emphasis + RIAA, Output Level по level-match.
- **ARA2 / Link:** ARA2 ставится первым слотом, Link работает через AudioSuite и Render; это не обработка звука.

Все четыре рецепта продукта используют один и тот же проверенный старт продукта. Это точка входа, а не обещание четырёх разных пресетов; тексты рецептов объясняют, зачем менять параметры дальше.

---

## 4. Что изменено в коде

- `source/acoustica_catalog.py` — 30 карточек, семейства, `ACOUSTICA_USES`.
- `source/acoustica_controls.py` — 214 ручек по продуктам.
- `source/acoustica_starters.py` — 114 стартовых значений; имена совпадают с картой продукта.
- `source/plain_language_guide.json` — 30 записей слоя «простым языком» (1574 всего).
- `source/product_control_maps.py` — подключение карт Acon.
- `source/official_plugin_references.py` — `Acon Digital` в `VENDORS`.
- `source/plugin_markers.json` — 30 записей, всего 1574.
- `source/build_plugin_navigator.py` — импорт каталога, вставка карточек, семейства, применения, стартовые значения, версия 3.20.0.
- `source/beginner_plugin_copy.py` — отдельные понятные описания для Remix, Remix:Drums, DeBleed:Drums, Dither, ARA2, Link, Vitalize, Phono Filter и DeFilter; подсказка для stem-семейства.
- Тесты: `test_acoustica_layer.py` (новый), обновлены счётчики в `test_picker_coverage.py`, `test_plugin_guides.py`, `test_design_audit.py`, `test_chain_skeletons.py` и шести node-тестах.

---

## 5. Проверки

- Python: **16/16** — включая `test_acoustica_layer.py` (30 карточек, 214 ручек, 120 рецептов, 114 стартовых значений, все имена входят в карту продукта, официальные ссылки уникальны).
- Node: **6/6** — каталог 1574, 167 семейств, 22 этапа в окне выбора, маркеры 1574, пустой шаблон, гайды, кнопки.
- Сборка: `plugins=1574 families=167 profiles=167 sources=33 chains=99`, `Unknown refs: 0`.
- HTML: 36 714 999 байт.
- Детерминированная сборка: повторный запуск даёт тот же SHA-256.

---

## 6. Откат и публикация

- **Откат на 3.19.0:** коммит `bef152b`; папка Google Drive `1xJYvxEIT0wl6oZzsa_gzlKy4vI9AxbuB`.
- Новая версия публикуется в `01 · Продукт — Plugin Navigator` (`104hZ6oBpmDMFl7k8O4IHYDAKXIMqTtcS`), в отдельную подпапку 3.20.0.
- Файлы релиза, `latest.json`, `CHECKSUMS_SHA256.txt` и отчёт открываются по ссылке «Читатель».
- Точные размеры и SHA-256 — в `current/CHECKSUMS_SHA256.txt` и `latest.json`.

---

## 7. Ограничения

- Acon Digital не публикует отдельные страницы для каждого редакторного модуля Acoustica; такие модули в каталог не входят.
- Часть стартовых значений — практическая точка входа по руководству, а не заводской пресет: у Acon для многих параметров нет одного «правильного» значения.
- Плагины Acon не проверялись на слух в этой сессии; карточки описывают назначение и безопасный старт, а не гарантируют результат на любом материале.
