# -*- coding: utf-8 -*-
"""线上验证：抓 12 个新 URL，打印状态码/字节数/title/noindex/hreflang。"""
import re
import subprocess
import time

PRE = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]
SLUGS = ["carbon-footprint-hang-tag-label.html", "recycled-ribbon-rpet-vs-paper-guide.html"]
OUT = "F:/hermes/cache/scratch/verify_page.html"

for s in SLUGS:
    for p in PRE:
        u = "https://taigetag.com/%s%s?t=%d" % (p, s, time.time_ns())
        r = subprocess.run(["curl", "-s", "-o", OUT, "-w", "%{http_code}", "--compressed", "-L", u],
                           capture_output=True, text=True)
        code = r.stdout.strip()
        try:
            html = open(OUT, encoding="utf-8", errors="ignore").read()
            size = len(html.encode("utf-8"))
        except Exception:
            html, size = "", 0
        m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S)
        title = m.group(1).strip()[:80] if m else "NONE"
        print("%s %-4s %6dB noindex=%d hreflang=%d | %s" % (
            code, p, size, html.count("noindex"), len(re.findall(r'hreflang="', html)), title))
