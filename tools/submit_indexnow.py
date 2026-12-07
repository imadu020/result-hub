#!/usr/bin/env python3
"""Submit all Result Hub sitemap URLs to IndexNow. Run ONLY after the
site is live and the key file is reachable at the site root."""
import re, urllib.request, json
BASE = "https://result-hub.pages.dev"
KEY = "2c38b49a67062f89217a16a55bf56f98"
sm = urllib.request.urlopen(BASE + "/sitemap.xml", timeout=30).read().decode()
urls = re.findall(r"<loc>(.*?)</loc>", sm)
payload = {"host": "result-hub.pages.dev", "key": KEY,
           "keyLocation": f"{BASE}/{KEY}.txt", "urlList": urls}
req = urllib.request.Request("https://api.indexnow.org/indexnow",
                             data=json.dumps(payload).encode(),
                             headers={"Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=30) as r:
    print("IndexNow:", r.status, f"({len(urls)} URLs)")
