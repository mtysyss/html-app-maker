#!/bin/bash
set -e

rm -rf dist
mkdir -p dist/macOS dist/Windows dist/Ubuntu
WORK_DIR=$(mktemp -d)
DIST_APP="$WORK_DIR/HTMLAppTool.app"

/usr/bin/python3 macos/make_icons.py
osacompile -o "$DIST_APP" macos/droplet.applescript

rm -f "$DIST_APP/Contents/Resources/applet.icns"
mv /tmp/generator.icns "$DIST_APP/Contents/Resources/custom.icns"
mv /tmp/webapp.icns "$DIST_APP/Contents/Resources/webapp.icns"
cp macos/url.js macos/browser.js "$DIST_APP/Contents/Resources/"

/usr/libexec/PlistBuddy -c "Delete :CFBundleIconFile" "$DIST_APP/Contents/Info.plist" 2>/dev/null || true
/usr/libexec/PlistBuddy -c "Add :CFBundleIconFile string custom" "$DIST_APP/Contents/Info.plist"

xattr -cr "$DIST_APP"
codesign --force --deep --sign - "$DIST_APP" 2>/dev/null

ditto -c -k --sequesterRsrc --keepParent "$DIST_APP" dist/HTMLAppTool_macOS.zip
rm -rf "$WORK_DIR"

/usr/bin/python3 -c '
for fname in ["install_windows.bat", "html_app_maker.ps1"]:
    data = open("windows/" + fname, "r", encoding="utf-8").read().replace("\r\n", "\n").replace("\n", "\r\n")
    open("dist/Windows/" + fname, "w", encoding="ascii").write(data)
'
(cd dist/Windows && zip -q ../HTMLAppTool_Windows.zip install_windows.bat html_app_maker.ps1)

cp ubuntu/html_app_maker.py ubuntu/install_ubuntu.sh dist/Ubuntu/
chmod +x dist/Ubuntu/install_ubuntu.sh dist/Ubuntu/html_app_maker.py
(cd dist/Ubuntu && zip -q ../HTMLAppTool_Ubuntu.zip html_app_maker.py install_ubuntu.sh)

echo "Build Complete:"
ls -lh dist/*.zip
