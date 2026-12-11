#!/usr/bin/env python3
"""Result Hub — official board notifications, past papers & study material
for all boards in Pakistan. Static build, fleet pattern.
Colour: hard acid yellow #EEFF41 on pure white, black ink text (the
'highlighter' identity — no other fleet site uses this colour).
Checked 7 December 2026.

HONESTY RULES (owner's concept):
- We NEVER host or announce a result. Result notices route to the
  official board site only.
- A notification exists here only if it was seen on the board's
  official site; its title, dates and facts are the board's own.
- Past papers come only from official board sources. Unsourced slots
  are shown empty, never filled with fabricated files.
- Study material is original, written in-house."""
import json, os, re, sys
import html as _htmlmod

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data_boards import BOARDS
from data_notifications import NOTIFICATIONS
from data_papers import PAPERS, UNSOURCED
from data_study import STUDY

BASE = "https://result-hub.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "7 December 2026"
DISCLAIMER = ("Result Hub collects official board notifications and study material in one place. "
              "It is not a board and does not issue, host or announce results — every result, "
              "date sheet and schedule is confirmed on the board's official website, which is "
              "always linked on the page.")

BOARD = {b["slug"]: b for b in BOARDS}
# Latest-first ordering: by the date printed on the board's listing; a
# notice whose listing prints no date is ordered by the date it was
# verified live on the official site (its `checked` date, ISO below) —
# it was the board's current notice on that day.
SEEN_ISO = "2026-12-07"
NOTIFS = sorted(NOTIFICATIONS, key=lambda n: n["announced_iso"] or SEEN_ISO, reverse=True)

NAV = [("Notifications", "/notifications/"), ("Boards", "/boards/"), ("Past Papers", "/past-papers/"),
       ("Study Material", "/study-material/"), ("About", "/about/")]


# ------------------------------------------------------------ SEO fitting
# Titles must fit <=60 chars and descriptions 140-160 (11 Dec deep review:
# 116/121 titles and 38 descriptions were out of range). The board's full
# official title stays verbatim in the H1; only the <title> is fitted.
_ACRONYMS = {"SSC", "HSSC", "HSC", "BISE", "FBISE", "DIT", "DAE", "OMR",
             "PBA", "AJK", "KP", "BIEK", "BSEK", "SBTE", "PBTE", "KPBTE",
             "BBISE", "ICT", "ALP", "SOS", "IUASM", "II", "IX", "SSC-I",
             "SSC-II", "HSSC-I", "HSSC-II", "HSCII", "PR"}
_FILLER_PREFIX = re.compile(
    r"^(press release|press note no\.?\s*\S+|notification|important "
    r"(announcement|circular)|official notification)\s*(regarding|[-–—:])?\s*",
    re.I)


def _clean_title(t):
    t = _FILLER_PREFIX.sub("", t.strip())
    out = []
    for w in t.split():
        core = re.sub(r"[^A-Za-z/-]", "", w)
        if core in _ACRONYMS:
            out.append(w)
        elif re.fullmatch(r"\d+(ST|ND|RD|TH)", w):
            out.append(w.lower())
        elif "-" in w and w.upper() == w and len(w) > 3:
            out.append("-".join(p if p in _ACRONYMS else p.capitalize()
                                for p in w.split("-")))
        elif w.isupper() and len(w) > 2:
            out.append(w.capitalize())
        else:
            out.append(w)
    return " ".join(out)


def _trunc(s, limit):
    if len(s) <= limit:
        return s
    return s[:limit - 1].rsplit(" ", 1)[0].rstrip(" —-|,:;") + "…"


def fit_title(base):
    cand = base + " | Result Hub"
    if len(cand) <= 60:
        return cand
    if len(base) <= 60:
        return base
    return _trunc(base, 47) + " | Result Hub"


def fit_desc(text, suffix=" Official source linked — confirm it on the "
                           "board's official website."):
    text = " ".join(text.split())
    if len(text) > 160:
        return _trunc(text, 160)
    if len(text) < 140:
        need = 140 - len(text)
        add = suffix if need >= 55 else (
            " Confirm it on the board's official website." if need >= 24
            else " Official source linked.")
        text = text.rstrip(".") + "." + add
    if len(text) > 160:
        return _trunc(text, 160)
    return text


def head(title, desc, path, ld_extra="", noindex=False):
    title = _htmlmod.escape(title, quote=True)
    desc = _htmlmod.escape(desc, quote=True)
    url = BASE + path
    ld = ('{"@context":"https://schema.org","@type":"WebSite","name":"Result Hub","url":"' + BASE + '/"}')
    robots = '<meta name="robots" content="noindex, follow">' if noindex else ''
    canon = '' if noindex else f'<link rel="canonical" href="{url}">'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}{canon}
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<meta name="msvalidate.01" content="1E87C6B7FD19545AFC1FB12AB9DDC39A">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Result Hub">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="/favicon-16.png" sizes="16x16" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
<script type="application/ld+json">{ld}</script>
{ld_extra}
</head>
<body>
<header class="site-head">
  <div class="head-in">
    <a class="brand" href="/"><span class="mark"><svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><rect width="64" height="64" rx="13" fill="#EEFF41"/><rect x="13" y="13" width="38" height="9" rx="4.5" fill="#0B0B0B"/><rect x="13" y="27" width="29" height="9" rx="4.5" fill="#0B0B0B"/><path d="M14 46 L24 55 L51 32" fill="none" stroke="#0B0B0B" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg></span><span>Result<em>Hub</em></span></a>
    <nav>{''.join(f'<a href="{h}">{t}</a>' for t, h in NAV)}</nav>
  </div>
</header>
<main>
<div class="ad-slot leader-slot" data-slot="page-top"></div>
"""


SISTERS = [
    ("ScholarPath", "S", "#1B7A43", "https://web.scholarpath.workers.dev", "Scholarships for Pakistani students — deadlines, eligibility and guides"),
    ("Meritwala", "M", "#0D47A1", "https://meritwala.pages.dev", "MDCAT merit calculator"),
    ("GradeHisab", "G", "#7B1FA2", "https://gradehisab.pages.dev", "GPA & CGPA calculator"),
]


def sisters():
    cards = "".join(
        f'<a class="sister-card" style="--sc:{c}" href="{u}">'
        f'<span class="sister-mark">{m}</span><span class="sister-body"><strong>{n}</strong>'
        f'<span>{d}</span></span><span class="sister-go">Open →</span></a>'
        for n, m, c, u, d in SISTERS)
    return f"""<section class="sisters">
  <h2>Related sites</h2>
  <div class="sister-grid">{cards}</div>
