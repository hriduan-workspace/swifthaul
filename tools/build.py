#!/usr/bin/env python3
"""SwiftHaul Highway Command rebuild. Static, subpath-safe for GitHub Pages."""
from pathlib import Path
import html, json, os
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
# One central base URL configuration. To connect a custom domain later,
# change only "base_url" in config/site.json, then rebuild and redeploy.
# Canonical tags and Open Graph URLs and sitemap and robots and structured
# data all regenerate from that single value. Internal links stay relative.
CONFIG = json.loads((ROOT / "config" / "site.json").read_text())
BASE = os.environ.get("SWIFTHAUL_BASE_URL", CONFIG["base_url"]).rstrip("/")
BASE_PATH = urlparse(BASE).path.rstrip("/")
NAV = [("services", "Services"), ("fleet", "Fleet"), ("tracking", "Tracking"),
       ("warehousing", "Warehousing"), ("routes", "Routes"), ("pricing", "Pricing"),
       ("support", "Support")]

ICONS = {
 "bolt": '<path d="M13 2 4 14h6l-1 8 9-12h-6z"/>',
 "nodes": '<circle cx="6" cy="18" r="3"/><circle cx="18" cy="6" r="3"/><circle cx="18" cy="18" r="3"/><path d="M8.5 16 15.5 8M9 18h6"/>',
 "snow": '<path d="M12 2v20M4 6l16 12M20 6 4 18M12 2l-3 3m3-3 3 3M12 22l-3-3m3 3 3-3"/>',
 "leaf": '<path d="M5 19C5 10 12 4 20 4c0 9-5 15-13 15M5 19c3-6 7-9 11-11"/>',
 "warehouse": '<path d="M3 21V9l9-6 9 6v12M7 21v-8h10v8M7 17h10"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3"/>',
 "route": '<circle cx="5" cy="19" r="3"/><circle cx="19" cy="5" r="3"/><path d="M5 16V9a4 4 0 0 1 4-4h7"/>',
 "headset": '<path d="M4 13a8 8 0 0 1 16 0M4 13v4a2 2 0 0 0 2 2h1v-7H6a2 2 0 0 0-2 1Zm16 0v4a2 2 0 0 1-2 2h-1v-7h1a2 2 0 0 1 2 1Z"/>',
}
def icon(name, cls=""):
    return f'<svg class="icon {cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

SERVICES = [
 ("bolt", "amber", "City delivery", "Short city runs inside a confirmed service area.", "Service area: Not stated."),
 ("nodes", "cyan", "Nationwide distribution", "Planned line haul with hub transfers between confirmed points.", "Routes: Not stated."),
 ("snow", "cyan", "Cold chain", "Planned temperature controlled movement for sensitive goods.", "Temperature range: Not stated."),
 ("leaf", "amber", "Farm to market", "Planned pickup from farm points toward buyers and markets.", "Pickup points: Not stated."),
 ("warehouse", "amber", "Warehouse and fulfilment", "Planned storage with pick and pack support for confirmed clients.", "Locations: Not stated."),
 ("target", "cyan", "Fleet tracking", "Planned shipment visibility drawn from real records only.", "Live tracking: Not stated."),
 ("route", "amber", "Pricing by route", "Planned quotes shaped by confirmed route and load details.", "Prices: Not stated."),
 ("headset", "cyan", "Support", "Planned help for booking questions and shipment questions.", "Channels and hours: Not stated."),
]

def esc(s): return html.escape(s, quote=True)

def header(prefix, current):
    links = "".join(
        f'<a href="{prefix}{slug}/"{" aria-current=\"page\"" if slug == current else ""}>{name}</a>'
        for slug, name in NAV)
    home = prefix if prefix else "./"
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap header-in">
<a class="brand" href="{home}" aria-label="SwiftHaul home"><span class="brand-mark" aria-hidden="true"><img class="logo-dark" src="{prefix}assets/logo-dark.webp" alt="" width="1090" height="1165"><img class="logo-light" src="{prefix}assets/logo-light.webp" alt="" width="1165" height="1165"></span><span class="brand-text">SwiftHaul<small>Transport &amp; Distribution</small></span></a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
<nav id="site-nav" class="site-nav" aria-label="Main">{links}</nav>
<div class="header-actions"><button class="theme-toggle" type="button" aria-label="Switch colour theme">Theme</button>
<a class="btn btn-amber" href="{prefix}pricing/">Get a quote <span aria-hidden="true">-&gt;</span></a></div>
</div></header>'''

NETWORK = [("Omor Consortium", "Parent hub"), ("Fawzia Agro", "Farm supply"),
           ("DailyBasket", "Supershop flow"), ("Saffron Dine", "Restaurant flow"),
           ("Prianta Boutique", "Boutique flow"), ("SwiftHaul", "Transport and distribution")]

def footer(prefix):
    home = prefix if prefix else "./"
    nav = "".join(f'<li><a href="{prefix}{s}/">{n}</a></li>' for s, n in NAV)
    net = "".join(f"<li><strong>{n}</strong><span>{r}</span></li>" for n, r in NETWORK)
    return f'''<footer class="site-footer"><div class="wrap footer-grid">
<div><a class="brand" href="{home}"><span class="brand-mark" aria-hidden="true"><img class="logo-dark" src="{prefix}assets/logo-dark.webp" alt="" width="1090" height="1165"><img class="logo-light" src="{prefix}assets/logo-light.webp" alt="" width="1165" height="1165"></span><span class="brand-text">SwiftHaul<small>Transport &amp; Distribution</small></span></a>
<p>Planned transport and distribution for Bangladesh. Live service details stay Not stated until confirmed.</p><div class="footer-status"><span>Planning stage</span><span>Coverage: Not stated</span><span>Prices: Not stated</span></div></div>
<nav aria-label="Footer"><h2>Explore</h2><ul>{nav}<li><a href="{prefix}about/">About</a></li><li><a href="{prefix}contact/">Contact</a></li></ul></nav>
<div><h2>Network</h2><ul class="network">{net}</ul>
<p class="note">Only interconnected Omor network sites are linked from SwiftHaul.</p></div>
</div><div class="wrap footer-base"><p>SwiftHaul. Planning stage website. <button class="share-btn" type="button" data-share>Share this page</button> <span data-share-status role="status" aria-live="polite"></span></p><p>Coverage: Not stated. Prices: Not stated. Contact details: Not stated.</p></div></footer>'''

def hero_visual():
    return '''<div class="hero-visual" role="img" aria-label="Illustrative Highway Command scene with a sweeping highway and delivery trucks and a planning route diagram. It is not a live map.">
