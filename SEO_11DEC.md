# Result Hub — SEO / Query Pass, 11 December 2026

Live: https://result-hub.pages.dev · Colour #EEFF41 / white canvas
unchanged · Ads byte-untouched (`assets/js/ads.js` sha256 identical
before/after; footer own-Smartlink "Sponsored" now on 126/126 pages;
no Popunder/Social Bar added, one Native max as settled).
Agent-claimed, awaiting Imad's verdict. Rank #1 is the aim, never promised.

## Deep review first (this pass)

- Recomputed from data: **28 boards, 73 notifications** (27 boards;
  BISE Sahiwal honestly empty; 34 dated / 39 "date not shown"),
  **120 papers** (FBISE 100 model papers, Gujranwala 11, Faisalabad 4,
  Rawalpindi 3, Lahore 2) + 4 unsourced slots shown empty,
  **12 original study PDFs** — all 12 re-opened (pdfinfo/pdftotext,
  2 pages each, printed titles match page labels).
- **YOUR OWN RESULT — official links:** all **176 unique official URLs**
  re-checked live 11 Dec (GET, browser UA, retries on timeouts):
  **58 × 200, 110 × 403 (WAF/bot block to datacenter IPs, mostly FBISE),
  8 × unreachable from this egress** (Bahawalpur 2, BIEK Karachi 2,
  DI Khan 2, Hyderabad 2), **0 dead (no 404)**. Nothing was "fixed" on a
  guess. Owner-browser (Pakistan IP) spot-check still owed for the 118
  WAF/unreachable URLs — they were verified on the official sites 7 Dec.
- **Defect found:** 3 FBISE paper source URLs contained literal spaces
  in hrefs — now percent-encoded (`%20`) at build time; a regression
  test asserts no external href contains a space.
- Pre-pass SEO state was already strong (titles ≤60, descriptions
  140–160 decoded, canonical/OG/schema/sitemap exact, 0 broken internal
  links). The gaps were query intent and findability, not tags:
  competitors (ilm.com.pk, result.pk, resultonline.pk, pakera.pk and
  the current result-guide sites) win on "how to check result by roll
  number / date sheet / roll number slip" intent, per-board result
  landing wording, and scannable indexes — plus invented "expected"
  dates, which we refuse. Ideas adopted, clutter and invention refused.
- GSC/Bing query data: **PARKED** — no Search Console query pull was
  possible in this lane (websites-account login not available here);
  query choices below come from competitor/search-result evidence and
  the site's own inventory, stated honestly. Verification meta tags
  for Google/Bing were already present and are untouched.

## What shipped

- **New Guides section (5 real pages, 121 → 126 pages):** `/guides/`
  hub + how to check your board result by roll number, how to find
  your board date sheet, roll number slip guide (get it / lost / wrong),
  past papers vs model papers. Routing-only throughout: no result
  hosted, no board date or SMS code stated, no guess-paper promotion.
  Each guide: query-led title/H1, steps, red-flag list, FAQ + Article/
  FAQPage/Breadcrumb schema, links into boards/notifications/papers/
  study. Linked from nav, homepage guides band, board pages and the
  notifications index.
- **Board pages query-led:** titles now "{Board} Result, Date Sheet &
  Notices | Result Hub", descriptions name result-checking via the
  official link, H2 "Check your {board} result on the official site"
  with guide links. No result is promised or hosted.
- **Findability (stranger test):** notifications index (73 cards) gains
  instant search + type filter with counts (Date Sheet 14, Result
  Announcement 14, Registration 23, …); past-papers index (120 rows)
  gains instant search by board/class/subject with synonyms
  (maths→math, matric→SSC, inter→HSSC) and per-board counts. Filters
  are device-only, multi-term AND, with honest empty states.
  Verified in jsdom: "lahore" → 2/73, type Date Sheet → 14/73,
  "fbise maths" → 9/120, nonsense → empty state shown.
- **Internal linking:** visible breadcrumbs on every non-home page
  (schema already existed), notification "more" = same board → same
  type → rest, study "more" = same subject → same level → rest.
- **Head/schema completeness:** robots `index, follow,
  max-image-preview:large`, og:image dimensions/alt + og:locale,
  twitter:image/alt, theme-color #EEFF41, WebSite schema inLanguage +
  publisher, table `scope="col"`, skip-to-content link, nav aria-label.
- **Sitemap/robots:** sitemap regenerated exact — 125 URLs (126 pages
  excl. noindex 404), guides included, lastmod = build date; robots
  unchanged and correct.

## Verification

- Static tests ALL PASSED (incl. new SEO checks: guides built, all
  titles ≤60 / descriptions 140–160 decoded, no spaced hrefs, filters
  present, sitemap 125) · jsdom tests ALL PASSED · `node --check`
  clean · post-build audit: 126 pages, 0 duplicate titles/descriptions,
  0 broken internal links, all JSON-LD parses, 1 H1 per page.
- Local serve: home/guides/notifications/papers/board all 200.
- Mobile: filter inputs 48px/16px (no iOS zoom), breadcrumbs wrap,
  existing ≥44px targets and table scroll wrappers unchanged.
  Rendered-device screenshot pass still owed (no browser in this lane).

## Top 5 how-to queries this pass targets

1. how to check board result by roll number (matric / inter)
2. {board} result — e.g. BISE Lahore result, FBISE result
3. {board} date sheet — how to find the official date sheet
4. roll number slip — how to get it / lost slip
5. past papers vs model papers / FBISE model papers by class & subject

## Deferrals (honest)

- GSC/Bing query data parked (login not in this lane) — re-run this
  pass against real queries once the websites account is available.
- Owner-browser spot-check of 118 WAF/unreachable official URLs.
- Notification harvest refresh (boards publish daily; content verified
  7 Dec, links re-checked 11 Dec) — natural next lane.
- Rendered-device (real phone) visual pass; no screenshot evidence here.
- No new notifications/papers harvested in this SEO lane; counts above
  are recomputed, not padded.
