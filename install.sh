#!/usr/bin/env bash
# One-click installer for Twinkle Star & Xiaobao Rich multi-platform theme pack
# Usage:
#   curl -fsSL https://raw.githubusercontent.com/youjiaqi421/twinkle-agent-theme/main/install.sh | bash
#   curl -fsSL https://raw.githubusercontent.com/youjiaqi421/twinkle-agent-theme/main/install.sh | bash -s -- --terminal xiaobao-light
set -euo pipefail

REPO_URL="https://github.com/youjiaqi421/twinkle-agent-theme.git"
PLUGIN_DIR="$HOME/.gemini/config/plugins/twinkle-star-theme"
TERMINAL_VARIANT=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --terminal)
      TERMINAL_VARIANT="${2:-xiaobao-light}"
      shift 2
      ;;
    --terminal=*)
      TERMINAL_VARIANT="${1#*=}"
      shift
      ;;
    *)
      shift
      ;;
  esac
done

echo "✨ Installing Twinkle Star & Xiaobao Rich Theme Pack..."

# 1. Antigravity Theme Plugin (clone or update)
mkdir -p "$(dirname "$PLUGIN_DIR")"
if [[ -d "$PLUGIN_DIR/.git" ]]; then
  echo "🔄 Updating existing installation in $PLUGIN_DIR ..."
  git -C "$PLUGIN_DIR" pull --ff-only
else
  if [[ -d "$PLUGIN_DIR" ]]; then
    BACKUP_DIR="${PLUGIN_DIR}.bak.$(date +%Y%m%d%H%M%S)"
    echo "⚠️ Existing non-git directory found; backing up to $BACKUP_DIR ..."
    mv "$PLUGIN_DIR" "$BACKUP_DIR"
  fi
  echo "📦 Cloning into $PLUGIN_DIR ..."
  git clone --depth 1 "$REPO_URL" "$PLUGIN_DIR"
fi
echo "✅ [Antigravity] Theme plugin ready (Settings → Appearance → Preset)"

# 2. Codex CLI (.tmTheme)
mkdir -p "$HOME/.codex/themes"
cp "$PLUGIN_DIR/codex/cli/"*.tmTheme "$HOME/.codex/themes/"
echo "✅ [Codex CLI] Installed 4 themes to ~/.codex/themes/ (run /theme in Codex CLI)"

# 3. Ghostty (if present)
if [[ -d "$HOME/.config/ghostty" ]]; then
  mkdir -p "$HOME/.config/ghostty/themes"
  cp "$PLUGIN_DIR/terminals/ghostty/"* "$HOME/.config/ghostty/themes/"
  echo "✅ [Ghostty] Installed 4 themes to ~/.config/ghostty/themes/"
fi

# 4. Warp (if present)
if [[ -d "$HOME/.warp" ]]; then
  mkdir -p "$HOME/.warp/themes"
  cp "$PLUGIN_DIR/terminals/warp/"*.yaml "$HOME/.warp/themes/"
  echo "✅ [Warp] Installed 4 themes to ~/.warp/themes/"
fi

# 5. Optional macOS Terminal.app (colors + 1:1 wallpaper + default)
if [[ -n "$TERMINAL_VARIANT" && "$(uname -s)" == "Darwin" ]]; then
  bash "$PLUGIN_DIR/tools/install-macos-terminal.sh" "$TERMINAL_VARIANT"
fi

echo ""
echo "🎉 All done! Next steps:"
echo "  • Antigravity  : Settings → Appearance → Preset → 选择「星星人 · Twinkle Star」或「小宝请发财 · Xiaobao Rich」"
echo "  • Codex CLI    : 输入 /theme 选择对应主题"
echo "  • Codex App    : 查看 $PLUGIN_DIR/codex/codex-app-themes.txt 复制导入串"
echo "  • DSH Web      : 插件 → 添加插件 → 填入 $PLUGIN_DIR/dsh"
if [[ -z "$TERMINAL_VARIANT" && "$(uname -s)" == "Darwin" ]]; then
  echo "  • macOS 终端   : 运行 bash $PLUGIN_DIR/tools/install-macos-terminal.sh xiaobao-light"
fi
echo "  • 自定义文字   : 打开 $PLUGIN_DIR/tools/customize-banner.html 或运行 python3 $PLUGIN_DIR/tools/customize-banner.py \"大宝请发财\""
