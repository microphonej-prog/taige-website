# -*- coding: utf-8 -*-
"""校验本轮两篇文章：属性完整性 / hreflang 条数 / noindex / 引号转义死链。"""
import re

SLUGS = ["green-claims-hang-tags-japan-korea-china", "pcr-poly-bag-en-15343-recycled-content"]
LANGS = ["", "en/", "fr/", "es/", "ja/", "ko/"]
ATTRS = ["zh", "en", "fr", "es", "ja", "ko"]

for slug in SLUGS:
    for pre in LANGS:
        p = "%sblog/%s.html" % (pre, slug)
        s = open(p, encoding="utf-8").read()
        tot = {a: len(re.findall(r'data-%s="' % a, s)) for a in ATTRS}
        hre = len(re.findall(r'<link rel="alternate" hreflang=', s))
        noindex = s.count("noindex")
        bad_q = len(re.findall(r"href=&#x27;", s))
        title = re.search(r"<title[^>]*>([^<]*)</title>", s).group(1)
        print("%-8s %-46s attrs %s hreflang=%d noindex=%d badq=%d" % (
            pre or "zh", slug[:44], "/".join(str(tot[a]) for a in ATTRS), hre, noindex, bad_q))
        print("         title:", title[:90])
