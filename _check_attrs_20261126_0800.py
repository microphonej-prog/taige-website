# -*- coding: utf-8 -*-
"""验收：六个 data-* 语言属性齐全（用 HTMLParser 逐属性读，避免正则被 > 截断）。"""
import sys
from html.parser import HTMLParser

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
PH = [l + "-ph" for l in LANGS]


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.missing = []
        self.n = 0
        self.vanished = []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        keys = set(d)
        if any(k.startswith("data-") and k[5:] in LANGS for k in keys):
            self.n += 1
            miss = [l for l in LANGS if ("data-" + l) not in keys or not d["data-" + l]]
            if miss:
                self.missing.append((tag, miss, (d.get("data-zh") or "")[:40]))
        if any(k.startswith("data-") and k[5:] in PH for k in keys):
            miss = [l for l in LANGS if ("data-" + l + "-ph") not in keys]
            if miss:
                self.missing.append((tag + "[ph]", miss, (d.get("data-zh-ph") or "")[:30]))


bad = 0
for path in sys.argv[1:]:
    p = P()
    p.feed(open(path, encoding="utf-8").read())
    print("%s: 多语元素 %d, 缺属性 %d" % (path, p.n, len(p.missing)))
    for m in p.missing[:12]:
        print("   ", m)
    bad += len(p.missing)
print("总缺失:", bad)
sys.exit(1 if bad else 0)
