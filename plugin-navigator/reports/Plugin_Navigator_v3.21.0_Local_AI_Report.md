# Plugin Navigator 3.21.0 — Audiopunks Everything Bundle

**Дата:** 17 октября 2026  
**Версия:** 3.21.0  
**Предыдущая версия:** 3.20.0 (коммит `68795bd`)  
**Ветка:** `arena/3088bf19-arena-ai-plugin`

---

## 1. Что сделано

В каталог добавлены **8 плагинов Audiopunks** из папки установщиков пользователя:

- Buenos 1.1.0;
- Ecoplate Reverb 1.0.0;
- Mongrel Rack 1.0.3;
- SansAmp Rack 1.0.1;
- Spectra 610 Complimiter 1.0.3;
- Tape Eater 1.0.0;
- Telefunken Echomixer 1.2.2;
- The Great British Spring 1.0.1.

**EAR 660 не добавлен:** его нет в папке установщиков, хотя на сайте Audiopunks он входит в Everything Bundle. Это сознательное решение по фактическому составу папки, а не пропуск.

Каждый плагин получил тот же слой, что и остальные карточки:

- официальную страницу продукта Audiopunks и общий manual hub;
- полное описание, «почему выбрать», «кому подходит», «кому не подходит»;
- место в цепочке, routing и применение по 33 источникам;
- маркеры сложности, статуса и характеров;
- карту конкретного продукта: **106 ручек** с ролью, «что слушать» и стартовым значением;
- **4 стартовые настройки** на плагин — 32 рецепта;
- слой «простым языком»: what / why / hear / diff и 4 ключевые ручки без жаргона;
- отдельные стартовые значения продукта — **32 пары «ручка: значение»**.

Итоговые счётчики сборки: **1582 плагина, 168 семейств, 33 источника, 99 цепочек**. В интерфейсе — «N из 1582».

---

## 2. Состав: 8 плагинов

| Плагин | Категория | Семейство | Ручек | Рецептов |
|---|---|---|---:|---:|
| Buenos | Creative FX и sound design | Modular и multi-FX | 12 | 4 |
| Ecoplate Reverb | Reverb | Plate и chamber reverbs | 13 | 4 |
| Mongrel Rack | Creative FX и sound design | Modular и multi-FX | 13 | 4 |
| SansAmp Rack | Guitar и bass rigs | Pedals, cabinets и IR | 18 | 4 |
| Spectra 610 Complimiter | Dynamics | VCA и bus-компрессоры | 12 | 4 |
| Tape Eater | Saturation и color | Cassette и lo-fi | 16 | 4 |
| Telefunken Echomixer | Saturation и color | Console, preamp и analog path | 14 | 4 |
| The Great British Spring | Reverb | Spring reverbs (новое) | 8 | 4 |

---

## 3. Что сверено с официальными источниками

- **Buenos.** Пять эффект-карт: Buenos Notches (phaser), Singularity (Spaghettification), Death Flange (swept reverb), Canyon Reverb (Gorge, Flow) и Micro Pitch Shift (XTalk, Haas). Подтверждены Main encoder, Secondary encoder, Bypass и Effect switches, слот карточки.
- **Ecoplate Reverb.** Гибрид свёртки и алгоритма по экземпляру Chris Coady; Decay, непрерывная Width, gain-compensated фильтры до/после эффекта, Mix/LVL, Pre-delay, Sync to Tempo, Input, Analog switch, Output Gain, ACG Filter.
- **Mongrel Rack.** Восемь процессоров Tchad Blake: Analog Delay 680, The Shaft, Tesla, Mongrel Mask, Vibrato TB Mod, Mongrelizer, Tremola, Gator. Rack Input/Output/Mix/Bypass и перестановка порядка перетаскиванием.
- **SansAmp Rack.** Коллаборация Audiopunks и Tech 21. Classic: LEAD/NORMAL/BASS, PRESENCE, AMPLIFIER, HIGH, OUTPUT и dip switches. PSA-1: BUZZ, PUNCH, CRUNCH, DRIVE, LOW/HIGH, LEVEL. Rack input/output, L/R и M/S, insert points, Mix, Phase.
- **Spectra 610 Complimiter.** Model 610 Уильяма Г. Диллея: раздельные peak limiting и compression, Slope от 1.1:1 до 100:1, автоматическая атака, release 50 мс–10 с, режимы Peak Limiting Only / Compression + Limiting / Compression Only, Vintage/Modern, Mism, Mix, Input Pad.
- **Tape Eater.** Два движка: кассетный тракт и Chew. Chew artefact amount, depth, speed, randomness, pitch bend, Magnetosis, Standard/Mismatched, Chew AM, tape saturation, bias, dropouts speed, playhead angle, speaker, EQ, internal mix, Play/Stop.
- **Telefunken Echomixer.** Модифицированный прибор 1960 года: три германиевых канала A/B/C с daisy chain, Reverb Mix и германиевая окраска, Pre-delay, mono/width, три пружинных танка, Spring Length, Global Tone EQ и Mix. Калибровка входа: оранжевый LED мигает, оптимум −18…−22 dBFS.
- **The Great British Spring.** Bandive, два танка Accutronics в пластиковой трубе, true stereo, Length, Pre-delay до 200 мс, gain-compensated HPF/LPF с bypass по двойному клику, Automatic Gain.

