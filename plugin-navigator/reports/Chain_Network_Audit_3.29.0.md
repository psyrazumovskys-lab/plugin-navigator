# Проверка 114 цепочек по сетевым рекомендациям — Plugin Navigator 3.29.0

Дата проверки: 2026-10-17. База: 3.29.0, 1859 плагинов, 114 цепочек, 411 шагов.

## Как проверяли

Каждая цепь разобрана по шагам: lane (insert / send / monitor), задача шага и плагин. Порядок сверен с опубликованными рекомендациями iZotope, FabFilter, Waves, Sound On Sound и Audiospectra. Жёсткие правила проверены машинно, мягкие расхождения перечислены как осознанный выбор.

Жёсткие правила (нарушение = дефект):
- **cleanup-first** — Шумодав, гейт, тюнинг и выравнивание фазы стоят до тона, динамики и окраса.
- **limiter-last** — После лимитера нет обработки: только измерители, иначе пик снова уходит выше потолка.
- **clipper-before-limiter** — Клиппер стоит до лимитера; после клиппера допустим только лимитер.
- **send-wet / send-postfader** — Посылы на ревербератор и задержку — 100% обработанного и после фейдера.
- **monitor-not-export** — Плагины контроля помечены «не экспорт»: они не попадают в файл.

## Итог

- Проверено цепочек: **114**.
- Прошли без нарушений: **114**.
- Жёстких нарушений: **0**.
- Мягких расхождений (документированные альтернативы): **31** в 5 видах.

| Альтернатива | Цепей | Почему это не дефект |
| --- | --- | --- |
| creative-anywhere | 14 | Творческий эффект вне общей схемы — решение по звуку. |
| deess-after-compression | 7 | Де-эссер после компрессора — одна из документированных схем; iZotope считает рабочими все позиции. |
| amp-before-eq | 5 | Усилитель или кабинет до эквалайзера — EQ правит уже перегруженный звук. |
| width-at-end | 3 | Инструмент ширины в конце цепи — расширение после тона и динамики. |
| saturation-before-compression | 2 | Сатурация до компрессора — выбор плотности вместо прозрачности. |

## Что поправлено по итогам проверки

- В «Теории и порядке сведения» финиш мастера теперь называет потолок истинного пика −1 dBTP и правило «после лимитера только измерители».
- В правило этапа «Шина и лимитер» добавлено, что клиппер снимает пики до лимитера.
- Добавлены два источника: Audiospectra (клиппер → лимитер → измерители) и iZotope (де-эссер до, после и в конце цепи).
- Мастер-цепи и цепи шины микса ссылаются на правило клиппера и лимитера; вокальные и речевые — на материал о де-эссере.
- Порядок шагов в базах не менялся: нарушений жёстких правил не найдено, а мягкие варианты оставлены осознанно.

## Цепочки

