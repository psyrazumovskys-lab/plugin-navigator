# Проверка описаний и инструкций — кампания 3.6

Команда пользователя (10.11.2026): «Нужно проверить все плагины по описанию и
инструкциям. Чтобы было понятным языком и максимально подробно. И соответствовало
информации в сети».

Критерии приёмки: (1) понятный язык; (2) максимальная подробность; (3) соответствие
информации в сети. Объём: все 1543 плагина (365 курированных + 1178 авто-карточек).

## Волна 0 — машинная QA по всем 1543 (10.11.2026)

Инструмент: `source/audit_language_detail.py` (полнота / подробность / понятность;
машинный отчёт `reports/guides_audit_flags.json`). Результаты волны:

Найдено и исправлено:

- **1152 пустых поля tooFar («перебор») у 232 курированных плагинов** — заполнены
  по словарю типовых контролов (272 уникальных имени: Output ×83, Mix ×56,
  HPF/LPF ×44…) + классовые шаблоны + раунд 2 по всем остаткам. Стиль слоя
  сохранён: симптом → действие («Клип или „громче значит лучше“ — вернуть запас
  и сравнить на одной громкости»).
- **Тонкие plain (<25 символов) у контролов: 3426 → 703.** 2723 расширены
  содержательными текстами; исправлены 32 смысловых промаха автоматического
  классификатора (шкалы измерений получили тексты про высоту нот — возвращены
  правильные формулировки).
- **40 коротких what** у вариантных авто-карточек (Waves Q/REQ/Sibilance/TrueVerb/
  SuperTap… в Mono/Stereo/Live-версиях) расширены до полных предложений.
- 1 отсутствующий пробел после запятой (C1 comp-sc) исправлен; смешанных алфавитов
  («caracterой»-класс) 0; дублей слов 0; двойных пробелов 0.

Инварианты после волны: 1543 плагина, 7373 контрола, пустых tooFar 0,
описаний у всех 1543 нет пустых, diff/what/why/hear заполнены у всех.

Остаток (осознанный, добирается в следующих волнах):

- thin_control 703 — короткие, но осмысленные тексты (хвост уникальных имён
  контролов); расширяются по кластерам вместе с web-сверкой.
- long_sentence 191 из 12 898 (1.5 %) — волна ясности: разборка и перефраз
  самых длинных предложений.
- english_run 384 — преимущественно имена продуктов в поле diff (по дизайну
  имена остаются английскими); выборочная ручная разборка.
- thin_desc 58 — однострочные описания авто-карточек, по факту корректные;
  проверяются web-волнами.

## План волн 1+

- Волна 1: курированные 365 — сетевая сверка описаний и инструкций по кластерам
  (FabFilter, Waves, Soundtoys, iZotope, SSL, UAD, Arturia, Overloud, Valhalla,
  TBProAudio и др.) — методика как у верификации маркеров.
- Волна 2: авто-карточки с индивидуальными описаниями (312) — выборочная
  сетевая сверка по вендорам.
- Волна 3: длинные предложения (191) и english_run (384) — ясность формулировок.
- Релиз: по завершении кампании (кандидат 3.6.0) — полная сборка, тесты,
  выкладка Drive + каталог по накатанному конвейеру.

## Волна 1 — исправления по отчёту + free-статусы + Waves-варианты (10.11.2026, команда «Делай»)

Исправлено 9 карточек (все — по сетевым источникам):

- **NLS Buss Stereo/Mono**: консоли исправлены на SSL 4000 G (Mark «Spike» Stent),
  EMI TG12345 Mk IV (Mike Hedges), кастомная Neve 5116 (Yoad Nevo) — Sweetwater,
  Mixonline, B&H, KVR.
- **Abbey Road J37 Tape Mono/Stereo**: скорости 15/30 → 7.5/15 ips; плёнки
  EMI 888/811/815 — Sweetwater, pluginlib.
- **Magma Lil Tube Mono + BB Tubes diff**: снят «бесплатный» (промо Black Friday
  2022) — rekkerd.
- **CLA EchoSphere Mono/Stereo**: снят «бесплатный подарок» — сейчас продаётся в
  наборе CLA Epic (был бесплатным только в промо 2020) — vst3s, Gearspace.