</section>
"""


# ------------------------------------------------------------ fleet directory
# Copied from the fleet directory (FLEET_DIRECTORY_SPEC, 5 Dec 2026) as on
# sibling sites, plus CanIPackIt (which a sibling's own directory excludes).
DIRECTORY = [('Study & Scholarships',
  [('ScholarPath', 'https://web.scholarpath.workers.dev', 'Scholarships for Pakistani students'),
   ('Scholarship Deadline Wire',
    'https://scholarship-deadline-wire.pages.dev',
    'Verified scholarship deadlines, dated'),
   ('Meritwala', 'https://meritwala.pages.dev', 'MDCAT merit calculator'),
   ('GradeHisab', 'https://gradehisab.pages.dev', 'GPA & CGPA calculator'),
   ('Typing Test Hub', 'https://typingtesthub.pages.dev', 'Typing speed test & courses'),
   ('FundsProof', 'https://fundsproof.pages.dev', 'Proof-of-funds calculator for visas')]),
 ('Travel & Visas',
  [('ETA Atlas', 'https://eta-atlas.pages.dev', 'ETA, ESTA & ETIAS checker'),
   ('Arrival Atlas', 'https://arrival-atlas.pages.dev', 'Digital arrival forms guide'),
   ('Travel Rules Wire', 'https://travel-rules-wire.pages.dev', 'Travel rules, dated changes'),
   ('Descent Atlas', 'https://citizenship-atlas.pages.dev', 'Citizenship by descent checker'),
   ('Work-Abroad Finder', 'https://work-abroad-finder.pages.dev', 'Work abroad by passport & age'),
   ('UAE Fines Hub', 'https://uae-fines-hub.pages.dev', 'UAE fines & overstay costs'),
   ('Gulf Settlement Wire',
    'https://gulf-settlement-wire.pages.dev',
    'Gulf gratuity & settlement rights'),
   ('PaperChain', 'https://paperchain.pages.dev', 'Apostille & attestation chain builder'),
   ('Family Rights Atlas',
    'https://family-rights-atlas.pages.dev',
    'Spouse & dependant rights abroad'),
   ('CertRoute', 'https://certroute.pages.dev', 'Vaccine certificate checker'),
   ('CanIPackIt', 'https://canipackit.pages.dev', 'Can I pack this food? Border checker')]),
 ('Creator Tools',
  [('CreatorFlow', 'https://creatorsflow-ai.pages.dev', 'Free tools for YouTubers'),
   ('SubtitleFlow', 'https://subtitleflow-ai.pages.dev', 'Subtitle tools & converters'),
   ('Creator Money Wire', 'https://creator-money-wire.pages.dev', 'YouTube pay & policy news'),
   ('YT Earnings', 'https://yt-earnings.pages.dev', 'YouTube money calculator'),
   ('PriceMyDeal', 'https://pricemydeal.pages.dev', 'Brand-deal price calculator'),
   ('CutMint', 'https://cutmint.pages.dev', 'Auto video editor in your browser'),
   ('SoundMint', 'https://soundmint-b7t.pages.dev', 'Beat maker & voice studio'),
   ('ToonMint', 'https://toonmint.pages.dev', 'Cartoon & animation maker'),
   ('PhotoMint', 'https://photomint.pages.dev', 'Photo editor & ID photos'),
   ('GuestMint', 'https://guestmint.pages.dev', 'Record podcast guests remotely'),
   ('ClipMint', 'https://clipmint-580.pages.dev', 'Shorts clipping & captions service')]),
 ('Money & Pakistan Tools',
  [('PakCalc', 'https://pakcalc.pages.dev', 'Pakistan income tax calculator'),
   ('BijliHisab', 'https://bijlihisab.pages.dev', 'Electricity bill calculator'),
   ('PhoneHisab', 'https://phonehisab.pages.dev', 'Mobile PTA tax calculator')]),
 ('Everyday Tools',
  [('Data File Workbench', 'https://datafileworkbench.pages.dev', 'Convert & clean data files'),
   ('PDF Tools Hub', 'https://pdftoolshub.pages.dev', 'PDF tools in your browser'),
   ('Image Tools Hub', 'https://imagetoolshub-38j.pages.dev', 'Image tools in your browser'),
   ('Text Tools Hub', 'https://texttoolshub.pages.dev', 'Word counter & text tools'),
   ('DraftMint', 'https://draftmint.pages.dev', 'Writing tools & word finder'),
   ('Datemint', 'https://datemint.pages.dev', 'Age & date calculators'),
   ('Qraftly', 'https://qraftly.pages.dev', 'QR code maker'),
   ('PehchanPhoto', 'https://pehchanphoto.pages.dev', 'ID photo maker')]),
 ('Fun & Entertainment',
  [('Playpocket', 'https://playpocket.pages.dev', '200 free browser games'),
   ('Dreamland', 'https://dreamlandhd.pages.dev', 'Free legal movies & anime'),
   ('Dreamland Audio', 'https://dreamland-audio.pages.dev', 'Free audiobooks read aloud'),
   ('AniMint', 'https://animint.pages.dev', 'Anime charts, seasons & manga'),
   ('Anime Watch-Order Wire',
    'https://anime-watch-order-wire.pages.dev',
    'Anime watch orders & filler skips'),
   ('Whirlpop', 'https://whirlpop.pages.dev', 'Spin wheel & name picker'),
   ('PartyMint', 'https://partymint.pages.dev', 'Multiplayer party games on phones')]),
 ('Hub', [('WebMint', 'https://webmintpk.pages.dev', 'All our sites in one hub')])]


def directory():
    def esc(s):
        return s.replace("&", "&amp;")
    groups = ""
    for gname, entries in DIRECTORY:
        links = "".join(
            f'<li><a href="{u}"><strong>{esc(n)}</strong> — {esc(l)}</a></li>'
            for n, u, l in entries)
        groups += f'<div class="fleet-group"><h3>{esc(gname)}</h3><ul>{links}</ul></div>'
    return ('<section class="fleet-dir" id="all-our-websites">\n'
            '  <h2>All our websites</h2>\n'
            '  <p class="small">Every free tool and guide in the WebMint fleet — one family, no sign-ups.</p>\n'
            f'  <div class="fleet-grid">{groups}</div>\n'
            '</section>\n')


def foot():
    return f"""<div class="ad-slot" data-slot="page-bottom"></div>
