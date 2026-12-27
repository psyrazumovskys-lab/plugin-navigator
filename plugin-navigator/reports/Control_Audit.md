# Аудит названий ручек — все 1911 карточек

Аудит локальный: сверяет наборы ручек с проверенными наборами производителей и ищет шаблонные/скопированные наборы. Страницы в этом проходе не открывались.

| Категория | Что значит | Карточек |
|---|---|---|
| A | Набор совпадает с проверенным набором производителя (фикстура) | 127 |
| B | Набор продуктовый и уникальный, ручки с указанием источника | 1589 |
| C | Набор похож на шаблон: только универсальные имена или один и тот же набор у 3+ плагинов | 190 |
| D | Ручки прямо помечены как взятые из описания | 0 |
| E | Карточка уровня семейства (мало ручек, честная пометка) | 5 |

Всего 1911. Совпало с фикстурами: 127. Групп-копий: 18, в них плагинов: 194.

## Проверка на примере

Карточка **CLA MixDown** (Waves) имела шаблонный набор: `Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character, Mix / Modules, Output`.
Официальное руководство даёт другие ручки: **Input**, **Bass**, **Treble**, **Glue**, **Drive**, **Output**, плюс Link Input/Output и переключение метров.
То есть шаблон не просто «неточен» — он описывает другой прибор. Такие наборы повторяются у 40 плагинов (Waves, Brainworx, Lindell Audio).

## Что это значит для очереди

Та же проверка по очереди из 1669 карточек: **286** карточек используют такой же общий или скопированный набор. Их нельзя писать из базы — только сверяя страницу.
Остальные 1383 набора уникальны для своего продукта; это не гарантия, но риск там ниже и его можно проверять выборочно.

## Очередь проверки

- `reports/done_cards_verify.csv` — 24 готовые карточки, где набор вызывает сомнение (Waves 10, Bogren 6, Sage Audio 2, Neural DSP 2, Soundtheory 2 и др.).
- `reports/control_audit_queue.csv` — все 1911 карточек с категорией и ссылкой на страницу, отсортированы от самых сомнительных.

## Где риск выше всего

Карточки, где ручки взяты из данных производителя, а не из прочитанной страницы:

- Waves: 622
- Plugin Alliance: 135
- Brainworx: 17
- Overloud: 13
- Unfiltered Audio: 9
- Soundtoys: 9
- Neural DSP: 9
- Lindell Audio: 6
- Friedman / Brainworx: 6
- SPL: 4
- Diezel / Brainworx: 4
- Carve Audio: 3

## Копии одного набора у разных плагинов

