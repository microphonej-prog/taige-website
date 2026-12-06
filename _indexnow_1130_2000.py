# -*- coding: utf-8 -*-
import json
import urllib.request

KEY = "IMPLQzV8ZJL3XT7alCYPLLhxLidYNlkc"
HOST = "taigetag.com"
urls = []
for pre in ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]:
    for slug in ["cbam-metal-trims-carbon-data", "hang-tag-weight-reduction"]:
        urls.append("https://%s/%s%s.html" % (HOST, pre, slug))

body = json.dumps({"host": HOST, "key": KEY,
                   "keyLocation": "https://%s/%s.txt" % (HOST, KEY),
                   "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(req, timeout=60) as r:
        print("IndexNow HTTP", r.status, "urls:", len(urls))
except urllib.error.HTTPError as e:
    print("IndexNow HTTP", e.code, e.read()[:300])