</main>
{sisters()}
<footer class="site-foot">
  <div class="foot-in">
  <p><strong>Result Hub</strong> — every board, every notice, from the official source. Notices verified {CHECKED}; official links re-checked 11 December 2026.</p>
  <p class="small">{DISCLAIMER}</p>
  <p class="small"><a href="/about/">About</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a> · <a href="https://araplhn.org/4/0ea3f7f35358126b13ede44aab41ec8c" target="_blank" rel="sponsored noopener">Sponsored</a></p>
  </div>
</footer>
<script src="/assets/js/ads.js" defer></script>
<script src="/assets/js/myhub.js" defer></script>
</body>
</html>
"""


def breadcrumb_ld(title, path, trail=None):
    label = title.split(" — ")[0].split(" | ")[0].split(": ")[-1]
    items = [{"@type": "ListItem", "position": 1, "name": "Result Hub",
              "item": BASE + "/"}]
    for name, href in (trail or []):
        items.append({"@type": "ListItem", "position": len(items) + 1,
                      "name": name, "item": BASE + href})
    items.append({"@type": "ListItem", "position": len(items) + 1,
                  "name": label, "item": BASE + path})
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": items}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>'


def page(title, desc, path, body, ld_extra="", trail=None):
    if path != "/":
        ld_extra = ld_extra + breadcrumb_ld(title, path, trail)
    return head(title, desc, path, ld_extra) + body + (directory() if path == "/" else "") + foot()


def notif_card(n):
    b = BOARD[n["board"]]
    date = n["announced"] if n["announced"] else "Date not shown in the official listing"
    return (f'<a class="card" href="/notifications/{n["slug"]}/">'
            f'<span><span class="tag">{n["type"]}</span><span class="tag plain">{n["level"]}</span></span>'
            f'<span class="card-title">{b["name"]}: {n["title"]}</span>'
            f'<span class="card-ex">{n["summary"][:150]}…</span>'
            f'<span class="card-go">Announced: {date} · Official source linked →</span></a>')


def board_card(b):
    count = sum(1 for n in NOTIFICATIONS if n["board"] == b["slug"])
    papers = sum(1 for p in PAPERS if p["board"] == b["slug"])
    bits = []
    if count:
        bits.append(f'{count} verified notification{"s" if count != 1 else ""}')
    if papers:
        bits.append(f'{papers} past paper{"s" if papers != 1 else ""}')
    ex = " · ".join(bits) if bits else "Official link verified — notifications are added as the board publishes them."
    return (f'<div class="card board-card">'
            f'<a class="card-main" href="/boards/{b["slug"]}/">'
            f'<span class="card-title">{b["name"]}</span>'
            f'<span class="card-ex">{ex}</span>'
            f'<span class="card-go">Board page →</span></a>'
            f'<button type="button" class="save-btn" data-save-board="{b["slug"]}" '
            f'data-board-name="{_htmlmod.escape(b["name"], quote=True)}" aria-pressed="false">☆ Save to My Boards</button></div>')



def paper_link(p):
    if p["file"]:
        return f'<a href="/assets/papers/{p["file"]}">Download PDF</a>'
    return f'<a href="{p["source"]}" target="_blank" rel="noopener">Read on the official site</a>'


# ------------------------------------------------------------ Wave 4: My Hub
# Device-only saved state (localStorage, assets/js/myhub.js): "My Boards"
# (favourite boards + exam/session) and a personal download checklist.
# Nothing is sent anywhere and no account exists — the panels say so.
def _attr(s):
    return _htmlmod.escape(str(s), quote=True)


def add_btn(item_id, label, href, kind):
    return (f'<button type="button" class="add-btn" data-add-item="{_attr(item_id)}" '
            f'data-item-label="{_attr(label)}" data-item-href="{_attr(href)}" '
            f'data-item-kind="{_attr(kind)}" aria-pressed="false">＋ Add to my download list</button>')


MYBOARDS_PANEL = """<section class="myhub-panel" data-myboards>
  <span class="eyebrow">Your hub</span>
  <h2 style="margin-top:0">My Boards</h2>
  <p class="small">Your saved boards, exam and session — stored <strong>only in this browser</strong> (device-only: no account, and nothing is sent to us). Saving a board never changes where results live: they are checked on each board's official site. Under each saved board, one progress line is built only from what this browser itself tracks: the papers you added and ticked in your download list, and the notification pages you have opened.</p>
  <div class="mb-list" data-mb-list></div>
  <div data-mb-progress-list></div>
  <div class="mb-prefs">
    <label>My exam
      <select data-mb-exam>
        <option value="">Not set</option>
        <option value="SSC">SSC (Matric)</option>
        <option value="HSSC">HSSC (Intermediate)</option>
        <option value="Technical">Technical (DAE / DIT)</option>
      </select></label>
    <label>Session
      <select data-mb-session>
        <option value="">Not set</option>
        <option value="1st Annual">1st Annual</option>
        <option value="2nd Annual">2nd Annual</option>
        <option value="Supplementary">Supplementary</option>
      </select></label>
  </div>
</section>
"""

CHECKLIST_PANEL = """<section class="myhub-panel" data-checklist>
  <span class="eyebrow">Download checklist</span>
  <h2 style="margin-top:0">My download list</h2>
  <p class="small">A personal checklist saved <strong>only in this browser</strong> — add papers and study PDFs as you browse, then tick each one off as you download it. Study PDFs download from this site; past papers open on the board's official site, where they are hosted.</p>
  <ul class="cl-list" data-cl-list></ul>
  <p class="small" data-cl-progress></p>
