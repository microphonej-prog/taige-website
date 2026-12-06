# -*- coding: utf-8 -*-
"""线上验证（urllib，自动解 gzip）：12 个新 URL 的状态/字节/title/noindex/hreflang。"""
import gzip
import re
import ssl
import time
import urllib.request

PRE = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]
SLUGS = ["carbon-footprint-hang-tag-label.html", "recycled-ribbon-rpet-vs-paper-guide.html"]
CTX = ssl.create_default_context()


def fetch(u):
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0", "Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=40, context=CTX) as r:
        raw = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            raw = gzip.decompress(raw)
        return r.status, raw.decode("utf-8", "ignore")


for s in SLUGS:
    for p in PRE:
        u = "https://taigetag.com/%s%s?t=%d" % (p, s, time.time_ns())
        status, html, err = None, "", ""
        for _ in range(3):
            try:
                status, html = fetch(u)
                break
            except Exception as e:
                err = "%s: %s" % (type(e).__name__, e)
                status, html = None, ""
                time.sleep(2)
        m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S)
        title = m.group(1).strip()[:60] if m else "NONE"
        print("%s %-10s %7dB noindex=%d hreflang=%d | %s %s" % (
            status, p, len(html.encode("utf-8")), html.count("noindex"),
            len(re.findall(r'hreflang="', html)), title, err))
