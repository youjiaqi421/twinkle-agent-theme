#!/usr/bin/env bash
# One-click macOS Terminal.app installer (colors + crisp 1:1 background wallpaper + set as default)
# Usage:
#   bash tools/install-macos-terminal.sh xiaobao-light   # 小宝请发财 · 浅色 (default)
#   bash tools/install-macos-terminal.sh xiaobao-dark    # 小宝请发财 · 深色
#   bash tools/install-macos-terminal.sh star-light      # 星星人 · 浅色
#   bash tools/install-macos-terminal.sh star-dark       # 星星人 · 深色
set -euo pipefail

VARIANT="${1:-xiaobao-light}"
REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
TERM_DIR="$REPO_DIR/terminals/macos-terminal"

case "$VARIANT" in
  xiaobao-light)
    FILE="$TERM_DIR/Xiaobao-Rich-Light.terminal"
    IMG="$TERM_DIR/terminal-xiaobao-light.jpg"
    NAME="Xiaobao-Rich-Light"
    ;;
  xiaobao-dark)
    FILE="$TERM_DIR/Xiaobao-Rich-Dark.terminal"
    IMG="$TERM_DIR/terminal-xiaobao-dark.jpg"
    NAME="Xiaobao-Rich-Dark"
    ;;
  star-light)
    FILE="$TERM_DIR/Twinkle-Star-Light.terminal"
    IMG="$TERM_DIR/terminal-star-light.jpg"
    NAME="Twinkle-Star-Light"
    ;;
  star-dark)
    FILE="$TERM_DIR/Twinkle-Star-Dark.terminal"
    IMG="$TERM_DIR/terminal-star-dark.jpg"
    NAME="Twinkle-Star-Dark"
    ;;
  *)
    echo "Unknown variant: $VARIANT (use: xiaobao-light | xiaobao-dark | star-light | star-dark)" >&2
    exit 1
    ;;
esac

# Cleanly quit Terminal first so it doesn't flush stale in-memory defaults on exit
osascript -e 'tell application "Terminal" to quit' 2>/dev/null || true
sleep 1

/usr/bin/osascript -l JavaScript - "$FILE" "$IMG" "$NAME" <<'EOF'
ObjC.import('Foundation');
function run(argv) {
  const filePath = argv[0];
  const imgPath = argv[1];
  const profileName = argv[2];

  const profileData = $.NSData.dataWithContentsOfFile(filePath);
  const profileDict = $.NSPropertyListSerialization.propertyListWithDataOptionsFormatError(
    profileData, $.NSPropertyListMutableContainersAndLeaves, null, $()
  );

  // macOS Terminal expects BackgroundImageBookmark to be an NSKeyedArchiver-archived NSData bookmark
  const imgUrl = $.NSURL.fileURLWithPath(imgPath);
  const rawBm = imgUrl.bookmarkDataWithOptionsIncludingResourceValuesForKeysRelativeToURLError(512, $(), $(), $());
  if (rawBm && !rawBm.isNil()) {
    const archivedBm = $.NSKeyedArchiver.archivedDataWithRootObject(rawBm);
    profileDict.setObjectForKey(archivedBm, 'BackgroundImageBookmark');
  }

  profileDict.setObjectForKey(profileName, 'name');
  profileDict.setObjectForKey(2.09, 'ProfileCurrentVersion');
  profileDict.setObjectForKey(0.0, 'BackgroundBlur');
  profileDict.setObjectForKey(120, 'columnCount');
  profileDict.setObjectForKey(36, 'rowCount');

  const defaults = $.NSUserDefaults.alloc.initWithSuiteName('com.apple.Terminal');
  const existing = defaults.dictionaryForKey('Window Settings');
  const ws = existing && !existing.isNil()
    ? $.NSMutableDictionary.dictionaryWithDictionary(existing)
    : $.NSMutableDictionary.dictionary;

  ws.setObjectForKey(profileDict, profileName);
  defaults.setObjectForKey(ws, 'Window Settings');
  defaults.setObjectForKey(profileName, 'Default Window Settings');
  defaults.setObjectForKey(profileName, 'Startup Window Settings');
  return 'Installed & set default: ' + profileName;
}
EOF

open -a Terminal
echo "✅ 已一键安装并打开默认终端主题：${NAME}（含 1:1 清晰壁纸）"
