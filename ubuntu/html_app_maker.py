#!/usr/bin/env python3
import os
import sys
import urllib.parse
import subprocess
import tkinter as tk
from tkinter import filedialog

def get_default_browser_cmd():
    try:
        desktop_file = subprocess.check_output(
            ["xdg-settings", "get", "default-web-browser"],
            text=True, stderr=subprocess.DEVNULL
        ).strip()
        name = desktop_file.lower()
        if "chrome" in name:
            return ["google-chrome"], True
        if "edge" in name:
            return ["microsoft-edge"], True
        if "brave" in name:
            return ["brave-browser"], True
        if "chromium" in name:
            return ["chromium-browser"], True
        if "vivaldi" in name:
            return ["vivaldi"], True
        if "firefox" in name:
            return ["firefox"], False
    except Exception:
        pass
    return ["xdg-open"], False

def make_desktop_app(html_path):
    abs_path = os.path.abspath(html_path)
    if not os.path.isfile(abs_path):
        return
    base_name = os.path.splitext(os.path.basename(abs_path))[0]
    file_url = "file://" + urllib.parse.quote(abs_path)

    browser_cmd, is_chromium = get_default_browser_cmd()
    if is_chromium:
        exec_str = f'{browser_cmd[0]} --app="{file_url}"'
        run_args = browser_cmd + [f"--app={file_url}"]
    else:
        exec_str = f'{browser_cmd[0]} "{file_url}"'
        run_args = browser_cmd + [file_url]

    app_data_dir = os.path.expanduser("~/.local/share/html-app-maker")
    os.makedirs(app_data_dir, exist_ok=True)
    default_icon = os.path.join(app_data_dir, "webapp_icon.png")
    icon_value = default_icon if os.path.exists(default_icon) else "applications-internet"

    desktop_dir = os.path.expanduser("~/Desktop")
    os.makedirs(desktop_dir, exist_ok=True)
    desktop_file = os.path.join(desktop_dir, f"{base_name}.desktop")

    content = f"""[Desktop Entry]
Version=1.0
Type=Application
Name={base_name}
Comment=HTML Desktop Application
Exec={exec_str}
Icon={icon_value}
Terminal=false
Categories=Utility;
"""
    with open(desktop_file, "w", encoding="utf-8") as f:
        f.write(content)
    os.chmod(desktop_file, 0o755)
    subprocess.run(["gio", "set", desktop_file, "metadata::trusted", "true"], stderr=subprocess.DEVNULL)

    subprocess.Popen(run_args)

def main():
    files = [p for p in sys.argv[1:] if p.lower().endswith((".html", ".htm"))]
    if not files:
        root = tk.Tk()
        root.withdraw()
        selected = filedialog.askopenfilenames(
            title="アプリ化するHTMLファイルを選択",
            filetypes=[("HTML files", "*.html *.htm"), ("All files", "*.*")]
        )
        files = list(selected)
    for f in files:
        make_desktop_app(f)

if __name__ == "__main__":
    main()
