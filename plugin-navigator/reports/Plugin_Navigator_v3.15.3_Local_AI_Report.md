# Plugin Navigator 3.15.3 — компоненты вернулись к своим продуктам

**Дата:** 17 октября 2026  
**Статус:** собрано, проверено, подготовлено к публикации.  
**Точка отката:** 3.15.2; в Windows-обновлении сохраняется `Plugin_Navigator_Full.exe.previous`.

## Задача

Провести повторный аудит всех 1544 карточек по категориям и семействам, сверить спорные места с сайтами вендоров и исправить подтверждённые ошибки. В аудите нашлись две системные проблемы:

1. **54 карточки в 24 товарных группах** лежали не в той категории, что их базовый продукт. Это компоненты `Mono`, `Stereo`, `Live`, `LT`: базовая карточка получила смысловое семейство, а компоненты остались в общих «форматных» корзинах Waves.
2. **10 карточек в `EQ и tone shaping`** по функции не являются эквалайзерами: мастеринговые цепочки, канальные стрипы, стерео-расширители, энхансеры.

Дополнительно исправлены очевидные дубли внутри EQ: `bx_masterdesk`, `bx_boom`, `bx_refinement` уже входили в 54 карточки как расщеплённые версии.

## Что изменено

1. **64 новых переноса** добавлены в `category_remap.json`: 54 исправления расщеплённых компонентов и 10 не-эквалайзеров. Всего записей стало 410.
2. **Ни одна карточка не удалена.** В базе по-прежнему 1544 карточки, 13 категорий, 166 семейств. Имена уникальны, `familyKey` у всех совпадает с категорией и семейством.
3. **Семейства перенесены вместе с карточками.** Ни одно семейство не оказалось в двух категориях: проверка `families across cats = 0`.
4. **Версия:** `APP_VERSION=3.15.3`, `neutralino.config.json`, `package.json`, `package-lock.json`, README, руководство и манифест обновления.
5. **Откат сохранён:** предыдущий EXE 3.15.2 остаётся рядом, папка 3.15.2 на Google Drive не перезаписывается.

## Категории: было → стало

| Категория | 3.15.2 | 3.15.3 | Δ |
|---|---:|---:|---:|
| Dynamics | 308 | 300 | −8 |
| EQ и tone shaping | 229 | 214 | −15 |
| Channel strips и macros | 158 | 173 | +15 |
| Metering и utility | 151 | 143 | −8 |
| Guitar и bass rigs | 136 | 121 | −15 |
| Saturation и color | 134 | 133 | −1 |
| Modulation и stereo | 133 | 138 | +5 |
| Reverb | 110 | 110 | 0 |
| Cleanup и restoration | 53 | 65 | +12 |
| Creative FX и sound design | 50 | 55 | +5 |
| Delay | 49 | 49 | 0 |
| Low-end processing | 28 | 38 | +10 |
| Instruments | 5 | 5 | 0 |
| **Всего** | **1544** | **1544** | **0** |

## Что перенесено

### 54 компонента к своим базовым продуктам

