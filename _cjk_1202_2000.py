# -*- coding: utf-8 -*-
"""扫描生成的语言页里残留的中文（可见文本 + placeholder/title/alt/aria-label）。"""
import re
import sys

for f in sys.argv[1:]:
    s = open(f, encoding="utf-8").read()
    s2 = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", " ", s, flags=re.S)
    hits = []
    for m in re.finditer(r">([^<>]+)<", s2):
        t = m.group(1).strip()
        if re.search(r"[\u4e00-\u9fff]", t):
            hits.append(t[:60])
    for m in re.finditer(r'(placeholder|title|alt|aria-label)="([^"]*[\u4e00-\u9fff][^"]*)"', s2):
        hits.append("%s=%s" % (m.group(1), m.group(2)[:50]))
    print("%s -> %d 处中文" % (f, len(hits)))
    for h in hits[:12]:
        print("    ", h)