</section>
"""

FINDER_DATA = {
    "boards": [{"slug": b["slug"], "name": b["name"], "official": b["official"]} for b in BOARDS],
    "notifs": [{"board": n["board"], "type": n["type"], "slug": n["slug"],
                "title": n["title"], "announced": n["announced"]} for n in NOTIFICATIONS],
    "paperCounts": {b["slug"]: sum(1 for p in PAPERS if p["board"] == b["slug"]) for b in BOARDS},
    "paperBoards": [p["board"] for p in PAPERS],
}
FINDER_TYPES = sorted(set(n["type"] for n in NOTIFICATIONS))

# ------------------------------------------------------- Wave D: Result watch
# A board joins the homepage "Result watch" strip ONLY when one of its own
# verified notifications states a date (the `event` field — the date printed
# in the board's notice itself) that is still in the future. The countdown
# runs to the earliest such stated date. No date is ever estimated or
# carried over from last year: a board whose notices state no future date
# appears in the plain list underneath with the words "no date announced
# yet", and never with a countdown.
import datetime as _dt

_MONTH_NAMES = ["January", "February", "March", "April", "May", "June", "July",
                "August", "September", "October", "November", "December"]
_MONTH_NUM = {name: i + 1 for i, name in enumerate(_MONTH_NAMES)}
_EVENT_DATE_RE = re.compile(r"(\d{1,2}) (" + "|".join(_MONTH_NAMES) + r") (\d{4})")


def _stated_dates(text):
    out = []
    for m in _EVENT_DATE_RE.finditer(text or ""):
        try:
            out.append(_dt.date(int(m.group(3)), _MONTH_NUM[m.group(2)], int(m.group(1))))
        except ValueError:
            pass
    return out


def _fmt_date(d):
    return f"{d.day} {_MONTH_NAMES[d.month - 1]} {d.year}"


_TODAY = _dt.date.today()
WATCH = []  # (watch_date, board, notification) — soonest first
for _b in BOARDS:
    _cands = []
    for _n in NOTIFS:
        if _n["board"] != _b["slug"]:
            continue
        for _d in _stated_dates(_n["event"]):
            if _d > _TODAY:
                _cands.append((_d, _n))
    if _cands:
        _cands.sort(key=lambda t: t[0])
        WATCH.append((_cands[0][0], _b, _cands[0][1]))
WATCH.sort(key=lambda t: t[0])
WATCH_SLUGS = {b["slug"] for _, b, _ in WATCH}
WATCH_NONE = [b for b in BOARDS if b["slug"] not in WATCH_SLUGS]


def watch_card(d, b, n):
    return (f'<div class="card watch-card" data-watch-board="{b["slug"]}" data-watch-date="{d.isoformat()}">'
            f'<span><span class="tag">{n["type"]}</span><span class="tag plain">{n["level"]}</span></span>'
            f'<span class="card-title">{b["name"]}: {n["title"]}</span>'
            f'<span class="card-ex">Date stated in the board\'s own notice: “{n["event"]}”</span>'
            f'<span class="card-go"><span class="watch-count" data-countdown-to="{d.isoformat()}" '
            f'data-date-label="{_fmt_date(d)}">Stated date: {_fmt_date(d)}</span></span>'
            f'<span class="card-go"><a href="/notifications/{n["slug"]}/">Read the notice →</a> · '
            f'<a href="{b["official"]}" target="_blank" rel="noopener">Official board site →</a></span></div>')


WATCH_HTML = """<section class="watch" data-result-watch>
  <span class="eyebrow">Result watch</span>
  <h2>Result <span class="hl">watch</span></h2>
  <p class="small">A board appears here only when one of its own published notices states a date — and the countdown runs to exactly that stated date, never to a guess, a rumour or last year's pattern. The stated date is whatever the notice itself dates (an exam schedule, a deadline) — it is <strong>not a promised result date</strong>. When a result is announced, it opens on the board's official site: Result Hub routes you there and never hosts or checks a result.</p>
""" + (('<div class="cards">' + "".join(watch_card(d, b, n) for d, b, n in WATCH) + "</div>") if WATCH else
       '<p>No board\'s verified notices state an upcoming date right now — this strip fills in only when a board publishes one.</p>') + """
  <h3>Every other board</h3>
  <ul class="watch-none">
""" + "".join(f'    <li><a href="/boards/{b["slug"]}/">{b["name"]}</a> — no date announced yet</li>\n' for b in WATCH_NONE) + """  </ul>
</section>
"""

PAGES = {}

# ------------------------------------------------------------------ home
# Homepage rail: the freshest verified notice from each of the nine
# most-recently-active boards — breadth first, so one board's long list
# never fills the whole rail. NOTIFS is already effective-date sorted,
# so the first item seen per board is that board's freshest.
_seen_boards, _rail = set(), []
for _n in NOTIFS:
    if _n["board"] not in _seen_boards:
        _seen_boards.add(_n["board"])
        _rail.append(_n)
latest = _rail[:9]
regions = []
for b in BOARDS:
    if b["region"] not in regions:
        regions.append(b["region"])

FAQ_ITEMS = [
    ("Does Result Hub announce results?",
     "No. Result Hub never hosts or announces a result. When a board announces a result, we link you to the board's official website, where the result is checked with your own roll number. Any site that asks for money to 'show' your result faster is not official."),
    ("Which boards does Result Hub cover?",
     f"The directory lists {len(BOARDS)} boards with verified official links — the BISE boards of Punjab, Sindh, Khyber Pakhtunkhwa, Balochistan and AJK, the Federal Board (FBISE), and the technical boards PBTE, SBTE and KPBTE. A board is listed only after its official website has been verified."),
    ("Where do the past papers come from?",
     "Only from the boards' own official websites. If a board has not published a paper publicly, the slot stays empty and says so — we never fill it with a third-party scan or a made-up file."),
    ("Is the study material free?",
     "Yes. Every study PDF on Result Hub is original material written in-house, free to download, with no sign-up."),
]
FAQ_LD = ('<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ_ITEMS]}) + '</script>')
FAQ_HTML = "<section>\n  <span class=\"eyebrow\">Honest answers</span>\n  <h2>Questions students ask</h2>\n" + "".join(
    f"  <h3>{q}</h3>\n  <p>{a}</p>\n" for q, a in FAQ_ITEMS) + "</section>"

PAGES["index.html"] = page(
    "Result Hub — Pakistan Board Notices, Date Sheets & Papers",
    fit_desc(f"Official notifications from {len(BOARDS)} Pakistan boards — date sheets, result announcements and registration schedules, each linked to the board's official site."),
    "/", f"""
