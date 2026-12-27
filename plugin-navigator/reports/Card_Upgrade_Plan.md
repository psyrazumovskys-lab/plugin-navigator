# План переработки карточек Plugin Navigator
> Полный план по всем автоматическим карточкам (1855 из 1911) — в `reports/Auto_Cards_Plan.md`,
> очередь партий — `reports/Auto_Cards_Queue.csv`.

Дата: 17.10.2026. Основание: разбор карточки HG-2 (ручки не соответствовали плагину) и эталонный формат описания, заданный пользователем на примере Looptrotter SA2RATE 2.

## 1. Проблема, которую решаем

Сейчас карточка отвечает на вопрос «что это», но не на вопрос «как этим пользоваться»:

- ручки часто взяты из шаблона семейства, а не из плагина (у HG-2 были выдуманные Mode / Character, Bias / Flux / Speed);
- нет порядка действий и цифр — «начните до слышимого изменения» бесполезно;
- не описаны блоки интерфейса (L/R, LINK, M/S), из-за чего дублирующиеся ручки путают;
- нет блока «с чего начать прямо сейчас» под конкретную задачу.

## 2. Целевой формат карточки (эталон — SA2RATE 2)

1. **Как проходит сигнал** — цепочка внутри плагина одним предложением.
2. **Из чего состоит интерфейс** — блоки как на экране, с пояснением, что где и почему ручки дублируются.
3. **С чего начать прямо сейчас** — 4–7 шагов с конкретными значениями под типовую задачу.
4. **Ручки** — название · что делает · что слышно · старт · что будет, если перекрутить.
5. **Порядок настройки** — 6–8 шагов от нейтрали до финальной проверки.
6. **Частые ошибки** — 2–4 пункта с «как правильно».
7. **Источник** — ссылка на официальную документацию и дата сверки.

Требования к качеству:

- названия ручек совпадают с реальным GUI, а не с семейством;
- если мануала нет — карточка честно помечает «по странице продукта» и не выдумывает органы управления;
- стартовые значения конкретные (числа, положения, частоты), а не «по вкусу»;
- для стереоприборов явно описаны LINK и режимы L/R — M/S.

## 3. Охват

| Уровень | Что это | Карточек | Формат |
|---|---|---|---|
| A | Список пользователя (183 позиции, ~174 эффекта) | ~174 | Полный: все 7 блоков, сверка по мануалу/странице продукта |
| B | Курируемые карточки с официальным мануалом вне списка | ~500 | Полный, по мере наличия документации |
| C | Остальные карточки | ~1200 | Описание + «как проходит сигнал» + универсальный порядок для семейства + честная пометка |

Инструменты (Kontakt 8, Serum, Vital, Analog Lab V, EZkeys, SE-CHOIR, Falcon, UVI Player, TONE3000) не добавляются — по решению пользователя.

## 4. Очереди работ

### Очередь A — список пользователя (приоритет)

