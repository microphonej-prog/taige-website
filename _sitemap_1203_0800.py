# -*- coding: utf-8 -*-
"""把今天两篇文章的 6 个语种 URL 写入 sitemap.xml，并刷新 blog 列表页 lastmod。幂等。"""
import re

DATE = "2026-12-03"
SLUGS = ["eudr-paper-hang-tags-due-diligence", "eco-friendly-zipper-material-guide"]
PRE = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]
IDX = ["blog/index.html", "en/blog/index.html", "fr/blog/index.html",
       "es/blog/index.html", "ja/blog/index.html", "ko/blog/index.html"]

path = "sitemap.xml"
s = open(path, encoding="utf-8", newline="").read()
before = s

# 1) 列表页 lastmod
for loc in IDX:
    pat = re.compile(r'(<loc>https://taigetag\.com/%s</loc>\r?\n\s*<lastmod>)[^<]*(</lastmod>)' % re.escape(loc))
    s, n = pat.subn(r'\g<1>%s\g<2>' % DATE, s, count=1)
    print("lastmod %-28s -> %s (%d)" % (loc, DATE, n))
    assert n == 1, loc

# 2) 文章 URL
assert "</urlset>" in s
blocks = []
for slug in SLUGS:
    for pre in PRE:
        loc = "https://taigetag.com/%s%s.html" % (pre, slug)
        pat = re.compile(r'(<loc>%s</loc>\r?\n\s*<lastmod>)[^<]*(</lastmod>\r?\n\s*<changefreq>)[^<]*(</changefreq>\r?\n\s*<priority>)[^<]*(</priority>)'
                         % re.escape(loc))
        s, n = pat.subn(r'\g<1>%s\g<2>monthly\g<3>0.7\g<4>' % DATE, s, count=1)
        if n:
            print("更新已有 %s (%d)" % (loc, n))
        else:
            blocks.append("  <url>\r\n    <loc>%s</loc>\r\n    <lastmod>%s</lastmod>\r\n"
                          "    <changefreq>monthly</changefreq>\r\n    <priority>0.7</priority>\r\n  </url>\r\n"
                          % (loc, DATE))

s = s.replace("</urlset>", "".join(blocks) + "</urlset>", 1)
open(path, "w", encoding="utf-8", newline="").write(s)

print("新增 URL 块:", len(blocks))
locs = re.findall(r"<loc>(.*?)</loc>", s)
print("sitemap 总 URL:", len(locs), "| 去重后:", len(set(locs)))
for slug in SLUGS:
    print(slug, "条数:", sum(1 for u in locs if slug in u))

# XML 合法性
import xml.etree.ElementTree as ET
ET.parse(path)
print("XML OK")
