#!/bin/bash
set -e

rm -rf dist
mkdir -p dist/macOS dist/Windows dist/Ubuntu
WORK_DIR=$(mktemp -d)
DIST_APP="$WORK_DIR/HTMLアプリ化ツール.app"

# --- macOS ビルド ---
/usr/bin/python3 macos/make_icons.py
osacompile -o "$DIST_APP" macos/droplet.applescript

rm -f "$DIST_APP/Contents/Resources/applet.icns"
mv /tmp/generator.icns "$DIST_APP/Contents/Resources/custom.icns"
mv /tmp/webapp.icns "$DIST_APP/Contents/Resources/webapp.icns"
cp macos/make_app.py "$DIST_APP/Contents/Resources/make_app.py"

/usr/libexec/PlistBuddy -c "Delete :CFBundleIconFile" "$DIST_APP/Contents/Info.plist" 2>/dev/null || true
/usr/libexec/PlistBuddy -c "Add :CFBundleIconFile string custom" "$DIST_APP/Contents/Info.plist"

xattr -cr "$DIST_APP"
codesign --force --deep --sign - "$DIST_APP" 2>/dev/null

ditto -c -k --sequesterRsrc --keepParent "$DIST_APP" dist/macOS/HTMLAppTool_macOS.zip
rm -rf "$WORK_DIR"

# --- Windows ビルド (CRLF変換してZIP化) ---
/usr/bin/python3 -c '
data = open("windows/HTMLアプリ化ツール.bat", "r", encoding="utf-8").read().replace("\r\n", "\n").replace("\n", "\r\n")
open("dist/Windows/HTMLアプリ化ツール.bat", "w", encoding="utf-8").write(data)
'
(cd dist/Windows && zip -q ../HTMLAppTool_Windows.zip HTMLアプリ化ツール.bat)

# --- Ubuntu ビルド ---
cp ubuntu/html_app_maker.py ubuntu/install_ubuntu.sh dist/Ubuntu/
(cd dist/Ubuntu && zip -q ../HTMLAppTool_Ubuntu.zip html_app_maker.py install_ubuntu.sh)

cp dist/macOS/HTMLAppTool_macOS.zip dist/
echo "マルチOSビルド完了:"
ls -lh dist/*.zip
