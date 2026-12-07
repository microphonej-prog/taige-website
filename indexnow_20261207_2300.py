# -*- coding: utf-8 -*-
"""IndexNow 提交 2026-12-07 23:00 CTR 优化改动的 25 个 URL（5 篇 × 5 语种）。"""
import json
import urllib.request

KEY = "IMPLQzV8ZJL3XT7alCYPLLhxLidYNlkc"
SLUGS = [
    "clothing-label-compliance-india.html",
    "compostable-packaging-certification-guide.html",
    "fusible-interlining-guide.html",
    "garment-trims-inventory-management.html",
    "hang-tag-back-printing-guide.html",
]
PRE = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]
urls = ["https://taigetag.com/%s%s" % (p, s) for s in SLUGS for p in PRE]

payload = {
    "host": "taigetag.com",
    "key": KEY,
    "keyLocation": "https://taigetag.com/%s.txt" % KEY,
    "urlList": urls,
}
req = urllib.request.Request(
    "https://api.indexnow.org/indexnow",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json; charset=utf-8"},
    method="POST",
)
try:
    with urllib.request.urlopen(req, timeout=45) as r:
        print("IndexNow HTTP", r.status, "| URLs", len(urls))
except urllib.error.HTTPError as e:
    print("IndexNow HTTP", e.code, e.read()[:300])
