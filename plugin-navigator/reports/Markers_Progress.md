# Маркеры плагинов — прогресс кампании

**Задача:** каждому из 1543 плагинов — паспорт маркеров по трём осям:
- **Сложность** (ровно одна): simple / medium / complex
- **Статус** (ровно один): legend / golden / gem / workhorse
- **Характеры** (0–2): pro / unusual / color / swiss

**Артефакт:** `source/plugin_markers.json` (schema v1). Mono/Stereo-варианты наследуют маркеры базового продукта. Каждый неочевидный маркер — с фактом в `basis` (источник карточки кампании «Простым языком» или живой поиск).

**План:** ~1543 плагина ≈ 1218 продуктов, партии по 50–80, всего ~20–25 партий. Пробная партия 60 — на проверку пользователю, дальше без подтверждений.

## Партия 1 (ПРОБНАЯ, 60) — 31.10.2026

Состав: преднамеренно нерепрезентативный (пересэмплированы знаменитые — для калибровки определений).

- Записей: 60 (legend 16 / golden 18 / gem 7 / workhorse 19)
- Сложность: simple 32 / medium 16 / complex 12
- Характеры: color 23 / pro 17 / swiss 9 / unusual 4
- QA: имена против db, словари осей, CJK/смешанные скрипты — ЧИСТО
- Флаги на калибровку (обсудить с пользователем):
  1. FabFilter Pro-R — golden или gem? (популярен, но не «тот самый стандарт» ревербов)
  2. RCompressor Stereo — считать ли «вездесущность через бандлы Waves» золотым стандартом?
  3. ValhallaSupermassive — gem или golden? (бесплатный + культ + списки «недооценённых»)

Калибровочные поиски партии: Plugin Alliance/PluginBoutique (SILO), Sweetwater/Gearspace/Dubspot (BAX EQ), Tape Op/SOS/Equipboard (Scheps Omni Channel), KVR/Sweetwater (Kramer Master Tape).

## Партия 2 (77) — 31.10.2026

Abbey Road (Chambers/Plates/REDD.37.51/RS56/TG12345/J37-варианты), API (550B/560 + все Mono/Stereo), Soundtoys (весь каталог, 20), Valhalla (7), FabFilter (остаток, 10), Ozone 12 (главный + 13 модулей). Поиск-калибровка: Reddit/MusicProductionWiki/Sinesquares (Soundtoys), PluginDrop/GhostNote (Valhalla), mixinggpt/HomeStudioToday (Timeless 3), RA/Sweetwater (Plates/Chambers). Ключевые решения: Little AlterBoy → golden («industry standard» хит-парадов), ValhallaRoom/Plate → golden, Timeless 3 → gem (стандарт дилэя остаётся за EchoBoy), модули Ozone наследуют golden комплекта. Коммит 4054b16.

## Партия 3 (128) — 31.10.2026

Весь iZotope (13 старых модулей Ozone + 7 недостающих Ozone 12 + 12 Neutron 5 + 4 Abbey Road Vinyl) и весь Steinberg (92 стоковых Cubase/Nuendo). Решения: Neutron 5 → gem (хвалим, но не стандарт), модули Ozone (оба поколения) → golden, Steinberg EQ-P1A/EQ-M5 → legend (нелицензированные оммажи Pultec EQP-1A/MEQ-5), Frequency → gem (лучший стоковый EQ), остальной Steinberg → workhorse (сток: вездесущ в DAW, вне её не цитируется). Коммит 9a809b1.

## ИТОГО на конец захода: 265/1543 (17.2%)

Сложность: simple 154 / medium 88 / complex 23. Статус: legend 52 / golden 57 / gem 38 / workhorse 118. Характеры: color 89 / unusual 29 / swiss 17 / pro 19. Пропорции пока искажены пересэмплированием знаменитых; работа продолжается партиями по 50–130.
