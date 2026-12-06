# -*- coding: utf-8 -*-
"""给 2026-11-30 20:00 两篇新文章补 sitemap（zh + en/fr/es/ja/ko），并刷新 6 语 blog 列表页 lastmod。"""
import re
import xml.etree.ElementTree as ET

DATE = "2026-11-30"
SLUGS = ["cbam-metal-trims-carbon-data", "hang-tag-weight-reduction"]
PREFIX = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]

s = open("sitemap.xml", encoding="utf-8", newline="").read()

# 1) blog 列表页 lastmod（6 语）
for pre in PREFIX:
    loc = "https://taigetag.com/%sindex.html" % pre
    pat = re.compile(r'(<loc>%s</loc>\s*<lastmod>)[^<]*(</lastmod>)' % re.escape(loc))
    s, n = pat.subn(r'\g<1>%s\g<2>' % DATE, s, count=1)
    print("lastmod %s -> %s (%d)" % (loc, DATE, n))

# 2) 文章 URL
added, updated, dup = 0, 0, []
for slug in SLUGS:
    for pre in PREFIX:
        loc = "https://taigetag.com/%s%s.html" % (pre, slug)
        if ("<loc>%s</loc>" % loc) in s:
            pat = re.compile(r'(<loc>%s</loc>\s*<lastmod>)[^<]*(</lastmod>\s*<changefreq>)[^<]*(</changefreq>\s*<priority>)[^<]*(</priority>)' % re.escape(loc))
            s, n = pat.subn(r'\g<1>%s\g<2>monthly\g<3>0.7\g<4>' % DATE, s, count=1)
            updated += 1
            dup.append((loc, n))
            continue
        block = ("  <url>\n"
                 "    <loc>%s</loc>\n"
                 "    <lastmod>%s</lastmod>\n"
                 "    <changefreq>monthly</changefreq>\n"
                 "    <priority>0.7</priority>\n"
                 "  </url>\n") % (loc, DATE)
        s = s.replace("</urlset>", block + "</urlset>", 1)
        added += 1

open("sitemap.xml", "w", encoding="utf-8", newline="").write(s)
print("added", added, "updated", updated, dup)

# 3) 校验：XML 合法 + URL 唯一
tree = ET.parse("sitemap.xml")
locs = [e.text for e in tree.getroot().iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
print("XML OK, url count:", len(locs), "unique:", len(set(locs)))
for slug in SLUGS:
    hit = [u for u in locs if slug in u]
    print(slug, len(hit))
