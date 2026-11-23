#!/bin/bash
# Plugin Navigator — macOS launcher.
#
# The application itself is the same self-contained HTML build as the Windows
# release.  A tiny local HTTP server (Perl, shipped with macOS) gives the page
# a stable http://127.0.0.1:PORT origin, so localStorage keeps the user's
# favorites, notes and chains between launches.  The page is opened in a
# dedicated Chrome/Edge/Brave app window when one of those browsers exists;
# otherwise the default browser is used.

set -u

HERE="$(cd "$(dirname "$0")" && pwd)"
RES="$(cd "$HERE/../Resources" && pwd)"
SUPPORT="$HOME/Library/Application Support/PluginNavigator"
PORT_FILE="$SUPPORT/mac-server.port"
LOG_FILE="$SUPPORT/mac-server.log"
URL=""

mkdir -p "$SUPPORT"

ping_server() {
  local port
  [ -f "$PORT_FILE" ] || return 1
  port="$(cat "$PORT_FILE" 2>/dev/null)"
  case "$port" in
    ''|*[!0-9]*) return 1 ;;
  esac
  /usr/bin/curl -fsS --max-time 1 "http://127.0.0.1:$port/__pn_ping" 2>/dev/null \
    | /usr/bin/grep -q 'plugin-navigator-mac'
}

if ping_server; then
  URL="http://127.0.0.1:$(cat "$PORT_FILE")/"
elif [ -x /usr/bin/perl ]; then
  /usr/bin/nohup /usr/bin/perl "$RES/server.pl" "$RES" "$SUPPORT" >>"$LOG_FILE" 2>&1 &
  disown $! 2>/dev/null || true
  for _ in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20; do
    /bin/sleep 0.15
    if ping_server; then
      URL="http://127.0.0.1:$(cat "$PORT_FILE")/"
      break
    fi
  done
fi

# Perl is part of macOS, but keep a graceful fallback just in case the server
# cannot start: open the HTML directly.  Browsers may then restrict localStorage
# for file:// pages, so the server path above is always preferred.
if [ -z "$URL" ]; then
  /usr/bin/open "$RES/Plugin_Navigator_Full.html"
  exit 0
fi

open_chromium_app() {
  local app="$1"
  [ -d "$app" ] || return 1
  /usr/bin/open -na "$app" --args \
    --app="$URL" \
    --user-data-dir="$SUPPORT/BrowserProfile" \
    --no-first-run \
    --no-default-browser-check \
    --disable-session-crashed-bubble \
    >/dev/null 2>&1 &
  return 0
}

# A separate browser profile keeps Plugin Navigator data away from the user's
# normal browsing and makes the window look like a standalone application.
if open_chromium_app "/Applications/Google Chrome.app"; then exit 0; fi
if open_chromium_app "$HOME/Applications/Google Chrome.app"; then exit 0; fi
if open_chromium_app "/Applications/Microsoft Edge.app"; then exit 0; fi
if open_chromium_app "/Applications/Brave Browser.app"; then exit 0; fi
if open_chromium_app "/Applications/Chromium.app"; then exit 0; fi

# Safari, Firefox or whatever the user chose as the default browser.
/usr/bin/open "$URL"
exit 0
