# -*- coding: utf-8 -*-
"""2026-12-04 08:00 IndexNow 提交（2 篇 × 6 语 = 12 条）+ CDN 预热"""
import json
import urllib.request
import urllib.error

KEY = "IMPLQzV8ZJL3XT7alCYPLLhxLidYNlkc"
HOST = "taigetag.com"
SLUGS = ["espr-unsold-stock-destruction-ban-trims", "amazon-climate-pledge-friendly-trims-evidence"]
PRE = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]
urls = ["https://%s/%s%s.html" % (HOST, p, s) for s in SLUGS for p in PRE]

try:
    r = urllib.request.urlopen("https://%s/%s.txt" % (HOST, KEY), timeout=20)
    print("key file:", r.status, repr(r.read()[:60]))
except Exception as e:
    print("key file ERROR:", e)

body = json.dumps({"host": HOST, "key": KEY,
                   "keyLocation": "https://%s/%s.txt" % (HOST, KEY),
                   "urlList": urls}).encode("utf-8")
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
try:
    r = urllib.request.urlopen(req, timeout=40)
    print("IndexNow:", r.status, r.read()[:200])
except urllib.error.HTTPError as e:
    print("IndexNow HTTPError:", e.code, e.read()[:200])

for u in urls:
    try:
        r = urllib.request.urlopen(u + "?warm=1", timeout=30)
        print("warm", r.status, u)
    except Exception as e:
        print("warm ERROR", u, e)
print("submitted urls:", len(urls))