| № | Партия | Состав | Карточек | Статус |
|---|---|---|---|---|
| A1 | EQ | HG-2 (эталон), Pro-Q 4, smart:EQ 4, Gullfoss, Gullfoss Master, soothe2, Maag EQ4, BAX EQ Master, BAX EQ Mix, SA2RATE 2 | 10 | сделано |
| A2 | EQ, продолжение | Kirchhoff-EQ, EQ SITRAL-295, Millennia NSEQ-2, SPL PQ, SPL Passeq, AMEK EQ 200, AMEK EQ 250, Natalus DSCEQ, LTL Chop Shop EQ, Knif Soma, Carve EQ, DSEQ3, TEOTE, RESO | 14 | **14 / 14 ✅** |
| A3 | Компрессоры | Pro-C 3, XTComp, FET-76, VCA-65, MC77, MU-66, VSC-2, SPL IRON, Opticom XLA-3, Lindell 254E, NEOLD U2A — готовы; остались Bettermaker ×2, OmniTec-436C, Magic Buss, Spectra 610, The Compressor Code, GilderComp, C502V, SA2RATE 2-компрессия | 20 | 11 / 20 |
| A4 | Многополосная динамика и лимитеры | Pro-MB, Pro-L 2, DynOne3, Ozone 12 Dynamics, Multiband Dynamics, Multipass, bx_XL V3, Lindell MBC, LimitOne, Elephant, OVC-128, smart:limit, bx_clipper, Vertigo VSS-2 | 14 | **14 / 14 ✅** |
| A5 | Транзиенты, гейты, панч | Transient Designer Plus, nvelope, PUNCH, G8, DrumXchanger, Peakbuster, spiff, Attacker Plus, bx_boom V3, Vitalizer MK3-T (как тон-инструмент) | 10 | — |
| A6 | Сатурация и дисторшн | Decapitator, Tape J-37, Tape Face, SILVER BULLET mk2, Magnetite, VariSaturator, HG-2MS, HG-2 (готово), Iron Deck, True Iron, TUVI, Forge, VSM-3, Dist TUBE-CULTURE, Dist OPAMP-21, Warmifier, Devil-Loc Deluxe, Diodrive, bx_distorange | 19 | — |
| A7 | Чистка, де-эссеры, вокал, бас | PITCHMAP, Pro-DS, SPL De-Esser Dual-Band, UNVEIL, UltraVox 2, Ozone 12 Clarity, Mantra, VocAlign, GilderVox, 902 De-esser, IRDX Core, BASSROOM, Bass Mint, Indent 2, Dent 2, Ampeg SVTVR | 16 | — |
| A8 | Реверб, дилей | ValhallaVintageVerb, ValhallaPlate, Pro-R 2, smart:reverb 2, SPRING-636, LX-24, RO-SPR, Convolve, Supermassive, GilderVerb, LIL PLATE, Room Service, ValhallaRoom, EchoBoy, ValhallaDelay, Timeless 3, FreqEcho, TAPE-201, BRIGADE, ExoDelay | 20 | — |
| A9 | Модуляция, стерео, метры, утилиты | WIDE, Spatifier, MSED, PHA-979, StageOne2, Neutron 5 Phase, Rotary CLS-222, SpaceModulator, kHs Chorus, kHs Ensemble, Chorus JUN-6, Flanger BL-20, kHs Disperser, bx_shredspread, SPAN Plus, Youlean LM2, MetricAB, Tonal Balance 3, true:balance, ISOL8, ABLM2, Correlometer, Violet Crown, Thunderbuss Mix, bx_refinement V3 | 25 | — |
| A10 | RX 12 (16 модулей) | De-click, De-clip, De-crackle, De-hum, De-ess, De-plosive, De-bleed, Breath Control, Mouth De-click, Voice De-noise, Spectral De-noise, De-reverb, Dialogue Isolate, Music Rebalance, Guitar De-noise, Repair Assistant | 16 | — |

Итого по очереди A: ~174 карточки.

### Очередь B — курируемые карточки с мануалами

Идём по вендорам и семействам, 12–15 карточек за партию. Приоритет — тем, у кого мануал уже привязан в карточке (716 точных официальных страниц).

### Очередь C — остальное

Для карточек без документации: описание, «как проходит сигнал» по типу прибора, универсальный порядок настройки семейства и честная пометка уровня данных. Выдуманные ручки удаляются.

## 5. Порядок работы над партией

1. Собрать факты: официальный мануал / страница продукта, названия органов управления.
2. Разложить интерфейс на блоки (верх/центр/низ, L/R, LINK, M/S).
3. Написать 6 блоков карточки по формату SA2RATE 2.
4. Синхронизировать слой «простым языком» (та же терминология).
5. Сборка `build_plugin_navigator.py` + прогон тестов.
6. Коммит и пуш после каждой партии.

## 6. Критерии готовности

- нет ручек, которых нет в плагине (проверяется тестом `test_plain_language.py`);
- у каждой карточки очереди A есть все 7 блоков и ссылка на источник;
- «С чего начать» содержит числа, а не общие слова;
- стартовые значения и порядок настройки не противоречат мануалу;
- сборка детерминирована, полный прогон `build_and_test.py` зелёный.

## 7. Релизы

- **3.37.0** — очередь A целиком (список пользователя) + публикация на Drive.
- **3.38.0+** — очередь B партиями по семействам.
- **3.39.0** — очередь C (честные карточки без выдуманных ручек).
