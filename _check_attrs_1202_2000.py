# -*- coding: utf-8 -*-
"""校验新文章：每个带 data-zh 的元素是否六语齐全（HTMLParser，不用正则）。"""
import sys
from html.parser import HTMLParser

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.missing = []
        self.total = 0
        self.langs = set()

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if "data-zh" in d:
            self.total += 1
            for k in d:
                if k.startswith("data-") and k[5:] in LANGS:
                    self.langs.add(k[5:])
            miss = [l for l in LANGS if "data-" + l not in d]
            if miss:
                self.missing.append((tag, d.get("class", ""), miss, (d.get("data-zh") or "")[:40]))


for f in sys.argv[1:]:
    p = P()
    p.feed(open(f, encoding="utf-8").read())
    print("%s: data-zh 元素 %d 个，缺语种元素 %d 个，出现的语种 %s"
          % (f, p.total, len(p.missing), ",".join(sorted(p.langs))))
    for m in p.missing[:10]:
        print("   ", m)
