# -*- coding: utf-8 -*-
import json, urllib.request

KEY = "IMPLQzV8ZJL3XT7alCYPLLhxLidYNlkc"
HOST = "taigetag.com"
SLUGS = ["eudr-paper-hang-tags-due-diligence", "eco-friendly-zipper-material-guide"]
PRE = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]
urls = ["https://%s/%s%s.html" % (HOST, p, s) for s in SLUGS for p in PRE]

# 1) 先确认密钥文件在线可读
try:
    r = urllib.request.urlopen("https://%s/%s.txt" % (HOST, KEY), timeout=20)
    print("key file:", r.status, repr(r.read()[:80]))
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
print("submitted urls:", len(urls))
