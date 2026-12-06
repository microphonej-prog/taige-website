# -*- coding: utf-8 -*-
"""线上验证：12 个新 URL 状态码、title、canonical、noindex；sitemap 含新 URL。"""
import re
import subprocess
import tempfile
import os

SLUGS = ["garment-label-adhesive-types-guide.html", "label-printer-printhead-maintenance-guide.html"]
PRE = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]
TMP = tempfile.mkdtemp()

print("== 新页面状态 ==")
for s in SLUGS:
    for p in PRE:
        url = "https://taigetag.com/%s%s" % (p, s)
        f = os.path.join(TMP, "p.html")
        code = subprocess.run(["curl", "-s", "--compressed", "-o", f, "-w", "%{http_code}", url],
                              capture_output=True, text=True).stdout.strip()
        html = open(f, encoding="utf-8", errors="ignore").read()
        title = re.search(r"<title[^>]*>(.*?)</title>", html, re.S)
        canon = re.search(r'rel="canonical" href="([^"]+)"', html)
        print("  %s  %-55s title=%s" % (code, p + s, (title.group(1)[:46] if title else "NONE")))
        print("      canonical=%s  noindex=%s  bytes=%d" % (
            canon.group(1) if canon else "NONE", "noindex" in html, len(html.encode("utf-8"))))

print("== sitemap ==")
f = os.path.join(TMP, "sitemap.xml")
subprocess.run(["curl", "-s", "--compressed", "-o", f, "https://taigetag.com/sitemap.xml"], check=False)
sm = open(f, encoding="utf-8", errors="ignore").read()
for s in SLUGS:
    print("  %s 命中 %d 次" % (s, sm.count(s)))
print("  2026-11-23 lastmod 条数:", sm.count("<lastmod>2026-11-23</lastmod>"))
print("  总 <url>:", sm.count("<url>"))
