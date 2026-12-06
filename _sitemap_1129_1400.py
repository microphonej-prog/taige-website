# -*- coding: utf-8 -*-
"""把本轮 2 篇文章的 6 语种 URL 写入 sitemap.xml，并刷新 blog 列表页 lastmod。"""
import re
import xml.etree.ElementTree as ET

DATE = "2026-11-29"
SLUGS = ["korea-packaging-epr-garment-bags.html", "reusable-garment-mailer-spec-guide.html"]
PRES = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]

path = "sitemap.xml"
s = open(path, encoding="utf-8", newline="").read()


def upd_lastmod(loc):
    global s
    pat = re.compile(r'(<loc>%s</loc>\s*<lastmod>)[^<]*(</lastmod>)' % re.escape(loc))
    s, n = pat.subn(lambda m: m.group(1) + DATE + m.group(2), s, count=1)
    return n


# 1) 列表页 lastmod
for pre in PRES:
    loc = "https://taigetag.com/%sindex.html" % pre
    n = upd_lastmod(loc)
    print("lastmod", loc, n)

# 2) 文章 URL
added = 0
for slug in SLUGS:
    for pre in PRES:
        loc = "https://taigetag.com/%s%s" % (pre, slug)
        if "<loc>%s</loc>" % loc in s:
            print("exists, update lastmod:", loc, upd_lastmod(loc))
            continue
        block = ("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n"
                 "    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n" % (loc, DATE))
        s = s.replace("</urlset>", block + "</urlset>", 1)
        added += 1
        print("added", loc)

open(path, "w", encoding="utf-8", newline="").write(s)
ET.parse(path)
locs = re.findall(r"<loc>(.*?)</loc>", s)
print("added %d, total urls %d, dup %d" % (added, len(locs), len(locs) - len(set(locs))))
for slug in SLUGS:
    print(slug, sum(1 for u in locs if u.endswith(slug)))
