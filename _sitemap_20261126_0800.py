# -*- coding: utf-8 -*-
"""把本轮 2 篇文章的 6 语 URL 写入 sitemap.xml，并刷新 blog 列表页 lastmod。"""
import re
import xml.etree.ElementTree as ET

DATE = "2026-11-26"
SLUGS = ["germany-verpackg-lucid-garment-packaging-bags.html",
         "pe-coated-vs-water-based-coated-paper-bags.html"]
LANGS = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]

path = "sitemap.xml"
s = open(path, encoding="utf-8", newline="").read()
before_lines = s.count("\n")

# 1) blog 列表页 lastmod
for pre in LANGS:
    loc = "https://taigetag.com/%sindex.html" % pre
    pat = re.compile(r"(<loc>%s</loc>\n\s*<lastmod>)[^<]*(</lastmod>)" % re.escape(loc))
    s, n = pat.subn(r"\g<1>%s\g<2>" % DATE, s, count=1)
    assert n == 1, (loc, n)
print("blog index lastmod 更新: 6")

# 2) 新增文章 URL
blocks = []
for slug in SLUGS:
    for pre in LANGS:
        loc = "https://taigetag.com/%s%s" % (pre, slug)
        assert "<loc>%s</loc>" % loc not in s, "已存在: " + loc
        blocks.append(
            "  <url>\n"
            "    <loc>%s</loc>\n"
            "    <lastmod>%s</lastmod>\n"
            "    <changefreq>monthly</changefreq>\n"
            "    <priority>0.7</priority>\n"
            "  </url>\n" % (loc, DATE))

s = s.replace("</urlset>", "".join(blocks) + "</urlset>", 1)
open(path, "w", encoding="utf-8", newline="").write(s)

# 3) 校验
locs = re.findall(r"<loc>(.*?)</loc>", s)
dups = {u for u in locs if locs.count(u) > 1}
ET.parse(path)
print("新增 URL: %d ; sitemap 总 URL: %d ; 重复: %d ; 新增行数: %d"
      % (len(blocks), len(locs), len(dups), s.count("\n") - before_lines))
assert not dups, dups
