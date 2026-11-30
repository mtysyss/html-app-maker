#!/usr/bin/env python3
import os
import sys
import shutil
import subprocess
import urllib.parse
import plistlib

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

def get_app_path_from_bundle_id(bundle_id):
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

def launch_with_default_browser(file_url):
    bundle_id = get_default_browser_bundle_id()
    app_path = get_app_path_from_bundle_id(bundle_id)
    chromium_ids = (
        "com.google.chrome",
        "com.microsoft.edgemac",
        "com.brave.browser",
        "com.vivaldi.vivaldi",
        "company.thebrowser.browser",
        "org.chromium.chromium",
    )
    if app_path and bundle_id.lower() in chromium_ids:
        subprocess.Popen(["open", "-na", app_path, "--args", f"--app={file_url}"])
    elif app_path:
        subprocess.Popen(["open", "-a", app_path, file_url])
    else:
        subprocess.Popen(["open", file_url])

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

    apple_script = f'''
set targetURL to "{file_url}"
set bundleID to do shell script "/usr/bin/python3 -c '
import os, plistlib
p = os.path.expanduser(\\"~/Library/Preferences/com.apple.LaunchServices/com.apple.launchservices.secure.plist\\")
bid = \\"com.apple.Safari\\"
if os.path.exists(p):
    with open(p, \\"rb\\") as f:
        d = plistlib.load(f)
    for h in d.get(\\"LSHandlers\\", []):
        if h.get(\\"LSHandlerURLScheme\\") in (\\"https\\", \\"http\\") and h.get(\\"LSHandlerRoleAll\\"):
            bid = h[\\"LSHandlerRoleAll\\"]
            break
print(bid)
'"
set lowerID to do shell script "echo " & quoted form of bundleID & " | tr '[:upper:]' '[:lower:]'"
try
    set appPath to POSIX path of (application id bundleID)
    if lowerID contains "chrome" or lowerID contains "edge" or lowerID contains "brave" or lowerID contains "vivaldi" or lowerID contains "chromium" then
        do shell script "open -na " & quoted form of appPath & " --args --app=" & quoted form of targetURL
    else
        do shell script "open -a " & quoted form of appPath & " " & quoted form of targetURL
    end if
on error
    do shell script "open " & quoted form of targetURL
end try
'''
    tmp_scpt = f"/tmp/{os.getpid()}_launcher.applescript"
    with open(tmp_scpt, "w", encoding="utf-8") as f:
        f.write(apple_script)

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
    subprocess.run(["/usr/libexec/PlistBuddy", "-c", "Delete :CFBundleIconFile", info_plist],
                   stderr=subprocess.DEVNULL)
    subprocess.run(["/usr/libexec/PlistBuddy", "-c", "Add :CFBundleIconFile string webapp", info_plist],
                   check=True)
    subprocess.run(["xattr", "-cr", out_app], stderr=subprocess.DEVNULL)

    launch_with_default_browser(file_url)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(1)
    tool_res = sys.argv[1]
    for p in sys.argv[2:]:
        if p.lower().endswith((".html", ".htm")):
            create_html_app(p, tool_res)
