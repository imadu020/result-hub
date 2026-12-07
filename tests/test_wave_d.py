#!/usr/bin/env python3
"""Wave D tests — Result watch strip + build invariants (static, stdlib only).

Run AFTER `python3 build.py`:
    python3 tests/test_wave_d.py

The expected Result watch set is computed here directly from the data
files, independently of build.py's own watch code: a board belongs in the
strip iff one of its notifications' `event` fields (the date stated in the
board's own notice) contains a calendar date in the future; its countdown
date is the earliest such date; the strip is sorted soonest-first.
"""
import datetime
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from data_boards import BOARDS          # noqa: E402
from data_notifications import NOTIFICATIONS  # noqa: E402
from data_papers import PAPERS          # noqa: E402
from data_study import STUDY            # noqa: E402

MONTHS = {name: i + 1 for i, name in enumerate(
    ["January", "February", "March", "April", "May", "June", "July",
     "August", "September", "October", "November", "December"])}
DATE_RE = re.compile(r"(\d{1,2}) (" + "|".join(MONTHS) + r") (\d{4})")

fails = []


def check(name, cond, extra=""):
    print(("PASS " if cond else "FAIL ") + name + ((" — " + extra) if extra and not cond else ""))
    if not cond:
        fails.append(name)


# ------------------------------------------------------------- data counts
check("28 boards", len(BOARDS) == 28, str(len(BOARDS)))
check("73 notifications", len(NOTIFICATIONS) == 73, str(len(NOTIFICATIONS)))
check("120 papers", len(PAPERS) == 120, str(len(PAPERS)))
check("12 study PDFs", len(STUDY) == 12, str(len(STUDY)))

# ------------------------------------------------- expected watch set (data)
today = datetime.date.today()
expected = {}  # board slug -> earliest future date stated in its notices
for n in NOTIFICATIONS:
    for m in DATE_RE.finditer(n["event"] or ""):
        try:
            d = datetime.date(int(m.group(3)), MONTHS[m.group(2)], int(m.group(1)))
        except ValueError:
            continue
        if d > today and (n["board"] not in expected or d < expected[n["board"]]):
            expected[n["board"]] = d
expected_order = sorted(expected.items(), key=lambda kv: kv[1])

# ------------------------------------------------------------- built pages
pages = []
for dirpath, _dirs, files in os.walk(ROOT):
    if "/.git" in dirpath or "/tests" in dirpath:
        continue
    for f in files:
        if f.endswith(".html"):
            pages.append(os.path.join(dirpath, f))
check("121 built pages (incl. 404)", len(pages) == 121, str(len(pages)))

home = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()

# ------------------------------------------------------- strip membership
strip = re.findall(r'data-watch-board="([^"]+)" data-watch-date="([^"]+)"', home)
check("strip contains exactly the boards with a confirmed future date",
      [s for s, _ in strip] == [s for s, _ in expected_order],
      f"built={[s for s, _ in strip]} expected={[s for s, _ in expected_order]}")
check("strip countdown dates equal the earliest future stated dates",
      [d for _, d in strip] == [d.isoformat() for _, d in expected_order],
      f"built={[d for _, d in strip]} expected={[d.isoformat() for _, d in expected_order]}")
dates = [d for _, d in strip]
check("strip sorted soonest-first", dates == sorted(dates), str(dates))
check("one countdown per strip board, nowhere else on the homepage",
      home.count("data-countdown-to") == len(expected),
      f"{home.count('data-countdown-to')} vs {len(expected)}")

# ------------------------------------------- no countdown for dateless boards
for p in pages:
    if os.path.relpath(p, ROOT) == "index.html":
        continue  # the homepage itself
    txt = open(p, encoding="utf-8").read()
    if "data-countdown-to" in txt:
        check(f"no countdown on {os.path.relpath(p, ROOT)}", False)
        break
else:
    check("no countdown on any non-homepage page", True)

# ---------------------------------------------- plain "no date" list is exact
none_block = re.search(r'<ul class="watch-none">(.*?)</ul>', home, re.S)
check("plain no-date list present", none_block is not None)
if none_block:
    items = re.findall(r'<li><a href="/boards/([^"]+)/">[^<]+</a> — no date announced yet</li>',
                       none_block.group(1))
    expected_none = [b["slug"] for b in BOARDS if b["slug"] not in expected]
    check("plain list = every board without a confirmed future date, exact wording",
          items == expected_none,
          f"built={items} expected={expected_none}")
    check("no strip board appears in the plain list",
          not any(s in items for s, _ in strip))

# ------------------------------------------------------- standing invariants
css = open(os.path.join(ROOT, "assets/css/style.css"), encoding="utf-8").read()
check("colour #EEFF41 untouched", "--accent:#EEFF41" in css)
check("routing-only wording on homepage (never hosts or checks a result)",
      "never hosts or checks a result" in home)
check("footer sponsored link intact",
      "https://araplhn.org/4/0110bf495a2c189b9300d76be3d8816a" in home)
check("My Boards progress host present on homepage",
      "data-mb-progress-list" in home)
boards_page = open(os.path.join(ROOT, "boards/index.html"), encoding="utf-8").read()
check("My Boards progress host + rh-data present on boards page",
      "data-mb-progress-list" in boards_page and 'id="rh-data"' in boards_page)
check("paperBoards mapping embedded (120 entries)",
      home.count('"paperBoards"') == 1 and
      len(re.search(r'"paperBoards": \[([^\]]*)\]', home).group(1).split(",")) == 120)

print()
if fails:
    print(f"{len(fails)} FAILURE(S): {fails}")
    sys.exit(1)
print("ALL WAVE D STATIC TESTS PASSED")
