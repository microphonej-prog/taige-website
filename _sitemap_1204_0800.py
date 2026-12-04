# -*- coding: utf-8 -*-
"""2026-12-04 08:00 sitemap：新增两篇 × 六语（zh/en/fr/es/ja/ko）+ blog 首页 lastmod"""
import re

DATE = "2026-12-04"
SLUGS = ["espr-unsold-stock-destruction-ban-trims", "amazon-climate-pledge-friendly-trims-evidence"]
PRE = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]

path = "sitemap.xml"
with open(path, encoding="utf-8", newline="") as f:
    s = f.read()
before = s

# 1) blog 列表页 lastmod（6 语）
for loc in ["https://taigetag.com/blog/index.html",
            "https://taigetag.com/en/blog/index.html",
            "https://taigetag.com/fr/blog/index.html",
            "https://taigetag.com/es/blog/index.html",
            "https://taigetag.com/ja/blog/index.html",
            "https://taigetag.com/ko/blog/index.html"]:
    pat = re.compile(r'(<loc>%s</loc>\r?\n\s*<lastmod>)[^<]*(</lastmod>)' % re.escape(loc))
    s, n = pat.subn(r'\g<1>%s\g<2>' % DATE, s, count=1)
    print("lastmod %s -> %s (%d)" % (loc, DATE, n))

# 2) 文章 URL（已存在则就地更新，否则追加）
assert "</urlset>" in s
blocks = []
for slug in SLUGS:
    done = 0
    for pre in PRE:
        loc = "https://taigetag.com/%s%s.html" % (pre, slug)
        pat = re.compile(r'(<loc>%s</loc>\r?\n\s*<lastmod>)[^<]*(</lastmod>\r?\n\s*<changefreq>)[^<]*(</changefreq>\r?\n\s*<priority>)[^<]*(</priority>)'
                         % re.escape(loc))
        s, n = pat.subn(r'\g<1>%s\g<2>monthly\g<3>0.7\g<4>' % DATE, s, count=1)
        if n:
            done += 1
        else:
            blocks.append(
                "  <url>\r\n"
                "    <loc>%s</loc>\r\n"
                "    <lastmod>%s</lastmod>\r\n"
                "    <changefreq>monthly</changefreq>\r\n"
                "    <priority>0.7</priority>\r\n"
                "  </url>\r\n" % (loc, DATE))
    print("%s: updated=%d appended=%d" % (slug, done, 6 - done))

s = s.replace("</urlset>", "".join(blocks) + "</urlset>", 1)
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write(s)

# 3) 校验：XML 合法 + 无重复 loc + 新 URL 全部存在
import xml.etree.ElementTree as ET
ET.parse(path)
locs = re.findall(r"<loc>(.*?)</loc>", s)
dups = sorted({u for u in locs if locs.count(u) > 1})
print("total loc:", len(locs), "| duplicates:", len(dups))
print("new blocks appended:", len(blocks))
for slug in SLUGS:
    for pre in PRE:
        u = "https://taigetag.com/%s%s.html" % (pre, slug)
        assert u in locs, u
print("all 12 new URLs present")
