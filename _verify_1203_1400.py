# -*- coding: utf-8 -*-
"""校验两篇新文章的 6 语 data 属性完整性 + 各语种页存在"""
import re
import os

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
SLUGS = ["recycled-paper-bag-strength-basis-weight", "overpackaging-limits-korea-japan-garment-bags"]

for slug in SLUGS:
    src = "blog/%s.html" % slug
    s = open(src, encoding="utf-8").read()
    tags = re.findall(r'<(?:p|h1|h2|h3|li|td|th|span|div|title|a)\b[^>]*data-zh="[^"]*"[^>]*>', s)
    missing = []
    for t in tags:
        lack = [l for l in LANGS if 'data-%s="' % l not in t]
        if lack:
            missing.append((lack, t[:60]))
    print(src, "| 带 data-zh 元素:", len(tags), "| 缺语种元素:", len(missing))
    for m in missing[:5]:
        print("   ", m)
    m = re.search(r'<title[^>]*>', s)
    print("   title 缺:", [l for l in LANGS if 'data-%s="' % l not in m.group(0)])
    m = re.search(r'<meta name="description"[^>]*>', s)
    print("   description 缺:", [l for l in LANGS if 'data-%s="' % l not in m.group(0)])
    for l in LANGS[1:]:
        p = "%s/blog/%s.html" % (l, slug)
        print("   ", p, "存在" if os.path.exists(p) else "缺失", os.path.getsize(p) if os.path.exists(p) else "")
