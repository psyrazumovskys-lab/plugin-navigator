# Plugin Navigator 3.19.0 — Imager и сверка с рекомендациями

**Дата:** 17 октября 2026  
**Версия:** 3.19.0  
**Предыдущая версия:** 3.18.0 (коммит `78da578`)  
**Ветка:** `arena/3088bf19-arena-ai-plugin`

---

## 1. Что сделано

В пункт «Панорама» добавлен второй слой пространства — **Imager**. Теперь карта показывает не только положение источника, но и то, какую ширину имеет смысл добавить каждому источнику.

Новое:

- 4 режима ширины: **Выключен**, **Естественно**, **Широко**, **Очень широко**;
- таблица по 9 группам: mono-источники, оверхэды/room, ритм-гитары, клавиши, пэды, струнные/духовые, бэки/ад-либы, FX/returns, master;
- отдельные правила: Width как mid/side, Stereoize только для моно, mono ниже 120 Гц, корреляция, запрет «width on width»;
- 6 новых ссылок на источники (iZotope Imager, документация Ozone 9, Sounds Like You, Kern Audio, Mixanalytic, Bchillmix);
- режим Imager сохраняется в `localStorage` и входит в резервную копию пользовательских данных.

Название пункта изменено на **«Панорама и Imager: универсальная карта»**.

---

## 2. Как устроен блок Imager

### Режимы

| Режим | Смысл |
|---|---|
| Выключен | Ширину делают только панорама и реальные дубли; Imager не нужен |
| Естественно | +10–25% к уже существующему стерео |
| Широко | +25–45%, только на поддержке; центр и низ не трогать |
| Очень широко | +40–80%, для пэдов и FX; mono проверять чаще |

### Таблица ширины

| Источник | Что делать |
|---|---|
| Kick, snare, bass, 808, lead vocal | 0 / bypass |
| Оверхэды / room | расширять по вкусу, но не выше режима |
| Ритм-гитары | только реальные дубли, не width на копии |
| Клавиши | умеренно |
| Пэды / атмосфера | ширина на пользу |
| Струнные / духовые | если они не в центре |
| Бэки / ад-либы | вокруг лида |
| FX / returns | шире всех |
| Master | 0–5%, лучше 0 |

Цифры в таблице — относительная ширина в процентах от исходного стерео, а не точная шкала конкретного плагина. Это указано в интерфейсе.

### Правила

- **Width — это mid/side.** +100% поднимает side до +6 dB; −100% делает полное mono.
- **Stereoize — только для моно-источника.** Mode II, Width 50–60%, затем время. Mode I (Haas) окрашивает, Mode II (velvet noise) звучит натуральнее.
- **Ниже 120 Гц — mono.** Однополосный Imager поднимает и side ниже 120 Гц, поэтому сначала M/S EQ или multiband.
- **Master — 0–5%, без Stereoize.** Ширину делают на пэдах, бэках, room и FX returns.
- **Корреляция:** трек > +0.3, микс > +0.5. После каждого шага — mono.
- **Не складывать width на width:** widened synth + chorus + wide reverb дают кашу и фазовые потери.

---

## 3. Сверка с рекомендациями из сети

Проверялись решения 3.17.0 и 3.18.0: центр, хэт, томы, оверхэды, room, гитары, акустика, перкуссия, бэки, ад-либы, низ и ширина.

### Подтверждено

- **Центр — опора.** Kick, snare, bass, 808 и lead vocal в 0. Совпадает с AudioSpectra, Point Prime, Sounds Like You и MixingGPT.
- **Хэт / ride 15–30%.** В 3.18 было 25–35% по жанрам; для программных хэтов 35–40% допустимо, но Latin снижен с 35 до 30.
- **Томы 20–40%.** После сверки сужены: универсальные 35/45, рок 30/45, металл 40/55.
- **Оверхэды 75–100%.** В 3.18: 70–90%; это в норме, оставлено.
- **Ритм-гитары 80–100%.** Подтверждено; универсальные подняты с 70 до 80.
- **Три гитары — L/C/R.** Центральная отдельной партией, тише и темнее, чтобы не спорить с вокалом. Подтверждено Cockos forum, HomeRecording, Reddit.
- **Дабл-вокал 40–80%, эд-либы 30–60%.** Бэки 40–70, ад-либы 40–60; в норме.
- **Низ ниже 100–150 Гц — mono.** Подтверждено Point Prime, Sounds Like You, Mixanalytic.
- **Ширина — не панорама.** Width не заменяет дубль и не создаёт новый источник; подтверждено документацией iZotope и REAPER-практикой.

### Уточнено в 3.19.0