| Продукт | Карточек | Было | Стало |
|---|---:|---|---|
| InPhase | 8 | Metering и utility | Modulation и stereo |
| Sibilance | 4 | Dynamics | Cleanup и restoration |
| DeEsser | 2 | Dynamics | Cleanup и restoration |
| RDeEsser | 2 | Dynamics | Cleanup и restoration |
| DeBreath | 1 | Channel strips и macros | Cleanup и restoration |
| SPL De-Esser Dual-Band | 1 | Dynamics | Cleanup и restoration |
| Ozone 12 Spectral Shaper | 1 | Dynamics | Cleanup и restoration |
| bx_refinement | 1 | EQ и tone shaping | Cleanup и restoration |
| Vocal Rider | 4 | Channel strips и macros | Dynamics |
| Scheps Parallel Particles | 2 | Dynamics | Low-end processing |
| JJP Bass | 3 | Guitar и bass rigs | Channel strips и macros |
| JJP Guitars | 2 | Guitar и bass rigs | Channel strips и macros |
| CLA Guitars | 2 | Guitar и bass rigs | Channel strips и macros |
| EKramer Bass | 2 | Guitar и bass rigs | Channel strips и macros |
| EKramer Guitar | 2 | Guitar и bass rigs | Channel strips и macros |
| Kramer HLS | 2 | EQ и tone shaping | Channel strips и macros |
| MaxxBass | 2 | Guitar и bass rigs | Low-end processing |
| RBass / Renaissance Bass | 2 | Guitar и bass rigs | Low-end processing |
| OneKnob Phatter | 2 | Creative FX и sound design | Low-end processing |
| bx_boom | 1 | EQ и tone shaping | Low-end processing |
| Morphoder | 3 | Modulation и stereo | Creative FX и sound design |
| OVox | 2 | Modulation и stereo | Creative FX и sound design |
| Berzerk | 2 | Saturation и color | Creative FX и sound design |
| bx_masterdesk | 1 | EQ и tone shaping | Channel strips и macros |
| **Итого** | **54** | | |

### 10 не-эквалайзеров из EQ

| Карточка | Функция | Стало |
|---|---|---|
| bx_masterdesk Pro | Мастеринговая цепочка | Channel strips и macros |
| bx_masterdesk True Peak | Мастеринговая цепочка | Channel strips и macros |
| bx_boom V3 | Формирователь бочки и низа | Low-end processing |
| bx_console AMEK 200 | Канальный стрип | Channel strips и macros |
| Swivel Audio HitStrip | Канальный стрип | Channel strips и macros |
| Noveltech Vocal Enhancer | Вокальный энхансер | Channel strips и macros |
| bx_enhancer | Сатуратор + компрессор + EQ + клиппер | Channel strips и macros |
| SPL BiG | Расширитель стереообраза | Modulation и stereo |
| bx_shredspread | M/S-ширина и EQ | Modulation и stereo |
| Noveltech Character | Энхансер характера | Saturation и color |
| **Итого** | | **10** |

### Что осталось спорным и не менялось

- `Swivel Audio Knocktonal` — тюнинг барабанов по нотам; формально резонансный EQ, но точной категории в сетке нет.
- `SPL Vitalizer` — базовая карточка в Saturation, `MK2-T`/`MK3-T` в EQ; можно выбрать одну политику позже.
- `Lindell 50 Buss` / `80 Buss` — шинные модули в Saturation; для шинной сатурации это допустимо.

## Проверки

| Проверка | Результат |
|---|---|
| `build_plugin_navigator.py` | PASS: 1544 плагина, 166 семейств, 166 профилей, 33 источника, 99 цепочек, Unknown refs 0 |
| `test_deterministic_build.py` | PASS: sha256 `ab890b73…`, 35 725 912 байт |
| `test_plugin_guides.py` | PASS: 1544 карточки, 1179 исторических auto-id, 313 vendor-описаний (133 источника), глубина 1544 |
| `test_picker_coverage.py` | PASS: 1544 плагина, 12 маркеров |
| `test_design_audit.py` | PASS: 353 шага, 16 статических id, контраст 17.11/7.64, 35 725 912 байт |
| `test_chain_research_audit.py` | PASS: 99 цепочек, 353 шага, 27 источников |
| `test_user_guide.py` | PASS: 26 разделов, 166 598 байт, sha256 `bae940d0…` |
| `test_chain_skeletons.py` | PASS: 33 источника, 99 вариантов, 582 этапа |
| `test_builder_layout.py` | PASS: один конструктор, проблем 0 |
| `test_plain_language.py` | PASS: 1544 карточки, 7384 ручки |
| `test_local_ai.py` | PASS: Qwen3.5 2B, Ollama |
| `node test_runtime.js` | PASS: store/restore, backup, update, checksum, legacy |
| `npm test` (test-runtime) | PASS: 42 кнопки, 33 источника, 99 пресетов, 1544 карточки |
| `test_update_channel.py` | PASS после публикации `latest.json` 3.15.3 |

