# -*- coding: utf-8 -*-
"""2026-12-01 08:00：把两篇新文章（各 6 语）写入 sitemap，并刷新 blog 列表页 lastmod。"""
import re
import xml.etree.ElementTree as ET

DATE = "2026-12-01"
SLUGS = ["epd-paper-hang-tags-iso-14025.html", "carbon-neutral-packaging-bag-iso-14068.html"]
PREFIX = ["", "en/", "fr/", "es/", "ja/", "ko/"]

path = "sitemap.xml"
with open(path, encoding="utf-8", newline="") as f:
    s = f.read()

# 1) blog 列表页 lastmod（6 语）
for pre in PREFIX:
    loc = "https://taigetag.com/%sblog/index.html" % pre
    pat = re.compile(r'(<loc>%s</loc>\s*<lastmod>)[^<]*(</lastmod>)' % re.escape(loc))
    s, n = pat.subn(r'\g<1>%s\g<2>' % DATE, s, count=1)
    print("blog index lastmod %-40s %d" % (loc, n))
    assert n == 1, loc

# 2) 新增文章 URL
blocks = []
for slug in SLUGS:
    for pre in PREFIX:
        loc = "https://taigetag.com/%sblog/%s" % (pre, slug)
        if "<loc>%s</loc>" % loc in s:
            print("已存在，跳过:", loc)
            continue
        blocks.append(
            "  <url>\r\n"
            "    <loc>%s</loc>\r\n"
            "    <lastmod>%s</lastmod>\r\n"
            "    <changefreq>monthly</changefreq>\r\n"
            "    <priority>0.7</priority>\r\n"
            "  </url>\r\n" % (loc, DATE))
        print("add", loc)

assert "</urlset>" in s
s = s.replace("</urlset>", "".join(blocks) + "</urlset>", 1)

# 3) 写回并校验 XML
open(path, "w", encoding="utf-8", newline="").write(s)
tree = ET.parse(path)
root = tree.getroot()
locs = [e.text for e in root.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
print("urls:", len(locs), "| dup:", len(locs) - len(set(locs)))
for slug in SLUGS:
    for pre in PREFIX:
        loc = "https://taigetag.com/%sblog/%s" % (pre, slug)
        print("verified", loc, locs.count(loc))
