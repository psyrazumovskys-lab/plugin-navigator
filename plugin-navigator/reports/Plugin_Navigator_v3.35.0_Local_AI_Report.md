# Plugin Navigator 3.35.0 — этап 4 завершён: полок больше нет

**Дата:** 17 октября 2026
**Версия:** 3.35.0
**Каталог:** 1883 плагина, **70 смысловых семейств**, 13 категорий, 33 источника, 114 цепочек, 22 этапа.

---

## 1. Что сделано

Разобраны **все оставшиеся вендорские полки** — 217 плагинов в 64 полках:

| Вендор | Плагинов | Полок | Куда разложены |
|---|---:|---:|---|
| Voxengo | 46 | 8 | 26 семейств |
| Arturia | 39 | 8 | 26 семейств |
| iZotope | 33 | 8 | 20 семейств |
| TBProAudio | 24 | 6 | 15 семейств |
| Bogren Digital | 18 | 1 | 3 семейства |
| Neural DSP | 9 | 2 | 3 семейства |
| Valhalla, SoundToys, Overloud, Mastering the Mix, KORG, Leapwing, Antares и ещё 10 полок | 48 | 31 | 27 семейств |
| **Итого** | **217** | **64** | — |

В базе осталось **0 вендорских полок**. Категории теперь означают только тип обработки: «Steinberg — динамика», «Arturia — эквалайзеры», «FabFilter — реверберация» и подобные полки исчезли. Название производителя осталось там, где ему место — в поле «фирма» и на карточке плагина.

## 2. Категории после разбора

| Категория | Плагинов |
|---|---:|
| Dynamics | 360 |
| EQ и tone shaping | 262 |
| Channel strips и macros | 205 |
| Saturation и color | 185 |
| Metering и utility | 163 |
| Modulation и stereo | 159 |
| Guitar и bass rigs | 144 |
| Reverb | 130 |
| Cleanup и restoration | 87 |
| Creative FX и sound design | 80 |
| Delay | 57 |
| Low-end processing | 46 |
| Instruments | 5 |

## 3. Спорные случаи — проверено по мануалам и описаниям

| Плагин | Что это на самом деле | Куда лёг |
|---|---|---|
| Voxengo Soniformer | 32-полосный спектральный компрессор/экспандер | Multiband и spectral dynamics |
| Voxengo TEQ-421 | фиксированный 3-полосный tone-EQ с гармонической окраской | Shelving, BAX и broad tone |
| Voxengo Peakbuster | транзиент-энхансер | Broadband transient shaping |
| Voxengo Voxformer | вокальный канал-стрип | Vocal chains |
| Voxengo Shumovick | креативный noise-padding, не модуляция | Cinematic и lo-fi transformations |
| Arturia Bus FORCE | параллельный канал-стрип (фильтр/EQ/компрессор/сатурация/клип) | Современные универсальные strips |
| Arturia Efx MOTIONS | многомодульный motion-эффект с beat repeat | Modular и multi-FX |
| Arturia Efx REFRACT | стерео multi-FX на унисоне | Doubling и widening |
| Arturia Pre 1973 / TridA / V76 | предусилители, не эквалайзеры | Console, preamp и analog path |
| Arturia Bus PEAK | лимитер с клиппером и tone-контролем | Brickwall limiters |
| iZotope Ozone 12 Master Rebalance | работа со стемами | Stem separation и drum production |
| iZotope Ozone 12 Unlimiter | восстановление динамики | Creative и extreme compression |
| iZotope Neutron 5 Density | upward-компрессия | Leveling, riders и upward compression |
| TBProAudio SLM2V2 | лимитер-максимайзер, а не метр | Brickwall limiters |
| TBProAudio ISOL8 | инструмент мониторинга (полосы, L/R/M/S) | Monitoring и translation |
| TBProAudio DSEQ3 | динамический спектральный EQ/де-эссер | De-harsh и spectral repair |
| TBProAudio Euphonia3 | сопоставление спектра с референсом | Shelving, BAX и broad tone |
| Bogren IRDX Core / Studio | динамика динамика, не IR-загрузчик | Pedals, cabinets и IR |
| Neural DSP Mantra | вокальная цепочка (тюнинг, Sculpt, компрессор) | Vocal chains |
| KORG Durban | басовый процессор | Bass amps, DI и multiband rigs |
| KORG Rosario | гитарный amp-sim (19 усилителей, включая high-gain) | High-gain guitar amps и suites |
| KORG Zurich | блок из 26 эффектов | Modular и multi-FX |
| Atkinson Gateway | amp-modeler NAM A2 | Clean, crunch и boutique guitar amps |
| Cymatics Voxity | вокальная цепочка | Vocal chains |

## 4. Что изменилось в интерфейсе

- В фильтре семейств больше нет группы «Полки производителей» — только «Типы обработки».
- 70 смысловых семейств, у каждого — пояснение по формуле «Что это → Зачем → Что услышишь → Чем отличается».
- Вендорские полки, которые оставались честными линейками (Voxengo, Arturia и другие), больше не существуют как отдельный уровень: их плагины ищутся по смыслу.
- Поиск 3.34.0 сохранён: главный список — совпадения по названию, фирме, семейству и типу; совпадения только в описании — в свёрнутом блоке.

## 5. Проверки

- Сборка: `plugins=1883 families=70 sources=33 chains=114`, `Unknown refs: 0`.
- `test_secondary_placements.py`: 112 плагинов / 149 связей, Dynamics 360.
- `test_family_explanations.py`: 70 семейств, 13 категорий — все с пояснениями.
- `test_plugin_guides.py`: anySource 64, service/no-source 61.
- `search-test.js`: 12 проверок, включая регрессию `adaptive`.
- Ожидания по числу семейств обновлены: 145 → 134 → 70.
- Полный прогон `build_and_test.py` — см. итог выпуска.

## 6. Что дальше

Этап 4 плана закрыт: вендорских полок не осталось. Следующие возможные шаги — не разбор полок, а качество карточек: проверка редких семейств на достаточность примеров и точечные уточнения раскладки по отзывам пользователей.

## 7. Файлы

- `plugin-navigator/current/Plugin_Navigator_Full_v3.35.0.html`
- `plugin-navigator/source/build_remaining_shelf_maps.py` + 6 JSON-карт
- `plugin-navigator/source/build_last_shelf_map.py` + `last_shelves_map.json`
- Windows/macOS сборки и `latest.json` — в папке выпуска на Google Drive.
