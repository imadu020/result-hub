# Adsterra wiring — 11 Dec 2026

Adsterra website **6270532** (result-hub.pages.dev, Approved). Keys wired
into `assets/js/ads.js` `ADS_CONFIG` (full keys in
`~/workspace/adsterra-inventory/`, captured 11 Dec 2026):

- `page-top` → Banner 728×90, placement 32792886, bauval.org
- `in-content` → Banner 300×250, placement 32792885, bauval.org
- `page-bottom` → Banner 300×250, placement 32792885, bauval.org
- `page-bottom` → Native Banner, placement 32792883, bauval.org
- Smartlink, placement 32792884 → `ADS_CONFIG.smartlink`, genuine-download
  hook only: clicks on the site's own study PDFs (`/assets/study/*.pdf`,
  12 original PDFs) open it once per session in a new tab; the download is
  never blocked. External official-board/result links are NOT hooked —
  results are routed, never hosted, and no content or links changed.

NO Popunder, NO Social Bar (fleet rule). Site rebuilt with
`python3 build.py` (121 pages); the rebuild changed no pages — only
`assets/js/ads.js` differs.

Note: `build.py foot()` carries a pre-existing hardcoded footer
"Sponsored" link with a different key (not this site's Smartlink, not
auto-rendered from `ADS_CONFIG`). Left byte-untouched per instructions
(a Wave D test asserts it intact); flagged for the owner to decide.

Tests: Wave D static ALL PASSED · Wave D jsdom ALL PASSED ·
`node --check assets/js/ads.js` clean.
