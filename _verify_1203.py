# -*- coding: utf-8 -*-
"""校验生成的 5 语文章页：hreflang 条数、noindex、裸中文残留、href 转义坑、卡片、锚文本"""
import re, os

SLUGS = ["eudr-paper-hang-tags-due-diligence", "eco-friendly-zipper-material-guide"]
LANGS = ["en", "fr", "es", "ja", "ko"]

for slug in SLUGS:
    print("####", slug)
    for l in LANGS:
        p = "%s/blog/%s.html" % (l, slug)
        s = open(p, encoding="utf-8").read()
        hl = len(re.findall(r'hreflang="', s))
        noidx = "noindex" in s.lower()
        bad = s.count("href=&#x27;")
        # 可见中文：排除 script/style/注释后，标签间文本含汉字
        t = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", " ", s, flags=re.S)
        cjk = []
        for m in re.finditer(r">([^<>]+)<", t):
            if re.search(r"[\u4e00-\u9fff]", m.group(1)):
                cjk.append(m.group(1).strip()[:40])
        attrs_zh = len(re.findall(r'data-(?:zh|en|fr|es|ja|ko)=', s))
        print("  %-3s hreflang=%d noindex=%s hrefEsc=%d 残留attr=%d 中文片段=%d %s"
              % (l, hl, noidx, bad, attrs_zh, len(cjk), cjk[:4]))
        ttl = re.search(r"<title>(.*?)</title>", s, re.S).group(1)
        print("      title:", ttl[:95])

print("\n#### blog/index.html 卡片")
for l, pre in [("zh", ""), ("en", "en/"), ("fr", "fr/"), ("es", "es/"), ("ja", "ja/"), ("ko", "ko/")]:
    s = open(pre + "blog/index.html", encoding="utf-8").read()
    print("  %-3s card1=%d card2=%d" % (l, s.count('href="eudr-paper-hang-tags-due-diligence.html"'),
                                        s.count('href="eco-friendly-zipper-material-guide.html"')))
