# Plugin Navigator 3.34.0 — поиск по смыслу и полки Steinberg

**Дата:** 17 октября 2026
**Версия:** 3.34.0 (заменяет 3.33.0)
**Каталог:** 1883 плагина, 134 семейства (70 смысловых + 64 вендорские полки), 13 категорий, 33 источника, 114 цепочек, 22 этапа.

---

## 1. Почему поиск работал плохо

Поиск шёл по строке `p.search` — это весь текст карточки: название, фирма, семейство, тип, категория и **описание**. Любое упоминание слова в описании давало плагин наравне с совпадением в названии.

Пример: запрос `adaptive` возвращал 18 карточек. Настоящих совпадений было два:

| Плагин | Почему совпал |
|---|---|
| **ADAPTIVERB** | название |
| **SUBSPACE** | тип обработки / текст карточки |

Остальные 16 — ревербераторы, у которых слово «adaptive» встретилось в описании (например, «adaptive decay»). Пользователь видел кучу плагинов «не по запросу».

## 2. Как ищет 3.34.0

Поиск разделён на два уровня.

**Главные поля (точное совпадение):**

| Поле | Вес |
|---|---|
| название, полное совпадение | 1000 |
| название, начинается с запроса | 600 |
| название, содержит запрос | 350 |
| фирма | 140 |
| семейство | 100 |
| тип обработки (`kind`) | 80 |
| категория | 55 |
| только описание | 15 |

**Правила:**

1. Запрос режется на слова; при нескольких словах односимвольные отбрасываются, дефисные термины (`pro-r`, `h-reverb`, `de-esser`) остаются одним словом.
2. Чтобы попасть в главный список, **все** слова запроса должны найтись в главных полях. Совпадение только в описании — не главный список.
3. Совпадения только по описанию не выбрасываются: они уходят в свёрнутый блок **«Ещё N по описанию»** под каталогом. В счётчике — `Найдено: N · ещё M по описанию`.
4. Если точных совпадений нет вообще, показываются совпадения по описанию (как раньше), чтобы поиск не отдавал пустоту.

**Проверка на реальных запросах:**

| Запрос | Было | Стало |
|---|---|---|
| `adaptive` | 18 карточек, 16 мусора | 2 точных (ADAPTIVERB, SUBSPACE) + 16 в свёрнутом блоке |
| `pro-r` | размытый список | Pro-R 2 и FabFilter Pro-R первыми |
| `de-esser` | 37 вперемешку | 21 точное совпадение, 16 по описанию |
| `waves h-reverb` | вся линейка Waves | 19 вариантов H-Reverb, первым Waves H-Reverb |

## 3. Полки Steinberg

92 плагина в 11 полках «Steinberg Media Technologies — …» разложены по **37 смысловым семействам**.

| Категория | Семейства |
|---|---|
| Dynamics | Vari-mu и tube compression, Diode-bridge и vintage compression, Multiband и spectral dynamics, Broadband и frequency-dependent transient shaping, Gate и expander, Brickwall limiters, Чистые и универсальные компрессоры |
| EQ и tone shaping | Чистый parametric и dynamic EQ, Pultec и passive EQ, Shelving/BAX, Air/presence, Фильтры и resonators |
| Modulation и stereo | Chorus/flanger/phaser, Tremolo/autopan, Doubling и widening, M/S и stereo matrix, Phase и time alignment |
| Saturation и color | Tube/transformer saturation, Tape machine, Cassette и lo-fi, Overdrive/distortion/fuzz |
| Reverb | Algorithmic reverbs, Convolution, Creative и granular spaces |
| Delay | Универсальные и character delays, Multi-tap |
| Metering | Reference, loudness и spectrum, Workflow и session utilities |
| Guitar | Clean/crunch amps, High-gain amps и suites, Bass amps, Pedals |
| Channel strips | Vocal chains |
| Creative FX | Vocal pitch/formant/resynthesis, Spectral/granular/glitch |
| Cleanup | Pitch correction |

**Спорные случаи проверены по справочнику Cubase:**

- **Raiser** — это лимитер для поднятия громкости, а не «уровневый компрессор» → Brickwall limiters.
- **Squasher** — многополосный компрессор с upward и downward компрессией → Multiband и spectral dynamics.
- **VST Amp Rack** — набор усилителей (Plexi, Plexi Lead, Diamond, Blackface, Tweed, Deluxe), не один усилитель → High-gain amps и suites.
- **MixerDelay** — выравнивание времени/фазы канала, а не дилей-эффект → Phase и time alignment (перенос в «Модуляцию»).
- **Octaver** — субоктавная гитарная педаль → Pedals (перенос в «Гитару»).
- **Lin Dither** — утилита экспорта, а не канал-стрип → Workflow.

## 4. Что стало с полками

- Смысловых семейств: **70**.
- Вендорских полок: **64** (было 75).
- Всего семейств: **134** (было 145).

Оставшиеся полки — честные линейки одного производителя: Voxengo 33, Arturia 31, iZotope 22, TBProAudio 18, Bogren Digital 18, Neural DSP 8. Они не выдают себя за тип обработки: в интерфейсе подписаны как «полка производителя».

## 5. Проверки

- Сборка: `plugins=1883 families=134 sources=33 chains=114`, `Unknown refs: 0`.
- Новый тест `search-test.js` (12 проверок): `adaptive` → ADAPTIVERB первым, Pro-R только в блоке «по описанию»; `pro-r`; `waves h-reverb`; пустой запрос; сброс.
- `Dynamics` остаётся 361 (переносы Steinberg не тронули динамику), `test_secondary_placements.py` проходит.
- Обновлены ожидания по числу семейств: 145 → 134 в пяти слоях и `ui-test-v2.js`.
- Полный прогон `build_and_test.py` — см. итог выпуска.

## 6. Файлы

- `plugin-navigator/current/Plugin_Navigator_Full_v3.34.0.html`
- `plugin-navigator/source/build_steinberg_shelf_map.py`, `steinberg_shelf_map.json`
- `plugin-navigator/source/test-runtime/search-test.js`
- Windows/macOS сборки и `latest.json` — в папке выпуска на Google Drive.

## 7. Что дальше

Остались полки: Voxengo (33), Arturia (31), iZotope (22), TBProAudio (18), Bogren Digital (18), Neural DSP (8) — 130 плагинов. Следующий шаг — Voxengo и Arturia.