Цены в карточки не вносились: пользователь просил их не добавлять.

---

## 4. Изменённые файлы

- `source/audiopunks_catalog.py` — 8 карточек, семейство Spring reverbs, применения по источникам;
- `source/audiopunks_controls.py` — 106 ручек;
- `source/audiopunks_starters.py` — 32 стартовых значения;
- `source/test_audiopunks_layer.py` — новый аудит слоя;
- `source/build_plugin_navigator.py` — импорт слоя, версия 3.21.0;
- `source/product_control_maps.py` — карты ручек;
- `source/official_plugin_references.py` — вендор Audiopunks;
- `source/plain_language_guide.json` — 8 новых записей слоя «простым языком»;
- `source/plugin_markers.json` — 8 новых наборов маркеров;
- `source/build_windows.py`, `neutralino.config.json`, `README_RU.txt`, `README.md` — версия, счётчики и заметки выпуска;
- обновлены счётчики в Python- и node-тестах.

---

## 5. Проверки

- Python: **17/17** — включая `test_acoustica_layer.py` (30 карточек, 214 ручек, 120 рецептов) и `test_audiopunks_layer.py` (8 карточек, 106 ручек, 32 рецепта, 32 стартовых значения, имена входят в карту продукта, официальные ссылки уникальны).
- Node: **6/6** — каталог 1582, 168 семейств, 22 этапа, маркеры 1582, пустой шаблон, гайды, кнопки.
- Сборка: `plugins=1582 families=168 profiles=168 sources=33 chains=99`, `Unknown refs: 0`.
- HTML: 37 024 888 байт.
- Детерминированная сборка: повторный запуск даёт тот же SHA-256.
- `test_update_channel.py` — после записи `latest.json`.

---

## 6. Откат и публикация

- **Откат на 3.20.0:** коммит `68795bd`; папка Google Drive `1d5FFNLhJ94XhOIeZ-GE95RIT-jzJfrPw`.
- Новая версия публикуется в `01 · Продукт — Plugin Navigator` (`104hZ6oBpmDMFl7k8O4IHYDAKXIMqTtcS`), в отдельную подпапку 3.21.0.
- Файлы релиза, `latest.json`, `CHECKSUMS_SHA256.txt` и отчёт открываются по ссылке «Читатель».
- Точные размеры и SHA-256 — в `current/CHECKSUMS_SHA256.txt` и `latest.json`.

---

## 7. Ограничения

- Audiopunks не публикует отдельные PDF-мануалы с полным списком диапазонов для всех карточек; названия ручек взяты с официальных страниц и digital manual, а стартовые значения — практическая точка входа.
- У Buenos часть параметров зависит от выбранной эффект-карты, поэтому Main и Secondary encoder описаны как контекстные, без выдуманных фиксированных диапазонов.
- Плагины не проверялись на слух в этой сессии; карточки описывают назначение и безопасный старт, а не гарантируют результат на любом материале.
- EAR 660 остаётся вне каталога до отдельного запроса: в папке пользователя его нет.
