# -*- coding: utf-8 -*-
"""把本轮 2 篇文章的 6 语 URL 写入 sitemap.xml，并刷新 6 个 blog 列表页 lastmod。"""
import re
import xml.etree.ElementTree as ET

DATE = "2026-12-03"
SLUGS = ["recycled-paper-bag-strength-basis-weight.html",
         "overpackaging-limits-korea-japan-garment-bags.html"]
LANGS = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]

path = "sitemap.xml"
s = open(path, encoding="utf-8", newline="").read()

for pre in LANGS:
    loc = "https://taigetag.com/%sindex.html" % pre
    pat = re.compile(r"(<loc>%s</loc>\r?\n\s*<lastmod>)[^<]*(</lastmod>)" % re.escape(loc))
    s, n = pat.subn(r"\g<1>%s\g<2>" % DATE, s, count=1)
    assert n == 1, (loc, n)
print("blog index lastmod 更新: 6")

blocks = []
for slug in SLUGS:
    for pre in LANGS:
        loc = "https://taigetag.com/%s%s" % (pre, slug)
        assert "<loc>%s</loc>" % loc not in s, "已存在: " + loc
        blocks.append(
            "  <url>\r\n"
            "    <loc>%s</loc>\r\n"
            "    <lastmod>%s</lastmod>\r\n"
            "    <changefreq>monthly</changefreq>\r\n"
            "    <priority>0.7</priority>\r\n"
            "  </url>\r\n" % (loc, DATE))

s = s.replace("</urlset>", "".join(blocks) + "</urlset>", 1)
open(path, "w", encoding="utf-8", newline="").write(s)

locs = re.findall(r"<loc>(.*?)</loc>", s)
dups = {u for u in locs if locs.count(u) > 1}
ET.parse(path)
print("新增 URL: %d ; sitemap 总 URL: %d ; 重复: %d" % (len(blocks), len(locs), len(dups)))
assert not dups, dups
