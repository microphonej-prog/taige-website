# -*- coding: utf-8 -*-
"""为本轮两篇文章补 sitemap（6 语 × 2 篇 = 12 条），并刷新 blog 列表页 lastmod。"""
import re

TODAY = "2026-11-29"
SLUGS = ["hang-tag-supplier-carbon-data-scope2", "sustainable-trims-green-premium-breakdown"]
LANGS = ["", "en", "fr", "es", "ja", "ko"]

s = open("sitemap.xml", encoding="utf-8").read()
orig = s

# 1) 已存在的旧条目先删（防重复），再统一插入
for slug in SLUGS:
    for l in LANGS:
        url = "https://taigetag.com/%sblog/%s.html" % ((l + "/") if l else "", slug)
        pat = r"\s*<url>\s*<loc>%s</loc>.*?</url>" % re.escape(url)
        s, n = re.subn(pat, "", s, flags=re.S)
        if n:
            print("removed stale", url, n)

blocks = []
for slug in SLUGS:
    for l in LANGS:
        url = "https://taigetag.com/%sblog/%s.html" % ((l + "/") if l else "", slug)
        blocks.append(
            "  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n"
            "    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n" % (url, TODAY)
        )

anchor = "</urlset>"
assert s.count(anchor) == 1
s = s.replace(anchor, "".join(blocks) + anchor, 1)

# 2) 刷新 blog 列表页（6 个）的 lastmod
idx_urls = ["https://taigetag.com/blog/index.html"] + [
    "https://taigetag.com/%s/blog/index.html" % l for l in LANGS[1:]
]
for u in idx_urls:
    pat = r"(<loc>%s</loc>\s*<lastmod>)[^<]*(</lastmod>)" % re.escape(u)
    s, n = re.subn(pat, r"\g<1>%s\g<2>" % TODAY, s)
    print("lastmod", u, "->", n)

open("sitemap.xml", "w", encoding="utf-8", newline="").write(s)

# 3) 校验
import xml.etree.ElementTree as ET
ET.parse("sitemap.xml")
locs = re.findall(r"<loc>(.*?)</loc>", s)
print("sitemap URL 总数:", len(locs), "| 重复:", len(locs) - len(set(locs)))
for slug in SLUGS:
    print(slug, "条数:", sum(1 for u in locs if slug in u))
print("新增字节:", len(s.encode()) - len(orig.encode()))
