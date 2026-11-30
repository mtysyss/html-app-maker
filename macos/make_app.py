import os, sys, shutil, subprocess, urllib.parse

f = os.path.abspath(sys.argv[1])
icns_src = sys.argv[2]
name, _ = os.path.splitext(os.path.basename(f))
out_app = os.path.expanduser(f"~/Desktop/{name}.app")
macos_dir = os.path.join(out_app, "Contents", "MacOS")
res_dir = os.path.join(out_app, "Contents", "Resources")
launch_path = os.path.join(macos_dir, "launch")
plist_path = os.path.join(out_app, "Contents", "Info.plist")

if os.path.exists(out_app):
    subprocess.run(["rm", "-rf", out_app], check=True)
os.makedirs(macos_dir, exist_ok=True)
os.makedirs(res_dir, exist_ok=True)
if os.path.exists(icns_src):
    shutil.copy2(icns_src, os.path.join(res_dir, "custom.icns"))

file_url = "file://" + urllib.parse.quote(f, safe="/")
script_body = f'#!/bin/bash\nopen -na "Google Chrome" --args --app="{file_url}"\n'

with open(launch_path, "w", encoding="utf-8") as fp:
    fp.write(script_body)
os.chmod(launch_path, 0o755)

plist_body = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>CFBundleExecutable</key><string>launch</string>
  <key>CFBundleIconFile</key><string>custom</string>
  <key>CFBundlePackageType</key><string>APPL</string>
</dict></plist>
"""
with open(plist_path, "w", encoding="utf-8") as fp:
    fp.write(plist_body)

subprocess.run(["xattr", "-cr", out_app], check=False)
subprocess.run(["codesign", "--force", "--deep", "--sign", "-", out_app], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
subprocess.run(["open", out_app], check=True)