- 40 плагинов: Bus Ride, Busboy, bx_masterdesk / Classic, CLA MixDown, Greg Wells MixCentric, Maserati GRP — набор: dynamics, eq, hpf / lpf, input / preamp, mix / modules, output
- 4 плагинов: Waves Clarity Vx DeReverb, Waves DeBreath, Waves NS1, Waves W43 — набор: learn / profile, mix, range, reduction / clean, sensitivity
- 12 плагинов: CINEFELT, Unfiltered Audio BYOME, Unfiltered Audio TRIAD, CLA Effects, Unfiltered Audio DENT, Waves Berzerk — набор: amount / macro, feedback / freeze, mix / output, mode / algorithm, modulation / random, time / grain / fft
- 7 плагинов: Waves SuperTap, Soundtoys Little PrimalTap, Soundtoys PrimalTap, Unfiltered Audio Fault, Unfiltered Audio Sandman Pro, Manny Marroquin Delay — набор: drive / character, feedback, low/high cut, mix, modulation, stereo / ping-pong
- 7 плагинов: Bettermaker Stereo Limiter, bx_limiter, Stealth Limiter, Cactus Clipper, Waves L3, Waves L3-16 — набор: input / drive, knee / shape, mix / output, oversampling, release / lookahead, threshold / ceiling
- 23 плагинов: DUEL LT, Soundtoys Devil-Loc Deluxe, Unfiltered Audio ZIP, Kramer PIE Compressor, Waves V-Comp, Smashburger Compressor — набор: attack, knee / curve, makeup / output, mix, ratio, release / recovery
- 14 плагинов: Gem EQ550, Bettermaker Mastering EQ, Waves Linear Phase EQ, bx_2098, Gem EQ84, V-EQ3 / V-EQ4 — набор: dynamic range / threshold, filter type / slope, frequency, gain, m/s / stereo, output / auto gain
- 28 плагинов: Darkglass Ultra, Mark Studio 2, Parallax, Friedman Buxom Betty, Friedman Dirty Shirley, Friedman Smallbox 50 — набор: bass / mid / treble, cab / ir, gain / drive, input / gate, master, mic / position
- 8 плагинов: SubTec, bx_boom / bx_boom V3, bx_subfilter, Waves Scheps Parallel Particles, Waves Torque, Waves LoAir — набор: amount / drive, decay / sustain, frequency / tune, mix / output, phase / polarity, sub / harmonics
- 8 плагинов: Waves MetaFlanger, Waves MondoMod, Double Dare, Soundtoys MicroShift, Waves Doubler, Waves PS22 Stereo Maker — набор: delay / detune, depth, feedback, mix, rate, stereo / phase
- 11 плагинов: Manny Marroquin Reverb, Overloud Breverb 2, Waves H-Reverb, Waves Renaissance Reverb, Room Service, Waves IR-1 — набор: damping / brightness, decay / rt60, ducking, low / high cut, mix, modulation
- 12 плагинов: Greg Wells ToneCentric, Maserati HMX, Overloud Gem Dopamine, Waves Vitamin, Manny Marroquin Distortion, Overloud Gem Tapedesk — набор: bias / flux / speed, input / drive, mix, mode / character, output, oversampling
- 5 плагинов: DePlosive:Dialogue, DeWind:Dialogue, DeRustle:Dialogue, DeBuzz:Dialogue, DeBird — набор: default / automatic, noise floor (db), sensitivity curve, solo noise

## Шаблонные наборы (категория C) — 190

