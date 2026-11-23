#!/bin/bash
# Fallback launcher: run the app bundle's executable directly through Terminal.
# This avoids Gatekeeper's app-bundle check on unsigned builds.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
APP="$HERE/Plugin Navigator.app"
/bin/chmod +x "$APP/Contents/MacOS/PluginNavigator" 2>/dev/null || true
if [ ! -x "$APP/Contents/MacOS/PluginNavigator" ]; then
  echo "Не найден Plugin Navigator.app рядом с этим файлом."
  echo "Распакуйте архив целиком и запустите Start_Plugin_Navigator.command из его папки."
  read -r -p "Нажмите Enter, чтобы закрыть окно…" _
  exit 1
fi
exec "$APP/Contents/MacOS/PluginNavigator"
