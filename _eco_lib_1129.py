# -*- coding: utf-8 -*-
"""本轮（2026-11-29 08:00）环保×辅料文章的骨架装配器。

从最近一篇成品文章抽取 style / header / footer 尾部，拼装新文章页。
所有可见文本走 data-zh/en/fr/es/ja/ko 六属性，默认中文（繁）。
"""
import html
import re

TEMPLATE = "blog/plastic-free-hang-tag-attachment-guide.html"
LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
DATE_ZH = "2026年11月29日"
DATE_EN = "November 29, 2026"
DATE_FR = "29 novembre 2026"
DATE_ES = "29 de noviembre de 2026"
DATE_JA = "2026年11月29日"
DATE_KO = "2026년 11월 29일"


def esc(v):
    """属性值与可见文本统一转义：内部禁裸双引号。"""
    return html.escape(v, quote=True)


def attrs(dd, skip=()):
    out = []
    for l in LANGS:
        if l in skip:
            continue
        out.append('data-%s="%s"' % (l, esc(dd[l])))
    return " ".join(out)


def load_template():
    s = open(TEMPLATE, encoding="utf-8").read()
    style = re.search(r"<style>.*?</style>", s, re.S).group(0)
    header = re.search(r'<header class="site-header">.*?</header>', s, re.S).group(0)
    tail = s[s.index('<footer class="site-footer">'):]
    return style, header, tail


def hreflang_block(slug):
    base = "https://taigetag.com/"
    rows = [
        ('zh-Hant', "blog/" + slug),
        ("en", "en/blog/" + slug),
        ("fr", "fr/blog/" + slug),
        ("es", "es/blog/" + slug),
        ("ja", "ja/blog/" + slug),
        ("ko", "ko/blog/" + slug),
    ]
    lines = ['<link rel="canonical" href="%sblog/%s">' % (base, slug)]
    for code, path in rows:
        lines.append('<link rel="alternate" hreflang="%s" href="%s%s">' % (code, base, path))
    lines.append('<link rel="alternate" hreflang="x-default" href="%sblog/%s">' % (base, slug))
    return "\n".join(lines)


def jsonld(slug, art):
    base = "https://taigetag.com/blog/" + slug
    return """<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@graph": [
  {
   "@id": "https://taigetag.com/#organization",
   "@type": "Organization",
   "name": "\u6771\u839e\u5e02\u6cf0\u95a3\u5305\u88c5\u88fd\u54c1\u6709\u9650\u516c\u53f8 (Dongguan Tage Packaging Products Co., Ltd.)",
   "alternateName": "TAGE Packaging",
   "url": "https://taigetag.com/",
   "logo": "https://taigetag.com/images/hero-bg.jpg",
   "email": "sales@taigetag.com",
   "address": {
    "@type": "PostalAddress",
    "streetAddress": "\u864e\u9580\u93ae\u9023\u5347\u8def143\u865f\u9023\u5347\u5ee3\u5834\u0032\u68df1042\u5ba4",
    "addressLocality": "\u6771\u839e\u5e02",
    "addressRegion": "\u5ee3\u6771\u7701",
    "addressCountry": "CN"
   }
  },
  {
   "@type": "BreadcrumbList",
   "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "\u9996\u9801", "item": "https://taigetag.com/"},
    {"@type": "ListItem", "position": 2, "name": "\u8f14\u6599 FAQ", "item": "https://taigetag.com/blog/index.html"},
    {"@type": "ListItem", "position": 3, "name": __H1__, "item": __URL__}
   ]
  },
  {
   "@type": "Article",
   "headline": __H1__,
   "url": __URL__,
   "inLanguage": ["zh-Hant", "en", "fr", "es", "ja", "ko"],
   "publisher": {"@id": "https://taigetag.com/#organization"},
   "author": {"@id": "https://taigetag.com/#organization"},
   "mainEntityOfPage": __URL__
  }
 ]
}
</script>""".replace("__H1__", '"%s"' % art["h1"]["zh"].replace('"', "'")).replace("__URL__", '"%s"' % base)


def render_block(kind, payload, out):
    if kind == "p":
        out.append('      <p %s>%s</p>' % (attrs(payload), esc(payload["zh"])))
    elif kind == "h2":
        out.append('      <h2 %s>%s</h2>' % (attrs(payload), esc(payload["zh"])))
    elif kind == "h3":
        out.append('      <h3 %s>%s</h3>' % (attrs(payload), esc(payload["zh"])))
    elif kind == "callout":
        out.append('      <div class="callout" %s>%s</div>' % (attrs(payload), esc(payload["zh"])))
    elif kind == "ul":
        out.append("      <ul>")
        for it in payload:
            out.append("        <li %s>%s</li>" % (attrs(it), esc(it["zh"])))
        out.append("      </ul>")
    elif kind == "table":
        head, rows = payload
        out.append("      <table>")
        out.append("        <thead>")
        out.append("          <tr>")
        for h in head:
            out.append("            <th %s>%s</th>" % (attrs(h), esc(h["zh"])))
        out.append("          </tr>")
        out.append("        </thead>")
        out.append("        <tbody>")
        for r in rows:
            out.append("          <tr>")
            for c in r:
                out.append("            <td %s>%s</td>" % (attrs(c), esc(c["zh"])))
            out.append("          </tr>")
        out.append("        </tbody>")
        out.append("      </table>")
    else:
        raise ValueError(kind)


