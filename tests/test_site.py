#!/usr/bin/env python3
"""Checks for the SwiftHaul Highway Command rebuild. Standard library only."""
from pathlib import Path
import os, re, shutil, subprocess, sys, tempfile
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://hriduan-workspace.github.io/swifthaul"
SLUGS = ["", "services", "fleet", "tracking", "warehousing", "routes", "pricing", "support", "about", "contact"]
FAIL = []

def check(name, ok, detail=""):
    print(("PASS" if ok else "FAIL"), name, detail)
    if not ok: FAIL.append(name)

class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.hrefs = []; self.titles = []; self._t = False
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "a" and "href" in d: self.hrefs.append(d["href"])
        if tag == "title": self._t = True
    def handle_endtag(self, tag):
        if tag == "title": self._t = False
    def handle_data(self, data):
        if self._t: self.titles.append(data.strip())

titles, all_text = [], ""
for slug in SLUGS:
    route = f"/{slug}/" if slug else "/"
    f = ROOT / slug / "index.html" if slug else ROOT / "index.html"
    check(f"route exists {route}", f.exists())
    if not f.exists(): continue
    text = f.read_text(); all_text += text
    p = Links(); p.feed(text); titles += p.titles
    check(f"canonical pages host {route}", f'<link rel="canonical" href="{BASE}{route}">' in text)
    check(f"no file-name links {route}", not any(h.endswith(".html") for h in p.hrefs))
    check(f"no root-absolute links {route}", not any(h.startswith("/") for h in p.hrefs), str([h for h in p.hrefs if h.startswith("/")]))
    check(f"concept nav {route}", all(f">{n}</a>" in text for n in
          ["Services", "Fleet", "Tracking", "Warehousing", "Routes", "Pricing", "Support"]))
    check(f"skip and theme {route}", 'class="skip"' in text and "theme-toggle" in text)
    check(f"network footer {route}", "Only interconnected Omor network sites are linked" in text and "omor-consortium/" in text and "Connected flows. Nothing else." in text)
    check(f"one h1 {route}", text.count("<h1") == 1)
    check(f"seo {route}", 'name="description"' in text and "application/ld+json" in text)

home = (ROOT / "index.html").read_text()
for needle in ["Move goods.", "Keep <em>promises.</em>", "Book a shipment", "Track delivery",
               "Built for every kind of load.", "Honest planning status.", "map-overlay", "status-card", "net-pill"]:
    check(f"home concept module {needle}", needle in home)
css_text = (ROOT / "assets/site.css").read_text()
check("overflow-x clip guard", "overflow-x:clip" in css_text)
check("grid children min-width guard", ".grid>*,.footer-grid>*" in css_text)
check("footer wrap guard", ".network li,.network span" in css_text)
from PIL import Image as _Im
check("hero hires 2560", _Im.open(ROOT / "assets/hero-dark.webp").size == (2560, 1440) and _Im.open(ROOT / "assets/hero-light.webp").size == (2560, 1440))
check("banner hires 2560", all(_Im.open(ROOT / f"assets/{n}").size == (2560, 1024) for n in ("fleet-depot.webp","warehouse-interior.webp","cold-chain-truck.webp","city-delivery-van.webp")))
check("accurate map path points", (ROOT / "index.html").read_text().count(" L") > 200)
check("hero images exist", (ROOT / "assets/hero-dark.webp").stat().st_size > 20000 and (ROOT / "assets/hero-light.webp").stat().st_size > 20000)
check("hero css photographic", 'url("hero-dark.webp")' in (ROOT / "assets/site.css").read_text() and 'url("hero-light.webp")' in (ROOT / "assets/site.css").read_text())
check("eight service cards", home.count('class="card"') >= 8, str(home.count('class="card"')))
check("unique titles", len(titles) == len(set(titles)) == len(SLUGS), str(titles))
check("404 project paths", "/swifthaul/services/" in (ROOT / "404.html").read_text())
sitemap = (ROOT / "sitemap.xml").read_text()
check("sitemap absolute clean", sitemap.count("<loc>https://hriduan-workspace.github.io/swifthaul/") == len(SLUGS) and ".html" not in sitemap)
check("robots", f"Sitemap: {BASE}/sitemap.xml" in (ROOT / "robots.txt").read_text())
check("nojekyll", (ROOT / ".nojekyll").exists())

