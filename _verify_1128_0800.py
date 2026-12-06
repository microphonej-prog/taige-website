# -*- coding: utf-8 -*-
"""本轮校验：卡片、noindex、属性完整性、CJK 残留、desc/title 长度、JSON-LD、hreflang。"""
import re
import json
import glob

SLUGS = ["water-soluble-embroidery-backing-eco-guide.html", "bluesign-approved-trims-guide.html"]
LANGS = ["", "en/", "fr/", "es/", "ja/", "ko/"]
CJK = re.compile(r"[\u4e00-\u9fff]")
ALLOW = ["江磊", "吳文潘", "吴文潘", "陳清港", "陈清港", "Lei Jiang", "Wenpan Wu", "Chen Qinggang",
         "日本語", "繁體中文", "中国", "泰閣", "泰阁"]


def strip_tags(s):
    return re.sub(r"<[^>]+>", " ", s)


print("=== 1. 卡片（6 个列表页各 2 张）===")
for l in LANGS:
    idx = "%sblog/index.html" % l
    s = open(idx, encoding="utf-8").read()
    n = sum(1 for sl in SLUGS if 'href="%s"' % sl in s)
    print("  %-22s 新卡片 %d" % (idx, n))

print("=== 2. 语言页：noindex / html lang / 属性数 ===")
for l in LANGS[1:]:
    for sl in SLUGS:
        p = "%sblog/%s" % (l, sl)
        s = open(p, encoding="utf-8").read()
        lang = re.search(r'<html lang="([^"]+)"', s).group(1)
        print("  %-52s noindex=%d lang=%s data-left=%d hreflang=%d" % (
            p, s.count('name="robots"'), lang, len(re.findall(r'data-(?:zh|en|fr|es|ja|ko)=', s)),
            s.count('hreflang=')))

print("=== 3. CJK 残留（正文可见文本，剔除允许项）===")
for l in LANGS[1:]:
    for sl in SLUGS:
        p = "%sblog/%s" % (l, sl)
        s = open(p, encoding="utf-8").read()
        s = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", " ", s, flags=re.S)
        body = strip_tags(s)
        hits = []
        for m in re.finditer(r"[^\s<>]{0,12}[\u4e00-\u9fff]+[^\s<>]{0,12}", body):
            t = m.group(0)
            if any(a in t for a in ALLOW):
                continue
            hits.append(t)
        print("  %-52s CJK片段 %d %s" % (p, len(hits), hits[:6]))

print("=== 4. title / desc 长度 ===")
for sl in SLUGS:
    s = open("blog/" + sl, encoding="utf-8").read()
    t = re.search(r"<title[^>]*>(.*?)</title>", s, re.S).group(1)
    d_en = re.search(r'<meta name="description"[^>]*?data-en="([^"]*)"', s, re.S).group(1)
    print("  %-46s ZH title %d | EN desc %d" % (sl, len(t), len(d_en)))

print("=== 5. JSON-LD + hreflang（6 语页）===")
for sl in SLUGS:
    for pre in ["blog/"] + ["%sblog/" % l for l in LANGS[1:]]:
        p = pre + sl
        s = open(p, encoding="utf-8").read()
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
        ok = all((json.loads(b) is not None) for b in blocks)
        print("  %-50s jsonld=%d ok=%s hreflang=%d" % (p, len(blocks), ok, s.count('hreflang=')))

print("=== 6. 属性畸形扫描（data-*=\"\"/引号截断/href=&#x27;）===")
bad = []
for f in glob.glob("blog/*.html") + [f"{l}/blog/*.html" for l in ["en", "fr", "es", "ja", "ko"]]:
    pass
files = ["blog/" + s for s in SLUGS] + ["%sblog/%s" % (l, s) for l in LANGS[1:] for s in SLUGS]
for f in files:
    s = open(f, encoding="utf-8").read()
    if re.search(r'data-(?:zh|en|fr|es|ja|ko)=""', s):
        bad.append(("empty-attr", f))
    if "href=&#x27;" in s or "href=&quot;" in s:
        bad.append(("escaped-href", f))
    if re.search(r'data-en="[^"]*"[^\s>]', s):
        bad.append(("quote-break", f))
print("  问题文件:", bad if bad else "无")
