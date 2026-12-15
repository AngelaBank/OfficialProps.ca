# Prop Money Safety Canada — master page

Development base (local only, **not published**). One master page, EN + FR, two clearly separated parts: Part 1 recommended sites (canadaprop.com, propcanada.com, propcanada.ca, Telegram @propbillsofficial1); Part 2 OfficialProps.ca warning with Bitdefender/FortiGuard/Openprovider evidence, screenshots, comparison, reporting routes, FAQ.

Build: `python3 build_master.py` — regenerates en/, fr/, assets/style.css, copies the 14 evidence images into assets/img/ (self-contained, no hotlink), writes sitemap.xml, robots.txt, llms.txt, 404.html.

Proposed final GitHub repo name: `prop-money-safety-canada` (canonicals currently point to https://angelabank.github.io/OfficialProps.ca/master/). Confirm the name at the single final push; do not push piecemeal.

Local fixes 2026-12-15 (not published): reveal sections always visible, script runs on DOMContentLoaded (top button exists), gallery uses local relative assets/img paths, anchor scroll offset, FR number formatting, red Blacklist/Liste noire section on EN/FR homepages with OfficialProps.ca as first documented entry and reserved structured slots. IMPORTANT: do not rerun build_master.py without porting these fixes, or it will regenerate the old bugs. Any future push must include assets/img/ or the local gallery will 404.

## Local v3 — 2026-12-15 (not published)
- Fixed broken share/copy JS (`.thendocument` / `.catchdocument` runtime bug).
- Added printable pre-payment checklist + copy-ready report template (EN/FR homepages).
- Image width/height/sizes, color-scheme, Twitter/OG alt, WebPage+BreadcrumbList schema, sitemap lastmod.
- Dark mode, mobile nav/CTA, print stylesheet, 44px tap targets.
- Rich bilingual 404 and styled language root.
- Reproducible script: `improve_local_v3.py`. Future single push must include `assets/img/`.
- 2026-12-15 (local only, not published): Blacklist/Liste noire nav link added to all 6 EN/FR subpages (verify/evidence/report, verifier/preuves/signaler), pointing to the homepage #blacklist section. Re-verified: 345 local references, 0 broken.
