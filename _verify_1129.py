# -*- coding: utf-8 -*-
"""本轮验收：六语属性完整性 / 可见文本残留中文 / sitemap / 卡片 / title。"""
import re
from html.parser import HTMLParser

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
SLUGS = ["bio-based-garment-bag-content-verification.html",
         "trim-freight-carbon-iso-14083-guide.html"]
FILES = ["blog/" + s for s in SLUGS] + ["%s/blog/%s" % (l, s) for l in LANGS[1:] for s in SLUGS]

CJK = re.compile(r'[\u4e00-\u9fff]')


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.elems = []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if any(k.startswith("data-") and k.split("-")[1] in LANGS for k in d):
            self.elems.append((tag, d))


bad = 0
for f in FILES:
    s = open(f, encoding="utf-8").read()
    p = P()
    p.feed(s)
    miss = []
    for tag, d in p.elems:
        have = [l for l in LANGS if ("data-%s" % l) in d]
        if len(have) != 6:
            miss.append((tag, [l for l in LANGS if l not in have]))
    # 可见文本残留中文（排除 ja/ko 的固有汉字语境，只看 en/fr/es）
    res = 0
    if f.startswith(("en/", "fr/", "es/")):
        body = re.sub(r'<script.*?</script>|<style.*?</style>|<!--.*?-->', ' ', s, flags=re.S)
        for m in re.finditer(r'>([^<>]+)<', body):
            t = m.group(1)
            if CJK.search(t) and not re.search(r'泰閣|泰阁|東莞|东莞|虎門|虎门', t):
                res += 1
    print("%-62s 元素%3d 缺语种%2d 中文残留%2d  title=%s" % (
        f, len(p.elems), len(miss), res, (re.search(r'<title[^>]*>(.*?)</title>', s, re.S).group(1)[:40])))
    if miss or res:
        bad += 1
        if miss:
            print("   缺:", miss[:3])
print("问题文件数:", bad)

sm = open("sitemap.xml", encoding="utf-8").read()
locs = re.findall(r"<loc>(.*?)</loc>", sm)
for s_ in SLUGS:
    n = len([u for u in locs if u.endswith("/" + s_)])
    print("sitemap 命中", s_, n)
idx = open("blog/index.html", encoding="utf-8").read()
for s_ in SLUGS:
    print("根列表卡片", s_, idx.count(s_))
