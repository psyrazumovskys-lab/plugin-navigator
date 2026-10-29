# Кампания «Простым языком» — трекер прогресса

Цель (решение пользователя, 28.10.2026): подробная простая инструкция понятным русским языком для ВСЕХ плагинов до выпуска новой версии. Релиз — только когда готово всё. Тексты пишет ассистент (не Groq), с проверкой по интернет-источникам (официальные мануалы вендоров — главный источник, обзоры — второй). Все ручки, каждая хотя бы кратко.

## Объём

| Категория | Сколько | Что делаем |
|---|---|---|
| ВСЕ плагины (курированные + из отчёта Cubase) | 1543 | ПОДРОБНЫЕ карточки одной глубины (решение пользователя от 28.10: «хочу подробные по каждому, чтобы не додумывать»): what/why/hear/diff + все ручки: plain → turn → start → tooFar |
| Блок «Чем отличается от похожих» | в каждой карточке | 2–4 ближайших плагина из каталога и конкретная разница между ними |

Итого текстов: ~1543 подробных карточек (5 блоков каждая) + ~3700 описаний ручек. Никаких «коротких одним предложением» — отменено пользователем.

## Стандарт записи

- `what` — что это и как устроено, 2–5 предложений без жаргона. БЕЗ метафор и литературных украшений (правило пользователя после ревью Pro-C 2: «простым словом, но понятным, без особых украшений»);
- `diff` — ОБЯЗАТЕЛЬНО: чем отличается от 2–4 похожих плагинов каталога (правило пользователя от 28.10: «чем два похожих плагина отличаются»);
- `why` — зачем берут, типичные задачи;
- `hear` — что услышишь на слух после включения;
- ручка: `plain` (что делает по-человечески) → `turn` (что слышишь, когда крутишь) → `start` (куда начинать) → `tooFar` (как понять, что перебрал; может быть пусто);
- `sources` — источники проверки, обязательно для полных карточек: официальный мануал + обзоры (MusicRadar, SOS, SonicScoop, MixOnline и т. п.) — из обзоров берутся конкретные цифры и приёмы;

## Файлы

- Данные: `source/plain_language_guide.json` (плагины в `plugins`, семейства в `families`);
- Слияние и UI: `source/build_plugin_navigator.py` (панель «Простым языком» — первая в «Быстро», свёрток «Все ручки простым языком», семейный слой с плашкой уровня; простой язык попадает и в контекст ИИ);
- Аудит: `source/test_plain_language.py` ( structure + «нет выдуманных ручек» + счётчики coverage);
- Счётчики в базе: `coverage.plainCards`, `coverage.plainControls`.

## Прогресс

Сводка: **232/1543 карточек (15,0 %), 1454 ручки** — партии 1–6 (все с блоком diff, все по строгому режиму источников).

