#!/usr/bin/env python3
"""Screenshot pass harness for the SwiftHaul local website.

Captures every route in dark and light themes at mobile and tablet and
laptop and PC and TV widths: 6 routes x 2 themes x 5 widths = 60 shots.

Needs a Chrome or Chromium binary that allows headless startup.
Set CHROME_BIN to its path. Example:
  CHROME_BIN=/path/to/chrome python3 tools/screenshot_pass.py

Shots land in ../screenshots/<date>/{dark,light}/<width>-<route>.png
Nothing is pushed or deployed. Both themes are served from local copies.
"""
from pathlib import Path
import os, shutil, subprocess, sys, tempfile, time, datetime

ROOT = Path(__file__).resolve().parents[1]
WIDTHS = [("mobile", 390, 844), ("tablet", 768, 1024), ("laptop", 1280, 800),
          ("pc", 1920, 1080), ("tv", 2560, 1440)]
ROUTES = [("home", "/"), ("services", "/services/"), ("coverage", "/coverage/"),
          ("tracking", "/tracking/"), ("about", "/about/"), ("contact", "/contact/")]

def main():
    chrome = os.environ.get("CHROME_BIN") or shutil.which("chromium") or shutil.which("google-chrome") or shutil.which("chrome")
    if not chrome:
        print("No Chrome or Chromium binary found. Set CHROME_BIN and retry.")
        return 2
    out = ROOT.parent / "screenshots" / datetime.date.today().isoformat()
    with tempfile.TemporaryDirectory() as tmp:
        light = Path(tmp) / "light"
        shutil.copytree(ROOT, light)
        for page in light.rglob("*.html"):
            page.write_text(page.read_text().replace('data-theme="dark"', 'data-theme="light"'))
        servers = []
        for port, cwd in [(8766, ROOT), (8767, light)]:
            servers.append(subprocess.Popen([sys.executable, "-m", "http.server", str(port)],
                                            cwd=cwd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
        time.sleep(1)
        ok = 0
        try:
            for theme, port in [("dark", 8766), ("light", 8767)]:
                (out / theme).mkdir(parents=True, exist_ok=True)
                for wname, w, h in WIDTHS:
                    for rname, route in ROUTES:
                        dest = out / theme / f"{wname}-{rname}.png"
                        cmd = [chrome, "--headless=new", "--no-sandbox", "--disable-gpu",
                               "--hide-scrollbars", f"--window-size={w},{h}",
                               f"--screenshot={dest}", f"http://127.0.0.1:{port}{route}"]
                        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
                        good = dest.exists() and dest.stat().st_size > 5000
                        ok += good
                        print(theme, wname, rname, dest.stat().st_size if dest.exists() else 0,
                              "OK" if good else "FAIL " + result.stderr.strip().splitlines()[-1] if result.stderr.strip() else "FAIL")
        finally:
            for server in servers:
                server.terminate()
    print(f"TOTAL OK {ok} of {2 * len(WIDTHS) * len(ROUTES)}")
    return 0 if ok == 2 * len(WIDTHS) * len(ROUTES) else 1

if __name__ == "__main__":
    raise SystemExit(main())
