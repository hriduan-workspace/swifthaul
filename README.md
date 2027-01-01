# SwiftHaul website

Highway Command rebuild for SwiftHaul. Black graphite with amber and cyan in dark mode. Warm ivory with graphite and amber in light mode. Monumental typography throughout.

Live address after Pages verification: https://hriduan-workspace.github.io/swifthaul/

Custom domain is skipped for now by Hriduan order on 1 January 2027. The site is custom domain ready: one central configuration drives every public URL.

## Connect a custom domain later

Change exactly one value, then rebuild and redeploy:

1. In `config/site.json`, set `base_url` to the custom domain address with no trailing slash. Example shape: `https://your-domain.example`
2. Run `python3 tools/build.py` and `python3 tests/test_site.py`.
3. Push the rebuilt files and point hosting or Pages at the custom domain.

Canonical tags and Open Graph URLs and sitemap and robots and structured data regenerate from that single value. Internal links stay clean and relative, so they need no edit. The share button uses the live page address at runtime, so shared links follow the connected domain immediately. Push and GitHub Pages verification for this rebuild update were authorised by Hriduan on 1 January 2027.

## Design match

The rebuild follows the approved Highway Command concept structure:

- Header with SwiftHaul mark and Services and Fleet and Tracking and Warehousing and Routes and Pricing and Support navigation and amber Get a quote action
- Hero with Move goods. Keep promises. headline and Book a shipment and Track delivery actions
- Photographic highway hero in dark and light variants with planning route diagram overlay and route status card
- What we do section with eight service cards in a four column grid
- Honest planning status strip
- Shared network footer with sister companies and roles

Concept mock statistics and phone and domain were not copied. They are not verified facts.

## Routes

- `/`
- `/services/`
- `/fleet/`
- `/tracking/`
- `/warehousing/`
- `/routes/`
- `/pricing/`
- `/support/`
- `/about/`
- `/contact/`
- Custom `404.html` for unknown routes only

Links are relative so every route works under the GitHub Pages project subpath. Canonicals and sitemap and social URLs use the Pages host.

## Truth rules

Coverage and prices and fleet size and launch date and contact details are Not stated until confirmed. Tracking shows real data only and the current panel sends nothing. The quote checklist stays in the browser and sends nothing. Planning estimates stay labelled as planning estimates.

## Local run and test

```bash
python3 tools/build.py
python3 tests/test_site.py
python3 -m http.server 8765
```

Screenshot harness: `tools/screenshot_pass.py`. Earlier attempt report: `docs/SCREENSHOT-PASS.md`.

## Interlinks

Planned delivery flows connect Fawzia Agro and DailyBasket and Saffron Dine and Prianta Boutique through SwiftHaul. The footer lists Omor Consortium and sister companies with roles. Live sister links arrive after approval and verification. SwiftHaul does not link directly to the independent Foundation. Foundation connection routes through Omor Consortium.

## Open gates

- Real screenshots in both themes at mobile and tablet and laptop and PC and TV widths
- Phone retest by Hriduan as final visual check
- Real coverage and prices and contact details and tracking source
- Live sister site URLs
- Custom domain later only on Hriduan order
