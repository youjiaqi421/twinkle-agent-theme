#!/usr/bin/env bash
# Zero-intrusion one-click WorkBuddy theme launcher (never modifies WorkBuddy.app)
# Usage:
#   bash tools/launch-workbuddy-theme.sh                        # Default: 小宝请发财 · 浅色
#   bash tools/launch-workbuddy-theme.sh s04-light-up-dark      # Apply any of the 30 themes
#   bash tools/launch-workbuddy-theme.sh --list                 # List all 30 theme IDs
#   bash tools/launch-workbuddy-theme.sh --reset                # Restore default WorkBuddy UI
set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
CDP_PORT="${WORKBUDDY_CDP_PORT:-9229}"

if [[ "${1:-}" == "--list" ]]; then
  node "$REPO_DIR/tools/workbuddy-theme.mjs" --list
  exit 0
fi

# Check if WorkBuddy is already listening on the local CDP port
if ! curl -sf "http://127.0.0.1:${CDP_PORT}/json/list" >/dev/null 2>&1; then
  echo "🚀 Restarting WorkBuddy with local theme bridge (port ${CDP_PORT})..."
  osascript -e 'tell application "WorkBuddy" to quit' 2>/dev/null || true
  sleep 2
  open -a WorkBuddy --args --remote-debugging-port="${CDP_PORT}"

  # Wait up to 15s for WorkBuddy renderer to become ready
  for _ in $(seq 1 30); do
    if curl -sf "http://127.0.0.1:${CDP_PORT}/json/list" | grep -q '"type": "page"'; then
      break
    fi
    sleep 0.5
  done
  sleep 1
fi

WORKBUDDY_CDP_PORT="${CDP_PORT}" node "$REPO_DIR/tools/workbuddy-theme.mjs" "$@"
