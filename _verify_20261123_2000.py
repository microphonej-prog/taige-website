# -*- coding: utf-8 -*-
"""校验 2026-11-23 20:00 两篇新文章：六语文件、hreflang、noindex、data-* 完整性、卡片、sitemap。"""
import html
import re
from html.parser import HTMLParser

SLUGS = ["seam-sealing-tape-waterproof-guide.html", "hang-tag-printing-defect-troubleshooting-guide.html"]
LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
DIRS = {"zh": "", "en": "en/", "fr": "fr/", "es": "es/", "ja": "ja/", "ko": "ko/"}


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.bad = []
        self.total = 0

    def handle_starttag(self, tag, attrs):
        names = dict(attrs)
        have = [l for l in LANGS if ("data-%s" % l) in names]
        if not have:
            return
        self.total += 1
        miss = [l for l in LANGS if l not in have]
        if miss:
            self.bad.append((tag, miss, {k: v for k, v in names.items() if k.startswith("data-")}.get("data-zh", "")[:40]))
        for l in have:
            if not (names.get("data-%s" % l) or "").strip():
                self.bad.append((tag, "EMPTY:%s" % l, ""))


for slug in SLUGS:
    print("=" * 78)
    print(slug)
    for l in LANGS:
        f = DIRS[l] + "blog/" + slug
        s = open(f, encoding="utf-8").read()
        p = P()
        p.feed(s)
        hl = len(re.findall(r'hreflang="[^"]+"', s))
        noidx = 'name="robots" content="noindex' in s
        # 正文段落数 + 表格数
        body = re.search(r'<section class="article-body">(.*?)</section>', s, re.S).group(1)
        print("  %-3s %6d bytes hreflang=%d noindex=%-5s data元素=%-3d 缺属性=%d %s | p=%d table=%d h2=%d" % (
            l, len(s.encode("utf-8")), hl, noidx, p.total, len(p.bad), p.bad[:2],
            len(re.findall(r"<p[ >]", body)), len(re.findall(r"<table>", body)),
            len(re.findall(r"<h2", body))))
        assert not p.bad, (l, p.bad)
        assert hl == 7, (l, hl)
        assert not noidx, l
        assert "data-de=" not in s and 'hreflang="de' not in s and 'hreflang="pt' not in s

print("=" * 78)
for l in LANGS:
    f = DIRS[l] + "blog/index.html"
    s = open(f, encoding="utf-8").read()
    hits = [slug for slug in SLUGS if 'href="%s"' % slug in s]
    print("  card in %-26s %d/2  %s" % (f, len(hits), hits))

sm = open("sitemap.xml", encoding="utf-8").read()
for slug in SLUGS:
    print("  sitemap hits %-52s %d" % (slug, len(re.findall(re.escape(slug), sm))))
print("  sitemap de/pt 残留:", len(re.findall(r"<loc>https://taigetag\.com/(?:de|pt)/", sm)))
print("OK")