<section class="hero hero-dark">
  <span class="eyebrow on-dark">All Pakistan boards · Official sources only</span>
  <h1>Every board notice, <span class="hl">in one place.</span></h1>
  <p class="lede">Date sheets, result announcements, registration schedules and exam notices from Pakistan's boards — collected from each board's <strong>official website</strong> and linked back to it. Result Hub never hosts a result: when a result is announced, we take you to the board's own page to check it.</p>
  <div class="proof-row">
    <span class="stat"><span class="stat-num">{len(BOARDS)}</span><span class="stat-label">boards covered</span></span>
    <span class="stat"><span class="stat-num">{len(NOTIFS)}</span><span class="stat-label">verified notifications</span></span>
    <span class="stat"><span class="stat-num">{len(PAPERS)}</span><span class="stat-label">papers from official sources</span></span>
    <span class="stat"><span class="stat-num">{len(STUDY)}</span><span class="stat-label">free study PDFs</span></span>
  </div>
  <p class="honest-line"><strong>One honest limit:</strong> results are checked on the official board site — Result Hub routes you there and never hosts or checks a result itself. Free, no sign-up.</p>
  <p><a class="btn on-dark" href="/notifications/">Latest notifications</a> <a class="btn on-dark" href="/boards/">Find your board</a></p>
</section>
<section class="checker" id="rh-finder">
  <span class="eyebrow">Instant finder</span>
  <h2 style="margin-top:0">Find your board — <span class="hl">in under 30 seconds</span></h2>
  <p class="small">Pick your board and what you need: your route appears instantly, with no sign-up and no form to submit. If you are looking for a result, the finder takes you to the board's official website — the only place a result is checked.</p>
  <label>Your board
    <select data-finder-board>
      <option value="">Choose a board…</option>
      {''.join(f'<option value="{b["slug"]}">{b["name"]}</option>' for b in BOARDS)}
    </select></label>
  <label>What do you need?
    <select data-finder-need>
      <option value="">Latest notifications (any type)</option>
      {''.join(f'<option value="{t}">{t}</option>' for t in FINDER_TYPES)}
      <option value="papers">Past papers</option>
      <option value="official">Official website — check a result</option>
    </select></label>
  <div id="rh-finder-result" aria-live="polite"></div>
</section>
<script id="rh-data" type="application/json">{json.dumps(FINDER_DATA).replace('</', '<' + chr(92) + '/')}</script>
{WATCH_HTML}
<section class="band band-tint">
  <span class="eyebrow">Freshest first</span>
  <h2>Latest official notifications</h2>
  <p class="small">The freshest verified notice from each of nine boards — ordered by the date printed on the board's own listing; where a board's listing prints no date, by the date the notice was verified live on the official site ({CHECKED}).</p>
  <div class="cards">
    {''.join(notif_card(n) for n in latest)}
  </div>
  <p><a href="/notifications/">All {len(NOTIFS)} verified notifications →</a></p>
</section>
<section class="band band-white">
  <span class="eyebrow">{len(BOARDS)} boards</span>
  <h2>Boards directory</h2>
  <p>Every board below has a verified official link. A board enters this directory only after its official website has been checked — the directory grows board by board.</p>
  <div class="ad-slot" data-slot="in-content"></div>
  <div class="cards">
    {''.join(board_card(b) for b in BOARDS)}
  </div>
  <p><a href="/boards/">The full boards directory →</a></p>
</section>
{MYBOARDS_PANEL}
<section class="band band-tint">
  <span class="eyebrow">Study resources</span>
  <h2>Past papers &amp; study material</h2>
  <div class="cards">
    <a class="card" href="/past-papers/"><span class="card-title">Past papers library</span><span class="card-ex">{len(PAPERS)} papers and official model papers sourced from board websites so far, organised by board, class and subject. Unsourced slots are shown empty — never filled with made-up files.</span><span class="card-go">Open the library →</span></a>
    <a class="card" href="/study-material/"><span class="card-title">Free study material</span><span class="card-ex">{len(STUDY)} original solved-notes PDFs written in-house — matric maths, physics numericals and English tenses — free to download, no sign-up.</span><span class="card-go">Download study PDFs →</span></a>
  </div>
</section>
<div class="note-box">
  <span class="eyebrow">The method</span>
  <h2 style="margin-top:0">How Result Hub works</h2>
  <p><strong>1.</strong> We read each board's official website. <strong>2.</strong> A notice is listed here only with the board's own title, dates and facts. <strong>3.</strong> Every page links to the official source, where you confirm it — and where results are always checked. If a board has published nothing new, its page says so instead of inventing news.</p>
</div>
{FAQ_HTML}
<section class="closing-band">
  <span class="eyebrow on-dark">Result Hub</span>
  <h2>Every board notice, <span class="hl">in one place.</span></h2>
  <p>Find the notice here, then confirm it where it counts — on your board's official website. Result Hub routes you there and never hosts or checks a result itself.</p>
  <p><a class="btn" href="/boards/">Find your board</a></p>
</section>
""", FAQ_LD)

# ------------------------------------------------------------------ notifications index
items_ld = ('<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "ItemList",
    "itemListElement": [{"@type": "ListItem", "position": i + 1,
                         "url": BASE + f"/notifications/{n['slug']}/",
                         "name": BOARD[n["board"]]["name"] + ": " + n["title"]}
                        for i, n in enumerate(NOTIFS)]}) + '</script>')

PAGES["notifications/index.html"] = page(
    "Board Notifications — Date Sheets & Results | Result Hub",
    fit_desc(f"All {len(NOTIFS)} verified official board notifications: date sheets, result announcements, registration and admission schedules — each linked to the board's official website."),
    "/notifications/", f"""
<section class="hero">
  <span class="kicker">Verified on official board sites · {CHECKED}</span>
  <h1>Board <span class="hl">notifications</span></h1>
  <p class="lede">Every notification below was seen on the board's own official website. Titles and dates are the board's; the link on each page takes you to the official source. Result announcements route you to the board — Result Hub never shows a result itself.</p>
</section>
<section>
  <div class="cards">
    {''.join(notif_card(n) for n in NOTIFS)}
  </div>