<svg class="scene" viewBox="0 0 640 520" aria-hidden="true" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop class="sky-a" offset="0"/><stop class="sky-b" offset="1"/></linearGradient>
<linearGradient id="road" x1="0" y1="0" x2="1" y2="1"><stop class="road-a" offset="0"/><stop class="road-b" offset="1"/></linearGradient></defs>
<rect width="640" height="520" fill="url(#sky)"/>
<g class="city"><rect x="30" y="210" width="34" height="90"/><rect x="76" y="180" width="26" height="120"/><rect x="520" y="190" width="30" height="110"/><rect x="562" y="220" width="40" height="80"/></g>
<path class="map-shape" d="M430 60 500 42 545 92 528 150 560 205 520 300 470 360 430 300 395 320 385 240 350 190 385 130 405 82Z"/>
<path class="route-line cyan" d="M405 300 C440 240 455 210 470 160 S520 95 540 80"/>
<path class="route-line amber" d="M405 300 C455 285 500 275 525 250"/>
<g class="nodes"><circle cx="405" cy="300" r="7"/><circle cx="470" cy="160" r="11"/><circle cx="540" cy="80" r="7"/><circle cx="525" cy="250" r="7"/><circle cx="425" cy="215" r="6"/></g>
<g class="map-labels"><text x="382" y="330">Khulna</text><text x="448" y="140">Dhaka</text><text x="512" y="62">Sylhet</text><text x="478" y="282">Chattogram</text><text x="382" y="205">Rajshahi</text></g>
<path class="highway" d="M-20 520 C140 400 210 430 300 340 C390 250 470 300 660 210 L660 520Z" fill="url(#road)"/>
<path class="lane" d="M20 505 C160 405 225 425 310 340 C395 255 480 300 640 225"/>
<path class="lane thin" d="M-10 470 C130 380 205 400 290 315 C380 225 460 270 650 185"/>
<g class="truck truck-a"><rect x="205" y="368" width="118" height="58" rx="7"/><path d="M323 385h34l22 24v17h-56z"/><rect class="truck-window" x="330" y="390" width="22" height="16" rx="3"/><circle cx="238" cy="432" r="13"/><circle cx="300" cy="432" r="13"/><circle cx="352" cy="432" r="13"/><path class="truck-mark" d="M222 402c14-18 30-5 44-18"/></g>
<g class="truck truck-b"><rect x="105" y="330" width="72" height="36" rx="5"/><path d="M177 340h20l14 15v11h-34z"/><circle cx="126" cy="370" r="8"/><circle cx="164" cy="370" r="8"/><circle cx="196" cy="370" r="8"/></g>
<g class="lights"><circle cx="150" cy="430" r="4"/><circle cx="430" cy="330" r="4"/><circle cx="540" cy="275" r="4"/></g>
</svg>
<p class="net-pill"><span class="dot" aria-hidden="true"></span>Planning network</p>
<div class="status-card"><p class="status-tag">Route status</p><strong>Not stated</strong>
<span>No live shipment record is shown on this planning website.</span>
<div class="progress" aria-hidden="true"><i></i></div><span class="status-foot">Confirmed routes will replace this card.</span></div>
</div>'''

def cards(prefix):
    out = []
    for ic, tone, name, desc, note in SERVICES:
        out.append(f'''<article class="card">{icon(ic, tone)}<h3>{esc(name)}</h3><p>{esc(desc)}</p>
<p class="note">{esc(note)}</p><a class="card-link" href="{prefix}services/" aria-label="Read the {esc(name)} plan">-&gt;</a></article>''')
    return "\n".join(out)

def strip():
    return '''<section class="strip"><div class="wrap strip-grid">
<div class="strip-note"><span class="info" aria-hidden="true">i</span><div><h2>Honest planning status.</h2>
<p>Estimates stay labelled as planning estimates. Final quotes are confirmed before dispatch.</p></div></div>
<dl><div><dd>Not stated</dd><dt>Live fleet</dt></div><div><dd>Not stated</dd><dt>Coverage</dt></div>
<div><dd>Not stated</dd><dt>Prices</dt></div><div class="strip-live"><span class="dot" aria-hidden="true"></span>Planning stage</div></dl>
</div></section>'''

def map_overlay():
    return """<div class="map-overlay" role="img" aria-label="Planning route diagram over the highway scene. Live coverage is not stated.">
<svg viewBox="0 0 360 400" aria-hidden="true">
<path class="map-shape" d="M308.7 306.5 L312.0 350.0 L308.4 352.2 L305.8 345.1 L298.7 344.5 L294.2 338.8 L289.3 341.6 L286.0 348.9 L285.8 356.7 L290.9 363.8 L294.4 384.0 L286.4 367.3 L278.8 358.0 L278.3 348.9 L273.1 340.0 L276.8 336.8 L275.2 332.5 L277.4 323.6 L274.8 327.0 L272.9 322.9 L275.2 318.0 L270.0 318.3 L272.9 312.4 L270.9 313.7 L268.1 296.5 L266.6 297.8 L265.0 293.9 L264.8 286.0 L268.5 284.1 L270.5 278.6 L263.8 286.2 L265.8 289.6 L263.6 290.2 L257.2 271.7 L245.0 257.5 L246.6 248.6 L242.2 258.0 L235.1 259.0 L236.7 261.5 L228.9 259.7 L228.2 262.3 L233.6 265.1 L230.1 271.2 L223.6 271.1 L219.5 262.4 L220.7 268.3 L215.2 268.5 L206.7 258.8 L197.3 238.6 L199.4 225.9 L195.6 214.5 L202.2 209.1 L200.1 207.9 L201.0 210.8 L196.0 211.9 L197.1 204.9 L188.5 206.1 L194.3 208.9 L192.8 218.5 L175.6 213.4 L196.0 227.1 L194.0 237.5 L193.2 235.7 L186.9 239.1 L192.2 249.1 L188.5 249.8 L185.3 257.1 L182.6 257.5 L189.5 260.7 L190.6 266.9 L186.5 274.3 L188.3 269.1 L193.3 270.0 L196.7 282.9 L194.5 290.2 L186.3 300.4 L183.4 298.7 L185.4 292.7 L183.8 287.1 L184.9 294.0 L177.4 313.2 L172.9 317.3 L166.6 315.7 L168.5 309.4 L165.1 314.3 L162.6 313.7 L163.8 307.2 L173.6 297.4 L174.8 292.7 L164.2 305.8 L161.0 305.1 L165.7 294.9 L159.4 306.7 L156.5 302.0 L154.2 287.9 L161.8 274.5 L156.7 280.6 L154.0 279.0 L152.0 288.4 L153.9 299.4 L149.6 300.4 L154.4 312.4 L144.6 315.8 L141.0 309.8 L139.4 313.3 L144.1 318.6 L136.4 323.1 L134.2 316.8 L138.7 298.0 L136.5 292.4 L139.8 284.1 L135.4 292.3 L137.1 298.0 L134.5 306.1 L131.2 286.7 L133.9 307.5 L130.6 318.8 L127.2 322.8 L125.1 321.2 L124.1 306.9 L124.4 311.8 L120.2 316.3 L121.0 325.3 L116.0 326.8 L114.7 316.9 L110.8 317.6 L108.5 311.5 L108.3 294.2 L104.5 287.3 L102.3 272.1 L99.8 270.9 L100.7 265.3 L98.7 258.8 L100.8 252.1 L94.7 244.1 L95.5 237.9 L101.7 229.9 L86.6 226.8 L90.8 212.0 L87.9 213.3 L77.6 201.9 L79.8 189.1 L87.6 184.7 L85.5 170.4 L89.5 166.7 L88.9 162.1 L84.5 158.9 L83.0 161.7 L73.9 160.3 L53.0 148.7 L48.0 139.7 L54.8 127.2 L53.3 122.8 L58.3 120.9 L60.6 125.0 L65.2 125.4 L71.1 114.3 L72.0 105.7 L99.6 107.0 L103.1 99.7 L94.9 96.7 L90.9 86.1 L84.9 88.6 L77.1 86.2 L61.6 68.2 L54.0 69.1 L51.7 65.6 L51.0 60.7 L56.1 46.2 L65.4 41.5 L66.0 37.4 L71.4 32.3 L75.2 32.9 L73.1 26.6 L64.8 25.9 L68.8 16.0 L70.2 20.9 L84.3 29.0 L87.5 34.5 L84.7 38.5 L89.5 36.7 L93.9 40.8 L96.9 37.6 L105.1 40.3 L104.4 36.4 L97.7 30.9 L100.6 27.5 L106.5 31.2 L109.9 34.5 L107.9 37.0 L110.8 45.8 L123.2 55.1 L135.0 57.5 L139.0 50.5 L136.2 46.1 L141.4 41.1 L141.5 44.9 L145.1 45.9 L147.3 53.0 L151.4 56.3 L148.8 66.6 L151.7 77.8 L150.9 99.7 L156.0 99.0 L182.1 108.1 L208.3 108.6 L232.0 104.9 L255.1 109.8 L277.7 106.2 L293.1 112.9 L303.5 122.0 L303.1 126.0 L297.6 127.7 L288.5 124.3 L289.1 131.4 L282.1 147.9 L281.9 154.7 L272.9 156.6 L274.2 160.3 L270.0 158.9 L268.7 170.2 L260.5 165.4 L258.8 171.1 L254.5 166.6 L251.8 174.1 L239.3 173.8 L237.9 180.4 L234.2 180.8 L230.9 185.8 L230.2 194.3 L226.1 197.5 L228.5 200.7 L226.6 204.3 L234.9 220.4 L236.4 236.3 L239.7 238.7 L238.9 228.6 L241.1 226.2 L252.0 246.1 L264.0 237.0 L261.1 225.6 L272.4 211.6 L271.3 197.4 L276.8 202.6 L284.4 196.8 L286.9 202.1 L290.6 198.4 L290.2 204.5 L295.7 220.5 L296.4 247.2 L304.1 261.6Z"/>
<path class="route-line cyan" d="M137.7 252.2 L82.3 156.6 L184.7 191.9 L268.1 123.5"/>
<path class="route-line amber" d="M137.7 252.2 L184.7 191.9 L263.2 282.8"/>
<g class="nodes"><circle cx="137.7" cy="252.2" r="6"/><circle cx="184.7" cy="191.9" r="10"/><circle cx="268.1" cy="123.5" r="6"/><circle cx="263.2" cy="282.8" r="6"/><circle cx="82.3" cy="156.6" r="5"/></g>
<g class="map-labels"><text x="104" y="276">Khulna</text><text x="158" y="176">Dhaka</text><text x="240" y="110">Sylhet</text><text x="214" y="308">Chattogram</text><text x="48" y="144">Rajshahi</text></g>
</svg>
<p class="net-pill"><span class="dot" aria-hidden="true"></span>Planning network</p>
</div>"""

def home(prefix):
    return f'''<section class="hero"><div class="wrap hero-grid">
