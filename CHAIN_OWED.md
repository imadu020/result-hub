# Result Hub — registration chain steps OWED (as of 7 Dec 2026)

Repo is complete locally at ~/workspace/result-hub. The site is NOT live
yet. Remaining steps, in fleet order, all needing the owner's signed-in
Chrome (or a push from an environment with GitHub access):

1. **GitHub repo** — create `imadu020/result-hub` (private, like siblings)
   and push `main`. (PAT cannot create repos; create in browser.)
2. **Cloudflare Pages** — legacy flow ("Import an existing Git
   repository"), project name `result-hub`, production branch `main`,
   framework None, build command EMPTY, output `/`.
   → Confirms the live URL is https://result-hub.pages.dev (BASE in
   build.py). If the project name differs, update BASE + rebuild.
3. **GSC** — add property for the live URL (account verification meta
   already in every page head), submit sitemap.xml.
4. **Bing Webmaster** — add + verify (msvalidate meta already in head),
   submit sitemap.xml.
5. **GA4** — create a property in account "Imad's Websites" (417567704),
   add the gtag snippet to build.py head() with the new Measurement ID,
   rebuild.
6. **Adsterra** — register the site (adult OFF), create Native +
   300×250 + 728×90 + Smartlink (NO popunder, NO social bar), record
   placement IDs + invoke keys in ~/workspace/sites-growth/
   ADSTERRA_CODES_2DEC.md, wire keys into assets/js/ads.js
   (page-top = 728×90, page-bottom = 300×250 + Native; Smartlink =
   the labelled footer "Sponsored" link, already in build.py foot()).
   Per the owner's 7 Dec order, ads stay as the empty slot structure
   until traffic arrives — wiring happens on his word.
7. **IndexNow** — key file `2c38b49a67062f89217a16a55bf56f98.txt` is at
   the repo root; once live, submit all sitemap URLs to
   api.indexnow.org with that key.
8. **WebMint hub card** — add Result Hub card (#48) to
   https://webmintpk.pages.dev and bump the service worker version.
9. **Fleet directory** — sibling sites add Result Hub to their
   "All our websites" directory on their next rebuild pass.

## Wave 4 ads track (7 Dec 2026) — keys owed, itemised

Ads wiring state: `assets/js/ads.js` is present and loads on every page.
ALL slot codes are empty strings — this site has NO Adsterra
registration and NO real keys yet, and none were invented. Empty slots
remove themselves, so nothing shows until real codes are wired.
Slot structure now in place:

- `page-top` (every page, below the header) — owed unit: **728×90**.
- `page-bottom` (every page, above the footer) — owed units:
  **300×250 + Native**.
- `in-content` (Wave 4, in-flow, labelled "Advertisement" when
  filled, never styled as board content) — homepage after the
  boards-directory intro, every board page after its notifications
  list, past-papers page after the paper tables — owed unit:
  **300×250 or Native** (one code reused across the three positions
  is fine).

Owed, in order: (1) register `result-hub.pages.dev` on Adsterra
(adult OFF); (2) create the units above + a **Smartlink**; (3) record
placement IDs + invoke keys in `~/workspace/sites-growth/
ADSTERRA_CODES_2DEC.md`; (4) paste the real codes into the three
`ADS_CONFIG.slots` entries in `assets/js/ads.js` and rebuild.
NO popunder, NO social bar — ever, for this site.

**Download-click pattern — NOT wired (owed-with-keys).** The site has
genuine downloads (12 original study PDFs; past papers open on the
boards' official sites). The one-Smartlink-open-per-session
download-click pattern must be wired in the SAME pass that the real
Smartlink URL lands — there is no Smartlink URL for this site in the
repo today, so no download handler was added. (The labelled
"Sponsored" footer link in `build.py foot()` predates Wave 4 and is a
separate, already-existing footer element — it is not a download
handler and was left untouched.)