| Цепь | Источник | Шагов | Вердикт | Мягкие примечания |
| --- | --- | --- | --- | --- |
| `curated-kick-min` | Бочка / Kick | 4 | PASS | — |
| `curated-kick-modern` | Бочка / Kick | 5 | PASS | — |
| `curated-kick-rock` | Бочка / Kick | 5 | PASS | — |
| `curated-snare-min` | Малый барабан / Snare / Clap | 4 | PASS | — |
| `curated-snare-pop` | Малый барабан / Snare / Clap | 5 | PASS | — |
| `curated-snare-rock` | Малый барабан / Snare / Clap | 4 | PASS | — |
| `curated-toms-min` | Toms | 4 | PASS | — |
| `curated-toms-modern` | Toms | 5 | PASS | — |
| `curated-perc-creative` | Toms | 4 | PASS | — |
| `curated-oh-min` | Overheads | 3 | PASS | — |
| `curated-oh-vintage` | Overheads | 3 | PASS | saturation-before-compression |
| `curated-oh-bright` | Overheads | 4 | PASS | — |
| `curated-room-natural` | Room Microphones | 3 | PASS | — |
| `curated-room-crush` | Room Microphones | 3 | PASS | — |
| `curated-room-tight` | Room Microphones | 3 | PASS | creative-anywhere |
| `curated-dbus-min` | Drum Bus | 3 | PASS | — |
| `curated-dbus-api` | Drum Bus | 3 | PASS | — |
| `curated-dbus-parallel` | Drum Bus | 3 | PASS | — |
| `curated-bass-min` | Bass Guitar | 4 | PASS | — |
| `curated-bass-rock` | Bass Guitar | 4 | PASS | amp-before-eq, creative-anywhere |
| `curated-bass-metal` | Bass Guitar | 4 | PASS | amp-before-eq, creative-anywhere |
| `curated-808-min` | 808 / Sub Bass | 4 | PASS | — |
| `curated-808-phone` | 808 / Sub Bass | 4 | PASS | — |
| `curated-808-kick` | 808 / Sub Bass | 4 | PASS | — |
| `curated-vocal-min` | Lead Vocal | 5 | PASS | deess-after-compression |
| `curated-vocal-modern` | Lead Vocal | 6 | PASS | deess-after-compression |
| `curated-vocal-fast` | Lead Vocal | 4 | PASS | — |
| `curated-bvox-min` | Backing Vocals | 5 | PASS | deess-after-compression |
| `curated-bvox-clean` | Backing Vocals | 6 | PASS | deess-after-compression |
| `curated-bvox-fast` | Backing Vocals | 4 | PASS | — |
| `curated-speech-min` | Speech / Podcast / Dialog | 6 | PASS | deess-after-compression |
| `curated-speech-fast` | Speech / Podcast / Dialog | 2 | PASS | — |
| `curated-speech-room` | Speech / Podcast / Dialog | 6 | PASS | deess-after-compression |
| `curated-egtr-clean` | Electric Guitar | 5 | PASS | amp-before-eq, creative-anywhere |
| `curated-egtr-rock` | Electric Guitar | 4 | PASS | amp-before-eq, creative-anywhere |
| `curated-egtr-metal` | Electric Guitar | 5 | PASS | amp-before-eq, creative-anywhere |
| `curated-agtr-min` | Acoustic Guitar | 4 | PASS | — |
| `curated-agtr-pop` | Acoustic Guitar | 5 | PASS | — |
| `curated-agtr-cinematic` | Acoustic Guitar | 3 | PASS | creative-anywhere |
| `curated-piano-min` | Acoustic Piano | 3 | PASS | — |
| `curated-piano-pop` | Acoustic Piano | 5 | PASS | — |
| `curated-piano-cinematic` | Acoustic Piano | 3 | PASS | creative-anywhere |
| `curated-synth-min` | Pads / Textures | 4 | PASS | — |
| `curated-synth-rhythm` | Pads / Textures | 4 | PASS | — |
| `curated-synth-ambient` | Pads / Textures | 4 | PASS | width-at-end |
| `curated-strings-min` | Strings | 3 | PASS | — |
| `curated-strings-warm` | Strings | 4 | PASS | — |
| `curated-strings-dark` | Strings | 3 | PASS | creative-anywhere |
| `curated-fx-transition` | FX / Transitions / Sound Design | 4 | PASS | — |
| `curated-fx-granular` | FX / Transitions / Sound Design | 3 | PASS | creative-anywhere |
| `curated-fx-random` | FX / Transitions / Sound Design | 3 | PASS | creative-anywhere |
| `curated-stem-min` | Instrument Stem | 4 | PASS | — |
| `curated-stem-analog` | Instrument Stem | 4 | PASS | — |
| `curated-stem-fast` | Instrument Stem | 1 | PASS | — |
| `curated-mixbus-min` | Mix Bus / Stereo Bus | 4 | PASS | — |
| `curated-mixbus-clean` | Mix Bus / Stereo Bus | 5 | PASS | — |
| `curated-mixbus-analog` | Mix Bus / Stereo Bus | 4 | PASS | — |
| `curated-master-min` | Premaster / Mastering | 4 | PASS | — |
| `curated-master-clean` | Premaster / Mastering | 6 | PASS | — |
| `curated-master-analog` | Premaster / Mastering | 5 | PASS | — |
| `curated-hihat-min` | Hi-hat / Cymbals | 3 | PASS | — |
| `curated-hihat-soft` | Hi-hat / Cymbals | 3 | PASS | — |
| `curated-hihat-character` | Hi-hat / Cymbals | 3 | PASS | width-at-end |
| `curated-perc-min` | Percussion | 3 | PASS | — |
| `curated-perc-move` | Percussion | 3 | PASS | — |
| `curated-perc-character` | Percussion | 3 | PASS | — |
| `curated-loop-min` | Drum Loop | 3 | PASS | — |
| `curated-loop-tight` | Drum Loop | 3 | PASS | creative-anywhere |
| `curated-loop-crush` | Drum Loop | 3 | PASS | — |
| `curated-sbass-min` | Synth Bass | 3 | PASS | — |
| `curated-sbass-sidechain` | Synth Bass | 3 | PASS | — |
| `curated-sbass-character` | Synth Bass | 3 | PASS | — |
| `curated-bbus-min` | Bass Bus | 3 | PASS | — |
| `curated-bbus-punch` | Bass Bus | 3 | PASS | — |
| `curated-bbus-fast` | Bass Bus | 1 | PASS | — |
| `curated-vbus-min` | Vocal Bus | 3 | PASS | deess-after-compression |
| `curated-vbus-character` | Vocal Bus | 3 | PASS | — |
| `curated-vbus-fast` | Vocal Bus | 1 | PASS | — |
| `curated-gbus-min` | Guitar Bus | 3 | PASS | — |
| `curated-gbus-rock` | Guitar Bus | 3 | PASS | — |
| `curated-gbus-fast` | Guitar Bus | 1 | PASS | — |
| `curated-keys-min` | Electric Piano / Keys / Organ | 3 | PASS | — |
| `curated-keys-vintage` | Electric Piano / Keys / Organ | 3 | PASS | — |
| `curated-keys-pop` | Electric Piano / Keys / Organ | 4 | PASS | — |
| `curated-slead-min` | Synth Lead / Pluck / Arp | 3 | PASS | — |
| `curated-slead-rhythm` | Synth Lead / Pluck / Arp | 3 | PASS | — |
| `curated-slead-character` | Synth Lead / Pluck / Arp | 3 | PASS | — |
| `curated-synthbus-min` | Synth / Keys Bus | 3 | PASS | — |
| `curated-synthbus-sidechain` | Synth / Keys Bus | 3 | PASS | width-at-end |
| `curated-synthbus-fast` | Synth / Keys Bus | 1 | PASS | — |
| `curated-brass-min` | Brass / Woodwinds | 3 | PASS | — |
| `curated-brass-cinematic` | Brass / Woodwinds | 3 | PASS | — |
| `curated-woodwind-warm` | Brass / Woodwinds | 4 | PASS | — |
| `curated-orch-min` | Full Orchestral Ensemble | 3 | PASS | — |
| `curated-orch-cinematic` | Full Orchestral Ensemble | 4 | PASS | — |
| `curated-orch-dark` | Full Orchestral Ensemble | 2 | PASS | — |
| `curated-sample-min` | Samples / Loops | 3 | PASS | — |
| `curated-sample-lofi` | Samples / Loops | 3 | PASS | — |
| `curated-sample-chop` | Samples / Loops | 3 | PASS | creative-anywhere |
| `curated-fx-multitap` | FX / Transitions / Sound Design | 5 | PASS | — |
| `curated-vocal-pitch` | Lead Vocal | 5 | PASS | — |
| `curated-eq-passive` | Mix Bus / Stereo Bus | 4 | PASS | — |
| `curated-console-preamp` | Drum Bus | 4 | PASS | — |
| `curated-monitor-translate` | Mix Bus / Stereo Bus | 4 | PASS | — |
| `curated-drums-macro` | Drum Bus | 4 | PASS | — |
| `curated-master-finish` | Premaster / Mastering | 6 | PASS | saturation-before-compression |
| `curated-kick-macro` | Бочка / Kick | 3 | PASS | — |
| `curated-multitap-classic` | FX / Transitions / Sound Design | 3 | PASS | — |
| `curated-master-max` | Premaster / Mastering | 3 | PASS | — |
| `curated-console-color` | Drum Bus | 4 | PASS | — |
| `curated-master-comp` | Premaster / Mastering | 4 | PASS | — |
| `curated-monitor-check` | Mix Bus / Stereo Bus | 4 | PASS | — |
| `curated-stem-split` | FX / Transitions / Sound Design | 3 | PASS | creative-anywhere |
| `curated-spring-return` | FX / Transitions / Sound Design | 2 | PASS | — |