def build(art):
    style, header, tail = load_template()
    slug = art["slug"]
    out = []
    out.append("<!DOCTYPE html>")
    out.append('<html lang="zh-Hant">')
    out.append("<head>")
    out.append('<meta charset="UTF-8">')
    out.append('<meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">')
    out.append('<meta http-equiv="Pragma" content="no-cache">')
    out.append('<meta http-equiv="Expires" content="0">')
    out.append('<meta name="viewport" content="width=device-width, initial-scale=1.0">')
    out.append('<title %s>%s</title>' % (attrs(art["title"]), esc(art["title"]["zh"])))
    out.append('<meta name="description" %s content="%s">' % (attrs(art["desc"]), esc(art["desc"]["zh"])))
    out.append('<link rel="icon" href="data:image/svg+xml,<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 100 100\'><rect width=\'100\' height=\'100\' rx=\'20\' fill=\'%23d99a2b\'/><text x=\'50\' y=\'68\' font-size=\'52\' text-anchor=\'middle\' fill=\'%2316222e\' font-family=\'Arial\' font-weight=\'800\'>T</text></svg>">')
    out.append('<link rel="stylesheet" href="../css/style.css?v=11">')
    out.append(hreflang_block(slug))
    out.append(style)
    out.append(jsonld(slug, art))
    out.append("</head>")
    out.append("<body>")
    out.append("")
    out.append(header)
    out.append("")
    out.append("<main>")
    out.append('  <section class="page-hero banner-products random-bg" data-bg="../images/hero-bg-user1.jpg,../images/hero-bg-user2.jpg,../images/hero-bg-user3.jpg,../images/hero-bg-user4.jpg,../images/hero-bg-user5.jpg,../images/hero-bg-user6.jpg,../images/banner-products.jpg">')
    out.append('    <div class="container">')
    out.append('      <div class="crumb"><a href="../index.html" data-zh="首頁" data-fr="Accueil" data-es="Inicio" data-en="Home" data-ja="ホーム" data-ko="홈">首頁</a> / <a href="index.html" data-zh="輔料 FAQ" data-fr="FAQ Accessoires" data-es="FAQ Accesorios" data-en="Trims FAQ" data-ja="副資材 FAQ" data-ko="부자재 FAQ">輔料 FAQ</a> / <span %s>%s</span></div>' % (attrs(art["crumb"]), esc(art["crumb"]["zh"])))
    out.append('      <h1 %s>%s</h1>' % (attrs(art["h1"]), esc(art["h1"]["zh"])))
    meta = {"zh": "泰閣包裝 · 更新於 " + DATE_ZH, "en": "By TAGE Packaging · Updated " + DATE_EN,
            "fr": "Par TAGE Packaging · Mis à jour le " + DATE_FR, "es": "Por TAGE Packaging · Actualizado el " + DATE_ES,
            "ja": "泰閣包装 · " + DATE_JA + "更新", "ko": "TAGE 패키징 · " + DATE_KO + " 업데이트"}
    out.append('      <p %s>%s</p>' % (attrs(meta), esc(meta["zh"])))
    out.append("    </div>")
    out.append("  </section>")
    out.append("")
    out.append('  <section class="article-body">')
    out.append('    <div class="container">')
    out.append("")
    for kind, payload in art["blocks"]:
        render_block(kind, payload, out)
        out.append("")
    # 相关文章
    out.append('      <h2 data-zh="相關文章" data-en="Related Reading" data-fr="À lire aussi" data-es="Lecturas relacionadas" data-ja="関連記事" data-ko="관련 글">相關文章</h2>')
    out.append("      <ul>")
    for href, lab in art["related"]:
        out.append('        <li><a href="%s" %s>%s</a></li>' % (href, attrs(lab), esc(lab["zh"])))
    out.append("      </ul>")
    out.append("")
    out.append('      <div class="cta-box">')
    cta_p = art["cta"]["p"]
    cta_b = art["cta"]["btn"]
    out.append('        <p %s>%s</p>' % (attrs(cta_p), esc(cta_p["zh"])))
    out.append('        <a class="cta-btn" href="../contact.html" %s>%s</a>' % (attrs(cta_b), esc(cta_b["zh"])))
    out.append("      </div>")
    out.append("")
    out.append("    </div>")
    out.append("  </section>")
    out.append("</main>")
    out.append("")
    out.append(tail)
    path = "blog/" + slug
    open(path, "w", encoding="utf-8", newline="").write("\n".join(out))
    return path