<div class="hero-copy"><p class="eyebrow"><span aria-hidden="true">—</span> Transport and distribution for Bangladesh</p>
<h1>Move goods.<br>Keep <em>promises.</em></h1>
<p class="lede">Nationwide distribution is planned for farms and supershops and restaurants and boutiques and growing businesses.</p>
<div class="actions"><a class="btn btn-amber" href="{prefix}pricing/">Book a shipment <span aria-hidden="true">-&gt;</span></a>
<a class="btn btn-ghost" href="{prefix}tracking/">Track delivery</a></div>
<ul class="truth-row"><li>Planning stage</li><li>Coverage: Not stated</li><li>Prices: Not stated</li></ul></div>
<div class="hero-side">{map_overlay()}
<div class="status-card"><p class="status-tag">Route status</p><strong>Not stated</strong>
<span>No live shipment record is shown on this planning website.</span>
<div class="progress" aria-hidden="true"><i></i></div><span class="status-foot">Confirmed routes will replace this card.</span></div>
</div>
</div></section>
<section class="section services-section"><div class="wrap"><p class="eyebrow">What we do</p>
<div class="section-head"><h2>Built for every kind of load.</h2><a href="{prefix}services/">View all services -&gt;</a></div>
<div class="grid cards">{cards(prefix)}</div></div></section>
{strip()}'''

BANNERS = {
 "services": ("city-delivery-van.webp", "White delivery van on a Dhaka city street at golden hour"),
 "fleet": ("fleet-depot.webp", "Row of white box trucks in a distribution depot at dusk"),
 "warehousing": ("warehouse-interior.webp", "Modern warehouse aisle with racking and a forklift under amber and cyan lights"),
 "routes": ("cold-chain-truck.webp", "Refrigerated truck with chilled crates at a night dock"),
 "about": ("fleet-depot.webp", "Row of white box trucks in a distribution depot at dusk"),
}
def page_hero(prefix, slug, eyebrow, title, lede):
    banner = ""
    if slug in BANNERS:
        img, alt = BANNERS[slug]
        banner = f'<figure class="page-banner"><img src="{prefix}assets/{img}" alt="{esc(alt)}" width="1400" height="600" loading="lazy"></figure>'
    return f'''<section class="page-hero"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{prefix}">Home</a><span aria-hidden="true">/</span><span aria-current="page">{esc(eyebrow)}</span></nav>
<p class="eyebrow">{esc(eyebrow)}</p><h1>{title}</h1><p class="lede">{esc(lede)}</p>{banner}</div></section>'''

def inner(prefix, slug):
    if slug == "services":
        rows = "".join(f'''<article class="service-row">{icon(ic, tone)}<div><h2>{esc(n)}</h2><p>{esc(d)}</p></div><p class="status-pill">Planned. {esc(note)}</p></article>''' for ic, tone, n, d, note in SERVICES)
        return page_hero(prefix, slug, "Services", "Built for every kind of load.",
            "Each service below is a careful plan. Availability and coverage and price stay Not stated until SwiftHaul confirms them.") + \
            f'<section class="section"><div class="wrap service-list">{rows}</div></section>' + strip()
    if slug == "fleet":
        return page_hero(prefix, slug, "Fleet", "The right vehicle.<br>Chosen with care.",
            "Fleet size and vehicle mix are Not stated. This page sets the standard every future vehicle must meet.") + f'''
