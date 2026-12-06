# -*- coding: utf-8 -*-
"""本轮 sitemap：追加 2 篇 × 6 语 = 12 条，并把 blog/index.html 六语 lastmod 刷成今天。"""
import re
import xml.etree.ElementTree as ET

TODAY = "2026-11-25"
SLUGS = ["sustainable-buttons-corozo-rpet-bio-resin.html", "recyclable-hang-tags-deinking-guide.html"]
LANGS = ["", "en", "fr", "es", "ja", "ko"]

p = "sitemap.xml"
s = open(p, encoding="utf-8", newline="").read()
before = len(re.findall(r"<loc>", s))

blocks = []
for slug in SLUGS:
    for l in LANGS:
        url = "https://taigetag.com/%sblog/%s" % (l + "/" if l else "", slug)
        assert "<loc>%s</loc>" % url not in s, "dup: " + url
        blocks.append(
            "  <url>\r\n"
            "    <loc>%s</loc>\r\n"
            "    <lastmod>%s</lastmod>\r\n"
            "    <changefreq>monthly</changefreq>\r\n"
            "    <priority>0.7</priority>\r\n"
            "  </url>\r\n" % (url, TODAY)
        )
assert s.count("</urlset>") == 1
s = s.replace("</urlset>", "".join(blocks) + "</urlset>", 1)

# blog 列表页 lastmod 刷今天
n = 0
for l in LANGS:
    url = "https://taigetag.com/%sblog/index.html" % (l + "/" if l else "")
    pat = re.compile(r"(<loc>%s</loc>\r\n    <lastmod>)([^<]*)(</lastmod>)" % re.escape(url))
    s, k = pat.subn(lambda m: m.group(1) + TODAY + m.group(3), s)
    n += k
    if k == 0:
        print("WARN 未命中:", url)

open(p, "w", encoding="utf-8", newline="").write(s)

ET.parse(p)
after = len(re.findall(r"<loc>", s))
print("loc before %d after %d (+%d), index lastmod updated %d" % (before, after, after - before, n))

# 验证 12 条都在
for slug in SLUGS:
    for l in LANGS:
        url = "https://taigetag.com/%sblog/%s" % (l + "/" if l else "", slug)
        assert s.count("<loc>%s</loc>" % url) == 1, url
print("12 new URLs present exactly once; XML OK")