| Параметр | Было в 3.18.0 | Стало в 3.19.0 | Причина |
|---|---:|---:|---|
| Универсальные ритм-гитары | 70 | 80 | рекомендации 80–100 |
| Pop ритм-гитары | 70 | 80 | то же |
| Jazz ритм-гитары | 50 | 60 | то же |
| Latin ритм-гитары | 60 | 70 | то же |
| Country ритм-гитары | 55 | 70 | то же |
| Hip-hop ритм-гитары | 60 | 70 | то же |
| Electronic ритм-гитары | 60 | 70 | то же |
| Универсальная акустика | 60 | 50 | рекомендации 30–50 |
| Rock акустика | 60 | 50 | то же |
| Pop акустика | 55 | 45 | то же |
| Hip-hop акустика | 50 | 40 | то же |
| Metal акустика | 70 | 55 | то же |
| Latin акустика | 55 | 50 | то же |
| Country акустика | 65 | 50 | то же |
| Универсальная перкуссия | 50 | 45 | рекомендации 30–50 |
| Rock / metal перкуссия | 50 | 45 | то же |
| Latin перкуссия | 55 | 50 | то же |
| Универсальные томы | 40/50 | 35/45 | рекомендации 20–40 |
| Rock томы | 35/55 | 30/45 | то же |
| Metal томы | 45/60 | 40/55 | то же |
| Electronic томы | 30/45 | 35/45 | выравнивание с базой |
| Latin хэт | 35 | 30 | рекомендации 15–30 |

### Пробелы 3.18.0, которые закрыты

- не было ширины и Imager вообще;
- не было правила «side ниже 120 Гц срезать / низ в mono» на уровне ширины;
- не было целей ширины по инструментам;
- не было порогов корреляции;
- не было mono-проверки через Imager (−100%) и предупреждения про однополосность.

### Что оставлено без изменений

- центр kick / snare / bass / 808 / lead vocal;
- оверхэды 70–90%, room 50–80%;
- лид-гитара в центре;
- клавиши 30–50%, пэды 40–60%, струнные 40–60%, духовые 30–50%;
- бэки 40–70%, ад-либы 40–60%;
- FX / returns в центре как точка входа, ширина — через Imager;
- 10 сценариев, 20 инструментов, 22 этапа, 99 цепочек, 1544 карточки.

---

## 4. Источники

### Панорама

- AudioSpectra — instrument panning cheat sheet: https://audiospectra.net/instrument-panning-cheat-sheet/
- AudioSpectra — mixing drums: https://audiospectra.net/mixing-drums-complete-guide/
- Point Prime — mixing cheat sheet: https://pointprimerecordings.com/blog/mixing-cheat-sheet/
- Sounds Like You — stereo width: https://soundslikeyoumusic.com/learn/stereo-width
- MixingGPT — trap beats: https://mixinggpt.com/blog/how-to-mix-trap-beats
- Mesh Plugins — vocal doubles: https://shop.meshplugins.com/blogs/the-hidden-sauce/how-to-pan-vocals-and-doubles
- Bchillmix — doubles, ad-libs, harmonies: https://bchillmix.com/blogs/news/garageband-recording-template-for-doubles-ad-libs-and-harmonies
- Plugg Supply — vocal doubles: https://plugg-supply.net/articles/how-to-use-vocal-doubles-and-adlibs
- Thir13een — vocal doubler: https://thir13een.com/blogs/vocal-mixing/vocal-doubler-logic-pro

### Imager и ширина

- iZotope — 6 tips for using Imager in Ozone 9: https://www.izotope.com/community/blog/6-tips-for-using-imager-in-ozone-9
- iZotope — Ozone 9 Imager help: https://s3.amazonaws.com/izotopedownloads/docs/ozone9/en/imager/index.html
- SoundForgePro — Ozone Imager: https://soundforgepro.com/ozone-imager/
- Born Creative Audio — Ozone Imager: https://borncreativeaudio.com/blog/ozone-imager
- SoundShock — Ozone Imager V2: https://soundshockaudio.com/ozone-imager-v2/
- Splice — Ozone Elements Imager: https://splice.com/blog/mastering-ozone-elements-imager/
- Kern Audio — stereo on individual tracks: https://kernaudio.io/guides/stereo/stereo-on-individual-tracks
- Mixanalytic — stereo width measurement: https://mixanalytic.com/blog/stereo-width-measurement-explained-for-audio-pros
- Bchillmix — how wide should your master be: https://bchillmix.com/blogs/news/mastering-stereo-width-how-wide-should-your-master-be
- Seimix — how to mix pads: https://seimix.com/rehber/how-to-mix-pads/
- Roast Your Mix — stereo width: https://roastyourmix.com/learn/stereo-width

---

## 5. Что изменено в коде

- `source/build_plugin_navigator.py`:
  - `APP_VERSION='3.19.0'`;
  - `PAN_GENRES` — уточнённые цифры;
  - `IMAGER_MODES` и `IMAGER_ROLES`;
  - `state.imagerMode`, сохранение `pn-imager-mode`;
  - UI-блок `.pan-imager`, таблица `.imager-table`, правила `.imager-rules`;
  - экспорт / импорт `imagerMode`;
  - 6 новых источников;
  - заголовок пункта «Панорама и Imager».
