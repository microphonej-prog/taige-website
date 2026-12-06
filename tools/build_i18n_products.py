# -*- coding: utf-8 -*-
"""多语产品详情页生成器
用法：python tools/build_i18n_products.py <lang>
  lang ∈ ja ko fr es zh（zh=根目录繁中）
数据源：tools/i18n/<lang>.json
模板复用目标语种 products.html 的 header/footer，保证导航与语言切换一致。
"""
import json, pathlib, sys, html as H, re

R = pathlib.Path(__file__).resolve().parent.parent
SLUGS = ["hang-tags", "woven-labels", "care-labels",
         "apparel-packaging-bags", "custom-paper-bags", "brochure-printing"]

# 各语种：目录前缀、<html lang>、hreflang 码、术语条、相对资源前缀
LANGS = {
    "en": dict(dir="en", html="en", hl="en", up="../", terms=None),
    "ja": dict(dir="ja", html="ja", hl="ja", up="../", terms={
        "MOQ": ("最小ロット", "1デザイン1,000枚から"), "MOV": ("最低受注金額", "USD 100"),
        "sample": ("サンプル", "7〜10営業日"), "bulk": ("量産", "15〜25営業日"),
        "fee": ("サンプル代", "量産時に充当（実質返金）")}),
    "ko": dict(dir="ko", html="ko", hl="ko", up="../", terms={
        "MOQ": ("최소 주문량", "디자인당 1,000개부터"), "MOV": ("최소 주문 금액", "USD 100"),
        "sample": ("샘플", "7~10영업일"), "bulk": ("양산", "15~25영업일"),
        "fee": ("샘플비", "양산 시 차감(실질 환급)")}),
    "fr": dict(dir="fr", html="fr", hl="fr", up="../", terms={
        "MOQ": ("Quantité minimum", "à partir de 1 000 pièces par modèle"), "MOV": ("Montant minimum", "USD 100"),
        "sample": ("Échantillon", "7 à 10 jours ouvrés"), "bulk": ("Production", "15 à 25 jours ouvrés"),
        "fee": ("Frais d'échantillon", "déduits de la commande")}),
    "es": dict(dir="es", html="es", hl="es", up="../", terms={
        "MOQ": ("Cantidad mínima", "desde 1.000 unidades por modelo"), "MOV": ("Pedido mínimo", "USD 100"),
        "sample": ("Muestra", "7 a 10 días laborables"), "bulk": ("Producción", "15 a 25 días laborables"),
        "fee": ("Coste de muestra", "se descuenta del pedido")}),
    "zh": dict(dir="", html="zh-Hant", hl="zh-Hant", up="", terms={
        "MOQ": ("起訂量", "每款 1,000 件起"), "MOV": ("最低訂單金額", "USD 100"),
        "sample": ("打樣", "7–10 個工作日"), "bulk": ("大貨", "15–25 個工作日"),
        "fee": ("打樣費", "大貨時抵扣")}),
}
TERMS_EN = {"MOQ": ("MOQ", "From 1,000 pcs per design"), "MOV": ("Min. order value MOV", "USD 100"),
            "sample": ("Sampling", "7–10 working days"), "bulk": ("Production", "15–25 working days"),
            "fee": ("Sample Fee", "Refundable (deducted from order)")}

ORG = {
 "@type": "Organization",
 "@id": "https://taigetag.com/#organization",
 "name": "東莞市泰閣包装製品有限公司 (Dongguan Tage Packaging Products Co., Ltd.)",
 "alternateName": "TAGE Packaging",
 "url": "https://taigetag.com/",
 "logo": "https://taigetag.com/images/hero-bg.jpg",
 "email": "sales@taigetag.com",
 "address": {"@type": "PostalAddress", "streetAddress": "虎門鎮連升路143號連升廣場2棟1042室",
             "addressLocality": "東莞市", "addressRegion": "廣東省", "addressCountry": "CN"},
}


def e(s):
    return H.escape(str(s), quote=False)


def eattr(s):
    return H.escape(str(s), quote=True)


def page_url(lang, slug):
    d = LANGS[lang]["dir"]
    return f"https://taigetag.com/{d + '/' if d else ''}{slug}.html"