- Bus Ride (Mixdown Online): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Busboy (Carve Audio): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- bx_masterdesk / Classic (Brainworx): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- CLA MixDown (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Greg Wells MixCentric (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Maserati GRP (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- bx_console AMEK 9099 (Brainworx): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- bx_console British Class A (Brainworx): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- bx_console Focusrite SC (Brainworx): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- bx_console N (Brainworx): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- bx_console SSL 4000 E (Brainworx): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- bx_console SSL 4000 G (Brainworx): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- bx_console SSL 9000 J (Brainworx): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Lindell 50 Series (Lindell Audio): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Lindell 80 Series (Lindell Audio): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Butch Vig Drums (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Eddie Kramer Drum Channel (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- JJP Drums (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Maserati DRM (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- CLA Unplugged (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Eddie Kramer Bass Channel (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Eddie Kramer Guitar Channel (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Greg Wells PianoCentric (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- JJP Bass (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- JJP Guitar (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- JJP Percussion (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- JJP Piano (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- JJP Strings & Keys (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Maserati ACG (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Maserati B72 (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- GilderVox (Gilder Audio): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- HVX Chain (Cr8ive Audio): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Butch Vig Vocals (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Eddie Kramer Vocal Channel (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Gem Voice (Overloud): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Greg Wells VoiceCentric (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- JJP Vocals (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Maserati VX1 (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Kramer HLS Channel (Waves): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- Lindell 6X-500 (Lindell Audio): Input / Preamp, HPF / LPF, EQ, Dynamics, Saturation / Character
- SPL De-Esser (SPL): Frequency / Detection, Threshold, Range / Reduction, Wide / Split Band, Listen / Audition
- Sssh (No Work On Monday): Frequency / Detection, Threshold, Range / Reduction, Wide / Split Band, Listen / Audition
- Waves RDeEsser (Waves): Frequency / Detection, Threshold, Range / Reduction, Wide / Split Band, Listen / Audition
- Waves Clarity Vx DeReverb (Waves): Reduction / Clean, Sensitivity, Range, Learn / Profile, Mix
- Waves DeBreath (Waves): Reduction / Clean, Sensitivity, Range, Learn / Profile, Mix
- Waves NS1 (Waves): Reduction / Clean, Sensitivity, Range, Learn / Profile, Mix
- Waves W43 (Waves): Reduction / Clean, Sensitivity, Range, Learn / Profile, Mix
- CINEFELT (Pat George): Amount / Macro, Mode / Algorithm, Time / Grain / FFT, Feedback / Freeze, Modulation / Random
- Unfiltered Audio BYOME (Unfiltered Audio): Amount / Macro, Mode / Algorithm, Time / Grain / FFT, Feedback / Freeze, Modulation / Random
- Unfiltered Audio TRIAD (Unfiltered Audio): Amount / Macro, Mode / Algorithm, Time / Grain / FFT, Feedback / Freeze, Modulation / Random
- CLA Effects (Waves): Amount / Macro, Mode / Algorithm, Time / Grain / FFT, Feedback / Freeze, Modulation / Random
- Unfiltered Audio DENT (Unfiltered Audio): Amount / Macro, Mode / Algorithm, Time / Grain / FFT, Feedback / Freeze, Modulation / Random
- Waves Berzerk (Waves): Amount / Macro, Mode / Algorithm, Time / Grain / FFT, Feedback / Freeze, Modulation / Random
- RESTRUKT (DSPTone): Amount / Macro, Mode / Algorithm, Time / Grain / FFT, Feedback / Freeze, Modulation / Random
- Unfiltered Audio SpecOps (Unfiltered Audio): Amount / Macro, Mode / Algorithm, Time / Grain / FFT, Feedback / Freeze, Modulation / Random
- Waves OVox (Waves): Amount / Macro, Mode / Algorithm, Time / Grain / FFT, Feedback / Freeze, Modulation / Random
- Waves Morphoder (Waves): Amount / Macro, Mode / Algorithm, Time / Grain / FFT, Feedback / Freeze, Modulation / Random
- Waves SoundShifter (Waves): Amount / Macro, Mode / Algorithm, Time / Grain / FFT, Feedback / Freeze, Modulation / Random
- Waves UltraPitch (Waves): Amount / Macro, Mode / Algorithm, Time / Grain / FFT, Feedback / Freeze, Modulation / Random
- Waves SuperTap (Waves): Time / Sync, Feedback, Low/High Cut, Modulation, Stereo / Ping-Pong

## Итог после правки 24 карточек (партия проверки)

Исправлено 22 карточки: Lindell 254E, Aphex Vintage Exciter Mono/Stereo, AudioTrack Mono/Stereo, King's Microphones M/S, TG Mastering (4 варианта), Ampknob (6), Archetype Tim Henson и Tim Henson X. Названия ручек заменены на реальные из руководств, тексты переписаны под них.

Две карточки (Gullfoss, Gullfoss Master) оставлены как были: их набор ручек совпадает с проверенным набором из каталога избранного, расхождение было ложным срабатыванием аудита.

Осталось 8 карточек в списке сомнительных, и все они объяснимы:
- SA1057 и SA1064 — одна серия Sage Audio, одинаковый набор ручек у двух разных предусилителей;
- Archetype: Tim Henson и Tim Henson X — один продукт в двух версиях;
- Ampknob BDH 5169, 66o6 Plus и BDH III — три усилителя с одним и тем же интерфейсом;
- B01 — пять ручек, из них четыре универсальные по названию, но соответствуют странице продукта.

После правки: A 127, B 1592, C 187, E 5. В очереди из 1669 карточек шаблонных наборов осталось 280 — их писать только по странице или мануалу.
