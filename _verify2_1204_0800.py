# -*- coding: utf-8 -*-
"""2026-12-04 08:00 校验（修正版）：data-* 完整性 + 语言页 title/正文语言 + sitemap"""
import re
from html.parser import HTMLParser

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
SLUGS = ["espr-unsold-stock-destruction-ban-trims", "amazon-climate-pledge-friendly-trims-evidence"]
DIRS = ["", "en/", "fr/", "es/", "ja/", "ko/"]


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.missing = []
        self.tags = 0

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if "data-zh" in d:
            self.tags += 1
            miss = [l for l in LANGS if ("data-" + l) not in d]
            if miss:
                self.missing.append((tag, miss))


ok = True
for slug in SLUGS:
    root = open("blog/%s.html" % slug, encoding="utf-8").read()
    root_title = dict(re.findall(r'data-(zh|en|fr|es|ja|ko)="([^"]*)"',
                                 re.search(r"<title[^>]*>", root).group(0)))
    for d in DIRS:
        f = "%sblog/%s.html" % (d, slug)
        s = open(f, encoding="utf-8").read()
        lang = d.strip("/") or "zh"
        p = P()
        p.feed(s)
        title = re.search(r"<title[^>]*>(.*?)</title>", s, re.S).group(1).strip()
        title_ok = (title == root_title[lang].replace("&amp;", "&").strip())
        cjk = 0
        if lang in ("en", "fr", "es", "ko"):
            body = s.split('<section class="article-body">', 1)[-1].split("</main>", 1)[0]
            body = re.sub(r"<script.*?</script>|<style.*?</style>", " ", body, flags=re.S)
            body = re.sub(r"<[^>]+>", " ", body)
            cjk = len(re.findall(r"[\u4e00-\u9fff]", body))
        bad = (lang == "zh" and p.missing) or (not title_ok) or cjk > 20
        if bad:
            ok = False
        print("%s %-58s lang=%-2s dzh_tags=%3d missing=%d title_ok=%s cjk=%d" % (
            "BAD" if bad else "OK ", f, lang, p.tags, len(p.missing), title_ok, cjk))

smap = open("sitemap.xml", encoding="utf-8").read()
for slug in SLUGS:
    n = len(re.findall(re.escape(slug), smap))
    print("sitemap refs", slug, n, "OK" if n == 6 else "BAD")
    ok = ok and n == 6

print("RESULT:", "PASS" if ok else "FAIL")
