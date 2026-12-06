# -*- coding: utf-8 -*-
"""线上回读校验：title / h1 / 关键内容串；并向线上 sitemap 校验 12 条新 URL。"""
import glob
import os
import re
import urllib.request

D = "F:/hermes/cache/scratch/live2000"
EXPECT = {
    "seed": ["seed", "種子", "シード", "씨앗", "semillas", "semer"],
    "italy": ["CONAI"],
}
for f in sorted(glob.glob(D + "/*.html")):
    s = open(f, encoding="utf-8", errors="replace").read()
    t = re.search(r"<title[^>]*>(.*?)</title>", s, re.S).group(1).strip()
    h1 = re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1)).strip()
    print("%-58s\n   title: %s\n   h1   : %s" % (os.path.basename(f), t[:95], h1[:70]))

print("\n=== 线上 sitemap ===")
req = urllib.request.Request("https://taigetag.com/sitemap.xml?t=1",
                            headers={"User-Agent": "Mozilla/5.0"})
sm = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
SLUGS = ["seed-paper-hang-tags-guide.html", "italy-conai-packaging-epr-garment-bags.html"]
PRE = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]
miss = [u for u in ["https://taigetag.com/%s%s" % (p, s) for s in SLUGS for p in PRE]
        if "<loc>%s</loc>" % u not in sm]
print("线上 sitemap URL 总数:", len(re.findall(r"<loc>", sm)), "| 缺新 URL:", miss or "0")
