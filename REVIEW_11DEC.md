# Result Hub — Deep Review, 11 December 2026 (masterpiece queue #50)

Live: https://result-hub.pages.dev · Colour #EEFF41 unchanged · Ads
(website 6270532, wired 11 Dec + footer Smartlink own key b561bde)
byte-untouched: `assets/js/ads.js` diff = 0 lines, own Smartlink key in
121/121 pages, no Popunder/Social Bar added.

## Phase 1 — inventory & truth audit

- **28 boards** (every BISE, FBISE, PBTE/SBTE/KPBTE), **73 notifications**
  (27 boards; BISE Sahiwal honestly empty), **120 papers** (FBISE 100 model
  papers, Gujranwala 11, Faisalabad 4, Rawalpindi 3, Lahore 2) + 4
  unsourced slots shown empty with reasons, **12 original study PDFs**,
  121 pages incl. 404, sitemap 120/120 exact, 0 broken internal links.
- **No result data hosted anywhere** — result notices route to official
  board pages only; no roll-number form exists. Notification dates are
  the boards' own (34 dated, 39 honestly "date not shown in the official
  listing"); nothing stale is presented as current. Result-watch strip:
  1 board (PBTE, stated schedule end 1 Jan 2027) — now explicitly
  labelled "not a promised result date".
- **Study PDFs: 12/12 opened** (pdfinfo/pdftotext), 2 pages each, printed
  title matches its page label in every case.

### Official-link check (YOUR OWN RESULT) — exact coverage

176 unique official URLs (28 board homepages + notification sources +
120 paper sources) checked live 11 Dec via curl through the egress proxy:

- **61 confirmed live (200)** — incl. 22/28 board homepages. The one
  apparent 404 (PBTE schedules) was a HEAD-request artifact: GET returns
  200 and the page was fetched live showing the exact notice
  ("Revised Examination Schedule of DIT (2-Year)", 7 Dec 2026 – 1 Jan
  2027) as its top item.
- **109 × 403 (WAF/bot block to datacenter IPs)** — FBISE 104 (incl. its
  100 model-paper PDFs), Rawalpindi 4, Sahiwal 1. FBISE homepage verified
  live by independent fetch (crawled ~1 h before check). No evidence any
  of these links is dead; they were verified on the official sites 7 Dec.
- **6 × unreachable from this proxy (000)** — Bahawalpur 2, DI Khan 2,
  Hyderabad 2. Bahawalpur's domain/notice corroborated by current search
  results (board notice dated 14 Nov 2026); the sites simply do not
  answer datacenter egress.
- **Dead links found: 0. Links changed: 0** (nothing was provably dead,
  so nothing was "fixed" on a guess). Owner-browser spot-check owed for
  the 115 WAF/unreachable URLs — see Deferrals.

### Defects found

1. **SEO titles >60 chars on 116/121 pages** (worst 240); descriptions
   outside 140–160 on 38 pages; notification descriptions hard-cut
   mid-word at 155 chars.
2. Boards-index description was stale (omitted Punjab/Sindh/Federal);
   lede used internal language ("the owner's list"); past-papers lede
   claimed FBISE's "complete official set" — softened to the verifiable
   "100 of its official documents".
3. "Related pages" was an arbitrary next-five rotation (notification →
   unrelated pages); "More latest notifications" ignored the same board.
4. Mobile: nav/button tap targets <44px; card grids overflowed 320px
   viewports; wide tables (past papers, FBISE's 100 rows) pushed pages
   sideways; a 728px leaderboard iframe could overflow phones;
   My-Boards select was 15.7px (iOS zoom).
5. Schema thin: 2-level breadcrumbs, Article without publisher/
   dateModified, no ItemList on boards/study, no board FAQ.
6. Competitors (ilm.com.pk, result.pk, resultonline.pk, pakera.pk) win
   on per-board result/date-sheet landing intent, key-date tables and
   FAQs — and on invented "expected" dates, which we refuse. Adopted
   ideas only: per-board FAQ (routing-only answers), richer schema.

## Phase 2 — six-axis build (this commit)

- **SEO:** every title ≤60 and every description 140–160 (404 excepted,
  noindex); zero duplicate titles/descriptions. Board's full official
  title stays verbatim in the H1 — only `<title>` is fitted (filler
  prefixes stripped, ALL-CAPS cleaned, acronyms preserved). 3-level
  breadcrumbs (Home → Notifications → Board), Article publisher +
  dateModified, ItemList on boards/study indexes, per-board FAQ +
  FAQPage schema (28 boards), sitemap `<lastmod>` added, title/desc
  attribute-escaping fixed.
- **Working:** same-board-first related notifications; same-section
  related pages; stale copy corrected (above); footer now dates both
  checks truthfully ("Notices verified 7 December 2026; official links
  re-checked 11 December 2026").
- **Mobile/interface/animation:** ≥44px targets throughout, 16px
  selects, `minmax(min(300px,100%),1fr)` grids, scrollable table
  wrappers, ad-slot overflow containment (keys/formats untouched),
  subtle hero/checker rise animation (reduced-motion already honoured),
  white canvas + #EEFF41 identity unchanged.
- **Ads:** settled formats/keys byte-untouched; Smartlink still
  genuine-download-only + labelled footer link; no Popunder/Social.

## Verification

- Wave D static tests ALL PASSED · Wave D jsdom ALL PASSED ·
  `node --check` clean on ads.js/myhub.js.
- Post-build audit: 121 pages, 0 titles >60, 0 descriptions out of
  140–160 (excl. 404), 0 duplicates, 0 broken internal links, sitemap
  120/120 exact with lastmod, schema on every page.

## Deferrals (honest)

- **Owner-browser link spot-check:** 115 official URLs (FBISE/Rawalpindi/
  Sahiwal WAF 403s; Bahawalpur/DI Khan/Hyderabad unreachable from
  datacenter egress) could not be individually re-verified from here.
  They were verified 7 Dec and show no evidence of being dead; a check
  from Imad's Chrome (Pakistan IP) is the only conclusive test.
- Notification content itself was not re-read against boards today
  (sources checked for reachability); per-notice "verified" dates remain
  7 December 2026, truthfully.
- Rendered-device (real phone) visual pass owed — mobile fixes are
  CSS-audited, not screenshot-verified.
- No new notifications harvested in this pass (review/build lane);
  boards publish daily, so a harvest refresh is the natural next lane.
