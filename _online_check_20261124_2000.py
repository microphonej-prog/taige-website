# -*- coding: utf-8 -*-
"""线上验证：12 个新页 200/无 noindex/hreflang=7 + sitemap 含新 URL + 列表页有卡片 + IndexNow 提交。"""
import gzip
import json
import random
import re
import urllib.error
import urllib.request

BASE = "https://taigetag.com/"
SLUGS = ["sustainable-wash-care-labels-guide.html", "linerless-labels-release-liner-waste.html"]
PRE = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]


def get(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Accept-Encoding": "gzip",
        "Cache-Control": "no-cache",
    })
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            raw = gzip.decompress(raw)
        return r.status, raw.decode("utf-8", "ignore")


ok = True
for pre in PRE:
    for slug in SLUGS:
        url = "%s%s%s?cb=%d" % (BASE, pre, slug, random.randint(1000, 99999))
        try:
            st, html = get(url)
            t = re.search(r"<title[^>]*>(.*?)</title>", html, re.S)
            hl = html.count('rel="alternate" hreflang')
            ni = "noindex" in html
            print("%s %-4s %-46s hreflang=%d noindex=%s | %s" % (
                st, pre.split("/")[0] or "zh", slug[:46], hl, ni,
                (t.group(1)[:66] if t else "NO TITLE")))
            if st != 200 or hl != 7 or ni:
                ok = False
        except Exception as e:
            print("FAIL", url, type(e).__name__, e)
            ok = False

print("\n--- sitemap ---")
st, sm = get(BASE + "sitemap.xml?cb=%d" % random.randint(1000, 99999))
locs = re.findall(r"<loc>(.*?)</loc>", sm)
for slug in SLUGS:
    hit = [u for u in locs if slug in u]
    print(slug, "loc 数", len(hit), "| 全站重复", len(locs) - len(set(locs)))
    if len(hit) != 6:
        ok = False

print("\n--- 列表页卡片 ---")
for pre in PRE:
    st, html = get("%s%sindex.html?cb=%d" % (BASE, pre, random.randint(1000, 99999)))
    n = sum(html.count(s) for s in SLUGS)
    print("%-4s index 卡片引用 %d" % (pre.split("/")[0] or "zh", n))
    if n < 2:
        ok = False

print("\n--- IndexNow ---")
KEY = "IMPLQzV8ZJL3XT7alCYPLLhxLidYNlkc"
urls = [BASE + p + s for s in SLUGS for p in PRE]
payload = {"host": "taigetag.com", "key": KEY,
           "keyLocation": BASE + KEY + ".txt", "urlList": urls}
req = urllib.request.Request("https://api.indexnow.org/indexnow",
                             data=json.dumps(payload).encode("utf-8"),
                             headers={"Content-Type": "application/json; charset=utf-8"},
                             method="POST")
try:
    with urllib.request.urlopen(req, timeout=45) as r:
        print("IndexNow HTTP", r.status, "| URLs", len(urls))
except urllib.error.HTTPError as e:
    print("IndexNow HTTP", e.code, e.read()[:300])
except Exception as e:
    print("IndexNow 失败:", type(e).__name__, e)

print("\nRESULT:", "ALL OK" if ok else "HAS FAILURES")
