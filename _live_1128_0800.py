# -*- coding: utf-8 -*-
"""线上验收：12 个新 URL 状态码 + title 抽样 + sitemap 新 URL + 列表页卡片（urllib + gzip）。"""
import gzip
import io
import re
import urllib.request

SLUGS = ["water-soluble-embroidery-backing-eco-guide.html", "bluesign-approved-trims-guide.html"]
PRE = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]


def get(url, cache_bust=False):
    u = (url + ("&cb=1" if "?" in url else "?cb=1")) if cache_bust else url
    req = urllib.request.Request(u, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Accept-Encoding": "gzip",
        "Cache-Control": "no-cache",
    })
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            raw = gzip.GzipFile(fileobj=io.BytesIO(raw)).read()
        return r.status, len(raw), raw.decode("utf-8", "replace")


print("=== 12 个新 URL ===")
for s in SLUGS:
    for pre in PRE:
        try:
            code, size, body = get("https://taigetag.com/%s%s" % (pre, s), cache_bust=True)
            t = re.search(r"<title[^>]*>(.*?)</title>", body, re.S)
            title = (t.group(1) if t else "NO-TITLE")[:58]
            print("  %-3s %7d  %-52s %s" % (code, size, "%s%s" % (pre, s), title))
        except Exception as e:
            print("  ERR %-52s %s" % ("%s%s" % (pre, s), e))

print("=== sitemap 线上 ===")
code, size, sm = get("https://taigetag.com/sitemap.xml", cache_bust=True)
print("  HTTP", code, size, "bytes, loc 总数", len(re.findall(r"<loc>", sm)))
for s in SLUGS:
    for pre in PRE:
        u = "https://taigetag.com/%s%s" % (pre, s)
        print("   ", "OK  " if "<loc>%s</loc>" % u in sm else "MISS", u)

print("=== 列表页卡片 ===")
for pre in PRE:
    try:
        code, size, b = get("https://taigetag.com/%sindex.html" % pre, cache_bust=True)
        n = sum(1 for s in SLUGS if 'href="%s"' % s in b)
        print("  %-3s %-22s 卡片 %d" % (code, pre or "root", n))
    except Exception as e:
        print("  ERR", pre, e)
