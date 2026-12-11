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

## Footer Sponsored link swap — 11 Dec 2026 (owner decision)

Imad decided: swap the pre-existing hardcoded footer "Sponsored" link
(foreign key `0110bf49…`, earning under another key) to Result Hub's own
Smartlink (placement 32792884, key `0ea3f7f35358126b13ede44aab41ec8c`,
invoke https://araplhn.org/4/0ea3f7f35358126b13ede44aab41ec8c).
`build.py foot()` href replaced, label/presentation unchanged; Wave D
static test updated to assert the own key. Rebuilt (121 pages): own key
in all 121 built HTML files, foreign key in zero. Wave D static + jsdom
ALL PASSED.