## Источники

- **iZotope — Signal chain: order of operations**. Plugin order changes the result. Corrective EQ before compression is conventional, but the best order depends on the source and purpose. <https://www.izotope.com/community/blog/signal-chain-order-of-operations>
- **iZotope — Which Comes First: EQ or Compressor?**. Technical cleanup EQ before compression prevents unwanted energy from driving the detector; creative EQ may follow compression. <https://www.izotope.com/en/learn/eq-before-or-after-compression.html>
- **Sound On Sound — How To Use Reverb Like A Pro: 1**. Shared reverb/delay normally uses a post-fader send and a 100% wet return. <https://www.soundonsound.com/techniques/how-use-reverb-pro-1>
- **Sound On Sound — Using Aux Sends & Returns**. Aux returns allow independent filtering and processing; parallel compression blends a heavily processed return with the dry signal. <https://www.soundonsound.com/techniques/using-aux-sends-returns>
- **Sound On Sound — How To Optimise Your Reverb Treatments**. Filter reverb returns to reduce low/low-mid mud; ducking and de-essing can preserve clarity. <https://www.soundonsound.com/techniques/how-optimise-your-reverb-treatments>
- **FabFilter — Basic compressor controls**. Attack and release must follow the transient and groove; too-fast attack removes impact and too-slow release may not recover. <https://www.fabfilter.com/learn/compression/basic-compressor-controls>
- **FabFilter — Side chain compression**. Kick-triggered bass ducking is valid; detector filtering improves targeting, while overly fast processing can distort bass-rich signals. <https://www.fabfilter.com/learn/compression/side-chain-compression>
- **Waves — How to Mix Kick and Bass to Perfection**. Balance and tuning come first; use complementary EQ, restrained sidechain compression, saturation for translation, and low-end referencing. <https://www.waves.com/how-to-mix-kick-bass-perfection>
- **Waves — Mix 808 and Kick Like a Hip Hop Pro**. Assign kick and 808 distinct roles; frequency-selective external sidechain can duck only the conflicting 808 band. <https://www.waves.com/mix-808-and-kick-like-a-pro>
- **iZotope — Ultimate Drum Compression Guide**. Compression is optional on revealing overheads, room crush is a character choice, and parallel compression can add punch while retaining dry transients. <https://www.izotope.com/en/learn/drum-compression.html>
- **iZotope — 2 Approaches to Mixing Live Drums**. Check polarity/phase relationships before detailed processing; judge spot mics, overheads and rooms as one kit. <https://izotope.com/en/learn/2-approaches-to-mixing-live-drums>
- **iZotope — 6 parallel compression mistakes in mixing**. Parallel processing must be level-matched and checked for phase/timing, unwanted frequency reinforcement and groove changes. <https://www.izotope.com/en/learn/parallel-compression-mistakes>
- **iZotope — Crafting a basic vocal chain**. A conservative vocal path uses corrective EQ, compression, de-essing as needed, then delay/reverb; order remains source-dependent. <https://www.izotope.com/en/learn/crafting-a-basic-vocal-chain>
- **Celemony — Transferring audio and ARA workflow**. Melodyne should receive the cleanest dry signal possible through ARA or Transfer and normally precede EQ, compression, reverb and other insert effects. <https://helpcenter.celemony.com/M5/doc/melodyneEssential5/en/M5tour_TransferARA?env=live>
- **iZotope — Essential tips for using reverb on vocals**. Use a 100% wet aux, choose pre-delay/decay for clarity and tempo, and EQ frequencies that mask the dry vocal. <https://izotope.com/en/learn/essential-tips-for-using-reverb-on-vocals>
- **iZotope — How to produce background vocals that complement a lead**. De-ess stacked vocals, unmask the lead, use panning/depth effects, and compress the background group only as much as its role needs. <https://www.izotope.com/en/learn/background-vocals.html>
- **iZotope — Understanding guitar compression: a beginner’s guide**. A useful starting order is subtractive EQ, compression, then creative tone shaping; exceptions should be chosen by listening. <https://www.izotope.com/en/learn/guitar-compression>
- **iZotope — How to mix piano**. Use broad EQ and as little processing as possible; align multi-mic recordings and compress subtly. <https://izotope.com/en/learn/how-to-mix-piano>
- **iZotope — Choosing the right EQ for your mix**. Acoustic guitars, pianos and strings expose over-EQ easily, so subtle broad moves are safer than aggressive surgery. <https://izotope.com/en/learn/choosing-the-right-eq>
- **iZotope — 5 Tips for Mixing Pads**. Pads often arrive too wide and wet; remove low-end buildup from both source and effects and narrow when clarity requires it. <https://www.izotope.com/en/learn/5-tips-for-mixing-pads>
- **iZotope — How to Edit Podcasts**. Repair noise first, then apply corrective/dynamic EQ, de-essing and compression; final loudness processing follows track cleanup. <https://www.izotope.com/community/blog/how-to-edit-podcasts>
- **Sound On Sound — How do I compress my orchestral recordings?**. Preserve orchestral dynamics; use automation or very gentle compression and avoid pumping. <https://www.soundonsound.com/sound-advice/q-how-do-compress-my-orchestral-recordings>
- **Sound On Sound — How should I treat my sample-library orchestral parts?**. Sample-library parts may need contextual EQ/compression, and filtered shared reverb can reduce clutter. <https://www.soundonsound.com/sound-advice/q-how-should-treat-my-sample-library-orchestral-parts>
- **iZotope — Essential tips for mix bus processing**. EQ, compression and saturation are typical but should be subtle; do not rely on a limiter to repair mix peaks. <https://www.izotope.com/en/learn/tips-for-mix-bus-processing>
- **iZotope — Mix Bus Compression 101**. Use conservative ratio and gain reduction, time release to the track, consider sidechain HPF, and always level-match. <https://www.izotope.com/community/blog/mix-bus-compression>
- **iZotope — What is an ideal mastering signal chain?**. Listen and plan first, perform corrective work before sweetening as needed, and use the fewest stages that solve the problem. <https://www.izotope.com/en/learn/what-is-an-ideal-mastering-signal-chain.html>
- **iZotope — Getting to know brickwall limiters**. A brickwall limiter normally ends mastering processing; True Peak is a delivery-dependent choice and limiting should be judged for transient damage. <https://www.izotope.com/community/blog/brickwall-limiters>
- **Audiospectra — Mastering chain order: clipper, limiter, meters**. The clipper shaves peaks before the limiter, and the limiter is always last: only meters may follow it, otherwise peaks leave above the ceiling again. <https://audiospectra.net/mastering-chain-order/>
- **iZotope — What is de-essing? The dos and don’ts of using a de-esser**. A de-esser before the compressor, after it, at the end of the chain, or as two gentle passes are all valid; the choice depends on what lifts the sibilance. <https://izotope.com/community/blog/the-dos-and-donts-of-de-essing>

## Ограничение

Проверка подтверждает порядок, маршрутизацию и наличие обоснования, но не заменяет прослушивание: стартовые настройки остаются точкой отсчёта для конкретного материала.
