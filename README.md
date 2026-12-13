# Result Hub


**Live site: [https://result-hub.pages.dev/](https://result-hub.pages.dev/)** — Result Hub — official Pakistan board notifications, date sheets, past papers and free study material. Results are routed to official board sites, never hosted here.
Official board notifications, past papers and free study material for all
boards in Pakistan — built 7 December 2026 to the WebMint fleet pattern.

- **Colour:** hard acid yellow `#EEFF41` on pure white, black ink text
  (the "highlighter" identity; no other fleet site uses this colour).
- **Build:** `python3 build.py` — data lives in `data_boards.py`,
  `data_notifications.py`, `data_papers.py`, `data_study.py`.
- **Study PDFs:** original, written in-house; regenerate with
  `PYTHONPATH=/tmp/pylibs python3 tools/gen_study.py` (fpdf2 + DejaVu fonts).

## Honesty rules (the site's whole point)
- We NEVER host or announce a result. Result notices route to the
  official board site only.
- A notification is listed only if it was seen on the board's official
  site; titles/dates are the board's own, and each page names the date
  it was verified.
- Past papers come only from official board sources; unsourced slots
  are shown empty, never fabricated.
- Study material is original content written for this site.

## Chain steps owed (console work, in the owner's signed-in Chrome)
See `CHAIN_OWED.md` — GitHub repo + Cloudflare Pages deploy, GSC, Bing,
GA property, Adsterra registration + code wiring, IndexNow submission.
