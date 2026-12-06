# -*- coding: utf-8 -*-
"""线上验证：新页 200 + title、sitemap 含新 URL、blog 列表有卡片。"""
import gzip
import random
import re
import urllib.request

BASE = "https://taigetag.com/"
SLUGS = ["garment-trims-category-list-guide.html", "molded-pulp-packaging-apparel-guide.html"]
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
                st, pre.split("/")[0] or "zh", slug[:46], hl, ni, (t.group(1)[:70] if t else "NO TITLE")))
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
    print(slug, "loc 数", len(hit), "| 重复", len(locs) - len(set(locs)))
    if len(hit) != 6:
        ok = False
print("sitemap total", len(locs), "status", st)

print("\n--- blog 列表卡片 ---")
for pre in PRE:
    st, html = get("%s%sindex.html?cb=%d" % (BASE, pre, random.randint(1000, 99999)))
    a = html.count("garment-trims-category-list-guide")
    b = html.count("molded-pulp-packaging-apparel-guide")
    print("%-3s status=%s 卡片=%d/%d" % (pre.split("/")[0] or "zh", st, a, b))
    if st != 200 or a < 1 or b < 1:
        ok = False

print("\n结果:", "全部通过" if ok else "有异常，请复查")
