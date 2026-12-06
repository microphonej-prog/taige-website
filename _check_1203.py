# -*- coding: utf-8 -*-
import re, sys

FILES = ["blog/eudr-paper-hang-tags-due-diligence.html",
         "blog/eco-friendly-zipper-material-guide.html"]

for f in FILES:
    s = open(f, encoding="utf-8").read()
    print("==", f, len(s.encode("utf-8")), "bytes")
    print("  lang-attr counts:", {l: s.count('data-%s="' % l) for l in ["zh", "en", "fr", "es", "ja", "ko"]})
    print("  ceils/CJK:", {l: len(re.findall(r'data-%s="([^"]*[\u4e00-\u9fff][^"]*)"' % l, s)) for l in ["en", "fr", "es", "ko"]})
    m = re.search(r"<title[^>]*>(.*?)</title>", s, re.S)
    print("  title:", m.group(1)[:90])
    print("  jsonld:", s.count('application/ld+json'), "| h1:", len(re.findall(r"<h1", s)), "| h2:", len(re.findall(r"<h2", s)))
    print("  div open/close:", s.count("<div"), s.count("</div>"), "| p:", s.count("<p "), s.count("</p>"))
    print("  table:", s.count("<table"), s.count("</table>"), "| callout:", s.count('class="callout"'))
    # 裸双引号截断检查：data-* 值里不应出现未转义的双引号
    bad = re.findall(r'data-(?:zh|en|fr|es|ja|ko)="[^"]*"[a-zA-Z\u4e00-\u9fff]', s)
    print("  suspicious attr:", len(bad))
    print("  href single-quote leftovers:", s.count("href='"))
