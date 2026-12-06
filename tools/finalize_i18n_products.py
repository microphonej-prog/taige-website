# -*- coding: utf-8 -*-
"""多语产品页收尾：
1) 各语种 products/index 的详情链接从 ../en/ 改为本地语种页，按钮去掉「（英文）」标注
2) 六个 en 详情页补 hreflang 组（六语 + x-default）
3) sitemap 收录 30 个新页
用法：python tools/finalize_i18n_products.py [--apply]
"""
import pathlib, re, sys

R = pathlib.Path(__file__).resolve().parent.parent
APPLY = "--apply" in sys.argv
SLUGS = ["hang-tags", "woven-labels", "care-labels", "apparel-packaging-bags", "custom-paper-bags", "brochure-printing"]
DIRS = {"ja": "ja", "ko": "ko", "fr": "fr", "es": "es", "zh": ""}
HL = {"zh": "zh-Hant", "en": "en", "ja": "ja", "ko": "ko", "fr": "fr", "es": "es"}

STD_LABEL = {"ja": "詳細仕様を見る", "ko": "전체 사양 보기", "fr": "Voir la fiche complète",
             "es": "Ver ficha completa", "zh": "查看完整規格", "en": "View Full Details"}
OLD_LABEL = {"ja": "詳細仕様を見る（英語）", "ko": "전체 사양 보기(영어)",
             "fr": "Voir la fiche complète (anglais)", "es": "Ver ficha completa (inglés)",
             "zh": "查看完整規格（英文）"}

def page_url(lang, slug):
    d = DIRS.get(lang, lang)
    return f"https://taigetag.com/{d + '/' if d else ''}{slug}.html"

def hreflang_block(slug):
    out = [f'<link rel="alternate" hreflang="{HL[l]}" href="{page_url(l, slug)}">' for l in ("zh", "en", "ja", "ko", "fr", "es")]
    out.append(f'<link rel="alternate" hreflang="x-default" href="{page_url("en", slug)}">')
    return "\n".join(out)

# ---------- 1) 语种内链本地化 ----------
for lang, d in DIRS.items():
    for fn in (["products.html", "index.html"] if not d else [f"{d}/products.html", f"{d}/index.html"]):
        p = R / fn
        if not p.exists(): continue
        s = p.read_text(encoding="utf-8"); o = s
        pre = "../en/" if d else "en/"
        for slug in SLUGS:
            s = s.replace(f'href="{pre}{slug}.html"', f'href="{slug}.html"')
        for old, new in OLD_LABEL.items():
            s = s.replace(old, new)
        # 根页 data-* 标注去英文
        s = s.replace("查看完整規格（英文）", "查看完整規格")
        if s != o:
            if APPLY: p.write_text(s, encoding="utf-8")
            print(f"{'OK ' if APPLY else '将改'} {fn}: 内链本地化")

# ---------- 2) en 页补 hreflang ----------
for slug in SLUGS:
    p = R / "en" / f"{slug}.html"
    s = p.read_text(encoding="utf-8")
    if 'hreflang="x-default"' in s:
        print(f"-- en/{slug}.html 已有 hreflang"); continue
    anchor = f'<link rel="canonical" href="https://taigetag.com/en/{slug}.html">'
    if anchor not in s:
        print(f"!! en/{slug}.html 未找到 canonical 锚点"); continue
    s = s.replace(anchor, anchor + "\n" + hreflang_block(slug))
    if APPLY: p.write_text(s, encoding="utf-8")
    print(f"{'OK ' if APPLY else '将补'} en/{slug}.html hreflang")

# ---------- 3) sitemap ----------
sm = R / "sitemap.xml"
x = sm.read_text(encoding="utf-8")
anchor = '  </url><url>\n    <loc>https://taigetag.com/fr/products.html</loc>'
assert x.count(anchor) == 1
new = []
for lang, d in DIRS.items():
    if lang == "en": continue
    for slug in SLUGS:
        loc = page_url(lang, slug)
        if loc in x: continue
        new.append(f'  </url><url>\n    <loc>{loc}</loc>\n    <lastmod>2026-12-06</lastmod>\n'
                   f'    <changefreq>monthly</changefreq>\n    <priority>0.9</priority>\n')
# en 六页已在 sitemap（12-06 加过）；只需检查
for slug in SLUGS:
    loc = page_url("en", slug)
    if loc not in x:
        new.append(f'  </url><url>\n    <loc>{loc}</loc>\n    <lastmod>2026-12-06</lastmod>\n'
                   f'    <changefreq>monthly</changefreq>\n    <priority>0.9</priority>\n')
if new:
    x = x.replace(anchor, "".join(new) + anchor)
    if APPLY: sm.write_text(x, encoding="utf-8")
print(f"{'OK ' if APPLY else '将加'} sitemap 新增 {len(new)} 条，总计 <loc> = {x.count('<loc>')}")