</section>
""", items_ld)

# ------------------------------------------------------------------ notification pages
for n in NOTIFS:
    b = BOARD[n["board"]]
    facts = [
        ("Board", b["name"]),
        ("Type", n["type"]),
        ("Class / level", n["level"]),
        ("Announced", n["announced"] if n["announced"] else "Not shown in the official listing — see the source"),
    ]
    if n["event"]:
        facts.append(("Date stated in the notice", n["event"]))
    facts.append(("Verified on the official site", n["checked"]))
    fact_html = "".join(f'<div class="fact"><div class="f-label">{k}</div><div class="f-value">{v}</div></div>' for k, v in facts)
    ld = {"@context": "https://schema.org", "@type": "Article",
          "headline": b["name"] + ": " + n["title"],
          "description": fit_desc(n["summary"]),
          "about": n["type"], "url": BASE + f"/notifications/{n['slug']}/",
          "isBasedOn": n["source"], "dateModified": "2026-12-07",
          "publisher": {"@type": "Organization", "name": "Result Hub",
                        "url": BASE + "/"}}
    if n["announced_iso"]:
        ld["datePublished"] = n["announced_iso"]
    same_board = [m for m in NOTIFS
                  if m["board"] == n["board"] and m["slug"] != n["slug"]]
    others = (same_board + [m for m in NOTIFS
                            if m["board"] != n["board"]])[:3]
    result_extra = " and check the result" if n["type"] == "Result Announcement" else ""
    PAGES[f"notifications/{n['slug']}/index.html"] = page(
        fit_title(f"{b['short']}: {_clean_title(n['title'])}"),
        fit_desc(n["summary"]),
        f"/notifications/{n['slug']}/", f"""
<section class="hero">
  <span class="kicker">{n["type"]} · {b["name"]}</span>
  <h1>{n["title"]}</h1>
  <p class="lede">{n["summary"]}</p>
</section>
<section>
  <div class="fact-grid">{fact_html}</div>
  <div class="official-cta">
    <h2 style="margin-top:0">Confirm it on the official board site</h2>
    <p>Boards update and revise notices. The board's own page is the final word — open it to read the full notice{result_extra}.</p>
    <p><a class="btn" href="{n['source']}" target="_blank" rel="noopener">Open the official source →</a></p>
    <p class="small">Official source: {n['source']}</p>
  </div>
  <p><a href="/boards/{b['slug']}/">More from {b['name']} →</a> · <a href="/notifications/">All notifications →</a></p>
  <h2>More notifications</h2>
  <div class="cards">{''.join(notif_card(m) for m in others)}</div>
</section>
""", '<script type="application/ld+json">' + json.dumps(ld) + '</script>',
        trail=[("Notifications", "/notifications/"),
               (b["name"], f"/boards/{b['slug']}/")])

# ------------------------------------------------------------------ boards index
region_groups = {}
for b in BOARDS:
    region_groups.setdefault(b["region"], []).append(b)
boards_sections = ""
for region, bs in region_groups.items():
    boards_sections += f'<h2>{region}</h2>\n<div class="cards">' + "".join(board_card(b) for b in bs) + "</div>\n"

boards_ld = ('<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "ItemList",
    "itemListElement": [{"@type": "ListItem", "position": i + 1,
                         "url": BASE + f"/boards/{b['slug']}/",
                         "name": b["name"]}
                        for i, b in enumerate(BOARDS)]}) + '</script>')

PAGES["boards/index.html"] = page(
    "Pakistan Boards Directory — Official Sites | Result Hub",
    fit_desc(f"Directory of {len(BOARDS)} Pakistan education boards with verified official website links — every BISE board, FBISE, and the technical boards PBTE, SBTE and KPBTE."),
    "/boards/", f"""
<section class="hero">
  <span class="kicker">Verified official links</span>
  <h1>Boards <span class="hl">directory</span></h1>
  <p class="lede">Every board below links to its real official website — the only place a result, date sheet or schedule is final. A board is listed only after its official site has been verified. All {len(BOARDS)} boards are listed: every BISE board, FBISE, and the three technical boards.</p>
</section>
<section>
{boards_sections}
</section>
<script id="rh-data" type="application/json">{json.dumps(FINDER_DATA).replace('</', '<' + chr(92) + '/')}</script>
{MYBOARDS_PANEL}
""", boards_ld)

# ------------------------------------------------------------------ board pages
for b in BOARDS:
    ns = [n for n in NOTIFS if n["board"] == b["slug"]]
    ps = [p for p in PAPERS if p["board"] == b["slug"]]
    notif_html = ('<div class="cards">' + "".join(notif_card(n) for n in ns) + "</div>") if ns else \
        "<p>No verified notification from this board is listed yet. Boards publish on their own schedule — check the official site below, and this page fills in as notices are verified.</p>"
    if ps:
        rows = "".join(
            f'<tr><td>{p["class"]}</td><td>{p["subject"]}</td><td>{p["year"]} · {p["session"]}</td>'
            f'<td>{paper_link(p)}</td></tr>' for p in ps)
        papers_html = f'<h2>Past papers from the official site</h2><div class="table-wrap"><table class="data"><tr><th>Class</th><th>Subject</th><th>Year</th><th>Paper</th></tr>{rows}</table></div>'
    else:
        papers_html = ('<h2>Past papers</h2><p>No paper from this board has been sourced from its official site yet. '
                       'The <a href="/past-papers/">past papers library</a> shows which slots are open — papers are added only from official sources.</p>')
    _short_name = b["name"].split(" (")[0].split(" — ")[0]
    _host = b["official"].replace("https://", "").replace("http://", "").rstrip("/")
    _board_faq = [
        (f"How do I check my {b['short']} result?",
         f"Results are checked only on the board's official website, {_host}, "
         "with your own roll number. Result Hub never hosts or announces "
         "results — this page routes you to the official site."),
        (f"Where is the {b['short']} date sheet published?",
         "On the board's official website. When a date-sheet notice is "
         "verified there, it is listed on this page with a link to the "
         "official source — never copied from social media."),
        (f"Is Result Hub the official {b['short']} website?",
         f"No. Result Hub is an independent index of official notices. "
         f"The board's own website is {_host}, and it is the final word "
         "on every result, date sheet and schedule."),
    ]
    _board_faq_ld = ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}}
                       for q, a in _board_faq]}) + '</script>')
    _board_faq_html = ("<h2>Questions students ask</h2>" + "".join(
        f"<h3>{q}</h3><p>{a}</p>" for q, a in _board_faq))
    PAGES[f"boards/{b['slug']}/index.html"] = page(
        fit_title(f"{_short_name} — Notices & Official Site"),
        fit_desc(f"{_short_name}: verified notifications, date sheets and "
                 f"registration notices, the official website link, and "
                 f"past papers from the official site."),
        f"/boards/{b['slug']}/", f"""
