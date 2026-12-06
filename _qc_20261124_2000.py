# -*- coding: utf-8 -*-
"""本轮质检：语言页中文残留 / hreflang de-pt 残留 / 内部链接 / 属性被引号截断。"""
import re
LANGS = ["en", "fr", "es", "ja", "ko"]
SLUGS = ["sustainable-wash-care-labels-guide", "linerless-labels-release-liner-waste"]
ALLOW = ["TAGE", "泰閣", "东莞", "東莞", "中国", "중국", "広東", "虎門", "虎门", "Lei Jiang", "Wenpan Wu", "Chen Qinggang"]

for slug in SLUGS:
    for l in LANGS:
        f = "%s/blog/%s.html" % (l, slug)
        s = open(f, encoding="utf-8").read()
        s2 = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", " ", s, flags=re.S)
        bad = []
        for m in re.finditer(r">([^<>]+)<", s2):
            t = m.group(1).strip()
            if t and re.search(r"[\u4e00-\u9fff]", t) and not any(a in t for a in ALLOW):
                bad.append(t[:60])
        for m in re.finditer(r'(placeholder|title|alt|aria-label)="([^"]*[\u4e00-\u9fff][^"]*)"', s):
            if not any(a in m.group(2) for a in ALLOW + ["繁體中文", "日本語"]):
                bad.append("ATTR:" + m.group(2)[:40])
        dp = re.findall(r'hreflang="(de|pt)[^"]*"', s)
        brk = s.count('""') + len(re.findall(r'data-\w+="[^"]*"[a-z]', s))
        print("%-4s %-40s 中文残留=%d %-40s hreflang(de/pt)=%d 可疑引号=%d" % (
            l, slug[:40], len(bad), str(bad[:2])[:40], len(dp), brk))