def hreflang_block(slug):
    out = []
    for L in ("zh", "en", "ja", "ko", "fr", "es"):
        out.append(f'<link rel="alternate" hreflang="{LANGS[L]["hl"]}" href="{page_url(L, slug)}">')
    out.append(f'<link rel="alternate" hreflang="x-default" href="{page_url("en", slug)}">')
    return "\n".join(out)


def header_footer(lang):
    src = R / LANGS[lang]["dir"] / "products.html" if LANGS[lang]["dir"] else R / "products.html"
    s = src.read_text(encoding="utf-8")
    h = re.search(r"<header class=\"site-header\">.*?</header>", s, re.S).group(0)
    f = re.search(r"<footer class=\"site-footer\">.*?</footer>", s, re.S).group(0)
    return h, f


def render(lang, data):
    L = LANGS[lang]
    up = L["up"]
    terms = L["terms"] or TERMS_EN
    out = []
    for slug in SLUGS:
        p = data["pages"][slug]
        title, desc = p["title"], p["desc"]
        canon = page_url(lang, slug)
        crumbs = p["crumb"]
        crumb_html = ' <span class="sep">/</span> '.join(
            [f'<a href="index.html">{e(crumbs[0])}</a>', f'<a href="products.html">{e(crumbs[1])}</a>', e(crumbs[2])])

        ld = {
            "@context": "https://schema.org",
            "@graph": [
                ORG,
                {"@type": "WebPage", "@id": canon + "#webpage", "url": canon, "name": title,
                 "inLanguage": L["hl"], "isPartOf": {"@id": "https://taigetag.com/#website"}},
                {"@type": "BreadcrumbList", "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": crumbs[0], "item": f"https://taigetag.com/{L['dir'] + '/' if L['dir'] else ''}"},
                    {"@type": "ListItem", "position": 2, "name": crumbs[1], "item": f"https://taigetag.com/{L['dir'] + '/' if L['dir'] else ''}products.html"},
                    {"@type": "ListItem", "position": 3, "name": p["h1"], "item": canon}]},
                {"@type": "FAQPage", "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in p["faq"]]},
            ],
        }

        items = "\n".join(f'        <li><strong>{e(b)}</strong> — {e(t)}</li>' for b, t in p["types"]["items"])
        mrows = "\n".join("        <tr>" + "".join(f"<td>{e(c)}</td>" for c in row) + "</tr>"
                          for row in p["matrix"]["rows"])
        mhead = "".join(f"<th>{e(c)}</th>" for c in p["matrix"]["headers"])
        srows = "\n".join("        <tr>" + "".join(f"<td>{e(c)}</td>" for c in row) + "</tr>"
                          for row in p["specs"]["rows"])
        shead = "".join(f"<th>{e(c)}</th>" for c in p["specs"]["headers"])
        steps = "\n".join(f'        <div class="step"><h3>{e(h3)}</h3><p>{e(t)}</p></div>' for h3, t in p["process"]["steps"])
        faq_more = "\n      ".join(f'<h3>{e(q)}</h3>\n      <p>{e(a)}</p>' for q, a in p.get("faq_more", []))
        rel = "\n".join(f'        <li><a href="{eattr(href)}">{e(txt)}</a></li>' for href, txt in p["related"]["items"])
        terms_html = "\n".join(
            f'        <div class="terms-item"><div class="t-label">{e(lab)}</div><div class="t-value">{e(val)}</div></div>'
            for lab, val in [terms["MOQ"], terms["MOV"], terms["sample"], terms["bulk"], terms["fee"]])

        html = f"""<!DOCTYPE html>
<html lang="{L['html']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}</title>
<meta name="description" content="{eattr(desc)}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='20' fill='%23d99a2b'/><text x='50' y='68' font-size='52' text-anchor='middle' fill='%2316222e' font-family='Arial' font-weight='800'>T</text></svg>">
<link rel="stylesheet" href="{up}css/style.css?v=13">
<link rel="canonical" href="{canon}">
{hreflang_block(slug)}
<meta property="og:type" content="website">
<meta property="og:site_name" content="TAGE Packaging">
<meta property="og:title" content="{eattr(title)}">
<meta property="og:description" content="{eattr(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="https://taigetag.com/images/{p.get('img', 'custom-garment-hang-tags-silk-screen.webp')}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
</head>
<body>

{data["_header"]}

<main>
  <section class="page-hero banner-products">
    <div class="container">
      <div class="crumb">{crumb_html}</div>
      <h1>{e(p["h1"])}</h1>
      <p>{e(p["intro"])}</p>
      <p style="margin-top:22px;"><a class="btn btn-amber" href="contact.html">{e(p["cta"])}</a> <a class="btn btn-ghost" href="#specs">{e(p.get("cta2", "Specifications"))}</a></p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <div class="kicker">{e(p["types"]["kicker"])}</div>
        <h2>{e(p["types"]["h2"])}</h2>
        <p>{e(p["types"]["lead"])}</p>
      </div>
      <ul class="detail-list">
{items}
      </ul>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <div class="section-head">
        <div class="kicker">{e(p["matrix"]["kicker"])}</div>
        <h2>{e(p["matrix"]["h2"])}</h2>
        <p>{e(p["matrix"]["lead"])}</p>
      </div>
      <table class="spec-table">
        <tr>{mhead}</tr>
{mrows}
      </table>
      <p class="terms-note">{e(p["matrix"].get("note", ""))}</p>
    </div>
  </section>

  <section class="section" id="specs">
    <div class="container">
      <div class="section-head">
        <div class="kicker">{e(p["specs"]["kicker"])}</div>
        <h2>{e(p["specs"]["h2"])}</h2>
      </div>
      <table class="spec-table">
        <tr>{shead}</tr>
{srows}
      </table>
      <div class="terms-strip">
{terms_html}
      </div>
      <p class="terms-note">{e(p["specs"].get("note", ""))}</p>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <div class="section-head">
        <div class="kicker">{e(p["process"]["kicker"])}</div>
        <h2>{e(p["process"]["h2"])}</h2>
      </div>
      <div class="process">
{steps}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <div class="kicker">{e(p["faq_head"]["kicker"])}</div>
        <h2>{e(p["faq_head"]["h2"])}</h2>
      </div>
      {faq_more}
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <div class="section-head">
        <div class="kicker">{e(p["related"]["kicker"])}</div>
        <h2>{e(p["related"]["h2"])}</h2>
      </div>
      <ul class="detail-list">
{rel}
      </ul>
    </div>
  </section>

  <section class="cta banner-cta">
    <div class="container">
      <h2>{e(p["cta_block"]["h2"])}</h2>
      <p>{e(p["cta_block"]["p"])}</p>
      <a class="btn btn-amber" href="contact.html">{e(p["cta"])}</a>
    </div>
  </section>
</main>

{data["_footer"]}

<button class="assist-fab" id="assistFab" type="button" aria-label="Ask">💬<span class="assist-badge"></span></button>
<div class="assist-panel" id="assistPanel">
  <div class="assist-head">TAGE Assist <span class="assist-dot"></span><span class="st" id="assistStatus">Online</span><button class="assist-close" id="assistClose" type="button" aria-label="Close">✕</button></div>
  <div class="assist-body" id="assistBody"></div>
  <div class="assist-quick" id="assistQuick"></div>
  <div class="assist-foot"><input id="assistInput" type="text" autocomplete="off"><button id="assistSend" type="button">Send</button></div>
</div>

<script src="{up}js/main.js?v=68"></script>
<script src="{up}js/assist.js?v=52"></script>
</body>
</html>
"""
        outpath = (R / L["dir"] / f"{slug}.html") if L["dir"] else (R / f"{slug}.html")
        outpath.parent.mkdir(parents=True, exist_ok=True)
        outpath.write_text(html, encoding="utf-8")
        print(f"OK  {L['dir'] or '.'}/{slug}.html  ({len(html)//1024} KB)")


def main():
    lang = sys.argv[1]
    data = json.loads((R / "tools" / "i18n" / f"{lang}.json").read_text(encoding="utf-8"))
    data["_header"], data["_footer"] = header_footer(lang)
    render(lang, data)


if __name__ == "__main__":
    main()
