# -*- coding: utf-8 -*-
"""线上验证：12 个新 URL 状态码、title、canonical、noindex；sitemap 含新 URL。"""
import os
import re
import subprocess

SLUGS = ["garment-label-adhesive-types-guide.html", "label-printer-printhead-maintenance-guide.html"]
PRE = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]
TMP = "F:/hermes/cache/scratch/oc"
os.makedirs(TMP, exist_ok=True)


def fetch(url, name):
    f = os.path.join(TMP, name)
    if os.path.exists(f):
        os.remove(f)
    p = subprocess.run(["curl", "-s", "--compressed", "-o", f, "-w", "%{http_code}", url],
                       capture_output=True, text=True)
    code = p.stdout.strip()
    if not os.path.exists(f):
        return code + " (" + p.stderr.strip()[:60] + ")", ""
    return code, open(f, encoding="utf-8", errors="ignore").read()


print("== 新页面状态 ==")
i = 0
for s in SLUGS:
    for p in PRE:
        i += 1
        url = "https://taigetag.com/%s%s" % (p, s)
        code, html = fetch(url, "p%d.html" % i)
        title = re.search(r"<title[^>]*>(.*?)</title>", html, re.S)
        canon = re.search(r'rel="canonical" href="([^"]+)"', html)
        print("  %s  %-56s %s" % (code, p + s, (title.group(1)[:44] if title else "NO TITLE")))
        if canon:
            print("       canonical %s  noindex=%s  %d bytes" % (
                "OK" if canon.group(1) == url else "MISMATCH " + canon.group(1),
                "noindex" in html, len(html.encode("utf-8"))))

print("== sitemap ==")
code, sm = fetch("https://taigetag.com/sitemap.xml", "sitemap.xml")
print("  sitemap HTTP", code)
for s in SLUGS:
    print("  %s 命中 %d" % (s, sm.count(s)))
print("  lastmod 2026-11-23 条数:", sm.count("<lastmod>2026-11-23</lastmod>"))
print("  总 <url>:", sm.count("<url>"))