<section class="section"><div class="wrap grid cards three">
<article class="card">{icon("warehouse","amber")}<h2>Load fit first</h2><p>Vehicle choice follows confirmed weight and size and goods sensitivity.</p><p class="note">Vehicle classes: Not stated.</p></article>
<article class="card">{icon("snow","cyan")}<h2>Cold chain care</h2><p>Temperature sensitive loads need proven equipment before any promise is made.</p><p class="note">Temperature range: Not stated.</p></article>
<article class="card">{icon("target","cyan")}<h2>Visible movement</h2><p>Tracking hardware and status discipline are planned from the first route.</p><p class="note">Live tracking: Not stated.</p></article>
</div></section>''' + strip()
    if slug == "tracking":
        return page_hero(prefix, slug, "Tracking", "Real records.<br>No fake status.",
            "Live tracking is Not stated. This panel sends nothing and invents no shipment status.") + f'''
<section class="section"><div class="wrap split"><div class="panel"><h2>Check a shipment</h2>
<label for="tracking-id">Shipment reference</label><input id="tracking-id" autocomplete="off" placeholder="Enter a reference">
<button class="btn btn-amber" type="button" id="tracking-check">Check status</button>
<p id="tracking-result" role="status" aria-live="polite">Tracking is not live on this planning website. No record can be checked here yet.</p></div>
<div><h2>What tracking must show later</h2><ul class="checklist">
<li>Pickup confirmation from a real record</li><li>Current hub or route stage from a real record</li>
<li>Delivery confirmation from a real record</li><li>Delay reason where a delay is recorded</li>
<li>A clear support route for a missing update</li></ul>
<p class="note">A reference typed here stays in your browser. Nothing is sent from this page.</p></div></div></section>'''
    if slug == "warehousing":
        return page_hero(prefix, slug, "Warehousing", "Storage with<br>a steady hand.",
            "Warehouse locations and capacity are Not stated. The fulfilment standard is being designed before any site is named.") + f'''
<section class="section"><div class="wrap grid cards three">
<article class="card">{icon("warehouse","amber")}<h2>Planned storage</h2><p>Clean and ordered storage for confirmed client goods.</p><p class="note">Locations: Not stated.</p></article>
<article class="card">{icon("nodes","cyan")}<h2>Pick and pack</h2><p>Careful picking with checked packing for shop and boutique orders.</p><p class="note">Capacity: Not stated.</p></article>
<article class="card">{icon("route","amber")}<h2>Hub transfers</h2><p>Planned transfer points where line haul meets city delivery.</p><p class="note">Hub points: Not stated.</p></article>
</div></section>''' + strip()
    if slug == "routes":
        return page_hero(prefix, slug, "Routes", "Routes first.<br>Claims after proof.",
            "Coverage is Not stated. City names in the planning diagram mark corridors to test. They do not prove live service.") + f'''
<section class="section"><div class="wrap split"><div class="route-panel">{map_overlay()}</div>
<div><h2>Published after confirmation</h2><ul class="checklist">
<li>Confirmed pickup areas</li><li>Confirmed drop areas</li><li>Confirmed hub points</li>
<li>Confirmed service days</li><li>Confirmed weight and size limits</li><li>Confirmed cold chain limits</li></ul>
<p class="note">Until confirmation lands each item stays Not stated.</p></div></div></section>''' + strip()
    if slug == "pricing":
        return page_hero(prefix, slug, "Pricing", "A quote you can<br>read twice.",
            "Prices are Not stated. Prepare the load details here and keep the summary in your browser. Nothing is sent.") + f'''
<section class="section"><div class="wrap split"><div class="panel"><h2>Quote checklist</h2>
<label>Pickup point <input id="q-pickup" autocomplete="off"></label>
<label>Drop point <input id="q-drop" autocomplete="off"></label>
<label>Goods type <input id="q-goods" autocomplete="off"></label>
<label>Weight and size <input id="q-weight" autocomplete="off"></label>
<label>Timing need <input id="q-time" autocomplete="off"></label>
<button class="btn btn-amber" type="button" id="quote-build">Build request summary</button>
<p id="quote-result" role="status" aria-live="polite">Your summary will appear here. It stays in your browser.</p></div>
<div><h2>Pricing principles</h2><ul class="checklist">
<li>Route and load shape every quote</li><li>The final quote is confirmed before dispatch</li>
<li>Planning estimates stay labelled as planning estimates</li><li>No price is promised before confirmation</li></ul>
<p class="note">Contact details for sending a request are Not stated.</p></div></div></section>'''
    if slug == "support":
        return page_hero(prefix, slug, "Support", "Help that answers<br>with facts.",
            "Support channels and hours are Not stated. This page sets the honesty standard for every future answer.") + f'''
<section class="section"><div class="wrap grid cards three">
<article class="card">{icon("headset","cyan")}<h2>Booking questions</h2><p>Clear guidance on load details and route confirmation.</p><p class="note">Channels: Not stated.</p></article>
<article class="card">{icon("target","cyan")}<h2>Shipment questions</h2><p>Answers drawn from real records with delay reasons where recorded.</p><p class="note">Hours: Not stated.</p></article>
<article class="card">{icon("bolt","amber")}<h2>Safety note</h2><p>Do not send payment to any number claiming to be SwiftHaul until official details are published and verified.</p></article>
</div></section>''' + strip()
    if slug == "about":
        return page_hero(prefix, slug, "About", "Move goods.<br>Keep <em>promises.</em>",
            "SwiftHaul is the planned transport and distribution company in the Omor Consortium design. Farm supply and supershops and restaurants and boutique delivery connect through one accountable movement system.") + f'''
<section class="section"><div class="wrap grid cards three">
<article class="card"><h2>Purpose</h2><p>Move goods with clear route confirmation and clear quote confirmation and status from real records.</p></article>
<article class="card"><h2>Planning status</h2><p>The company is in planning design. Legal status and launch date and fleet size are Not stated on this website.</p></article>
<article class="card"><h2>Network role</h2><p>Planned delivery support for Fawzia Agro and DailyBasket and Saffron Dine and Prianta Boutique.</p></article>
</div></section>''' + strip() + f'''
<section class="section"><div class="wrap split"><div><p class="eyebrow">Working principles</p><h2>Proof before promotion.</h2></div>
<ul class="checklist"><li>No invented coverage</li><li>No invented prices</li><li>No invented fleet numbers</li>
<li>No invented delivery times</li><li>No fake tracking status</li><li>Not stated where a fact is unknown</li></ul></div></section>'''
    if slug == "contact":
        return page_hero(prefix, slug, "Contact", "Prepare the load.<br>Confirm before dispatch.",
            "Contact details are Not stated. Prepare a clear request on the pricing page and keep it ready for official channels.") + f'''
