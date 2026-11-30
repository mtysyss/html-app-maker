#!/bin/bash
set -e
INSTALL_DIR="$HOME/.local/share/html-app-maker"
mkdir -p "$INSTALL_DIR" "$HOME/Desktop"
cp "$(dirname "$0")/html_app_maker.py" "$INSTALL_DIR/html_app_maker.py"
chmod +x "$INSTALL_DIR/html_app_maker.py"

DESKTOP_ICON="$HOME/Desktop/HTMLアプリ化ツール.desktop"
cat << DESKTOP > "$DESKTOP_ICON"
[Desktop Entry]
Version=1.0
Type=Application
Name=HTMLアプリ化ツール
Comment=HTMLファイルをドロップしてChrome Appモード用アイコンを作成
Exec=/usr/bin/python3 $INSTALL_DIR/html_app_maker.py %F
Icon=applications-internet
Terminal=false
MimeType=text/html;
DESKTOP

chmod +x "$DESKTOP_ICON"
gio set "$DESKTOP_ICON" metadata::trusted true 2>/dev/null || true
echo "セットアップ完了: デスクトップに「HTMLアプリ化ツール」を作成しました。"
echo "※アイコンに禁止マークが出る場合は、右クリック＞「起動を許可する(Allow Launching)」を選択してください。"
