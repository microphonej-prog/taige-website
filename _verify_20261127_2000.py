# -*- coding: utf-8 -*-
"""本轮校验：卡片、noindex、sitemap、desc 长度、JSON-LD、hreflang 条数。"""
import re
import json

SLUGS = ["seed-paper-hang-tags-guide.html", "italy-conai-packaging-epr-garment-bags.html"]
LANGS = ["", "en/", "fr/", "es/", "ja/", "ko/"]

print("=== 1. 卡片 ===")
for idx in ["blog/index.html"] + ["%sblog/index.html" % l for l in LANGS[1:]]:
    s = open(idx, encoding="utf-8").read()
    n = sum(1 for sl in SLUGS if 'href="%s"' % sl in s)
    print("  %-24s 新卡片 %d" % (idx, n))

print("=== 2. 语言页存在 / noindex ===")
for l in LANGS[1:]:
    for sl in SLUGS:
        p = "%sblog/%s" % (l, sl)
        s = open(p, encoding="utf-8").read()
        print("  %-42s noindex=%d html-lang=%s" % (p, s.count('name="robots"'),
              re.search(r'<html lang="([^"]+)"', s).group(1)))

print("=== 3. sitemap ===")
sm = open("sitemap.xml", encoding="utf-8").read()
for l in LANGS:
    for sl in SLUGS:
        u = "https://taigetag.com/%sblog/%s" % (l, sl)
        print("  %-70s %s" % (u, "OK" if "<loc>%s</loc>" % u in sm else "MISSING"))

print("=== 4. description 长度 / title 长度 ===")
for sl in SLUGS:
    s = open("blog/" + sl, encoding="utf-8").read()
    d_en = re.search(r'data-en="([^"]*)"', re.search(r'<meta name="description".*?>', s, re.S).group(0)).group(1)
    t_en = re.search(r'<title[^>]*data-en="([^"]*)"', s).group(1)
    print("  %s\n    EN desc %d 字符 | EN title %d 字符" % (sl, len(d_en), len(t_en)))

print("=== 5. JSON-LD 解析 + hreflang 条数 ===")
for sl in SLUGS:
    for pre in ["blog/"] + ["%sblog/" % l for l in LANGS[1:]]:
        p = pre + sl
        s = open(p, encoding="utf-8").read()
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
        ok = all((json.loads(b) is not None) for b in blocks)
        print("  %-46s jsonld=%d ok=%s hreflang=%d" % (p, len(blocks), ok, s.count('hreflang=')))
