# Plugin Navigator 3.25.1 — полный каталог плагинов

Дата проверки: 17 октября 2026.
Ветка: `arena/3088bf19-arena-ai-plugin`, база: `source/plugin_navigator_database.json`.
Приложение: `current/Plugin_Navigator_Full.html`.

## Итог

| Показатель | 2.7.7 | 3.25.1 | Прирост |
|---|---:|---:|---:|
| Карточки плагинов | 365 | **1774** | **+1409** |
| Семейства | 68 | **168** | **+100** |
| Профили | 68 | 168 | +100 |
| Источники | — | 33 | — |
| Цепочки обработки | — | 99 | — |
| Этапы цепочек | — | 22 | — |

Все **1409** карточек, которых не было в Windows-версии 2.7.7, находятся в базе и в
собранном HTML. Это не список импортированных названий: у каждой карточки заполнены
категория, семейство, описание, место в обработке, примечание, официальная ссылка,
аналоги, руководство, ручки, стартовые настройки и сценарии применения.

## Что заполнено

- **1774/1774** — категория, семейство, краткое и полное описание, `where`,
  `placement`, `routing`, `whyChoose`, `note`, `guide`.
- **1774/1774** — официальная ссылка производителя (`official.vendorSite`),
  у **1758** — точная страница продукта (`official.productPage`),
  у **1774** — хаб руководств (`official.manualHub`).
- **9144** ручки с ролью, звучанием, стартовым значением и ограничением.
- **6253** стартовые настройки, **11268** шагов workflow, **6660** сценариев применения.
- **598** карточек с аналогами, **1655** с привязкой к источникам/задачам.
- **84** вендора, **13** категорий.

### Крупнейшие вендоры

| Вендор | Карточек |
|---|---:|
| Waves | 839 |
| Plugin Alliance | 161 |
| Steinberg Media Technologies | 92 |
| Analog Obsession | 81 |
| iZotope | 49 |
| Voxengo | 46 |
| Kilohearts | 44 |
| Arturia | 39 |
| Acon Digital | 30 |
| Blue Cat Audio | 28 |
| Neural DSP | 27 |
| TBProAudio | 24 |
| Overloud | 23 |
| Brainworx | 22 |
| Soundtoys | 20 |

### Статус ручек

| Статус | Карточек |
|---|---:|
| Карта по данным производителя | 965 |
| Карта по конкретному продукту | 463 |
| Карта по документации | 312 |
| Модель уровня семейства | 34 |

## Примеры новых карточек

- **DeNoise 3** (Acon Digital) — AI-шумодав; 9 ручек, включая
  `Mode: Automatic / Manual`, `Noise Floor (dB)`, `Reduction Curve`, `M/S Mode`,
  `Solo Noise`, `Soft Knee (%)`, `Reaction Time (ms)`, `Noise Profile`, `Analyze`;
  четыре стартовых набора: Room Microphones, Lead Vocal, Speech / Podcast / Dialog,
  Samples / Loops.
- **Bus Ride** (Mixdown Online) — финишер шины и мастера; 7 ручек
  (`Input / Preamp`, `HPF / LPF`, `EQ`, `Dynamics`, `Saturation / Character`,
  `Mix / Modules`, `Output`), четыре стартовых набора: Instrument Stem, Drum Bus,
  Bass Bus, Vocal Bus.

## Проверки

```
cd plugin-navigator/source
PYTHONPATH=/tmp/pylibs python3 build_and_test.py
```

Результат: **BUILD + ALL TESTS PASS**.

- `plugins=1774 families=168 profiles=168 sources=33 chains=99`
- `Unknown refs: 0`
- `test_plugin_guides`: 1774 плагина, 9144 ручки, точные product pages — 1758.
- `npm test`: 42 кнопки, 33 источника, 99 пресетов, 1774 плагина в каталоге.
- Повторная сборка детерминирована: тот же HTML и тот же SHA-256.

## Контрольные суммы

| Файл | Размер, байт | SHA-256 |
|---|---:|---|
| `Plugin_Navigator_Full.html` | 43 596 932 | `523fc2d922cd81ebadc92119b4603d78e0f183b05a0ae97fe10a18fade9d2afb` |
| `Plugin_Navigator_Full_v3.25.1_Windows_x64.zip` | 7 740 725 | `840dbba34e6a2fc1f09f18365b259684b6f84d88bedc5eb41ac2367d232af1da` |
| `Plugin_Navigator_v3.25.1_Download.zip` | 12 001 532 | `fecc7c8cdf8ea8bb7b8872e6e5bbd3a4483d97d228a167322165825d66ee931c` |
| `Plugin_Navigator_Full_v3.25.1_macOS_universal.zip` | 8 502 342 | `92696b4dd7a2c9a2fd050fd395954168eade9423016f5138d03d9b609fe4daf1` |
| `Plugin_Navigator_Full_v3.25.1_macOS_launcher.zip` | 6 618 484 | `809b6cb8d33572dbc9a4aea83568205049101baa8ac17ceb0ea21a5c1b109fd5` |

## Почему 3.25.1, а не отдельная 2.8.0

В ветке уже был выпущен полный каталог 3.25.1: те же **1774** карточки, что и в
исходном каталоге 3.25.1, плюс вычитка текстов и macOS-сборка. Отдельная 2.8.0 с
портом 1409 карточек была бы откатом назад, поэтому в ветку опубликована 3.25.1;
черновик 2.8.0 в релиз не пошёл. Актуальная версия в `current/latest.json` —
**3.25.1**.
