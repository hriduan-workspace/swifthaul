#!/usr/bin/env python3
"""Build the SwiftHaul website plan PDF locally. Standard library plus Pillow for the concept image."""
from pathlib import Path
import textwrap

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parent / "deliverables" / "SwiftHaul-Website-Plan-rebuild-2027-01-01.pdf"
CONCEPT = ROOT.parent / "ui-concepts-2026-12-31" / "media-generation-create-one-wide-presentation-i-0-fc4ef316-bd5a-4eb4-992b-3facc0a13681.webp"
W, H = 595, 842

SECTIONS = [
    ("1. Purpose and audience", [
        "SwiftHaul is the planned transport and distribution company in the Omor Consortium design.",
        "The website explains planned movement services for farms and supershops and restaurants and boutiques and other businesses in Bangladesh.",
        "The first audience is a business owner checking whether a route can be served. The second audience is a shipment customer checking status from a real record. The third audience is a sister company team planning supply movement.",
        "Weakness first: the company is in planning design. Live coverage and prices and fleet size and launch date and contact details are Not stated. The website must not sound live before proof exists.",
    ]),
    ("2. Structure and pages", [
        "Home route: / matching the approved Highway Command concept with monumental hero and highway scene and route status card and eight service cards and honest planning strip.",
        "Concept navigation routes: /services/ and /fleet/ and /tracking/ and /warehousing/ and /routes/ and /pricing/ and /support/ plus /about/ and /contact/. Each page carries Not stated fields for facts that still need confirmation.",
        "Routes page: /routes/ with an illustrative planning diagram. City names show corridors to test. They do not prove live service.",
        "Tracking route: /tracking/ with a local panel that sends nothing and invents no status. Live tracking is Not stated.",
        "About route: /about/ with purpose and planning status and network role and working principles.",
        "Pricing page holds the local quote checklist. Contact page lists phone and email and office and support hours as Not stated.",
        "Unknown routes use a custom 404 page with a home route and a services route. The 404 file is never linked in navigation.",
    ]),
    ("3. Highway Command UI system", [
        "Dark mode uses black graphite with amber and cyan. Light mode uses warm ivory with graphite and amber.",
        "Both themes carry identical content and identical module order. Theme choice persists in the browser. System preference is respected on first visit.",
        "Typography is monumental in the hero and plain in body copy. Cards use one radius system. Route lines use amber and cyan. Focus rings stay visible in both themes.",
        "Responsive rules cover mobile and tablet and laptop and PC and TV widths. Tap targets are at least 44 pixels. Main actions are at least 48 pixels. Reduced motion is respected.",
        "The approved concept image follows this section. Concept mock numbers and phone and domain were not copied into the website because they are not verified facts.",
    ]),
    ("4. Content and truth rules", [
        "No invented claims. No invented prices. No invented dates. No invented people. No invented testimonials. No invented statistics. No invented legal status.",
        "Coverage and timing and price claims appear only after confirmation. Unknown fields read Not stated.",
        "Tracking shows real data only. A typed reference stays in the browser at this checkpoint. No status is generated.",
        "Planning estimates must be labelled as planning estimates wherever they appear later.",
        "Public copy was checked for the comma rule and the religious event ban. No secrets belong in the public repository or ZIP or PDF.",
    ]),
    ("5. Features at this checkpoint", [
        "Shared header with clean route navigation and theme toggle and quote action.",
        "Service grid with eight planned services and honest status notes.",
        "Coverage panel with illustrative corridors and a confirmation checklist.",
        "Tracking panel with an honest not live message.",
        "Quote checklist that builds a local summary and sends nothing.",
        "Shared network footer with company names and roles. Live sister links wait for approval and verification.",
        "Skip link and breadcrumbs and unique page titles and descriptions and structured data and sitemap and robots file.",
    ]),
    ("6. Interlinks and business structure", [
        "Planned delivery flows connect Fawzia Agro and DailyBasket and Saffron Dine and Prianta Boutique through SwiftHaul.",
        "Omor Consortium is the parent hub in the current design. The shared footer names the hub and the sister companies with their roles.",
        "Live URLs are Not stated at this checkpoint. Placeholder links do not ship. Links are added after each sister website is approved and verified.",
        "SwiftHaul does not link directly to the independent Foundation. Foundation connection routes through Omor Consortium under the current structure.",
    ]),
    ("7. GitHub Pages with custom domain skipped", [
        "Repository target from the brief is swifthaul under hriduan-workspace. Memory recorded on 31 December 2026 says the repository was created Public with README after the rate limit reset. Live repository state must still be verified before any push step.",
        "Hriduan ordered custom domain skipped for now and authorised push and GitHub Pages verification for this rebuild update only.",
        "One central configuration in config/site.json holds base_url. Canonical tags and Open Graph URLs and sitemap and robots and structured data generate from that single value. Internal links stay clean and relative. The share button uses the live page address at runtime. Later change is exactly one place: set base_url to the custom domain address, then rebuild and test and redeploy.",
        "Push to main carries the static site. Pages serves the main branch root. Relative links keep every route working under the project subpath.",
        "Live verification covers title and canonical and sitemap and robots and key routes and theme parity and mobile layout and interlinks. Rollback is a revert commit plus redeploy plus live verification.",
    ]),
    ("8. Testing evidence", [
        "Local build produced six clean routes plus a custom 404 page.",
        "Automated checks passed with zero failures. Checks covered route existence and clean canonicals and internal link resolution and unique titles and one main heading per page and skip links and theme toggle presence and network footer presence.",
        "Truth checks confirmed that concept mock statistics and phone and domain do not appear as claims. Not stated appears across the site wherever a fact is unknown.",
        "Contrast checks passed for light text and light muted text and light accent and light cyan and dark text and dark muted text and dark amber and dark cyan and text on amber. Every checked pair reached at least 4.5 to 1.",
        "HTTP smoke checks returned 200 for every route and for CSS and sitemap and robots. An unknown route returned 404 from the local server. GitHub Pages will serve the custom 404 page after deployment.",
        "Site files excluding tools and tests and docs measured 59512 bytes at this checkpoint. Budget limit in the test is 250000 bytes.",
        "Screenshot pass attempted on 1 January 2027 across the earlier routes and two themes and five widths. Result was 0 of 60 captured because the only local Chrome binary refuses headless startup under its WebGL domain policy. The guard was not bypassed and no mock render is presented as a screenshot. The harness and report live in the repository for a run where a headless browser is allowed.",
        "Layout audit fixes from that attempt: navigation collapses at 900 pixels and below for tablet header fit. The mobile header no longer wraps the quote action to a tall second row. The network footer stacks at 480 pixels and below. Tests pass with zero failures after the fixes.",
        "Still open: real screenshots in both themes at mobile and tablet and laptop and PC and TV widths plus phone retest as the final visual check.",
    ]),
    ("9. Roadmap", [
        "Rebuild: Highway Command site rebuilt from scratch on 1 January 2027 to match the approved concept structure and navigation and modules.",
        "Checkpoint two: Hriduan review of design and copy and page order. Apply corrections locally and rebuild and retest.",
        "Next: confirm sister site URLs and real coverage and prices and contact details. Replace Not stated fields only with verified facts.",
        "Checkpoint four: confirm real coverage and prices and contact details and tracking data source. Replace Not stated fields only with verified facts.",
        "Live gate: verify the Pages address and every route and both themes before reporting live.",
    ]),
    ("10. Risks", [
        "Publishing mock concept numbers would create false trust. Mitigation: truth checks block those strings in tests.",
        "A planning diagram could be read as live coverage. Mitigation: every diagram is labelled as planning and not live.",
        "A quote form could imply live booking. Mitigation: the checklist sends nothing and contact details read Not stated.",
        "Sister links could point to unapproved sites. Mitigation: names and roles only until live URLs are verified.",
        "Project subpath links can break when written as root absolute paths. Mitigation: relative links everywhere with absolute canonicals on the Pages host.",
        "Repository state can change after the brief record. Mitigation: verify live repository state before any push step.",
    ]),
    ("11. Launch checklist", [
        "Hriduan approval recorded for this website update.",
        "Repository existence and visibility and README state verified live.",
        "Custom domain skipped for now by Hriduan order.",
        "Absolute sitemap and social URLs written on the GitHub Pages host.",
        "Real coverage and prices and contact details confirmed or kept as Not stated.",
        "Tracking data source confirmed or tracking kept as not live.",
        "Sister site live URLs verified before footer links are added.",
        "Screenshot pass completed in both themes at five width classes.",
        "Full test suite passes after the final local build.",
        "ZIP refreshed with no secrets inside.",
        "Push to main only after every item above is settled.",
        "Live verification passed before any live report.",
    ]),
    ("12. Acceptance sign-off", [
        "Design: Highway Command. Dark and light parity required.",
        "Routes: home and services and coverage and tracking and about and contact with clean trailing slash URLs.",
        "Truth state: coverage Not stated. Prices Not stated. Fleet Not stated. Launch date Not stated. Contact details Not stated. Custom domain skipped for now.",
        "Approval recorded: Hriduan authorised this rebuild push and Pages verification on 1 January 2027 for this update only.",
        "Sign-off: rebuild authorised by Hriduan on 1 January 2027.",
        "Next gate: live verification of every route in both themes.",
    ]),
]