## Релизные файлы

- HTML: `Plugin_Navigator_Full_v3.15.3.html`, 35 725 912 байт, sha256 `ab890b73041fba965dd1654ced7c567c6c35b4e48a15425790dd9c0d485de08b`.
- Windows ZIP: `Plugin_Navigator_Full_v3.15.3_Windows_x64.zip`, 6 939 566 байт, sha256 `2eb01dbff20cd48fa8d31ebbf63705b6fcb42e9f0a5cacf22646e1bfe76b790d`; EXE внутри — `ee60d8096db5af2b4212449c006d4fe0055907bf7512186830908822034cd38c`.
- Download ZIP: `Plugin_Navigator_v3.15.3_Download.zip`; точный размер и sha256 — в `CHECKSUMS_SHA256.txt` (файл пересобран после финального отчёта).
- Манифест обновления: `latest.json` в папке релиза; `manifestFileId` не меняется.

## Откат

Кнопка «Вернуть предыдущую версию» в «О программе → Мои данные» возвращает EXE 3.15.2. Папка 3.15.2 на Google Drive не перезаписывается. Новый релиз лежит в отдельной подпапке 3.15.3.

## Источники

- Waves DeBreath — https://www.waves.com/plugins/debreath
- Waves DeEsser — https://www.waves.com/plugins/deesser
- Waves RDeEsser — https://www.waves.com/plugins/renaissance-deesser
- Waves Sibilance — https://www.waves.com/plugins/sibilance
- Waves InPhase — https://www.waves.com/plugins/inphase
- Waves MaxxBass — https://www.waves.com/plugins/maxxbass
- Waves OneKnob Phatter — https://www.waves.com/plugins/oneknob-phatter
- Waves Morphoder — https://www.waves.com/plugins/morphoder
- Waves OVox — https://www.waves.com/plugins/ovox-vocal-resynthesis
- Waves Vocal Rider — https://www.waves.com/plugins/vocal-rider
- Waves Scheps Parallel Particles — https://www.waves.com/plugins/scheps-parallel-particles
- Waves JJP Bass — https://www.waves.com/plugins/jjp-bass
- Waves JJP Guitars — https://www.waves.com/plugins/jjp-guitars
- Waves CLA Guitars — https://www.waves.com/plugins/cla-guitar
- Waves Eddie Kramer Guitar Channel — https://www.waves.com/plugins/eddie-kramer-guitar-channel
- Waves Eddie Kramer Bass Channel — https://www.waves.com/plugins/eddie-kramer-bass-channel
- Waves Kramer HLS Channel — https://www.waves.com/plugins/kramer-hls-channel
- Waves Renaissance Bass — https://www.waves.com/plugins/renaissance-bass
- Waves Berzerk — https://www.waves.com/plugins/berzerk-distortion
- Brainworx bx_masterdesk Pro — https://www.plugin-alliance.com/en/products/bx_masterdesk_pro.html
- Brainworx bx_boom V3 — https://www.plugin-alliance.com/en/products/bx_boom_v3.html
- Brainworx bx_refinement V3 — https://files.plugin-alliance.com/products/bx_refinement_v3/bx_refinement_v3_manual.pdf
- Brainworx bx_console AMEK 200 — https://www.kvraudio.com/news/native-instruments-plugin-alliance-releases-brainworx-bx_console-amek-200-59180
- Swivel Audio HitStrip — https://swivel-audio.com/hitstrip/
- Noveltech Character / Vocal Enhancer — https://www.plugin-alliance.com/en/brand/noveltech.html
- Brainworx bx_enhancer — https://www.plugin-alliance.com/products/bx_enhancer
- SPL BiG — https://www.soundonsound.com/news/spl-big-plugin-alliance
- Brainworx bx_shredspread — https://www.plugin-alliance.com/collections/all?page=3
- SPL De-Esser Classic / Dual-Band — https://www.plugin-alliance.com/products/de-esser-collection
- iZotope Ozone Spectral Shaper — https://www.izotope.com/en/learn/clean-mastering
