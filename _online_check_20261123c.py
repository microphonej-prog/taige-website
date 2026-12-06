# -*- coding: utf-8 -*-
"""线上验证：12 个新 URL 状态码、title、canonical、noindex；sitemap 含新 URL。"""
import gzip
import re
import urllib.request

SLUGS = ["garment-label-adhesive-types-guide.html", "label-printer-printhead-maintenance-guide.html"]
PRE = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]


def fetch(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Accept-Encoding": "gzip",
        "Cache-Control": "no-cache",
    })
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            raw = r.read()
            if r.headers.get("Content-Encoding") == "gzip":
                raw = gzip.decompress(raw)
            return r.status, raw.decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return "%s:%s" % (type(e).__name__, e), ""


print("== 新页面状态 ==")
for s in SLUGS:
    for p in PRE:
        url = "https://taigetag.com/%s%s" % (p, s)
        code, html = fetch(url)
        title = re.search(r"<title[^>]*>(.*?)</title>", html, re.S)
        canon = re.search(r'rel="canonical" href="([^"]+)"', html)
        print("  %s  %-56s %s" % (code, p + s, (title.group(1)[:44] if title else "NO TITLE")))
        if canon:
            print("       canonical %s  noindex=%s  %d bytes" % (
                "OK" if canon.group(1) == url else "MISMATCH " + canon.group(1),
                "noindex" in html, len(html.encode("utf-8"))))

print("== sitemap ==")
code, sm = fetch("https://taigetag.com/sitemap.xml")
print("  sitemap HTTP", code)
for s in SLUGS:
    print("  %s 命中 %d" % (s, sm.count(s)))
print("  lastmod 2026-11-23 条数:", sm.count("<lastmod>2026-11-23</lastmod>"))
print("  总 <url>:", sm.count("<url>"))