def esc(s):
    return s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")

class Pdf:
    def __init__(self):
        self.pages = []  # list of content stream bytes
        self.images = {}  # name -> (w,h,jpeg bytes)
    def add_image(self, name, path):
        from PIL import Image
        import io
        im = Image.open(path).convert("RGB")
        im.thumbnail((1400, 900))
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=82)
        self.images[name] = (im.width, im.height, buf.getvalue())
        return im.width, im.height
    def build(self, out):
        objects = []
        def obj(data):
            objects.append(data); return len(objects)
        # placeholders: 1 catalog, 2 pages, 3 font, 4 bold font
        objects = [b"", b"", b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
                   b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>"]
        image_ids = {}
        for name, (w, h, data) in self.images.items():
            image_ids[name] = obj(f"<< /Type /XObject /Subtype /Image /Width {w} /Height {h} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length {len(data)} >>\nstream\n".encode() + data + b"\nendstream")
        page_ids = []
        for content in self.pages:
            cid = obj(f"<< /Length {len(content)} >>\nstream\n".encode() + content + b"\nendstream")
            xobj = ""
            if image_ids:
                xobj = "/XObject << " + " ".join(f"/{n} {i} 0 R" for n, i in image_ids.items()) + " >>"
            pid = obj(f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {W} {H}] /Contents {cid} 0 R /Resources << /Font << /F1 3 0 R /F2 4 0 R >> {xobj} >> >>".encode())
            page_ids.append(pid)
        objects[0] = b"<< /Type /Catalog /Pages 2 0 R >>"
        objects[1] = ("<< /Type /Pages /Kids [" + " ".join(f"{i} 0 R" for i in page_ids) + f"] /Count {len(page_ids)} >>").encode()
        data = bytearray(b"%PDF-1.4\n")
        offsets = []
        for i, body in enumerate(objects, 1):
            offsets.append(len(data))
            data += f"{i} 0 obj\n".encode() + body + b"\nendobj\n"
        xref = len(data)
        data += f"xref\n0 {len(objects)+1}\n0000000000 65535 f \n".encode()
        for off in offsets:
            data += f"{off:010d} 00000 n \n".encode()
        data += f"trailer\n<< /Size {len(objects)+1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(bytes(data))

def main():
    pdf = Pdf()
    iw, ih = pdf.add_image("Concept", CONCEPT)
    lines = []  # (kind, text)
    lines.append(("cover_title", "SwiftHaul"))
    lines.append(("cover_sub", "Website plan and local checkpoint"))
    lines.append(("cover_meta", "Highway Command rebuild. 1 January 2027."))
    lines.append(("cover_meta", "Custom domain skipped for now. GitHub Pages route used."))
    lines.append(("cover_meta", "Rebuild push authorised by Hriduan on 1 January 2027 for this update only."))
    lines.append(("image", "Approved Highway Command concept. Mock numbers in the image are not verified facts and were not copied into the website."))
    for title, paras in SECTIONS:
        lines.append(("h", title))
        for p in paras:
            lines.append(("p", p))
    # paginate
    page = []
    y = H - 64
    page_no = 1
    def flush():
        nonlocal page, y, page_no
        footer = f"BT /F1 8 Tf 0.35 0.38 0.42 rg 48 34 Td (SwiftHaul website plan. Local checkpoint. Page {page_no}) Tj ET\n"
        pdf.pages.append(("".join(page) + footer).encode())
        page = []; y = H - 64; page_no += 1
    def need(height):
        if y - height < 64:
            flush()
    for kind, text in lines:
        if kind == "cover_title":
            need(90); page.append(f"0.96 0.65 0.07 rg 48 {y-8} 64 6 re f\nBT /F2 52 Tf 0.09 0.10 0.12 rg 48 {y-58} Td ({esc(text)}) Tj ET\n"); y -= 92
        elif kind == "cover_sub":
            need(34); page.append(f"BT /F2 22 Tf 0.09 0.10 0.12 rg 48 {y-22} Td ({esc(text)}) Tj ET\n"); y -= 40
        elif kind == "cover_meta":
            need(22); page.append(f"BT /F1 12 Tf 0.30 0.33 0.38 rg 48 {y-14} Td ({esc(text)}) Tj ET\n"); y -= 24
        elif kind == "image":
            disp_w = W - 96; disp_h = disp_w * ih / iw
            need(disp_h + 44)
            page.append(f"q {disp_w:.0f} 0 0 {disp_h:.0f} 48 {y-disp_h:.0f} cm /Concept Do Q\n")
            y -= disp_h + 10
            for wl in textwrap.wrap(text, 96):
                page.append(f"BT /F1 9 Tf 0.30 0.33 0.38 rg 48 {y-10} Td ({esc(wl)}) Tj ET\n"); y -= 13
            y -= 14
        elif kind == "h":
            need(52); y -= 14
            page.append(f"0.96 0.65 0.07 rg 48 {y-4} 42 4 re f\nBT /F2 17 Tf 0.09 0.10 0.12 rg 48 {y-28} Td ({esc(text)}) Tj ET\n"); y -= 44
        else:
            wrapped = textwrap.wrap(text, 96)
            need(len(wrapped) * 15 + 8)
            for wl in wrapped:
                page.append(f"BT /F1 10.5 Tf 0.16 0.18 0.21 rg 48 {y-12} Td ({esc(wl)}) Tj ET\n"); y -= 15
            y -= 8
    if page:
        flush()
    pdf.build(OUT)
    print("Wrote", OUT, OUT.stat().st_size, "bytes", len(pdf.pages), "pages")

if __name__ == "__main__":
    main()
