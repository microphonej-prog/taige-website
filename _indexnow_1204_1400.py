# -*- coding: utf-8 -*-
"""2026-12-04 14:00 IndexNow 提交 12 个新 URL + blog 列表页"""
import json
import urllib.request

KEY = "IMPLQzV8ZJL3XT7alCYPLLhxLidYNlkc"
URLS = []
for slug in ["eu-microplastics-restriction-glitter-hang-tags", "recycled-hang-tag-brightness-oba"]:
    for pre in ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]:
        URLS.append("https://taigetag.com/%s%s.html" % (pre, slug))

payload = {
    "host": "taigetag.com",
    "key": KEY,
    "keyLocation": "https://taigetag.com/%s.txt" % KEY,
    "urlList": URLS,
}
req = urllib.request.Request(
    "https://api.indexnow.org/indexnow",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json; charset=utf-8"},
    method="POST",
)
try:
    with urllib.request.urlopen(req, timeout=40) as r:
        print("IndexNow HTTP", r.status, "urls:", len(URLS))
except Exception as e:
    print("IndexNow failed:", e)
