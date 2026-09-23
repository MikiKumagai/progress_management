#!/bin/bash
set -eu

# FinderやDockからでも、プロジェクトの環境とDBを使用する。
APP_DIR="$(cd -- "$(dirname -- "$0")" && pwd)"
cd "$APP_DIR"
mkdir -p log
exec >> log/launcher.log 2>&1

printf '\n--- %s ---\n' "$(date '+%Y-%m-%d %H:%M:%S')"
exec "$APP_DIR/.venv/bin/python" -u -m ui.app