<section class="section"><div class="wrap split"><div><h2>Contact status</h2>
<dl class="facts"><div><dt>Phone</dt><dd>Not stated</dd></div><div><dt>Email</dt><dd>Not stated</dd></div>
<div><dt>Office</dt><dd>Not stated</dd></div><div><dt>Support hours</dt><dd>Not stated</dd></div></dl></div>
<div class="panel"><h2>Start with the load</h2><p>Pickup point and drop point and goods type and weight and timing need shape every honest quote.</p>
<a class="btn btn-amber" href="{prefix}pricing/">Prepare a quote request</a>
<p class="note">Do not send payment to any number claiming to be SwiftHaul until official contact details are published and verified.</p></div>
</div></section>'''
    raise ValueError(slug)

FLOWS = [
 ("Fawzia Agro","Farm supply flow","Planned farm to market movement for produce and estate supply.","https://hriduan-workspace.github.io/fawzia-agro/"),
 ("DailyBasket","Supershop flow","Planned store replenishment and customer delivery support.","https://hriduan-workspace.github.io/dailybasket/"),
 ("Saffron Dine","Restaurant flow","Planned ingredient supply and prepared food delivery support.","https://hriduan-workspace.github.io/saffron-dine/"),
 ("Prianta Boutique","Boutique flow","Planned parcel delivery with careful handling for boutique orders.","https://hriduan-workspace.github.io/prianta-boutique/"),
 ("Omor Consortium","Parent hub","The parent hub connecting every company in the network design.","https://hriduan-workspace.github.io/omor-consortium/"),
]
def flows():
    cards="".join(f'<article class="card"><p class="eyebrow">{esc(role)}</p><h3>{esc(name)}</h3><p>{esc(desc)}</p><a href="{url}">Visit {esc(name)}</a></article>' for name,role,desc,url in FLOWS)
    return f'<section class="section"><div class="wrap"><p class="eyebrow">Interconnected network</p><h2>Connected flows. Nothing else.</h2><p class="lede">SwiftHaul links only to websites interconnected with its planned delivery work and to Omor Consortium as parent hub.</p><div class="grid cards three">{cards}</div></div></section>'
EXTRA = {
 "services": ("How a planned booking will work",["Share pickup and drop points","Share goods type with weight and size","Receive route confirmation before dispatch","Receive final quote confirmation before dispatch","Follow status from real records only"]),
 "fleet": ("Fleet readiness standard",["Roadworthy vehicles with checked documents","Load securing equipment on every planned trip","Cold chain equipment proven before chilled promises","Driver conduct standard set before launch","Maintenance records kept for every vehicle"]),
 "tracking": ("Tracking honesty rules",["No status without a real record","No invented location on a map","Delay reasons recorded where a delay happens","Delivery proof stored with the shipment record","Support answers drawn from the same record"]),
 "warehousing": ("Warehouse operating standard",["Goods received against a checked list","Storage zones matched to goods sensitivity","Picking checked before packing","Packing matched to route distance","Dispatch confirmed before loading"]),
 "routes": ("Route confirmation standard",["Corridor demand checked before service claims","Hub points confirmed before route publication","Service days published only after confirmation","Weight limits published only after confirmation","Cold chain limits published only after proof"]),
 "pricing": ("Quote readiness checklist",["Pickup point with a clear landmark","Drop point with a clear landmark","Goods type with sensitivity noted","Weight and size measured honestly","Timing need stated before confirmation"]),
 "support": ("Support answer standard",["Answers drawn from real shipment records","Unknown facts marked Not stated","Payment safety guidance on every channel","Delay reasons shared where recorded","Escalation path published after launch"]),
 "about": ("What SwiftHaul will not claim",["No coverage claim without confirmed routes","No price claim without confirmed quotes","No fleet claim without counted vehicles","No speed claim without measured trips","No tracking claim without real records"]),
 "contact": ("Before official channels open",["Prepare load details on the pricing page","Keep goods measurements ready","Note timing needs clearly","Wait for verified official contact details","Send no payment to unverified numbers"]),
}
def extra_section(slug):
    if slug not in EXTRA: return ""
    title,items=EXTRA[slug]
    lis="".join(f"<li>{esc(i)}</li>" for i in items)
    return f'<section class="section"><div class="wrap split"><div><p class="eyebrow">Guide</p><h2>{esc(title)}</h2></div><ul class="checklist">{lis}</ul></div></section>'

PAGES = {
 "": ("SwiftHaul | Transport and distribution planning for Bangladesh",
      "SwiftHaul is a planned transport and distribution company for Bangladesh. Service plans are shown with coverage and prices marked Not stated until confirmed."),
 "services": ("Services | SwiftHaul", "Planned SwiftHaul services with honest Not stated fields for unconfirmed facts."),
 "fleet": ("Fleet | SwiftHaul", "SwiftHaul fleet planning standard. Fleet size and vehicle mix are Not stated."),
 "tracking": ("Tracking | SwiftHaul", "SwiftHaul tracking will use real shipment records only. Live tracking is Not stated."),
 "warehousing": ("Warehousing | SwiftHaul", "Planned SwiftHaul warehousing and fulfilment. Locations and capacity are Not stated."),
 "routes": ("Routes | SwiftHaul", "SwiftHaul coverage is Not stated until routes are confirmed."),
 "pricing": ("Pricing | SwiftHaul", "Prepare a SwiftHaul quote request locally. Prices are Not stated until confirmed."),
 "support": ("Support | SwiftHaul", "SwiftHaul support planning. Channels and hours are Not stated."),
 "about": ("About | SwiftHaul", "About SwiftHaul as a planned transport and distribution company inside the Omor Consortium design."),
 "contact": ("Contact | SwiftHaul", "SwiftHaul contact details are Not stated until official channels are published and verified."),
}

def render(slug):
    prefix = "../" if slug else ""
    title, desc = PAGES[slug]
    route = f"/{slug}/" if slug else "/"
    body = (home(prefix) + flows()) if not slug else (inner(prefix, slug) + extra_section(slug) + flows())
    schema = {"@context": "https://schema.org", "@type": "Organization", "name": "SwiftHaul",
              "description": "Planned transport and distribution company for Bangladesh.", "url": BASE + "/"}
    return f'''<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{BASE}{route}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{BASE}{route}">
