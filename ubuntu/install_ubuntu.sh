#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
APP_DIR="$HOME/.local/share/html-app-maker"
mkdir -p "$APP_DIR"
cp "$SCRIPT_DIR/html_app_maker.py" "$APP_DIR/html_app_maker.py"
chmod +x "$APP_DIR/html_app_maker.py"

python3 -c '
import struct, zlib
w, h = 64, 64
raw = bytearray()
for y in range(h):
    raw.append(0)
    for x in range(w):
        dx, dy = x - 31.5, y - 31.5
        if dx*dx + dy*dy <= 29*29:
            r = int(14 + (30 - 14) * (x / 64.0))
            g = int(165 + (58 - 165) * (y / 64.0))
            b = int(233 + (138 - 233) * (x / 64.0))
            raw.extend([r, g, b, 255])
        else:
            raw.extend([0, 0, 0, 0])
def chunk(tag, data):
    return struct.pack("!I", len(data)) + tag + data + struct.pack("!I", zlib.crc32(tag + data) & 0xffffffff)
png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack("!IIBBBBB", w, h, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(bytes(raw))) + chunk(b"IEND", b"")
open("'"$APP_DIR"'/tool_icon.png", "wb").write(png)
open("'"$APP_DIR"'/webapp_icon.png", "wb").write(png)
'

DESKTOP_FILE="$HOME/Desktop/HTMLAppTool.desktop"
cat << DESKTOP > "$DESKTOP_FILE"
[Desktop Entry]
Version=1.0
Type=Application
Name=HTMLAppTool
Comment=Convert HTML file to Desktop App
Exec=/usr/bin/python3 $APP_DIR/html_app_maker.py %F
Icon=$APP_DIR/tool_icon.png
Terminal=false
Categories=Utility;
DESKTOP

chmod +x "$DESKTOP_FILE"
gio set "$DESKTOP_FILE" metadata::trusted true 2>/dev/null || true
echo "Setup Complete: HTMLAppTool created on Desktop."