- `source/test-runtime/ui-test-v2.js` — проверки 4 режимов, 9 строк, сохранения и возврата.
- `source/test_design_audit.py` — проверки `IMAGER_MODES`, `data-imager-mode`, Stereoize, 120 Гц, корреляции.
- `source/build_windows.py` — `UPDATE_NOTES`, README 3.19.0, откат на 3.18.0.
- `source/Plugin_Navigator_Windows_Source/neutralino.config.json` — версия 3.19.0.
- `current/Plugin_Navigator_User_Guide_RU.md` — раздел «Панорама и Imager».
- `README.md` — раздел «Новое в 3.19.0».

---

## 6. Проверки

Фактические результаты:

- **15 Python-тестов PASS**, включая `test_design_audit.py`, `test_builder_explanations.py`, `test_plugin_free_stages.py`, `test_deterministic_build.py` и `test_update_channel.py`.
- **6 Node-тестов PASS**, включая `ui-test-v2.js` (4 режима, 9 строк таблицы, сохранение `pn-imager-mode`, возврат в natural).
- Сборка: `plugins=1544 families=166 profiles=166 sources=33 chains=99`, `Unknown refs: 0`.
- `test_design_audit`: `{version:'3.19.0', steps:353, necessity:{start:197,conditional:110,creative:34,monitor:12}, static_ids:16, html_bytes:35759835, contrast_text:17.11, contrast_muted:7.64}`.
- `test_update_channel`: `exeName: Plugin_Navigator_Full.exe`, `dataFile: %APPDATA%\PluginNavigator\userdata.json`, runtimeChecks «store/restore ok, backup/restore ok (1), update check ok, same version ok, drive direct url ok, offline ok, checksum guard ok, legacy import ok».
- HTML содержит Imager, 4 режима, 9 строк, Stereoize, правило 120 Гц, корреляцию и ссылку на папку 3.19.0.

Артефакты:

| Файл | Размер | SHA-256 |
|---|---:|---|
| `Plugin_Navigator_Full_v3.19.0.html` | 35 759 835 | `bd521971d8fc80435ac96b74fbdf6a6bb680a30095c438d21c5cba7ce259fef8` |
| `Plugin_Navigator_Full_v3.19.0_Windows_x64.zip` | 6 949 496 | `6a9abb4feb7f845d6ca8279a2122ce6017553bc6d3760079abd01f07e9a4f2ca` |
| `Plugin_Navigator_v3.19.0_Download.zip` | 10 408 061 | `bb45245d5e54173e54451c22ea9e3d42d7067c2ec7ad29ef62ca9110c9435374` |
| `latest.json` | 1 657 | `a5571c05f4a70f63082dc41629ec85f6f4dec9fdf258c2e273bf7ab20b899bf1` |

EXE внутри ZIP: `8115932fb15e6d9d4313a454334c44137046c449b9403912bc4d2dcfd10d475f`.

---

## 7. Публикация и откат

**Папка 3.19.0:** `1xJYvxEIT0wl6oZzsa_gzlKy4vI9AxbuB`  
**Файлы (8, все public):**

- Windows ZIP — `141xNYG_UAimgkQ7iM2yM_B_ibkpwKPHk`
- HTML — `1ESWY8WH_cwuKAuez4nSKHkbQQ3NSvN5D`
- Download ZIP — `1Y_8b6AA4najJTUl96f6kyGIlwiNPa7iq`
- CHECKSUMS_SHA256.txt — в папке версии
- гайд HTML — `1QBhW7n6MQ9jfuZAy7qr5dNccH5LvMKdP`
- гайд MD — `1-qNPkn0DCXmTh5CLGv0dLdOTD_DBRXeW`
- отчёт — в папке версии
- дубль manifest — `1NgmcHXg-3aNmPuICkQTDP_l3DI1_gcM6`

**Канонический manifest:** `1-lHfa-c662btVL5ql7Q75Q5xsGp_Ups3` — обновлён, `fetch_page` подтвердил `version: 3.19.0` и `zip.url` на `141xNYG_UAimgkQ7iM2yM_B_ibkpwKPHk`.

**Откат:**

- **3.19.0:** папка `1xJYvxEIT0wl6oZzsa_gzlKy4vI9AxbuB`, ZIP `141xNYG_UAimgkQ7iM2yM_B_ibkpwKPHk`.
- **3.18.0:** коммит `78da578`, папка `14qTTV_qFOCF0tdujaRW8IU0JPygzYb65`, HTML `14kvYrtUWhZAPk7KVs9Qq0hnXJsmQnybX`, Windows ZIP `1MHZtaiRMjDKNRAnhtJOkXBJ6aWCHwrTx`.
- **3.17.0:** коммит `861d8e2`, папка `1gM4QA4IydNSrzNMmpa1N22p5KyGduipq`.

Откат — вернуть предыдущую папку в `update_config.json` → `downloadPage` и канонический `latest.json`, затем перезапустить `test_update_channel.py`.

---

## 8. Ограничения

- Цифры ширины — относительные, не точная шкала Ozone Imager или другого плагина.
- `Stereoize` работает по-разному в разных имаджерах; в приложении описана логика iZotope.
- Однополосный Imager не заменяет multiband/M-S EQ для низа.
- Проверка «на слух» и в mono обязательна: карта — стартовая точка, а не догма.