<section class="hero">
  <span class="kicker">{b["region"]}</span>
  <h1>{b["name"]}</h1>
  <p class="lede">Verified notifications from {b["name"]}, each linked to the board's official website — where results are checked and every schedule is final.</p>
</section>
<section>
  <div class="official-cta">
    <h2 style="margin-top:0">The official website</h2>
    <p>Check results, download date sheets and read notices on the board's own site:</p>
    <p><a class="btn" href="{b['official']}" target="_blank" rel="noopener">{b['official'].replace('https://', '').replace('http://', '').rstrip('/')} →</a></p>
  </div>
  <h2>Verified notifications</h2>
  {notif_html}
  <div class="ad-slot" data-slot="in-content"></div>
  {papers_html}
  {_board_faq_html}
</section>
""", _board_faq_ld, trail=[("Boards", "/boards/")])

# ------------------------------------------------------------------ past papers
if PAPERS:
    by_board = {}
    for p in PAPERS:
        by_board.setdefault(p["board"], []).append(p)
    _paper_idx = {id(p): i for i, p in enumerate(PAPERS)}
    paper_sections = ""
    for slug, ps in by_board.items():
        b = BOARD[slug]
        rows = "".join(
            f'<tr><td>{p["class"]}</td><td>{p["subject"]}</td><td>{p["year"]} · {p["session"]}</td>'
            f'<td>{paper_link(p)}</td>'
            f'<td><a href="{p["source"]}" target="_blank" rel="noopener">Official source</a></td>'
            f'<td>{add_btn("paper-" + str(_paper_idx[id(p)]), b["name"] + ": " + p["class"] + " " + p["subject"] + " (" + str(p["year"]) + ")", p["source"], "Open on official site")}</td></tr>' for p in ps)
        paper_sections += (f'<h2>{b["name"]}</h2><div class="table-wrap"><table class="data">'
                           f'<tr><th>Class</th><th>Subject</th><th>Year</th><th>Paper</th><th>Source</th><th>My list</th></tr>{rows}</table></div>')
else:
    paper_sections = "<p>The first officially sourced papers are being verified now and will appear here with their official source links.</p>"

unsourced_rows = "".join(
    f'<tr><td>{a}</td><td>{bb}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>'
    for a, bb, c, d, e in UNSOURCED)

PAGES["past-papers/index.html"] = page(
    "Past Papers from Official Board Sites | Result Hub",
    fit_desc("Past papers sourced only from official board websites, by board, class, subject and year. Unsourced slots stay empty — no third-party scans, no fabricated files."),
    "/past-papers/", f"""
<section class="hero">
  <span class="kicker">Official sources only</span>
  <h1>Past <span class="hl">papers</span></h1>
  <p class="lede">Papers appear here only when they come from a board's own official website — {len(PAPERS)} verified so far. Two honest notes: FBISE does not keep a year-by-year past-paper archive — it publishes official model question papers and assessment frameworks instead, and 100 of its official documents are listed below, labelled as model papers. BISE Gujranwala is the opposite: it runs a real official past-paper viewer (2021–2025), linked below paper by paper. Every entry names its official source. If a board has not published a paper publicly, its slot below stays empty and says why.</p>
</section>
<section>
{paper_sections}
<div class="ad-slot" data-slot="in-content"></div>
{CHECKLIST_PANEL}
<h2>Open slots — not yet sourced from an official site</h2>
<div class="table-wrap"><table class="data"><tr><th>Board</th><th>Level</th><th>Classes</th><th>Subjects</th><th>Status</th></tr>{unsourced_rows}</table></div>
<div class="note-box"><p><strong>Why so strict?</strong> The internet is full of 'past papers' that are actually guess papers, wrong-year scans or paid-site bait. A smaller library that is 100% official beats a big one you cannot trust in the exam hall.</p></div>
</section>
""")

# ------------------------------------------------------------------ study material
study_cards = "".join(
    f'<a class="card" href="/study-material/{s["slug"]}/">'
    f'<span><span class="tag">{s["subject"]}</span><span class="tag plain">{s["level"]}</span></span>'
    f'<span class="card-title">{s["title"]}</span>'
    f'<span class="card-ex">{s["desc"]}</span>'
    f'<span class="card-go">Free PDF →</span></a>' for s in STUDY)

study_ld = ('<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "ItemList",
    "itemListElement": [{"@type": "ListItem", "position": i + 1,
                         "url": BASE + f"/study-material/{s['slug']}/",
                         "name": s["title"]}
                        for i, s in enumerate(STUDY)]}) + '</script>')

PAGES["study-material/index.html"] = page(
    "Free Study Material — Solved Notes PDFs | Result Hub",
    fit_desc(f"{len(STUDY)} free original study PDFs written in-house: solved matric maths units, physics numericals, chemistry, biology and English grammar — no sign-up."),
    "/study-material/", f"""
<section class="hero">
  <span class="kicker">Original · In-house · Free</span>
  <h1>Study <span class="hl">material</span></h1>
  <p class="lede">Solved notes written by Result Hub — not copied from any textbook or notes site. Every PDF works its examples step by step and ends with practice questions and answers.</p>
</section>
<section>
  <div class="cards">{study_cards}</div>
</section>
{CHECKLIST_PANEL}
""", study_ld)

for s in STUDY:
    others = [t for t in STUDY if t["slug"] != s["slug"]][:3]
    other_cards = "".join(
        f'<a class="card" href="/study-material/{t["slug"]}/"><span class="card-title">{t["title"]}</span>'
        f'<span class="card-ex">{t["desc"][:120]}…</span><span class="card-go">Free PDF →</span></a>' for t in others)
    _study_base = (s["title"].replace(", Solved Notes", "")
                   .replace("Pakistan Studies", "Pak Studies"))
    PAGES[f"study-material/{s['slug']}/index.html"] = page(
        fit_title(_study_base + " — Free PDF"),
        fit_desc(s["desc"],
                 suffix=" Free original PDF from Result Hub — download "
                        "with no sign-up."),
        f"/study-material/{s['slug']}/", f"""
