# Plugin Navigator 3.2.0 — отчёт по локальному ИИ и каталогу

Дата выпуска: 28 октября 2026. Коммит ветки arena/3088bf19-arena-ai-plugin.

## Что изменилось в 3.2.0

Каталог из отчёта Cubase (1543 плагина: 365 курированных + 1178 авто-карточек) получил
индивидуальные описания вместо общесемейного текста:

- 312 авто-карточек описаны индивидуально — все вендоры, кроме Waves (705) и
  Plugin Alliance (161), которые получают описания в следующих релизах;
- 132 описания сверены с официальными источниками вендоров (28.10.2026): каталог
  voxengo.com (все 46 продуктов), загрузочная страница tbproaudio.de, masteringthemix.com,
  документация Steinberg (Cubase 13/15), korg.com (гаджеты Gadget), neuraldsp.com (Mantra),
  overloud.com (серия Gem), продукты Arturia FX Collection, Cymatics Voxity, NAM/Gateway;
- 180 описаний составлены по базе знаний ассистента с честной пометкой источника в карточке;
- Controls и Starting Settings авто-карточек остаются Family-level, бейдж «АВТО» сохранён;
- описание входит в поисковый индекс карточки; ИИ видит источник описания в контексте
  (строка «АВТО-КАРТОЧКА … описание индивидуальное — …»).

## Состояние ИИ-движка (без изменений с 3.0.0)

- Встроенный WebLLM: Qwen3.5 2B (Q8_0, ~1,1 ГБ, скачивается один раз), num_ctx 8192;
- Подключение Ollama: /api/tags, /api/chat, /api/pull, стриминг, выбор модели,
  OLLAMA_ORIGINS для CORS, num_predict:numPredict;
- Протокол «ЗАПРОС ДАННЫХ» (правило 18): 6 инструментов только-чтение, до 3 раундов
  за ответ, единый для WebLLM и Ollama (search_plugins, plugin_card, family_plugins,
  category_plugins, source_tasks, owned_plugins);
- Строгий retrieval-контекст slice(0,8000), max_tokens:aiNP(800), think-фикс,
  pn-ai-backend и aiBackend-обёртки сохранены.

## Проверки

- node --check встроенного скрипта HTML: OK;
- 6/6 аудитов PASS (user_guide, design, chain_research, plugin_guides, local_ai,
  deterministic_build) — deterministic_build: побайтовая воспроизводимость сборки;
- контрольные суммы SHA-256 для зипов и EXE в CHECKSUMS_SHA256.txt.

## Данные

- Покрытие каталога: 1543 плагина, 155 семейств, 99 цепочек, 33 источника задач;
- coverage.autoCards = 1178, coverage.autoDesc = 312 (132 vendor / 180 knowledge);
- 365 курированных карточек не изменялись.
