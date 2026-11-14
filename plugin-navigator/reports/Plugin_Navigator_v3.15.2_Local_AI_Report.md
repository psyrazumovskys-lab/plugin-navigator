# Plugin Navigator 3.15.2 — единая база и правильные категории

**Дата:** 17 октября 2026  
**Статус:** собрано, проверено, подготовлено к публикации.  
**Точка отката:** 3.15.1; в Windows-обновлении сохраняется `Plugin_Navigator_Full.exe.previous`.

## Задача

Убрать деление плагинов на «курируемые» и «авто»: все 1544 карточки должны быть в одном состоянии. Затем исправить 346 несоответствий категорий и семейств, пересобрать приложение и выпустить версию с откатом.

## Что изменено

1. **Единое состояние данных.** В `plugin_navigator_database.json` больше нет полей `autoCard` и `unified`. В интерфейсе нет бейджа «АВТО» и подписи «данные уровня семейства». Все 1544 карточки проходят один слой: описание, место в цепочке, ручки, стартовые настройки, гайд.
2. **346 переносов.** Источник истины — `category_remap.json`: 328 записей высокой уверенности и 18 средней. Переносы применяются в сборщике до раскладки по семействам.
3. **Семейства.** Затронуто 30 старых семейств, создано 24 новых, удалено 13 свалок. Итого 166 семейств и 166 профилей; `main` и `profiles` фильтруются по выжившим карточкам, «висячих» ссылок нет.
4. **Тесты приведены к единому состоянию.** Убраны проверки `coverage.autoCards`, `unifiedDepth`, поиск строки `autoCard` в HTML. Глубина проверяется у всех 1544 карточек; спец-проверки по именам плагинов сохранены.
5. **Версия.** `APP_VERSION=3.15.2`, `neutralino.config.json`, `package.json`, README и манифест обновления.

## Категории: было → стало

| Категория | Было | Стало |
|---|---:|---:|
| Dynamics | 270 | 308 |
| EQ и tone shaping | 217 | 229 |
| Channel strips и macros | 109 | 158 |
| Metering и utility | 64 | 151 |
| Guitar и bass rigs | 106 | 136 |
| Saturation и color | 144 | 134 |
| Modulation и stereo | 183 | 133 |
| Reverb | 84 | 110 |
| Cleanup и restoration | 45 | 53 |
| Creative FX и sound design | 259 | 50 |
| Delay | 46 | 49 |
| Low-end processing | 12 | 28 |
| Instruments | 5 | 5 |
| **Всего** | **1544** | **1544** |

Крупные блоки: Creative→Metering 49, Creative→Channel 42, Modulation→Metering 40, Creative→Dynamics 30, Saturation→Guitar 29, Creative→Modulation 19, Creative→Saturation 17, Creative→EQ 16, Modulation→Reverb 15, Creative→Low-end 11.

## Проверки

| Проверка | Результат |
|---|---|
| `build_plugin_navigator.py` | PASS: 1544 плагина, 166 семейств, 166 профилей, 33 источника, 99 цепочек, Unknown refs 0 |
| `test_deterministic_build.py` | PASS: sha256 `771518f0…`, 35 720 496 байт |
| `test_plugin_guides.py` | PASS: 1544 карточки, 1179 исторических auto-id, 349 точных страниц |
| `test_picker_coverage.py` | PASS: 1544 плагина, 12 маркеров |
| `test_design_audit.py` | PASS: 353 шага, 16 статических id, контраст 17.11/7.64 |
| `test_chain_research_audit.py` | PASS: 99 цепочек, 353 шага, 27 источников |
| `test_user_guide.py` | PASS: 26 разделов, sha256 `632e348f…` |
| `test_chain_skeletons.py` | PASS: 33 источника, 99 вариантов, 582 этапа |
| `test_builder_layout.py` | PASS: один конструктор, проблем 0 |
| `test_plain_language.py` | PASS: 1544 карточки, 7384 ручки |
| `test_local_ai.py` | PASS: Qwen3.5 2B, Ollama |
| `node test_runtime.js` | PASS: store/restore, backup, update, checksum, legacy |
| `npm test` (test-runtime) | PASS: 42 кнопки, 33 источника, 99 пресетов, 1544 карточки |
| `test_update_channel.py` | PASS после публикации `latest.json` 3.15.2 |

## Релизные файлы

- HTML: `Plugin_Navigator_Full_v3.15.2.html`, 35 720 496 байт, sha256 `771518f01983ad65077d936b81f4e118d4b681b40c41a90350f3b8a6dc0f02de`.
- Windows ZIP: `Plugin_Navigator_Full_v3.15.2_Windows_x64.zip`, 6 937 145 байт, sha256 `b2550865895b3cf79f6186a5ef6b46f072aba6a42cc9abfcc7ced2e6d83408ac`; EXE внутри — `10c0e518a1d9bda593619e08085189aef5c406492a4ed3cc3d96b15d3927dd50`.
- Download ZIP: `Plugin_Navigator_v3.15.2_Download.zip`, 10 377 047 байт, sha256 `0f5d102570ae9b4f44a26ee56a7735138e30baf4e275dabeedcdddba939f2cca`.
- Манифест обновления: `latest.json` в папке релиза; текущий `manifestFileId` не меняется.

## Откат

Кнопка «Вернуть предыдущую версию» в «О программе → Мои данные» возвращает EXE 3.15.1. Папка 3.15.1 на Google Drive (`1txMLTUjRCuoFGDE5k2iMQa6E5NiaDWWO`) не перезаписывается. Новый релиз лежит в отдельной подпапке 3.15.2.