<meta property="og:image" content="{BASE}/assets/social-preview.png"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{BASE}/assets/social-preview.png">
<link rel="icon" href="{prefix}assets/favicon.png" type="image/png">
<link rel="preload" as="image" href="{prefix}assets/hero-dark.webp"><link rel="preload" as="image" href="{prefix}assets/hero-light.webp">
<link rel="stylesheet" href="{prefix}assets/tokens.css">
<link rel="stylesheet" href="{prefix}assets/site.css">
<script>try{{var t=localStorage.getItem("swifthaul-theme");if(t)document.documentElement.dataset.theme=t;}}catch(e){{}}</script>
<script type="application/ld+json">{json.dumps(schema)}</script>
</head>
<body>
{header(prefix, slug)}
<main id="main">
{body}
</main>
{footer(prefix)}
<script src="{prefix}assets/site.js" defer></script>
</body>
</html>
'''

TOKENS = """/* Highway Command: black graphite amber cyan dark. Warm ivory graphite amber light. */
:root{--bg:#faf6ee;--surface:#fffdf7;--surface-2:#f4ecdc;--text:#14171c;--muted:#4d5561;
--accent:#b45309;--amber:#f5a623;--cyan:#0f766e;--border:#e2d7c0;--focus:#005fcc;--on-amber:#14171c;
--hero-a:#f7ecd4;--hero-b:#faf6ee;--max:1320px;--radius:16px;
--font:Inter,ui-sans-system,system-ui,-apple-system,"Segoe UI",sans-serif}
[data-theme="dark"]{--bg:#06080b;--surface:#0d1219;--surface-2:#111927;--text:#f8f4ea;--muted:#c3cad4;
--accent:#ffb020;--amber:#ffb020;--cyan:#2dd4ee;--border:#223041;--focus:#7dd3fc;--on-amber:#14171c;
--hero-a:#0a1220;--hero-b:#06080b}
"""

CSS = r"""
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--text);font-family:var(--font);line-height:1.6}
a{color:var(--accent)}svg{max-width:100%}.wrap{width:min(var(--max),calc(100% - 2.5rem));margin-inline:auto}
.skip{position:absolute;left:1rem;top:-5rem;background:var(--amber);color:var(--on-amber);padding:.7rem 1rem;border-radius:10px;z-index:30;font-weight:700}
.skip:focus{top:1rem}:focus-visible{outline:3px solid var(--focus);outline-offset:3px}
.site-header{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--bg) 94%,transparent);backdrop-filter:blur(14px);border-bottom:1px solid var(--border)}
.header-in{display:flex;align-items:center;gap:1.4rem;min-height:78px}
.brand{display:flex;gap:.7rem;align-items:center;color:var(--text);text-decoration:none;font-weight:900;font-size:1.45rem;line-height:1;letter-spacing:-.02em}
.brand small{display:block;font-size:.56rem;letter-spacing:.22em;text-transform:uppercase;color:var(--muted);margin-top:.35rem;font-weight:700}
.brand-mark{width:48px;height:48px;flex:none;border-radius:12px;overflow:hidden;display:block}.brand-mark img{width:100%;height:100%;object-fit:cover;display:block}.logo-light{display:none!important}[data-theme=light] .logo-light{display:block!important}[data-theme=light] .logo-dark{display:none!important}
.site-nav{display:flex;gap:1.35rem;margin-left:auto}.site-nav a{color:var(--text);text-decoration:none;font-weight:600;padding:.65rem .1rem}
.site-nav a[aria-current=page]{box-shadow:inset 0 -3px var(--amber)}
.header-actions{display:flex;gap:.6rem;align-items:center}.nav-toggle{display:none}
button,input{font:inherit}.theme-toggle,.nav-toggle{min-height:44px;border:1px solid var(--border);background:var(--surface);color:var(--text);border-radius:999px;padding:.55rem 1rem;cursor:pointer}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:.5rem;min-height:50px;padding:.8rem 1.4rem;border-radius:11px;font-weight:800;text-decoration:none;border:1px solid var(--border)}
.btn-amber{background:linear-gradient(180deg,#ffb93e,var(--amber));color:var(--on-amber)!important;border-color:transparent;box-shadow:0 10px 26px rgba(245,166,35,.28)}
.btn-ghost{background:color-mix(in srgb,var(--surface) 70%,transparent);color:var(--text)!important}
.hero{position:relative;padding:clamp(3.2rem,6vw,5.6rem) 0 clamp(3.4rem,6vw,5.8rem);border-bottom:1px solid var(--border);overflow:hidden;background:#06080b url("hero-dark.webp") center right/cover no-repeat}
[data-theme=light] .hero{background:#f7ecd4 url("hero-light.webp") center right/cover no-repeat}
.hero:before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(4,7,11,.94) 0%,rgba(4,7,11,.86) 34%,rgba(4,7,11,.38) 58%,rgba(4,7,11,.05) 82%)}
[data-theme=light] .hero:before{background:linear-gradient(90deg,rgba(250,246,238,.97) 0%,rgba(250,246,238,.9) 34%,rgba(250,246,238,.42) 58%,rgba(250,246,238,.04) 84%)}
.hero .wrap{position:relative;z-index:1}
.hero-copy{max-width:620px}
.hero-side{position:relative;min-height:560px}
.map-overlay{position:absolute;top:1.6rem;right:6%;width:min(258px,58%)}
.map-overlay svg{width:100%;height:auto;filter:drop-shadow(0 18px 34px rgba(0,0,0,.35))}
.route-panel{position:relative;background:var(--surface-2);border:1px solid var(--border);border-radius:24px;min-height:430px;overflow:hidden}
.route-panel .map-overlay{top:1rem;right:50%;transform:translateX(50%)}
.services-section{padding-top:clamp(2.6rem,5vw,4.2rem)}
.page-hero{padding:clamp(3rem,6vw,5.5rem) 0;background:radial-gradient(900px 460px at 88% 0%,color-mix(in srgb,var(--amber) 14%,transparent),transparent 60%),linear-gradient(180deg,var(--hero-a),var(--hero-b));border-bottom:1px solid var(--border)}
.hero-grid{display:grid;grid-template-columns:1.02fr .98fr;gap:clamp(2rem,4vw,4rem);align-items:center}
.eyebrow{color:var(--cyan);font-weight:900;letter-spacing:.17em;text-transform:uppercase;font-size:.76rem;margin:0 0 .8rem}
h1{font-size:clamp(3.2rem,6.4vw,6rem);line-height:.98;letter-spacing:-.045em;margin:.2rem 0 1.3rem;font-weight:900}
h1 em{color:var(--accent);font-style:normal}h2{font-size:clamp(1.9rem,3.6vw,3.1rem);line-height:1.06;letter-spacing:-.03em;margin:.2rem 0 1rem}
h3{margin:.7rem 0 .35rem;font-size:1.06rem}.lede{font-size:clamp(1.02rem,1.6vw,1.22rem);color:var(--muted);max-width:36rem}
.actions{display:flex;gap:.8rem;flex-wrap:wrap;margin:1.7rem 0 1.4rem}
.truth-row{display:flex;gap:1.5rem;flex-wrap:wrap;list-style:none;padding:0;margin:0;color:var(--muted);font-weight:650;font-size:.92rem}
.hero-visual{position:relative;border-radius:26px;overflow:hidden;border:1px solid var(--border);box-shadow:0 34px 80px rgba(0,0,0,.35);min-height:420px;background:var(--surface-2)}
.scene{position:absolute;inset:0;width:100%;height:100%}
.sky-a{stop-color:#0b1626}.sky-b{stop-color:#1a2a3f}.road-a{stop-color:#2a3442}.road-b{stop-color:#11161f}
[data-theme=light] .sky-a{stop-color:#bcd9ea}[data-theme=light] .sky-b{stop-color:#f2e3c2}
[data-theme=light] .road-a{stop-color:#5a6572}[data-theme=light] .road-b{stop-color:#39424e}
.city rect{fill:rgba(10,16,26,.55)}[data-theme=light] .city rect{fill:rgba(70,90,110,.4)}
.map-shape{fill:rgba(20,34,52,.82);stroke:rgba(45,212,238,.55);stroke-width:2}
[data-theme=light] .map-shape{fill:rgba(255,253,247,.94);stroke:rgba(180,83,9,.85);stroke-width:2}
.route-line{fill:none;stroke-width:3;stroke-linecap:round;stroke-dasharray:1 7}
.route-line.cyan{stroke:#2dd4ee}.route-line.amber{stroke:#ffb020}
.nodes circle{fill:#ffb020;stroke:#0d1219;stroke-width:3}
.map-labels text{fill:#f8f4ea;font-weight:700;font-size:15px}
[data-theme=light] .map-labels text{fill:#14171c}
.lane{fill:none;stroke:#ffb020;stroke-width:4;stroke-dasharray:26 20;opacity:.9}
.lane.thin{stroke:#f8f4ea;stroke-width:2;opacity:.55}
.truck rect,.truck path{fill:#f4f6f8;stroke:#9aa7b4;stroke-width:1.5}
.truck circle{fill:#14171c;stroke:#cfd8e0;stroke-width:3}
.truck .truck-window{fill:#223041}.truck .truck-mark{fill:none;stroke:#f5a623;stroke-width:5;stroke-linecap:round}
.lights circle{fill:#ffd27a}
.net-pill{position:absolute;top:-2.4rem;right:0;left:auto;white-space:nowrap;margin:0;display:flex;gap:.5rem;align-items:center;background:color-mix(in srgb,var(--surface) 88%,transparent);border:1px solid var(--border);border-radius:999px;padding:.45rem .9rem;font-size:.72rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase}
.dot{width:9px;height:9px;border-radius:50%;background:#22c55e;flex:none}
.status-card{position:absolute;right:0;bottom:0;width:min(300px,calc(100% - 2.4rem));background:color-mix(in srgb,var(--surface) 94%,transparent);border:1px solid var(--border);border-radius:18px;padding:1.1rem 1.2rem;backdrop-filter:blur(10px)}
.status-tag{margin:0;color:var(--cyan);text-transform:uppercase;font-size:.7rem;font-weight:900;letter-spacing:.14em}
.status-card strong{display:block;font-size:1.45rem;margin:.25rem 0}.status-card span{color:var(--muted);font-size:.92rem}
.progress{height:6px;border-radius:99px;background:var(--border);margin:.8rem 0 .5rem;overflow:hidden}
.progress i{display:block;height:100%;width:38%;border-radius:99px;background:linear-gradient(90deg,var(--cyan),var(--amber))}
.section{padding:clamp(3rem,6vw,5.5rem) 0}.section.alt{background:var(--surface-2)}
.section-head{display:flex;justify-content:space-between;align-items:end;gap:1rem;margin-bottom:1.6rem}
.section-head a{font-weight:800;text-decoration:none;white-space:nowrap}
.grid{display:grid;gap:1rem}.cards{grid-template-columns:repeat(4,1fr)}.cards.three{grid-template-columns:repeat(3,1fr)}.flows{grid-template-columns:repeat(4,1fr)}
.card{position:relative;background:var(--surface);border:1px solid var(--border);border-radius:14px;padding:1.35rem 1.4rem 2.4rem;min-height:178px}
.card p{color:var(--muted);margin:.3rem 0}.icon{width:34px;height:34px}.icon.amber{color:var(--accent)}.icon.cyan{color:var(--cyan)}
.card-link{position:absolute;right:1.2rem;bottom:1rem;font-weight:900;text-decoration:none;color:var(--muted)}
.note{color:var(--muted)}
.strip{background:linear-gradient(90deg,var(--surface-2),var(--surface));border-block:1px solid var(--border);padding:1.7rem 0;margin-bottom:clamp(1.5rem,3vw,2.4rem)}
.strip-grid{display:grid;grid-template-columns:1fr 1.7fr;gap:2rem;align-items:center}
.strip-note{display:flex;gap:1rem}.info{display:grid;place-items:center;width:30px;height:30px;flex:none;border:1.6px solid var(--muted);border-radius:50%;font-weight:800;color:var(--muted)}
.strip h2{font-size:1.15rem;margin:0 0 .3rem}.strip p{color:var(--muted);margin:0}
.strip dl{display:grid;grid-template-columns:repeat(4,1fr);gap:0;margin:0;align-items:center}.strip dl>div{border-left:1px solid var(--border);padding-left:1.4rem}
.strip dd{margin:0;font-size:1.5rem;font-weight:900}.strip dt{color:var(--muted);font-size:.85rem}
.strip-live{display:flex;gap:.55rem;align-items:center;font-weight:750}
.split{display:grid;grid-template-columns:1fr 1fr;gap:clamp(2rem,5vw,5rem);align-items:start}
.steps{list-style:none;padding:0;margin:0;display:grid;gap:1rem}
.steps li{background:var(--surface);border:1px solid var(--border);border-radius:var(--radius);padding:1.25rem}
.steps strong,.steps span{display:block}.steps span{color:var(--muted)}
.crumbs{display:flex;gap:.5rem;color:var(--muted);margin-bottom:2rem}.crumbs a{color:var(--muted)}
.service-list{display:grid;gap:1rem}
.service-row{display:grid;grid-template-columns:56px 1fr auto;gap:1.2rem;align-items:center;background:var(--surface);border:1px solid var(--border);border-radius:var(--radius);padding:1.4rem}
.service-row h2{font-size:1.55rem}.service-row p{color:var(--muted);margin:.25rem 0}
.status-pill{border:1px solid var(--border);border-radius:999px;padding:.5rem .95rem;font-weight:750;color:var(--text)!important}
.checklist{list-style:none;padding:0;display:grid;gap:.85rem}
.checklist li{padding-left:1.8rem;position:relative}
.checklist li:before{content:"";position:absolute;left:0;top:.45em;width:.8rem;height:.8rem;border-radius:50%;background:var(--amber)}
.panel{background:var(--surface);border:1px solid var(--border);border-radius:22px;padding:1.6rem}
.panel label{display:block;font-weight:750;margin:1rem 0}
.panel input{display:block;width:100%;min-height:50px;margin-top:.35rem;border:1px solid var(--border);border-radius:12px;background:var(--bg);color:var(--text);padding:.7rem .9rem}
.facts{display:grid;grid-template-columns:1fr 1fr;gap:1.2rem;margin:0}
.facts dt{color:var(--muted)}.facts dd{margin:0;font-size:1.35rem;font-weight:900}
.site-footer{border-top:1px solid var(--border);background:var(--surface);padding:2.1rem 0 1.1rem}
.footer-grid{display:grid;grid-template-columns:1fr .62fr 1.45fr;gap:1.25rem}
.site-footer h2{font-size:.95rem;letter-spacing:.14em;text-transform:uppercase}
.site-footer ul{list-style:none;padding:0;margin:.6rem 0 0}.site-footer li{margin:.34rem 0}
.site-footer a{color:var(--text);text-decoration:none}.site-footer p{color:var(--muted)}
.network li{display:flex;justify-content:space-between;gap:1rem;border-bottom:1px solid var(--border);padding-bottom:.3rem}
.network span{color:var(--muted);text-align:right}
.share-btn{min-height:40px;border:1px solid var(--border);background:var(--surface-2);color:var(--text);border-radius:999px;padding:.4rem .9rem;cursor:pointer;font-weight:700}
.footer-base{display:flex;justify-content:space-between;gap:.8rem;flex-wrap:wrap;border-top:1px solid var(--border);margin-top:1.25rem;padding-top:.85rem}
.footer-grid nav ul{display:grid;grid-template-columns:1fr 1fr;gap:.1rem 1rem}
.footer-status{display:flex;flex-wrap:wrap;gap:.45rem;margin-top:.8rem}
.footer-status span{border:1px solid var(--border);border-radius:999px;padding:.28rem .65rem;font-size:.8rem;color:var(--muted)}
@media(max-width:1024px){.footer-grid>div:last-child{grid-column:1/-1}.network{display:grid;grid-template-columns:1fr 1fr;gap:0 1.6rem}}
@media(max-width:640px){.network{grid-template-columns:1fr}}
@media(max-width:1180px){.site-nav{gap:.95rem}.cards,.flows{grid-template-columns:repeat(2,1fr)}}
@media(max-width:1024px){.hero-grid,.split,.strip-grid{grid-template-columns:1fr}.footer-grid{grid-template-columns:1fr 1fr}.hero-side{min-height:460px}}
@media(max-width:900px){.header-in{flex-wrap:wrap;padding:.7rem 0;gap:.6rem}.nav-toggle{display:block;margin-left:auto}
.site-nav{display:none;width:100%;flex-direction:column;order:4;margin-left:0}.site-nav.open{display:flex}
.header-actions .btn{display:none}.theme-toggle{padding:.5rem .75rem}}
@media(max-width:760px){.cards,.cards.three,.flows,.footer-grid{grid-template-columns:1fr}
.strip dl{grid-template-columns:1fr 1fr}.service-row{grid-template-columns:1fr}
.section-head{align-items:start;flex-direction:column}h1{font-size:clamp(2.8rem,14vw,4.4rem)}
.hero-side{min-height:430px}.map-overlay{width:min(300px,80%)}.status-card{right:0;bottom:0}}
@media(max-width:480px){.brand{font-size:1.15rem}.brand small{display:none}.brand-mark{width:38px;height:38px}
.network li{flex-direction:column;gap:.1rem}.network span{text-align:left}h1,h2{overflow-wrap:anywhere}
.wrap{width:calc(100% - 1.6rem)}.net-pill{font-size:.62rem}}
@media(min-width:1920px){:root{--max:1680px}body{font-size:19px}}

/* Horizontal overflow guards: no section may widen the page at any width. */
html,body{overflow-x:clip;max-width:100%}
img,svg,video{max-width:100%}
.grid>*,.footer-grid>*,.strip-grid>*,.hero-grid>*,.split>*,.cards>*,.flows>*{min-width:0}
.header-in,.brand,.brand-text{min-width:0}
.network li,.network span,.footer-base,.truth-row{min-width:0;overflow-wrap:anywhere}
.strip dl>div{min-width:0;overflow-wrap:anywhere}
.actions{flex-wrap:wrap}.btn{max-width:100%;text-align:center}
input,select,textarea{max-width:100%;min-width:0}
.status-pill{white-space:normal}
@media(max-width:760px){.map-overlay{width:min(260px,72%)}.status-card{width:min(300px,100%)}
.strip dl>div{padding-left:.9rem}.footer-grid{gap:1.1rem}h1{font-size:clamp(2.5rem,12vw,3.6rem)}}
@media(max-width:480px){.strip dl{grid-template-columns:1fr 1fr}.actions .btn{flex:1 1 100%}
.footer-base{flex-direction:column;align-items:flex-start;gap:.8rem}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*:before,*:after{transition:none!important;animation:none!important}}
"""

JS = """(() => {
  const root = document.documentElement;
  const toggle = document.querySelector('.theme-toggle');
  if (toggle) toggle.addEventListener('click', () => {
    const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
    root.dataset.theme = next;
    try { localStorage.setItem('swifthaul-theme', next); } catch (e) {}
  });
  const navToggle = document.querySelector('.nav-toggle');
  const nav = document.querySelector('.site-nav');
  if (navToggle && nav) navToggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    navToggle.setAttribute('aria-expanded', String(open));
  });
  const check = document.querySelector('#tracking-check');
  if (check) check.addEventListener('click', () => {
    const ref = document.querySelector('#tracking-id').value.trim();
    document.querySelector('#tracking-result').textContent = ref
      ? 'Tracking is not live yet, so reference ' + ref + ' cannot be checked here. No status has been invented.'
      : 'Enter a reference first. Tracking is not live yet, so no status can be checked here.';
  });
  const share = document.querySelector('[data-share]');
  if (share) share.addEventListener('click', async () => {
    const url = window.location.href;
    const status = document.querySelector('[data-share-status]');
    try {
      if (navigator.share) { await navigator.share({ title: document.title, url }); }
      else { await navigator.clipboard.writeText(url); if (status) status.textContent = 'Link copied.'; }
    } catch (e) { if (status) status.textContent = url; }
  });
  const build = document.querySelector('#quote-build');
  if (build) build.addEventListener('click', () => {
    const get = id => document.querySelector(id).value.trim() || 'Not stated';
    document.querySelector('#quote-result').textContent =
      'Pickup: ' + get('#q-pickup') + '. Drop: ' + get('#q-drop') + '. Goods: ' + get('#q-goods') +
      '. Weight and size: ' + get('#q-weight') + '. Timing: ' + get('#q-time') +
      '. Contact details and prices remain Not stated. Nothing was sent.';
  });
})();
"""

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0d1219"/><path d="M12 42c12-22 28-6 40-22" fill="none" stroke="#ffb020" stroke-width="8" stroke-linecap="round"/><path d="M12 52c14-9 26-9 40-20" fill="none" stroke="#2dd4ee" stroke-width="5" stroke-linecap="round"/></svg>
"""

def main():
    assets = ROOT / "assets"; assets.mkdir(parents=True, exist_ok=True)
    (assets / "tokens.css").write_text(TOKENS)
    (assets / "site.css").write_text(CSS)
    (assets / "site.js").write_text(JS)
    (assets / "favicon.svg").write_text(FAVICON)
    for slug in PAGES:
        dest = ROOT / slug / "index.html" if slug else ROOT / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(render(slug))
    # 404 uses absolute project path so assets resolve at any depth on Pages.
    not_found = render("about")
    not_found = not_found.replace("<title>About | SwiftHaul</title>", "<title>Page not found | SwiftHaul</title>")
    body_start = not_found.index('<main id="main">')
    body_end = not_found.index("</main>")
    nf_body = f'''<main id="main"><section class="page-hero"><div class="wrap"><p class="eyebrow">404</p>
<h1>Route not found.</h1><p class="lede">This route is not part of the SwiftHaul planning website.</p>
<div class="actions"><a class="btn btn-amber" href="{BASE_PATH}/">Go home</a>
<a class="btn btn-ghost" href="{BASE_PATH}/services/">View services</a></div></div></section>
'''
    not_found = not_found[:body_start] + nf_body + not_found[body_end:]
    not_found = not_found.replace('href="../', f'href="{BASE_PATH}/').replace('src="../', f'src="{BASE_PATH}/')
    import re
    not_found = re.sub(r'<link rel="canonical"[^>]*>\n', '', not_found)
    (ROOT / "404.html").write_text(not_found)
    routes = [f"/{s}/" if s else "/" for s in PAGES]
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"  <url><loc>{BASE}{r}</loc></url>\n" for r in routes) + "</urlset>\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    (ROOT / ".nojekyll").write_text("")
    print("Built", len(routes), "routes plus 404")

if __name__ == "__main__":
    main()
