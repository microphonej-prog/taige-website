# -*- coding: utf-8 -*-
"""2026-12-06 执行③：其余四个品类页（woven/care/bags/paper/brochure 共 5 个内链）+ sitemap 收录"""
import pathlib
R = pathlib.Path(r"C:\Users\micro\taige-website")

P = R / "en" / "products.html"
s = P.read_text(encoding="utf-8")

PAIRS = [
    ("Precisely woven brand identity — durable, wash-proof, crisp detail.",
     "woven-labels.html", "Full woven label specification and FAQ"),
    ("Clear care &amp; composition info meeting international standards — durable, no fading.",
     "care-labels.html", "Full care label specification and FAQ"),
    ("Complete solutions from inner to outer packaging.",
     "apparel-packaging-bags.html", "Full bag specification and FAQ"),
    ("Eco-friendly, biodegradable garment packaging — kraft texture with branded printing and custom handles.",
     "custom-paper-bags.html", "Full paper bag specification and FAQ"),
    ("Brand brochures, product catalogs and flyers — print quality controlled from paper to binding.",
     "brochure-printing.html", "Full brochure printing specification and FAQ"),
]
n = 0
for para, url, label in PAIRS:
    old = f"<p>{para}</p>"
    if url in s:
        print(f"--   已存在内链: {url}"); continue
    assert s.count(old) == 1, f"段落未找到/不唯一: {para[:30]} ({s.count(old)})"
    s = s.replace(old, f'<p>{para} <a href="{url}">{label} →</a></p>'); n += 1

FOOT = [
    ('<li><a href="products.html#wovenlabels">Woven Labels</a></li>', '<li><a href="woven-labels.html">Woven Labels</a></li>'),
    ('<li><a href="products.html#carelabels">Care Labels</a></li>', '<li><a href="care-labels.html">Care Labels</a></li>'),
    ('<li><a href="products.html#bags">Packaging Bags</a></li>', '<li><a href="apparel-packaging-bags.html">Packaging Bags</a></li>'),
    ('<li><a href="products.html#paperbags">Eco Paper Bags</a></li>', '<li><a href="custom-paper-bags.html">Eco Paper Bags</a></li>'),
    ('<li><a href="products.html#brochures">Brochures</a></li>', '<li><a href="brochure-printing.html">Brochures</a></li>'),
]
for old, new in FOOT:
    if old in s:
        s = s.replace(old, new); n += 1
P.write_text(s, encoding="utf-8")
print(f"OK   en/products.html: 内链 {n} 处")

# sitemap
SM = R / "sitemap.xml"
x = SM.read_text(encoding="utf-8")
anchor = '  </url><url>\n    <loc>https://taigetag.com/fr/products.html</loc>'
assert x.count(anchor) == 1
for slug, prio in [("woven-labels", "0.9"), ("care-labels", "0.9"),
                   ("apparel-packaging-bags", "0.9"), ("custom-paper-bags", "0.9"),
                   ("brochure-printing", "0.8")]:
    loc = f"https://taigetag.com/en/{slug}.html"
    if loc in x:
        print("--   sitemap 已有", slug); continue
    entry = (f'  </url><url>\n    <loc>{loc}</loc>\n    <lastmod>2026-12-06</lastmod>\n'
             f'    <changefreq>monthly</changefreq>\n    <priority>{prio}</priority>\n')
    # 插到锚点前（保持 en/products.html 之后的一段位置）
    x = x.replace(anchor, entry + anchor)
    print("OK   sitemap +", slug)
SM.write_text(x, encoding="utf-8")
print("sitemap <loc> 数:", x.count("<loc>"))
