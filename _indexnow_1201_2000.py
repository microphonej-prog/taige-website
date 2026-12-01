# -*- coding: utf-8 -*-
"""向 IndexNow 提交本轮 12 个新 URL。"""
import json
import urllib.request
import urllib.error

KEY = "IMPLQzV8ZJL3XT7alCYPLLhxLidYNlkc"
SLUGS = ["laminated-paper-bag-adhesive-recyclability.html", "oxo-degradable-garment-bag-ban-eu.html"]
PREFIX = ["", "en/", "fr/", "es/", "ja/", "ko/"]
urls = ["https://taigetag.com/%sblog/%s" % (p, s) for s in SLUGS for p in PREFIX]

body = json.dumps({
    "host": "taigetag.com",
    "key": KEY,
    "keyLocation": "https://taigetag.com/%s.txt" % KEY,
    "urlList": urls,
}).encode("utf-8")

req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(req, timeout=60) as r:
        print("IndexNow HTTP", r.status, "| urls:", len(urls))
except urllib.error.HTTPError as e:
    print("IndexNow HTTP", e.code, e.read()[:200])