- **Abbey Road Chambers**: пространства исправлены (камера Studio Two, Mirror
  Room, Stone Room Olympic — живая каменная, большие барабаны), S.T.E.E.D. =
  Send. Tape. Echo. Delay., петля REDD → дилей → RS106/RS127 — Sweetwater.

Free-волна: 72 упоминания → ~35 реальных заявлений. Подтверждены сетью:
StudioRack (бесплатный), bx_megasingle (PA Free), Double Dare (Canvas Audio),
Chance (Friendgineer Labs), RESTRUKT (DSPTone), DUEL LT (Audiorift); стабильные
бесплатные линейки (Voxengo, TBProAudio, Valhalla, bx_solo/subfilter/cleansweep,
SPL Free Ranger, Ozone Imager, Youlean base, Soundshed, Gateway) приняты без
изменений. Устаревших статусов после EchoSphere/Lil Tube не осталось.

Waves-варианты: Space Rider подтверждён (3 эффекта с нуля + Rider-морфинг),
CLA-3A (LA-3A оптический) подтверждён, Kramer 15/7.5 ips подтверждён ранее.

Остаток кампании: полная сверка курированных 365 по кластерам вендоров,
авто-описания (312), ясность (191 длинное предложение), подробность
(703 тонких plain + 146 коротких what). Затем релиз 3.6.0.

## КАМПАНИЯ «ЕДИНАЯ ГЛУБИНА» (решение пользователя, 10.11.2026)

«Все плагины должны быть одинаково сделаны. Нужно чтобы все плагины были
сделаны одинаково глубоко и понятно. Никаких автокарточек» + «одинаковая
сетевая проверка всех без деления».

Стандарт для каждого из 1543: settings 3+ (рецепты со значениями и контролем),
fullDescription, whyChoose, bestFor/notFor, placement/routing, official links,
маркеры, plain-слой. Механизм: `source/unified_curation.json` (v1) + блок
слияния в билдере; `coverage.unifiedDepth` — счётчик; флаг `unified` у карточки.
Честность переходного периода: бейдж «АВТО» и дисклеймеры показываются только
у карточек, ещё не прошедших уравнивание (`autoCard && !unified`). Финальный
релиз убирает деление из статистики и интерфейса полностью.

Порядок: волна = вендор = проверка сети + углубление одновременно.
Волны: Waves (705) → Plugin Alliance (161) → Steinberg (92) → Voxengo (46) →
Arturia (39) → iZotope (34) → TBProAudio (24) → Bogren (18) → MtM (11) →
Overloud (10) → Neural DSP (9) → Valhalla (9) → малые.

### Партия 1 — Waves Q/REQ/SSLEQ/Q-Clone: 25/1178 (10.11.2026)

- Q1–Q10 Mono/Stereo (14): один продукт Q10 (1993, первый paragraphic-EQ
  плагин; 6 типов кривых, ±18 дБ, 16 Гц–16 кГц, пропорциональный Q) —
  waves.com/plugins/q10-equalizer + официальный PDF-гайд.
- REQ 2/4/6 Mono/Stereo (6): Renaissance Equalizer, компоненты mono/stereo ×
  2/4/6 полос ровно по мануалу; асимметричные колокола (подъём шире выреза),
  16 Гц–21 357 Гц шаг 1/16 тона — waves.com/plugins/renaissance-equalizer.
- SSLEQ Mono/Stereo (2): = SSL G-Equalizer (набор SSL 4000): 4 полосы, shelf
  края, середины 200 Гц–2.5 кГц / 600 Гц–7 кГц, кнопки ÷3/×3 —
  waves.com/plugins/ssl-g-equalizer.
- Q-Clone Mono/Stereo + Q-Capture Mono (3): система переноса кривых железного
  EQ (захват через Q-Capture) — waves.com/plugins/q-clone.

Каждая карточка: 3 рецепта (sweep & cut / воздух / муть — адаптированы под
семейство), полные описания, официальные ссылки. Статусы рецептов честные:
«Curated starting point (family-informed)». Интеграция: билдер сливает
unified_curation.json, тесты — новые инварианты (settings>=3, official,
guide-поля), инвариант «у авто только plain» заменён на «plain либо полный
унифицированный набор». Сборка и ВСЕ тесты PASS (включая ui-test против
свежего HTML). Релизные артефакты current/ не тронуты — релиз 3.6.0 по
завершении кампании.

