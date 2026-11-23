#!/bin/bash
# Stop the loopback HTTP server started by Plugin Navigator.app.
set -u
SUPPORT="$HOME/Library/Application Support/PluginNavigator"
PID_FILE="$SUPPORT/mac-server.pid"

if [ -f "$PID_FILE" ]; then
  PID="$(cat "$PID_FILE" 2>/dev/null)"
  case "$PID" in
    ''|*[!0-9]*) ;;
    *) /bin/kill "$PID" 2>/dev/null || true ;;
  esac
fi

/usr/bin/pkill -f "Plugin Navigator.app/Contents/Resources/server.pl" 2>/dev/null || true
/bin/rm -f "$SUPPORT/mac-server.pid" "$SUPPORT/mac-server.port"
echo "Фоновый сервер Plugin Navigator остановлен."
