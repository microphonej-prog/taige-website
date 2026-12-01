# -*- coding: utf-8 -*-
"""校验两篇新文章：属性齐全 / 无裸引号 / 可见文本语言 / 关键词 / 环保+品类要素。"""
import re, sys
from html.parser import HTMLParser

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
SLUGS = ["blog/laminated-paper-bag-adhesive-recyclability.html",
         "blog/oxo-degradable-garment-bag-ban-eu.html"]


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.bad = []      # (tag, missing langs)
        self.count = 0
        self.tags = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("meta", "link", "br", "img", "input", "hr", "source", "path", "rect", "circle", "polygon", "text", "g"):
            return
        d = dict(attrs)
        has = [l for l in LANGS if "data-" + l in d]
        if has:
            self.count += 1
            miss = [l for l in LANGS if l not in has]
            if miss:
                self.bad.append((tag, d.get("class", ""), miss))
        self.tags += 1
        self.stack.append(tag)

    def handle_endtag(self, tag):
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()


for f in SLUGS:
    s = open(f, encoding="utf-8").read()
    p = P()
    p.feed(s)
    print("==", f)
    print("   elements with data-*:", p.count, "| missing-lang:", len(p.bad))
    for b in p.bad[:8]:
        print("   MISSING", b)
    # 裸引号：属性值外泄的迹象（> 之后紧跟字母再跟 < 的怪标签）
    print("   suspicious tags:", re.findall(r'<[a-z]{1,20}[A-Za-z0-9]*"', s)[:5])
    # 可见文本应为繁体中文（zh 版）
    vis = re.sub(r'<script.*?</script>|<style.*?</style>|<!--.*?-->', ' ', s, flags=re.S)
    zh_vis = re.findall(r'>([^<>]{6,})<', vis)
    han = sum(len(re.findall(r'[\u4e00-\u9fff]', t)) for t in zh_vis)
    print("   visible CJK chars:", han)
    # 关键词
    t = re.search(r'<title[\s\S]*?data-en="([^"]*)"', s).group(1)
    print("   EN title:", t, "| len", len(t))
    eco = re.search(r'sustainab|recycl|eco|biodegrad|FSC|GRS|PPWR|carbon|compost', t, re.I)
    trim = re.search(r'hang tag|woven label|care label|packaging bag|paper bag|garment bag|ribbon|label', t, re.I)
    biz = re.search(r'manufacturer|supplier|custom|wholesale', t, re.I)
    print("   title eco/trim/biz:", bool(eco), bool(trim), bool(biz))
    print("   hreflang:", len(re.findall(r'hreflang=', s)), "| canonical:", re.search(r'canonical" href="([^"]*)"', s).group(1))
    print("   noindex:", s.count("noindex"))
