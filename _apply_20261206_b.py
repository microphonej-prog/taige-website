# -*- coding: utf-8 -*-
"""2026-12-06 整改方案执行②：
1) 五个 products 页交期统一（打样 7-10、大货 15-25 工作日，六语 data-* 同步）
2) en/products.html 增加指向新品类页 /en/hang-tags.html 的内链
3) sitemap 收录新页
"""
import pathlib, re, sys

R = pathlib.Path(r"C:\Users\micro\taige-website")

# 交期映射：旧 -> 新（同一语种内 打样与大货 的旧区间都不重叠于新值，可安全批量）
LEAD = {
    "working days": [("3-5 working days", "7-10 working days"), ("5-7 working days", "7-10 working days"),
                     ("10-15 working days", "15-25 working days"), ("15-20 working days", "15-25 working days")],
    "個工作日": [("3 - 5 個工作日", "7 - 10 個工作日"), ("5 - 7 個工作日", "7 - 10 個工作日"),
                 ("10 - 15 個工作日", "15 - 25 個工作日"), ("15 - 20 個工作日", "15 - 25 個工作日")],
    "Werktage": [("3–5 Werktage", "7–10 Werktage"), ("5–7 Werktage", "7–10 Werktage"),
                 ("10–15 Werktage", "15–25 Werktage"), ("15–20 Werktage", "15–25 Werktage")],
    "dias úteis": [("3–5 dias úteis", "7–10 dias úteis"), ("5–7 dias úteis", "7–10 dias úteis"),
                   ("10–15 dias úteis", "15–25 dias úteis"), ("15–20 dias úteis", "15–25 dias úteis")],
    "jours ouvrés": [("3 à 5 jours ouvrés", "7 à 10 jours ouvrés"), ("5 à 7 jours ouvrés", "7 à 10 jours ouvrés"),
                     ("10 à 15 jours ouvrés", "15 à 25 jours ouvrés"), ("15 à 20 jours ouvrés", "15 à 25 jours ouvrés")],
    "días laborables": [("3 a 5 días laborables", "7 a 10 días laborables"), ("5 a 7 días laborables", "7 a 10 días laborables"),
                        ("10 a 15 días laborables", "15 a 25 días laborables"), ("15 a 20 días laborables", "15 a 25 días laborables")],
    "営業日": [("3 - 5 営業日", "7 - 10 営業日"), ("5 - 7 営業日", "7 - 10 営業日"),
               ("10 - 15 営業日", "15 - 25 営業日"), ("15 - 20 営業日", "15 - 25 営業日")],
    "기준": [("영업일 기준 3 - 5일", "영업일 기준 7 - 10일"), ("영업일 기준 5 - 7일", "영업일 기준 7 - 10일"),
             ("영업일 기준 10 - 15일", "영업일 기준 15 - 25일"), ("영업일 기준 15 - 20일", "영업일 기준 15 - 25일")],
}

FILES = ["products.html", "en/products.html", "ja/products.html", "ko/products.html", "fr/products.html", "es/products.html"]
total = 0
for f in FILES:
    p = R / f
    s = p.read_text(encoding="utf-8")
    before = s
    n = 0
    for pairs in LEAD.values():
        for old, new in pairs:
            c = s.count(old)
            if c:
                s = s.replace(old, new); n += c
    if s != before:
        p.write_text(s, encoding="utf-8"); total += n
        print(f"OK   {f}: 交期替换 {n} 处")
    else:
        print(f"--   {f}: 无匹配（可能已改）")

# 2) en/products.html 内链到品类页
p = R / "en" / "products.html"
s = p.read_text(encoding="utf-8")
if "hang-tags.html" not in s:
    old = '<p>The first touchpoint of your brand — print quality speaks for itself.</p>'
    new = ('<p>The first touchpoint of your brand — print quality speaks for itself. '
           '<a href="hang-tags.html">Full hang tag specification, artwork and FAQ →</a></p>')
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = '<li><a href="products.html#hangtags">Hang Tags</a></li>'
    if s.count(old2) == 1:
        s = s.replace(old2, '<li><a href="hang-tags.html">Hang Tags</a></li>')
    p.write_text(s, encoding="utf-8"); print("OK   en/products.html: 增加指向 hang-tags.html 的内链 2 处")
else:
    print("--   en/products.html: 内链已存在")

# 3) sitemap 收录
p = R / "sitemap.xml"
s = p.read_text(encoding="utf-8")
if "en/hang-tags.html" not in s:
    anchor = "  <url>\n    <loc>https://taigetag.com/en/products.html</loc>"
    assert s.count(anchor) == 1, "sitemap 锚点未找到"
    entry = ("  <url>\n    <loc>https://taigetag.com/en/hang-tags.html</loc>\n"
             "    <lastmod>2026-12-06</lastmod>\n    <changefreq>monthly</changefreq>\n"
             "    <priority>0.9</priority>\n  </url>\n")
    s = s.replace(anchor, entry + anchor)
    p.write_text(s, encoding="utf-8"); print("OK   sitemap.xml: 新增 en/hang-tags.html")
else:
    print("--   sitemap.xml: 已存在")

print("交期替换合计:", total, "处")
