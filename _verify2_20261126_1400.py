# -*- coding: utf-8 -*-
"""线上验证（带重试）：抓 12 个新 URL，打印状态码/字节数/title/noindex/hreflang。"""
import re
import subprocess
import time

PRE = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]
SLUGS = ["carbon-footprint-hang-tag-label.html", "recycled-ribbon-rpet-vs-paper-guide.html"]
OUT = "F:/hermes/cache/scratch/verify_page2.html"

for s in SLUGS:
    for p in PRE:
        u = "https://taigetag.com/%s%s?t=%d" % (p, s, time.time_ns())
        code, err = "", ""
        for attempt in range(3):
            r = subprocess.run(["curl", "-sS", "-o", OUT, "-w", "%{http_code}",
                                "--compressed", "--max-time", "40", u],
                               capture_output=True, text=True)
            code = (r.stdout or "").strip()
            err = (r.stderr or "").strip()[:60]
            if code == "200":
                break
            time.sleep(2)
        try:
            html = open(OUT, encoding="utf-8", errors="ignore").read()
            size = len(html.encode("utf-8"))
        except Exception:
            html, size = "", 0
        m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S)
        title = m.group(1).strip()[:60] if m else "NONE"
        print("%s %-10s %7dB noindex=%d hreflang=%d | %s %s" % (
            code or "ERR", p, size, html.count("noindex"), len(re.findall(r'hreflang="', html)),
            title, err))