Остаток: 1153 карточки.

### Партия 2 — мега-заход: +296 (итого 321/1178, 27%) — 10.11.2026

Команда пользователя: «Попробуй сделать побольше карточек сразу». Два метода:

**Вывод из курированных близнецов — 240 карточек.** 214+26 авто-вариантов
(Mono/Stereo/Live/5.0/LT/long/comp-sc) — варианты продуктов, у которых уже есть
курированная карточка с проверенными фактами: H-Reverb/H-Delay/H-Comp, C1/C4/C6,
CLA-2A/3A/76, API 2500/550A/550B/560, L1/L2/L3/L3-16/L3-LL, TrueVerb, RVerb
(=Renaissance Reverb), RCompressor, RVox, RBass, RDeEsser, Sibilance, F6,
NS1, OVox, Doubler, SuperTap, UltraPitch, MondoMod/Morphoder/MetaFlanger,
OneKnob (7 продуктов), Kramer-серия, Eddie Kramer BA/DR/GT/VC, JJP-серия (7),
Greg Wells-серия, Maserati-серия, MannyM-серия, Abbey Road (TG Mastering/
Saturator/J37/Plates/RS56/Studio 3/Chambers), Scheps 73/Particles, CLA-серия,
Vocal Rider, Waves Tune (+LT/Real-Time), Clarity Vx, PuigChild, Center, DeBreath,
DeEsser, LoAir, MaxxBass/MaxxVolume, MV2, Smack Attack, Torque, Vitamin, W43,
InPhase. Вариант получает префикс о формате; факты, ссылки и рецепты — из
курированной карточки (сетевая проверка выполнена при её курировании).

**Свежие по сетевым волнам — 56 карточек (9 продуктов, 9 поиск-волн):**
- Curves Equator/AQ/Resolve ×4 (12): подавитель резонансов с Learn / автономный
  EQ (генеративный ИИ, 5 вариаций, Smart Tilt, Offset) / размаскировка с
  сайдчейн-связкой — Waves, audioxpress, форум Waves.
- X-Click/X-Crackle/X-Hum/X-Noise/Z-Noise ×2 (10): набор Restoration —
  по официальному описанию и ритейлерским сводкам.
- Abbey Road Reel ADT ×6 + ADT2V ×4: ADT Кена Таунсенда (Lennon/Beatles),
  2 деки, Varispeed (ручной/LFO 5 форм/random/синх), ADT2V — два голоса.
- Silk Vocal ×4: 2000 полос анализа, Low/Mid/High + Dynamics, male/female,
  HPF 60 Гц, Speed/Precision, Delta.
- Abbey Road RS124 ×2: Altec 436B, ~25 юнитов, бас Маккартни («Come Together»),
  15–20 дБ GR, Studio/Cutter, Super Fuse — waves.com, SOS, gearnews.
- Abbey Road REDD.17 ×2 и REDD.37.51 ×2: консоли REDD (V72 против REDD.47,
  Pop/Classic EQ: колокол 5 кГц против полки 10 кГц, Bass Lift) — waves.com.
- OneKnob Pumper ×2: мгновенный дакинг, 10 ритмов 1/32–такты, 3 смещения.
- InTrigger ×6: умный замены барабанов 2025 (авто-порог, Onset Gate, COSMOS,
  8 слоёв, Humanize, + Live-версия) — sonicstate, SOS, rekkerd.
- PAZ ×6: психоакустический анализатор (полосы слуха, Stereo Position,
  Peak/RMS, бит-прозрачен) — официальный PDF-мануал.

Интеграция: unified_curation.json = 321 запись; coverage.unifiedDepth = 321;
сборка и ВСЕ тесты PASS (включая ui-test против свежего HTML и инварианты
settings>=3/official/полноты для каждой unified-карточки). Релизные артефакты
current/ не тронуты.

Остаток: 857 карточек. Следующие кластеры Waves: GTR-серия, Voltage-ампы,
Retro Fi, Lofi Space, Kaleidoscopes, MetaFilter, Doubler2/4, RChannel, NX,
B360, WLM, Immersive Wrapper, TG Meter Bridge, REDD-хвосты, King's Mics,
Vinyl, EMI TG12345; далее Plugin Alliance (161) и остальные вендоры.



