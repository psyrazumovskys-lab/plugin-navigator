# Neutralino macOS shell

`bin/neutralino-mac_universal` — официальный Neutralinojs **6.10.0** для macOS,
universal (x86_64 + arm64).

Источник: релиз `neutralinojs/neutralinojs` v6.10.0,
asset `neutralinojs-v6.10.0.zip` → `neutralino-mac_universal`.

Проверка:

```bash
shasum -a 256 bin/neutralino-mac_universal
# 14edc29d1d7452724073d1221e5ea0fa1d867f37ec9fed53428063562c648668
```

Лицензия Neutralinojs — MIT, текст в `LICENSE`.

Почему бинарник лежит в репозитории: сборка macOS-версии должна быть
воспроизводимой без macOS SDK и без скачивания с GitHub во время сборки.
Клиентская библиотека в HTML — 6.10.0, поэтому сервер и клиент совпадают по
версии.