- [x] Инфраструктура: схема, слияние, UI, тест, счётчики (28.10.2026)
- [x] Партия 1 — топ по цепочкам, FabFilter (28.10.2026, стиль 2.0 после ревью пользователя): Pro-Q 3 (9 ручек, 44 цепочки), Pro-C 2 (9 ручек, 16 цепочек), Saturn 2 (8 ручек, 13 цепочек). Источники: мануалы FabFilter + обзоры MusicRadar, MusicManta, SonicScoop, MixOnline, MusicProductionWiki (таблицы типовых настроек).
- [x] Схема v3: обязательный блок «Чем отличается от похожих» (UI + тест); заполнен для всех 13 готовых карточек (28.10.2026)
- [x] Партия 2 — топ по цепочкам, не-FabFilter (28.10.2026, 10 карточек / 64 ручки): Newfangled Saturate (16 цепочек), Waves F6 (9), Room Service (9), Pro-DS (8), HG-2 (7), Decapitator (6), SPL HawkEye (6), Pro-G (5), MC77 (5), SuperPlate (5). Источники: мануалы Eventide/Newfangled, Waves, FabFilter, SPL, Soundtoys + обзоры SOS, DJBooth, Barry Rudolph, CDM, MIDI Audio Expert, KVR.
- [x] Партия 3 — топ по цепочкам, 50 карточек / 312 ручек (29.10.2026): Cactus Clipper, EchoBoy, bx_refinement/V3, Gem Dopamine, Pro-L 2, Pro-R, Gem Comp LA, AMEK EQ 200, Metric AB, PanMan, Maag EQ4, MicroShift, FilterFreak 2, Dangerous BAX EQ, InPhase, nvelope, H-Reverb, API 2500, Pro-MB, CINEFELT, Erebos, UltraPump, Abbey Road Chambers, DUEL LT, API 550B, SPL Iron, J37 Tape, dbx 160, Smack Attack, Little Plate, API 550A, Trans-X, PuigChild 670, Devil-Loc Deluxe, RESTRUKT, bx_townhouse, Melodyne, Renaissance Vox, Sibilance, Double Dare, GilderVox, H-Delay, PianoCentric, Timeless 3, SILO, TCL-2, IR-1, SpecOps, Dangerous Compressor, bx_control V2. Источники: мануалы Waves/FabFilter/Soundtoys/API/Plugin Alliance/Celemony + обзоры SOS, MusicRadar, TapeOp, Sweetwater, Gearspace, Logic Fiends, MixOnline, Pluginerds, audioloom, rekkerd, KVR, audiorift, audiiartist, gregkocis.
- [x] Ретро-проверка партии 3 по строгому режиму (29.10.2026, +32 живых поиска): исправлены ошибки — Timeless 3 (задержка 5 мс–5 с, а не 2 с), Renaissance Vox («Energy» — индикатор входа, не ручка; Comp = один фейдер threshold+ratio), Gem Comp LA (два характера: LA-2A + LA-3A), Trans-X (версии Wide и Multi), API 2500 (Thrust: Normal/Med/Loud), Maag EQ4 (полосы 10/40/160/650 Гц + 2,5 кГц), Pro-R (Character = модуляция), Sibilance (Mode: ниже/выше 4 кГц); ~25 карточек обогащены фактами из мануалов и обзоров (SOS, MusicRadar, MixOnline, elysia, SPL-мануал, обзоры Waves).
- [x] Партия 4 — 100 карточек / 643 ручки (29.10.2026, удвоенная партия по решению пользователя «давай попробуем сразу 100»; строгий режим: ~70 живых поисков, волны 1–10): малоизвестные audioloom/Carve/Canvas/Tokyo Speirs/Styx/Gilder/Sonic Labs/JVAL/Maciel/TUP (Mixtape, Bus Ride, Busboy, Chance, Forge, HVX Chain, Prickly Clip, Sage Velvet, Sssh, SubTec, Slapshot, Epicizer, Kick Slammer, Ultimate Snare, VxBx, GilderComp, SPEAKMIX, The Josie TD3), Neural DSP (Parallax, Archetype: Cory Wong, Fortin Nameless Suite), Friedman BE-100, Ampeg SVT-VR Classic, Vertigo VSC-2, bx_opto, API 560, Abbey Road Reverb Plates; Scheps 73 / Omni Channel, Newfangled Punctuate, Soundtoys (Crystallizer, PhaseMistress, PrimalTap, FilterFreak 1), Waves CLA-2A/3A/76; CLA/Kramer/JJP/Maserati/Butch Vig signature-серии (CLA Drums/Bass/Guitar/Unplugged/Vocals, CLA MixDown, Eddie Kramer Drum/Bass/Guitar/Vocal Channel, Kramer Master Tape, Kramer HLS, JJP Drums/Bass/Guitar/Percussion/Piano/Strings & Keys/Vocals, Maserati GRP/DRM/ACG/B72/VX1, Butch Vig Vocals/Drums); консоли bx_console (N, SSL 4000 E/G, SSL 9000 J, AMEK 9099, Focusrite SC, British Class A) + SSL E/G-Channel + Lindell 50/80/6X-500 + bx_greenscreamer; Waves-утилиты (Bass Rider, Clarity Vx, Clarity Vx DeReverb, MaxxVolume, RBass, V-Comp, DeBreath, DeEsser, RDeEsser, MM Triple D); Ozone 12 suite + модули (Dynamics, Imager, Maximizer, Tonal Balance Control, Spectral Shaper) + iZotope RX Spectral De-noise; SPL De-Esser, TG Mastering Chain, bx_masterdesk, MixCentric, VoiceCentric, Gem Voice, FabFilter Volcano 3. Источники: страницы продуктов + SOS, MusicRadar, MusicTech, Bonedo, Dubspot, KVR, Gearspace, Sweetwater, Audiofanzine, StrongMocha, SonicScoop, TapeOp, ask.audio, reviewrevival, producerhive, equipboard, gearnews, rickveneer, pluginoise, plugindrop, soundforgepro, michaelmusco, kernaudio, mixinggpt, productsofmusic, musicproductionwiki, wavespluginreviews, lordreverb, lootaudio, audiotools.vip, viewtech, getmacos, everythingrecording, mixonline, plugincrack, pluginerds, chernobylaudio, after11audio, provideocoalition, taperssection, urtree, reddit/talkbass/routenote/bigfish/thomann/audiodeluxe/midi-audio-expert/geargods/magneticmag/mastrng/progressiveaxler/samplesoundreview/mixandmastermysong/soundsofrevolution/djbooth. Заодно исправлены старые опечатки: Smack Attack «мультiband», Devil-Loc Deluxe «в трактe» (лат. e), Timeless 3 «повторaх» (лат. a), Epicizer «аудioloom», SpecOps «Оперция».
- [x] Партия 5 — 50 карточек / 409 ручек (29.10.2026, «делай сколько можешь»): elysia (museq, mpressor, karacter, alpha compressor), Brainworx (bx_subfilter, bx_solo, bx_saturator V2, bx_rockrack V3, bx_pultec, bx_limiter, bx_digital V3, bx_boom, bx_2098), Canvas Audio Zenbox, Waves-классика (UltraPitch, Tune Real-Time, Tune, TrueVerb, Torque, SuperTap, SoundShifter, SSL G-Master Buss Compressor, StudioRack, S1, Renaissance Reverb/EQ/Compressor, Q10, Q-Clone, PuigChild 660, PS22, OneKnob Wetter/Pressure/Phatter/Louder/Driver/Brighter, OVox, NS1, Morphoder, MondoMod, MetaFlanger, MaxxBass, MV2, MS Matrix, LoAir, H-Comp, W43, Vocal Rider, Vitamin). Источники: Gearspace, MusicRadar, SOS, Sweetwater, Audiofanzine, TapeOp, MixOnline, SonicScoop, Dubspot, Attack Magazine, equipboard, KVR, Thomann, audioloom, BPB, digitalrecordingarts, sageaudio, violetrecording, whippedcreamsounds и др. — 48 живых поисков.
- [x] Партия 6 — 19 карточек / 119 ручек (29.10.2026): Unfiltered Audio (BYOME, TRIAD, DENT, Fault, Sandman Pro), Soundtoys (Effect Rack, Little AlterBoy, Little PrimalTap, EchoBoy Jr), Waves (CLA Effects, Berzerk, L1, L2, MM Delay), ExoDelay (DSPTone), Threepeat (Audio Issues), Bettermaker Stereo Limiter, Ozone Vintage Limiter, Stealth Limiter (IK). Источники: AudioNewsRoom, StrongMocha, MusicRadar, Pluginboutique, Reddit, BPB, TapeOp, Dubspot, Boom Box Post, Everything Recording, Gemtracks, Gearspace, Sweetwater, producerspot, blacktidemusic, productlondon, tapetownstudio, recordingbase, bobbyowsinskiblog, allpcworld, plugincrack, synthtopia, kmraudio, lootaudio, frontendaudio, audiokarma, dylandroll, arefyevstudio, blog.music-production-guide — 19 живых поисков.
- [ ] Партии 7–N — остальные курированные по категориям (Dynamics → EQ → Saturation → Cleanup → Reverb/Delay → Mod → Metering → Channel strips); с ручками осталось ~133, затем 1178 авто-карточек Cubase
- [ ] Плагины из отчёта Cubase (1178): подробные карточки той же глубины — what/why/hear/diff по официальным страницам и мануалам вендоров, ручки по данным вендора или семейства (с честной пометкой уровня)
- [ ] Финал: 1543/1543 подробных карточек → сборка релиза 3.4.0, зипы, диск, каталог v45

## Правила кампании

1. Коммит и push после каждой партии (песочница откатывается —git это страховка).
2. Никаких выдуманных ручек: тест валится, если имя ручки не из базы.
3. Новый релиз не собираем, пока всё не готово (решение пользователя).
4. ИИ-контекст автоматически подхватывает слой — отдельной работы не требует.
5. СТРОГИЙ РЕЖИМ ИСТОЧНИКОВ (решение пользователя, 29.10.2026): минимум один живой поиск на каждый плагин — официальная страница или обзор; известные плагины не исключаются. Все факты, цифры и приёмы в карточке опираются на проверенный источник.
