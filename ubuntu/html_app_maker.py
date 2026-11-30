#!/usr/bin/env python3
import os
import sys
import urllib.parse
import subprocess

def get_default_browser_cmd():
    try:
        desktop_file = subprocess.check_output(
            ["xdg-settings", "get", "default-web-browser"],
            text=True, stderr=subprocess.DEVNULL
        ).strip().lower()
        if "chrome" in desktop_file:
            return ["google-chrome"], True
        if "edge" in desktop_file:
            return ["microsoft-edge"], True
        if "brave" in desktop_file:
            return ["brave-browser"], True
        if "chromium" in desktop_file:
            return ["chromium-browser"], True
        if "vivaldi" in desktop_file:
            return ["vivaldi"], True
        if "firefox" in desktop_file:
            return ["firefox"], False
    except Exception:
        pass
    return ["xdg-open"], False

def select_html_files():
    try:
        out = subprocess.check_output(
            ["zenity", "--file-selection", "--multiple", "--separator=\n",
             "--title=Select HTML File", "--file-filter=HTML files | *.html *.htm"],
            text=True, stderr=subprocess.DEVNULL
        ).strip()
        if out:
            return [line for line in out.splitlines() if line.strip()]
    except Exception:
        pass
    try:
        import tkinter as tk
        from tkinter import filedialog
        root = tk.Tk()
        root.withdraw()
        return list(filedialog.askopenfilenames(
            title="Select HTML File",
            filetypes=[("HTML files", "*.html *.htm"), ("All files", "*.*")]
        ))
    except Exception:
        return []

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
        files = select_html_files()
    for f in files:
        make_desktop_app(f)

if __name__ == "__main__":
    main()
