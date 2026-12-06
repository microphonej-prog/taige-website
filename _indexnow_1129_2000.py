# -*- coding: utf-8 -*-
import json, urllib.request

KEY = "IMPLQzV8ZJL3XT7alCYPLLhxLidYNlkc"
HOST = "taigetag.com"
SLUGS = ["hang-tag-supplier-carbon-data-scope2", "sustainable-trims-green-premium-breakdown"]
urls = []
for s in SLUGS:
    urls.append("https://%s/blog/%s.html" % (HOST, s))
    for l in ["en", "fr", "es", "ja", "ko"]:
        urls.append("https://%s/%s/blog/%s.html" % (HOST, l, s))
for l in ["", "en", "fr", "es", "ja", "ko"]:
    urls.append("https://%s/%sblog/index.html" % (HOST, (l + "/") if l else ""))

body = json.dumps({"host": HOST, "key": KEY,
                   "keyLocation": "https://%s/%s.txt" % (HOST, KEY),
                   "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
try:
    r = urllib.request.urlopen(req, timeout=30)
    print("IndexNow HTTP", r.status, "| 提交 URL 数:", len(urls))
except urllib.error.HTTPError as e:
    print("IndexNow HTTP", e.code, e.read()[:200])