<section class="hero">
  <span class="kicker">{s['subject']} · {s['level']}</span>
  <h1>{s['title']}</h1>
  <p class="lede">{s['desc']}</p>
</section>
<section>
  <div class="official-cta">
    <h2 style="margin-top:0">Download the PDF</h2>
    <p>Original solved notes, written in-house for Result Hub. Free — no sign-up, no watermark games.</p>
    <p><a class="btn" href="/assets/study/{s['file']}">Download PDF →</a></p>
    <p>{add_btn("study-" + s["slug"], s["title"], "/assets/study/" + s["file"], "Download PDF")}</p>
  </div>
  <h2>More study material</h2>
  <div class="cards">{other_cards}</div>
  <p><a href="/past-papers/">Past papers library →</a> · <a href="/notifications/">Latest board notifications →</a></p>
</section>
""", trail=[("Study Material", "/study-material/")])

# ------------------------------------------------------------------ about / privacy / 404
PAGES["about/index.html"] = page(
    "About Result Hub — What It Refuses to Do | Result Hub",
    fit_desc("Result Hub collects official notifications from Pakistan's education boards, past papers from official sources, and original free study material."),
    "/about/", f"""
<section class="hero"><h1>About <span class="hl">Result Hub</span></h1></section>
<section>
<p>Students in Pakistan lose marks and money every year to fake 'result announced' pages, wrong date sheets forwarded on WhatsApp, and notes sites selling copied material. Result Hub is the boring, careful alternative: <strong>official notifications from every board, in one place, each linked to the board's own website.</strong></p>
<h2>What Result Hub does</h2>
<ul class="notes">
<li>Collects date sheets, result announcements, registration and admission schedules from boards' official websites, with the board's own titles and dates.</li>
<li>Publishes past papers only when they come from an official board source.</li>
<li>Writes its own study material — original solved notes, free to download.</li>
</ul>
<h2>What Result Hub refuses to do</h2>
<ul class="notes">
<li><strong>Host or announce a result.</strong> Results live on board websites, checked with your own roll number. Always.</li>
<li><strong>Invent a date.</strong> If a board's listing does not state a date, our page says exactly that.</li>
<li><strong>Fill gaps with copies.</strong> An empty slot labelled 'not yet sourced' is worth more than a fake paper.</li>
</ul>
<p>{DISCLAIMER}</p>
<p class="small">Part of the WebMint fleet of free tools and guides. Notifications checked {CHECKED}.</p>
</section>""")

PAGES["privacy/index.html"] = page(
    "Privacy — No Accounts, No Roll Numbers | Result Hub",
    fit_desc("Result Hub is a static information site: no accounts, no uploads, and we never ask for your roll number. Saved boards stay only in your own browser."),
    "/privacy/", """
<section class="hero"><h1>Privacy</h1></section>
<section>
<p>Result Hub has no accounts and no forms that collect personal information. <strong>We never ask for your roll number, CNIC or any personal detail</strong> — results are checked on the board's official website, not here. This site shows ads served by Adsterra; ad partners may use cookies to show and measure ads.</p>
<p>The “My Boards” saves, the download checklist and the record of which notification pages you have opened are stored <strong>only in your own browser</strong> (localStorage on your device). They are never sent to us or to anyone else, and you can erase them any time by clearing your browser's site data.</p>
</section>""")

PAGES["404.html"] = head("Page not found — Result Hub", "That page is not here.", "/404.html", noindex=True) + """
<section class="hero"><h1>404 — <span class="hl">not on the notice board</span></h1>
<p class="lede">That page does not exist. The notice board does:</p>
<p><a class="btn" href="/notifications/">Latest notifications</a></p></section>""" + foot()


def build():
    _titles = {}
    for _rel, _h in PAGES.items():
        _m = re.search(r"<title>(.*?)</title>", _h)
        _titles[_rel] = _m.group(1) if _m else _rel
    _order = [_r for _r in PAGES if _r not in ("index.html", "404.html")]
    for rel, html in PAGES.items():
        if rel not in ("index.html", "404.html"):
            # Related pages stay inside the same section (notifications
            # link to notifications, boards to boards) instead of the
            # arbitrary next-five-pages rotation this replaced.
            _section = rel.split("/")[0]
            _peers = [r for r in _order if r.split("/")[0] == _section]
            _idx = _peers.index(rel)
            _rot = [r for r in _peers[_idx + 1:] + _peers[:_idx] if r != rel]
            _picks = (_rot + [r for r in _order if r not in _peers])[:5]
            _links = "".join(
                f'<li><a href="/{_pp.replace("index.html", "")}">{_titles[_pp].split(" — ")[0].split(" | ")[0]}</a></li>'
                for _pp in _picks)
            _block = f'<section><h2>Related pages</h2><ul class="notes">{_links}</ul></section>\n'
            html = html.replace('<div class="ad-slot" data-slot="page-bottom"></div>',
                                _block + '<div class="ad-slot" data-slot="page-bottom"></div>', 1)
        path = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
    urls = [BASE + ("/" if rel == "index.html" else "/" + rel.replace("index.html", "")) for rel in PAGES if rel != "404.html"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    # lastmod = build date: every page's content genuinely changes on a
    # rebuild (titles, related links, watch strip), so this stays honest.
    sm += [f"<url><loc>{u}</loc><lastmod>{_TODAY.isoformat()}</lastmod></url>"
           for u in sorted(urls)]
    sm.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm) + "\n")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    with open(os.path.join(ROOT, "site.webmanifest"), "w", encoding="utf-8") as f:
        json.dump({"name": "Result Hub", "short_name": "Result Hub",
                   "start_url": "/", "display": "standalone",
                   "background_color": "#ffffff", "theme_color": "#101418",
                   "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                             {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, f, indent=1)
    print(f"Result Hub built: {len(PAGES)} pages (incl. 404) · {len(BOARDS)} boards · "
          f"{len(NOTIFICATIONS)} notifications · {len(PAPERS)} papers · {len(STUDY)} study PDFs")


if __name__ == "__main__":
    build()
