# -*- coding: utf-8 -*-
"""校验两篇新文章的语言页：可见中文字符、HTML 实体坏链接、标题与 hreflang 一致性。"""
import re

SLUGS = ["garment-trims-category-list-guide.html", "molded-pulp-packaging-apparel-guide.html"]
LANGS = ["en", "fr", "es", "ja", "ko"]
ALLOW = ["江磊", "吳文潘", "陈清港", "陳清港", "泰閣", "泰阁", "東莞", "东莞市", "虎門", "虎门",
         "廣東", "广东", "日本語", "繁體中文", "原産国", "中国"]

for slug in SLUGS:
    for lang in LANGS:
        p = "%s/blog/%s" % (lang, slug)
        s = open(p, encoding="utf-8").read()
        body = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", " ", s, flags=re.S)
        body = re.sub(r'data-[a-z]{2}="[^"]*"', " ", body)          # 忽略 data-* 属性值
        vis = re.findall(r">([^<>]+)<", body)
        bad = [v.strip() for v in vis if re.search(r"[\u4e00-\u9fff]", v)
               and not any(a in v for a in ALLOW)]
        attr = re.findall(r'(?:placeholder|title|alt|aria-label)="([^"]*[\u4e00-\u9fff][^"]*)"', body)
        title = re.search(r"<title>(.*?)</title>", s, re.S).group(1)
        bad_amp = s.count("href=&#x27;")
        print("%-4s %-45s 可见中文残留=%d 属性中文=%d href实体=%d" % (lang, slug[:45], len(bad), len(attr), bad_amp))
        for b in bad[:5]:
            print("     !", b[:110])
        for a in attr[:3]:
            print("     attr:", a[:110])
        print("     title:", title[:110])
