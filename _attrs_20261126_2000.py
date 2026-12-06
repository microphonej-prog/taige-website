# -*- coding: utf-8 -*-
"""检查新文章页每个正文元素是否齐全 6 语 data-*。"""
import sys
from html.parser import HTMLParser

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
TEXT_TAGS = {"p", "h1", "h2", "h3", "li", "td", "th", "div", "span", "a"}


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.problems = []
        self.count = 0

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag not in TEXT_TAGS:
            return
        if "data-zh" not in d:
            return
        self.count += 1
        missing = [l for l in LANGS if "data-" + l not in d]
        if missing:
            self.problems.append((tag, d.get("class", ""), missing,
                                  (d.get("data-zh") or "")[:24]))


for f in sys.argv[1:]:
    p = P()
    p.feed(open(f, encoding="utf-8").read())
    print(f)
    print("  六语元素数: %d ; 缺属性元素: %d" % (p.count, len(p.problems)))
    for tag, cls, missing, zh in p.problems[:20]:
        print("   !", tag, cls, missing, zh)
