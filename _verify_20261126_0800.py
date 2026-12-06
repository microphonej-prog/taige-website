# -*- coding: utf-8 -*-
"""线上验收：12 个新 URL 状态码 + title + 卡出现在 6 个列表页 + sitemap 含新 URL。"""
import os
import re
import subprocess

SLUGS = ["germany-verpackg-lucid-garment-packaging-bags.html",
         "pe-coated-vs-water-based-coated-paper-bags.html"]
PRE = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]
OUT = "F:/hermes/cache/scratch/verify_20261126"
os.makedirs(OUT, exist_ok=True)


def fetch(url, n):
    p = "%s/%s" % (OUT, n)
    r = subprocess.run(["curl", "-s", "-m", "40", "-o", p,
                        "-w", "%{http_code}", url], capture_output=True, text=True)
    return r.stdout.strip(), p


print("== 新页面 ==")
bad = 0
for s in SLUGS:
    for pre in PRE:
        url = "https://taigetag.com/%s%s" % (pre, s)
        code, p = fetch(url, (pre + s).replace("/", "_"))
        body = open(p, encoding="utf-8", errors="ignore").read()
        size = len(body.encode("utf-8"))
        t = re.search(r"<title[^>]*>([^<]*)</title>", body)
        ok = code == "200" and t and size > 20000
        bad += 0 if ok else 1
        print("%-3s %7d %-58s %s" % (code, size, (pre + s)[:58], (t.group(1)[:48] if t else "NO TITLE")))

print("\n== 列表页新卡片 ==")
for pre in ["", "en/", "fr/", "es/", "ja/", "ko/"]:
    url = "https://taigetag.com/%sblog/index.html" % pre
    code, p = fetch(url, "idx_" + (pre or "zh").replace("/", "") + ".html")
    body = open(p, encoding="utf-8", errors="ignore").read()
    hits = sum(1 for s in SLUGS if s in body)
    print("%-3s %-22s 两张卡片命中 %d/2" % (code, url, hits))
    bad += 0 if hits == 2 else 1

print("\n== 线上 sitemap ==")
code, p = fetch("https://taigetag.com/sitemap.xml", "sitemap.xml")
sm = open(p, encoding="utf-8", errors="ignore").read()
for s in SLUGS:
    n = len(re.findall(re.escape(s), sm))
    print("%-3s %-58s loc x%d (应为 6)" % (code, s, n))
    bad += 0 if n == 6 else 1

print("\n不符合项:", bad)
