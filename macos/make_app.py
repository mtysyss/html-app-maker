#!/usr/bin/env python3
import os
import sys
import shutil
import subprocess
import urllib.parse
import plistlib

CHROMIUM_BUNDLES = (
    "com.google.chrome",
    "com.microsoft.edgemac",
    "com.brave.browser",
    "com.vivaldi.vivaldi",
    "company.thebrowser.browser",
    "org.chromium.chromium",
)

def get_default_browser_bundle_id():
    try:
        ls_path = os.path.expanduser(
            "~/Library/Preferences/com.apple.LaunchServices/com.apple.launchservices.secure.plist"
        )
        if os.path.exists(ls_path):
            with open(ls_path, "rb") as f:
                data = plistlib.load(f)
            for handler in data.get("LSHandlers", []):
                if handler.get("LSHandlerURLScheme") in ("https", "http"):
                    role = handler.get("LSHandlerRoleAll")
                    if role:
                        return role
    except Exception:
        pass
    return "com.apple.Safari"

def find_app_path(bundle_id):
    try:
        out = subprocess.check_output(
            ["mdfind", f"kMDItemCFBundleIdentifier == '{bundle_id}'"],
            text=True
        ).strip().splitlines()
        if out:
            return out[0]
    except Exception:
        pass
    return None

def resolve_app_mode_browser():
    default_id = get_default_browser_bundle_id()
    if default_id.lower() in CHROMIUM_BUNDLES:
        path = find_app_path(default_id)
        if path:
            return path, True
    for cid in CHROMIUM_BUNDLES:
        path = find_app_path(cid)
        if path:
            return path, True
    safari_path = find_app_path("com.apple.Safari") or "/Applications/Safari.app"
    return safari_path, False

def launch_now(file_url):
    app_path, is_chromium = resolve_app_mode_browser()
    if is_chromium:
        subprocess.Popen(["open", "-na", app_path, "--args", f"--app={file_url}"])
    else:
        scpt_lines = [
            "tell application \"Safari\"",
            "    activate",
            f"    open location \"{file_url}\"",
            "end tell",
            "delay 0.6",
            "tell application \"System Events\"",
            "    tell process \"Safari\"",
            "        try",
            "            click menu item \"ツールバーを隠す\" of menu \"表示\" of menu bar 1",
            "        on error",
            "            try",
            "                click menu item \"Hide Toolbar\" of menu \"View\" of menu bar 1",
            "            end try",
            "        end try",
            "    end tell",
            "end tell"
        ]
        subprocess.Popen(["osascript", "-e", "\n".join(scpt_lines)])

def create_html_app(html_path, tool_res_dir):
    abs_html = os.path.abspath(html_path)
    if not os.path.isfile(abs_html):
        return
    base_name = os.path.splitext(os.path.basename(abs_html))[0]
    file_url = "file://" + urllib.parse.quote(abs_html)

    desktop_dir = os.path.expanduser("~/Desktop")
    out_app = os.path.join(desktop_dir, f"{base_name}.app")
    if os.path.exists(out_app):
        shutil.rmtree(out_app)

    app_path, is_chromium = resolve_app_mode_browser()
    if is_chromium:
        scpt_lines = [
            f"set appPath to \"{app_path}\"",
            f"set targetURL to \"{file_url}\"",
            "do shell script \"open -na \" & quoted form of appPath & \" --args --app=\" & quoted form of targetURL"
        ]
    else:
        scpt_lines = [
            "tell application \"Safari\"",
            "    activate",
            f"    open location \"{file_url}\"",
            "end tell",
            "delay 0.6",
            "tell application \"System Events\"",
            "    tell process \"Safari\"",
            "        try",
            "            click menu item \"ツールバーを隠す\" of menu \"表示\" of menu bar 1",
            "        on error",
            "            try",
            "                click menu item \"Hide Toolbar\" of menu \"View\" of menu bar 1",
            "            end try",
            "        end try",
            "    end tell",
            "end tell"
        ]

    tmp_scpt = f"/tmp/{os.getpid()}_launcher.applescript"
    with open(tmp_scpt, "w", encoding="utf-8") as f:
        f.write("\n".join(scpt_lines) + "\n")

    subprocess.run(["osacompile", "-o", out_app, tmp_scpt], check=True)
    os.remove(tmp_scpt)

    res_dir = os.path.join(out_app, "Contents", "Resources")
    default_applet_icns = os.path.join(res_dir, "applet.icns")
    if os.path.exists(default_applet_icns):
        os.remove(default_applet_icns)

    webapp_icns = os.path.join(tool_res_dir, "webapp.icns")
    if os.path.exists(webapp_icns):
        shutil.copy2(webapp_icns, os.path.join(res_dir, "webapp.icns"))

    info_plist = os.path.join(out_app, "Contents", "Info.plist")
    subprocess.run(["/usr/libexec/PlistBuddy", "-c", "Delete :CFBundleIconFile", info_plist], stderr=subprocess.DEVNULL)
    subprocess.run(["/usr/libexec/PlistBuddy", "-c", "Add :CFBundleIconFile string webapp", info_plist], check=True)
    subprocess.run(["xattr", "-cr", out_app], stderr=subprocess.DEVNULL)

    launch_now(file_url)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(1)
    tool_res = sys.argv[1]
    for p in sys.argv[2:]:
        if p.lower().endswith((".html", ".htm")):
            create_html_app(p, tool_res)
