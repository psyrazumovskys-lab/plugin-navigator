# Plugin Navigator 3.33.0 — полки Plugin Alliance разложены по смыслу

Дата: 2026-10-17. Предыдущий выпуск: 3.32.0.

## Что изменилось

### 1. 146 плагинов Plugin Alliance больше не лежат в 11 полках

Полки «Plugin Alliance — динамика», «— эквалайзеры», «— сатурация» отвечали на вопрос «кто», а не «что это». Теперь каждый плагин разложен по смысловому семейству:

- 146 плагинов → **44 семейства**;
- 11 полок Plugin Alliance исчезли;
- семейств в базе **145** (70 смысловых + 75 полок остальных производителей).

Крупные направления: 16 плагинов в параметрическом и динамическом EQ, 10 в пассивных и Pultec-подобных, 7 в ламповой сатурации, 7 в VCA и bus-компрессорах, 7 в high-gain усилителях, 6 в opto-компрессорах, 6 в дисторшне.

### 2. Усилители убраны из «Сатурации» в «Гитару и бас»

Это была настоящая ошибка каталога: ENGL E765 RT, ENGL Savage 120, Friedman DS40, Fuchs Overdrive Supreme 50, Fuchs Train II, Suhr SE100, Gallien Krueger 800RB, Chandler GAV19T и bx_rockergain100 лежали в категории «Saturation и color». Теперь они там, где им место:

- high-gain: ENGL E765 RT, ENGL Savage 120, Fuchs Train II, Suhr SE100, bx_rockergain100, bx_megadual, bx_megasingle;
- clean/crunch: Chandler GAV19T, Friedman DS40, Fuchs Overdrive Supreme 50, bx_rockrack V3;
- бас: Ampeg SVTVR, bx_bassdude, Gallien Krueger 800RB.

### 3. Проверено по мануалам, а не по названию

- **SPL De-Verb Plus** — не компрессор, а обратный transient shaper, убирающий хвост и реверб: перенесён в «Cleanup → Noise, breath и de-reverb».
- **SPL DrumXchanger** — замена барабанов сэмплами, то есть рабочая утилита: «Metering → Workflow».
- **Swivel Audio BDE** — дисторшн с сохранением динамики, а не «усилитель бочки»: «Saturation → Overdrive, distortion и fuzz».
- **Vertigo VSS-2** — полноценный канал-стрип (фильтры + VCA-компрессор + EQ + лампы), а не просто компрессор.
- **bx_tonebox** — модульный multi-FX из шести модулей, а не «окраска»: «Creative FX → Modular и multi-FX».
- **bx_subsynth** — сабгармоники, место в «Low-end → Subharmonic».
- **Lindell 902 De-esser** — де-эссер, перенесён в «Cleanup → De-essers».
- **TOMO LISA** — динамический EQ с opto-ячейкой на каждую полосу, а не «mastering EQ».
- **Bettermaker Passive Equalizer** — пассивный эквалайзер.
- **SPL Transient Designer Plus** — транзиент-шейпер, а не универсальный компрессор.

Компрессоры разложены по схеме: opto (U2A, OptoMax, Opticom, bx_opto, Vac Attack, MAGNUM-K), FET (XTComp), diode-bridge (U17, 254E), VCA и bus (alpha, bx_glue, Bettermaker, Shadow Hills Class A), mastering (AMEK, Bettermaker Mastering), многополосные (354E, MBC, DSM V3, Hype), лимитеры (bx_limiter, LAAL, bx_clipper), клипперы и максимайзеры (bx_XL).

## Проверки

- сборка: `plugins=1883 families=145 profiles=145 sources=33 chains=114`, неизвестных ссылок 0;
- python-аудиты: пояснения (70 семейств + 13 категорий), смежные категории (112 плагинов / 149 связей), слой 2026, манифест, вендорские слои — PASS;
- jsdom: 11 сценариев — PASS;
- полный прогон `build_and_test.py`: BUILD + ALL TESTS PASS.

## Состав

- плагинов: 1883;
- семейств: 145 (70 смысловых + 75 полок производителей);
- категорий: 13;
- смежных связей: 149 у 112 плагинов;
- пояснений: 70 семейств + 13 категорий;
- источников: 33; цепочек: 114; этапов: 22.

## Осталось на следующие выпуски

- Steinberg (82 плагина в 7 полках) — следующий по размеру производитель;
- затем оставшиеся полки: 309 плагинов после Plugin Alliance;
- после разбора полок перепроверить смежные категории у плагинов, сменивших категорию.