for banned in ["98.6", "850+", "09612", "64 districts", "swifthaul.com.bd", "On-time", "All routes operational", "LIVE NETWORK"]:
    check(f"no invented claim {banned}", banned not in all_text)
check("Not stated used", all_text.count("Not stated") >= 30, str(all_text.count("Not stated")))
visible = re.sub(r"<script.*?</script>|<style.*?</style>", " ", all_text, flags=re.S)
visible = re.sub(r"<[^>]+>", " ", visible)
bad = re.findall(r",\s+(?:and|or|but)\b", visible, flags=re.I)
check("comma rule", not bad, str(bad))
for w in ["Halloween", "Christmas"]:
    check(f"no banned event {w}", w not in visible)

css = (ROOT / "assets/site.css").read_text(); tokens = (ROOT / "assets/tokens.css").read_text()
for needle in ["@media(max-width:480px)", "@media(max-width:760px)", "@media(max-width:900px)",
               "@media(max-width:1024px)", "@media(max-width:1180px)", "@media(min-width:1920px)",
               "prefers-reduced-motion", ":focus-visible", "min-height:50px", "grid-template-columns:repeat(4,1fr)"]:
    check(f"css {needle}", needle in css)
check("dark tokens", "#06080b" in tokens and "#ffb020" in tokens and "#2dd4ee" in tokens)
check("light tokens", "#faf6ee" in tokens)

def lum(h):
    vals = [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]
    vals = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in vals]
    return 0.2126 * vals[0] + 0.7152 * vals[1] + 0.0722 * vals[2]
def contrast(a, b):
    la, lb = lum(a), lum(b); return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)
for fg, bg, name in [("#14171c", "#faf6ee", "light text"), ("#4d5561", "#faf6ee", "light muted"),
                     ("#b45309", "#faf6ee", "light accent"), ("#0f766e", "#faf6ee", "light cyan"),
                     ("#f8f4ea", "#06080b", "dark text"), ("#c3cad4", "#06080b", "dark muted"),
                     ("#ffb020", "#06080b", "dark amber"), ("#2dd4ee", "#06080b", "dark cyan"),
                     ("#14171c", "#ffb020", "on amber")]:
    r = contrast(fg, bg); check(f"contrast {name}", r >= 4.5, f"{r:.2f}:1")

total = sum(p.stat().st_size for p in ROOT.rglob("*") if p.is_file()
            and not {"tools", "tests", "docs"} & set(p.parts))
check("performance budget under 2400KB", total < 2_400_000, f"{total} bytes")
js = (ROOT / "assets/site.js").read_text()
check("theme persists", "localStorage" in js)
check("tools send nothing", "fetch(" not in js and "XMLHttpRequest" not in js)

# Central base URL switch path: one config value drives every public URL.
config = (ROOT / "config/site.json").read_text()
check("central config holds base_url", '"base_url": "https://hriduan-workspace.github.io/swifthaul"' in config)
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp) / "site"
    shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns("__pycache__"))
    env = dict(os.environ, SWIFTHAUL_BASE_URL="https://example.com")
    subprocess.run([sys.executable, "tools/build.py"], cwd=work, env=env, check=True, capture_output=True)
    home2 = (work / "index.html").read_text()
    check("switch canonical", '<link rel="canonical" href="https://example.com/">' in home2)
    check("switch og url", '<meta property="og:url" content="https://example.com/">' in home2)
    check("switch schema url", '"url": "https://example.com/"' in home2)
    check("switch sitemap", "<loc>https://example.com/services/</loc>" in (work / "sitemap.xml").read_text())
    check("switch robots", "Sitemap: https://example.com/sitemap.xml" in (work / "robots.txt").read_text())
    check("switch 404 paths", 'href="/services/"' in (work / "404.html").read_text())
    generated = home2 + (work / "sitemap.xml").read_text() + (work / "robots.txt").read_text()
    check("switch leaves no old base", "hriduan-workspace.github.io/swifthaul" not in generated)
    check("share uses runtime url", "window.location.href" in (work / "assets/site.js").read_text())

all_text="".join((ROOT/(s+"/index.html" if s else "index.html")).read_text() for s in ["","services","fleet","tracking","warehousing","routes","pricing","support","about","contact"])
check("old foundation name zero", "Omor Foundation" not in all_text and "omor-foundation" not in all_text)
check("no direct foundation link", "farzana-foundation" not in all_text and "Farzana Foundation" not in all_text)
print(f"\n{len(FAIL)} failures")
sys.exit(1 if FAIL else 0)
