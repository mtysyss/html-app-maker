#!/usr/bin/env python3
import os
import sys
import shutil
import stat
import subprocess
import urllib.parse

def find_chrome():
    for cmd in ["google-chrome", "google-chrome-stable", "chromium-browser", "chromium"]:
        path = shutil.which(cmd)
        if path:
            return path
    return "google-chrome"

def make_desktop_app(html_path):
    abs_path = os.path.abspath(html_path)
    if not (abs_path.lower().endswith(".html") or abs_path.lower().endswith(".htm")):
        return
    name, _ = os.path.splitext(os.path.basename(abs_path))
    desktop_dir = os.path.expanduser("~/Desktop")
    os.makedirs(desktop_dir, exist_ok=True)
    desktop_file = os.path.join(desktop_dir, f"{name}.desktop")

    file_url = "file://" + urllib.parse.quote(abs_path, safe="/")
    chrome_bin = find_chrome()

    content = f"""[Desktop Entry]
Version=1.0
Type=Application
Name={name}
Comment=Open {name} in Chrome App Mode
Exec={chrome_bin} --app="{file_url}"
Icon=web-browser
Terminal=false
Categories=Utility;
"""
    with open(desktop_file, "w", encoding="utf-8") as f:
        f.write(content)

    st = os.stat(desktop_file)
    os.chmod(desktop_file, st.st_mode | stat.S_IEXEC | stat.S_IXGRP | stat.S_IXOTH)
    subprocess.run(["gio", "set", desktop_file, "metadata::trusted", "true"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    subprocess.Popen([chrome_bin, f"--app={file_url}"])

if __name__ == "__main__":
    files = sys.argv[1:]
    if not files:
        res = subprocess.run(
            ["zenity", "--file-selection", "--multiple", "--separator=|", "--title=appモード化するHTMLファイルを選択", "--file-filter=HTML files | *.html *.htm"],
            capture_output=True, text=True
        )
        if res.returncode == 0 and res.stdout.strip():
            files = res.stdout.strip().split("|")
    for f in files:
        make_desktop_app(f)
