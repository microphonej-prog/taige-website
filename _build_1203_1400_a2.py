# -*- coding: utf-8 -*-
"""2026-12-03 14:00 每日 FAQ（环保×辅料）第二篇
主题池：2) 环保法规与合规
过度包装红线：韩国空隙比、日本层数与欧盟 2030 上限（服装包装袋 / 纸袋 / 衣架袋）
slug = overpackaging-limits-korea-japan-garment-bags
英文主稿 → zh/fr/es/ja/ko 从英文翻译。de/pt 已下线，不生成。
"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
TEMPLATE = "blog/cbam-metal-trims-carbon-data.html"
OLD_TITLE_ZH = "CBAM 與金屬輔料：鋼製鈕扣、鉚釘與氣眼的碳數據怎麼給"
OLD_SLUG = "cbam-metal-trims-carbon-data"

M = {
    "zh": "泰閣包裝 · 更新於 2026年12月3日",
    "en": "By TAGE Packaging · Updated December 3, 2026",
    "fr": "Par TAGE Packaging · Mis à jour le 3 décembre 2026",
    "es": "Por TAGE Packaging · Actualizado el 3 de diciembre de 2026",
    "ja": "泰閣包装 · 2026年12月3日更新",
    "ko": "TAGE 패키징 · 2026년 12월 3일 업데이트",
}


def esc(v):
    v = re.sub(r'&(?!(?:amp|quot|lt|gt|#x27|#\d+);)', '&amp;', v)
    return v.replace('"', '&quot;')


def A(d):
    return ' '.join('data-%s="%s"' % (l, esc(d[l])) for l in LANGS)


def render(items):
    out = []
    for kind, data in items:
        if kind == "p":
            out.append('      <p %s>%s</p>' % (A(data), esc(data["zh"])))
        elif kind == "h2":
            out.append('      <h2 %s>%s</h2>' % (A(data), esc(data["zh"])))
        elif kind == "callout":
            out.append('      <div class="callout" %s>%s</div>' % (A(data), esc(data["zh"])))
        elif kind == "ul":
            out.append('      <ul>')
            for li in data:
                out.append('        <li %s>%s</li>' % (A(li), esc(li["zh"])))
            out.append('      </ul>')
        elif kind == "cta":
            pd, bd = data["p"], data["btn"]
            out.append('      <div class="cta-box">')
            out.append('        <p %s>%s</p>' % (A(pd), esc(pd["zh"])))
            out.append('        <a class="cta-btn" href="../contact.html" %s>%s</a>' % (A(bd), esc(bd["zh"])))
            out.append('      </div>')
        elif kind == "table":
            head, rows = data
            out.append('      <table>')
            out.append('        <thead>')
            out.append('          <tr>')
            for c in head:
                out.append('            <th %s>%s</th>' % (A(c), esc(c["zh"])))
            out.append('          </tr>')
            out.append('        </thead>')
            out.append('        <tbody>')
            for r in rows:
                out.append('          <tr>')
                for c in r:
                    out.append('            <td %s>%s</td>' % (A(c), esc(c["zh"])))
                out.append('          </tr>')
            out.append('        </tbody>')
            out.append('      </table>')
    return "\n".join(out)


def build_page(slug, title, desc, crumb_cat, h1, meta_line, body_html, out_path):
    t = open(TEMPLATE, encoding="utf-8").read()
    body_html = body_html.rstrip()
    if body_html.endswith("</main>"):
        body_html = body_html[: -len("</main>")].rstrip()

    t, n = re.subn(r'  <section class="article-body">.*?</main>', body_html + "\n</main>", t, count=1, flags=re.S)
    assert n == 1, "body region"

    title_tag = '<title %s>%s</title>' % (A(title), esc(title["zh"]))
    t, n = re.subn(r'<title[^>]*>.*?</title>', lambda m: title_tag, t, count=1, flags=re.S)
    assert n == 1, "title"

    desc_tag = '<meta name="description" %s content="%s">' % (A(desc), esc(desc["zh"]))
    t, n = re.subn(r'<meta name="description"[^\n]*?>', lambda m: desc_tag, t, count=1)
    assert n == 1, "desc"

    span = '<span %s>%s</span>' % (A(crumb_cat), esc(crumb_cat["zh"]))
    t, n = re.subn(r'<span data-zh="[^"]*"[^>]*>[^<]*</span>', lambda m: span, t, count=1)
    assert n == 1, "crumb span"

    h1_tag = '<h1 %s>%s</h1>' % (A(h1), esc(h1["zh"]))
    t, n = re.subn(r'<h1[^>]*>.*?</h1>', lambda m: h1_tag, t, count=1, flags=re.S)
    assert n == 1, "h1"

    meta_tag = '<p %s>%s</p>' % (A(meta_line), esc(meta_line["zh"]))
    t, n = re.subn(r'<p data-zh="泰閣包裝 · 更新於[^>]*>[^<]*</p>', lambda m: meta_tag, t, count=1)
    assert n == 1, "meta line"

    t = t.replace(OLD_SLUG + ".html", slug + ".html")
    t, n = re.subn(re.escape(OLD_TITLE_ZH), lambda m: esc(title["zh"]), t)
    assert n == 2, "json-ld headline+breadcrumb: %d" % n

    open(out_path, "w", encoding="utf-8", newline="").write(t)
    print("wrote", out_path, len(t.encode("utf-8")), "bytes")


T2 = {
    "zh": "過度包裝紅線：韓國空隙比、日本層數與歐盟 2030 上限｜服裝包裝袋｜TAGE",
    "en": "Sustainable Custom Garment Bags: Korea and Japan Overpacking Limits | TAGE",
    "fr": "Sacs vêtement sur-emballés : limites en Corée, au Japon et en UE | TAGE",
    "es": "Bolsas de prenda y sobreembalaje: límites en Corea, Japón y la UE | TAGE",
    "ja": "過大包装の上限：韓国の空間比率・日本の層数・EU 2030 規制と衣料用袋｜TAGE",
    "ko": "과대포장 상한: 한국 공간비율·일본 포장 횟수·EU 2030 규제와 의류 포장백 | TAGE",
}
D2 = {
    "zh": "韓國把包裝空隙比壓在 20%、層數 2 層以內，日本把衣架袋列入 12 個收費品類，歐盟 2030 起對電商包裝設 50% 空隙上限——服裝袋與紙袋該怎麼改。",
    "en": "Korea caps void space at 20 percent and two layers, Japan lists garment covers among twelve charged items, and the EU sets a 50 percent ceiling in 2030.",
    "fr": "La Corée plafonne le vide d'emballage à 20 % et deux couches, le Japon taxe les housses de vêtement, l'UE fixe 50 % en 2030.",
    "es": "Corea limita el hueco de embalaje al 20 % y dos capas, Japón cobra las fundas de prenda y la UE fija un 50 % en 2030.",
    "ja": "韓国は空隙率 20%・2 層まで、日本は衣類用カバーを有料 12 品目に、EU は 2030 年に空隙率 50% の上限を設けます。袋の設計をどう合わせるか整理します。",
    "ko": "한국은 포장 공간비율 20%·2회 이내, 일본은 의류 커버를 유료 12품목에, EU는 2030년 공간비율 50% 상한을 둡니다. 봉투 설계를 어떻게 맞출지 정리합니다.",
}
CAT2 = {
    "zh": "環保法規與合規", "en": "Regulation and Compliance", "fr": "Réglementation et conformité",
    "es": "Normativa y cumplimiento", "ja": "環境規制とコンプライアンス", "ko": "환경 규제와 컴플라이언스",
}
H1_2 = {
    "zh": "過度包裝是可以量出來的：韓國空隙比、日本層數與歐盟 2030 上限",
    "en": "Overpacking Is Measurable: Korea Void Ratio, Japan Layers and the EU 2030 Ceiling",
    "fr": "Le sur-emballage se mesure : vide en Corée, couches au Japon, plafond UE 2030",
    "es": "El sobreembalaje se mide: hueco en Corea, capas en Japón, techo UE 2030",
    "ja": "過大包装は測れる：韓国の空隙率、日本の層数、EU 2030 の上限",
    "ko": "과대포장은 측정됩니다: 한국 공간비율, 일본 포장 횟수, EU 2030 상한",
}

BODY2 = [
    ("p", {
        "zh": "品牌要一隻「看起來大方」的服裝袋：袋身比衣服寬 4 cm、內襯一張卡紙、外面再套一層透明膠袋，最後放進手提紙袋。這套組合在過去叫質感，現在叫可測量的風險。韓國把包裝空隙率壓在 20% 以內、層數 2 層以內並實際抽查；日本把衣架袋（衣類用カバー）與衣架列入 12 個必須收費或提供替代的特定塑料製品；歐盟 2030 年起對電商與組合包裝設 50% 空隙率上限。過度包裝不再是審美問題，而是三個數字：空隙率、層數、克重。",
        "en": "A brand wants a generous-looking garment bag: 4 cm wider than the garment, a card insert inside, a clear poly bag over it, and the whole thing dropped into a carrier bag. That combination used to read as quality. Now it reads as a measurable risk. Korea caps packaging void space at 20 percent and layers at two, and inspects it. Japan lists the garment cover and the hanger among twelve single-use plastic products that retailers must charge for or replace. From 2030 the EU sets a 50 percent void-space ceiling for e-commerce and grouped packaging. Overpacking is no longer a matter of taste; it comes down to three numbers: void ratio, layer count and basis weight.",
        "fr": "Une marque veut une housse de vêtement généreuse : 4 cm plus large que le vêtement, une carte à l'intérieur, un sac plastique transparent par-dessus, le tout glissé dans un sac papier. Ce montage passait pour du soin. Il se lit désormais comme un risque mesurable. La Corée plafonne le vide d'emballage à 20 % et les couches à deux, et contrôle. Le Japon inscrit la housse de vêtement et le cintre parmi douze produits plastiques à usage unique que les distributeurs doivent facturer ou remplacer. À partir de 2030, l'UE fixe un plafond de 50 % de vide pour les emballages e-commerce et groupés. Le sur-emballage n'est plus une affaire de goût : ce sont trois chiffres — taux de vide, nombre de couches, grammage.",
        "es": "Una marca quiere una bolsa de prenda generosa: 4 cm más ancha que la prenda, un cartón dentro, una bolsa de plástico transparente encima y el conjunto dentro de una bolsa de papel. Ese montaje se leía como cuidado. Ahora se lee como un riesgo medible. Corea limita el hueco de embalaje al 20 % y las capas a dos, y lo inspecciona. Japón incluye la funda de prenda y la percha entre doce productos plásticos de un solo uso que el comercio debe cobrar o sustituir. Desde 2030 la UE fija un techo del 50 % de hueco para envases de comercio electrónico y agrupados. El sobreembalaje ya no es cuestión de gusto: son tres cifras —hueco, capas y gramaje.",
        "ja": "ブランドは「ゆとりのある」衣類袋を求めます。衣類より 4 cm 広い袋、中に台紙、外に透明ポリ袋、最後に手提げ紙袋。かつては上質さでしたが、今は測定可能なリスクです。韓国は包装の空隙率を 20% 以下、包装回数を 2 回以内に制限し、実際に検査します。日本は衣類用カバーとハンガーを、小売が有料化または代替提供を迫られる特定プラスチック使用製品 12 品目に含めました。EU は 2030 年から EC と組合せ包装に空隙率 50% の上限を設けます。過大包装は美意識ではなく、空隙率・層数・坪量という三つの数字の問題です。",
        "ko": "브랜드는 '넉넉해 보이는' 의류 봉투를 원합니다. 옷보다 4 cm 넓은 봉투, 안에 대지, 겉에 투명 비닐, 마지막으로 종이 쇼핑백. 예전에는 고급스러움이었지만 지금은 측정 가능한 위험입니다. 한국은 포장 공간비율을 20% 이하, 포장 횟수를 2회 이내로 제한하고 실제로 점검합니다. 일본은 의류 커버와 옷걸이를 소매가 유료화하거나 대체 제공해야 하는 특정 플라스틱 사용제품 12품목에 넣었습니다. EU는 2030년부터 전자상거래·조합 포장에 공간비율 50% 상한을 둡니다. 과대포장은 미적 문제가 아니라 공간비율·층수·평량 세 숫자의 문제입니다.",
    }),
    ("h2", {
        "zh": "一、空隙率怎麼算：把「看起來大方」換成百分比",
        "en": "1. How void ratio is calculated",
        "fr": "1. Comment se calcule le taux de vide",
        "es": "1. Cómo se calcula el hueco",
        "ja": "1. 空隙率の計算方法",
        "ko": "1. 공간비율 계산법",
    }),
    ("p", {
        "zh": "各國算法一致：空隙率等於包裝內部容積減去內容物容積，再除以包裝內部容積，乘 100%。一隻 30×40×8 cm 的服裝袋內腔約 9,600 cm³，一件摺好的襯衫實測約 5,800 cm³，空隙率就是 (9600−5800)/9600 ≈ 39.6%——在韓國已經超標一倍。要壓到 20% 以內，袋腔得收到 7,250 cm³ 左右，等於把袋寬從 30 cm 收到 26 cm、厚度從 8 cm 收到 6.5 cm。這就是為什麼「袋子放寬一點比較好裝」和「空隙比合規」永遠在拉扯：前者是車間效率，後者是法規數字，只有把尺寸按 10 mm 步進重排，兩邊才可能同時成立。",
        "en": "The arithmetic is the same everywhere: void ratio equals the internal packaging volume minus the product volume, divided by the internal packaging volume, times 100. A 30 by 40 by 8 cm garment bag holds about 9,600 cm³; a folded shirt measures around 5,800 cm³, so the void ratio is (9600 minus 5800) over 9600, roughly 39.6 percent — double the Korean ceiling. To reach 20 percent the bag cavity has to come down to about 7,250 cm³, which means narrowing the width from 30 to 26 cm and the gusset from 8 to 6.5 cm. That is why a roomier bag for packing speed and a compliant void ratio will always pull against each other: one is a line-efficiency number, the other a legal one, and they only meet when dimensions are re-cut in 10 mm steps.",
        "fr": "Le calcul est partout le même : le taux de vide égale le volume interne de l'emballage moins le volume du produit, divisé par le volume interne, fois 100. Une housse de 30 × 40 × 8 cm offre environ 9 600 cm³ ; une chemise pliée mesure près de 5 800 cm³, soit un vide de (9600 moins 5800) sur 9600, environ 39,6 % — le double du plafond coréen. Pour descendre à 20 %, la cavité doit tomber à environ 7 250 cm³ : largeur de 30 à 26 cm, soufflet de 8 à 6,5 cm. Voilà pourquoi une poche large pour la vitesse de conditionnement et un taux de vide conforme se contredisent : l'un est un chiffre d'atelier, l'autre un chiffre réglementaire, et ils ne se rejoignent qu'en recoupant les dimensions par pas de 10 mm.",
        "es": "La aritmética es la misma en todas partes: el hueco equivale al volumen interno del envase menos el volumen del producto, dividido por el volumen interno, por 100. Una funda de 30 × 40 × 8 cm da unos 9.600 cm³; una camisa doblada mide unos 5.800 cm³, así que el hueco es (9600 menos 5800) sobre 9600, cerca del 39,6 %, el doble del techo coreano. Para bajar al 20 % la cavidad debe quedar en unos 7.250 cm³: ancho de 30 a 26 cm y fuelle de 8 a 6,5 cm. Por eso una bolsa holgada para la velocidad de envasado y un hueco conforme se pelean: una cifra es de taller y la otra legal, y solo se encuentran recortando dimensiones en pasos de 10 mm.",
        "ja": "計算はどこでも同じです。空隙率は包装の内容積から内容物の体積を引き、内容積で割って 100 を掛けます。30×40×8 cm の衣類袋は約 9,600 cm³、畳んだシャツは実測約 5,800 cm³ なので、(9600 − 5800) ÷ 9600 で約 39.6%。韓国の上限のほぼ二倍です。20% 以下にするには内容積を約 7,250 cm³ まで下げ、幅を 30 cm から 26 cm、マチを 8 cm から 6.5 cm にする必要があります。詰めやすさと空隙率の適合が衝突するのは、前者が現場の効率、後者が法規の数字だからで、寸法を 10 mm 刻みで組み直すときにだけ両立します。",
        "ko": "계산은 어디서나 같습니다. 공간비율은 포장 내부 용적에서 내용물 용적을 빼고 내부 용적으로 나눈 뒤 100을 곱합니다. 30×40×8 cm 의류 봉투는 약 9,600 cm³, 접은 셔츠는 실측 약 5,800 cm³ 이므로 (9600 − 5800) ÷ 9600 으로 약 39.6%, 한국 상한의 두 배입니다. 20% 이하로 낮추려면 내부 용적을 약 7,250 cm³ 까지 줄여 폭을 30 cm 에서 26 cm, 거셋을 8 cm 에서 6.5 cm 로 줄여야 합니다. 넉넉한 봉투와 공간비율 준수가 충돌하는 이유는 하나는 현장 효율, 다른 하나는 법규 숫자이기 때문이며, 치수를 10 mm 단위로 다시 짜야 둘 다 성립합니다.",
    }),
    ("h2", {
        "zh": "二、韓國：20% 空隙比與 2 層上限，會真的查",
        "en": "2. Korea: a 20 percent void ratio, two layers, and real inspections",
        "fr": "2. Corée : 20 % de vide, deux couches, et de vrais contrôles",
        "es": "2. Corea: 20 % de hueco, dos capas y controles reales",
        "ja": "2. 韓国：空隙率 20%・2 層まで、実際に検査される",
        "ko": "2. 한국: 공간비율 20%·2회 이내, 실제 점검",
    }),
    ("p", {
        "zh": "韓國的法律基礎是《資源節約與回收促進法》（자원의 절약과 재활용촉진에 관한 법률）第 9 條，具體數值由環境部令《產品包裝材質與包裝方法標準》規定：多數商品的包裝空間比 20% 以下、包裝次數 2 次以內；加工食品更嚴，15% 與 1 次。所謂「包裝次數」指一層包裝算一次，袋中袋、袋外套盒都會累加，所以「衣服裝進膠袋、再放進紙袋」已經是 2 次，不能再加內襯卡紙框。抽查由環境公團與地方自治體執行，超標會被要求改善並可處罰。服裝屬於多數適用商品之一，但具體品類以環境部令附表為準——出貨前先確認你的品類在不在表內，比事後補救便宜得多。計量一律用 cm 與 g/m²。",
        "en": "The legal basis in Korea is article 9 of the Act on the Promotion of Saving and Recycling of Resources, with the numbers set in the Ministry of Environment ordinance on packaging material and method standards: for most products a void ratio of 20 percent or less and no more than two packaging layers, and for processed food a stricter 15 percent and one layer. A packaging layer counts each wrapper, so a poly bag inside a paper bag is already two layers and a card frame would be a third. Inspections are carried out by the Korea Environment Corporation and local governments, and exceeding the limit brings a corrective order and a penalty. Apparel is among the covered products, but the exact category list sits in the annex to the ordinance, so confirm your category before shipping; it is far cheaper than fixing it after inspection. Units are cm and g/m².",
        "fr": "En Corée, la base légale est l'article 9 de la loi sur l'économie et le recyclage des ressources, les valeurs étant fixées par l'arrêté du ministère de l'Environnement sur les matériaux et méthodes d'emballage : pour la plupart des produits un vide de 20 % au plus et deux couches maximum, et pour les aliments transformés 15 % et une couche. Chaque enveloppe compte comme une couche : un sac plastique dans un sac papier fait déjà deux couches, un cadre carton serait la troisième. Les contrôles sont menés par la Korea Environment Corporation et les collectivités, et le dépassement entraîne injonction de mise en conformité et sanction. L'habillement fait partie des produits visés, mais la liste précise figure en annexe de l'arrêté : vérifiez votre catégorie avant expédition. Unités : cm et g/m².",
        "es": "La base legal en Corea es el artículo 9 de la ley de ahorro y reciclaje de recursos, con las cifras fijadas por la orden del Ministerio de Medio Ambiente sobre materiales y métodos de embalaje: para la mayoría de productos un hueco del 20 % o menos y dos capas como máximo, y para alimentos procesados un 15 % y una capa. Cada envoltorio cuenta como capa: una bolsa de plástico dentro de una de papel ya son dos, y un marco de cartón sería la tercera. Las inspecciones las realizan la Korea Environment Corporation y los gobiernos locales, y el exceso conlleva orden de corrección y sanción. La confección está entre los productos cubiertos, pero la lista exacta está en el anexo de la orden: confirme su categoría antes de embarcar. Unidades: cm y g/m².",
        "ja": "韓国の法的根拠は資源の節約とリサイクル促進に関する法律 第 9 条で、数値は環境部令の製品包装材質・包装方法基準が定めます。多くの製品で空隙率 20% 以下、包装回数 2 回以内、加工食品はより厳しく 15%・1 回です。包装回数は包み一層ごとに数えるため、ポリ袋に入れて紙袋へ入れた時点で 2 回、台紙の枠を足せば 3 回になります。検査は韓国環境公団と地方自治体が行い、超過には改善命令と課徴金があり得ます。衣類は対象品目に含まれますが、詳細な品目は環境部令の別表によるため、出荷前に自分の品目を確認してください。単位は cm と g/m² です。",
        "ko": "한국의 법적 근거는 자원의 절약과 재활용촉진에 관한 법률 제9조이며, 수치는 환경부령 제품 포장재질·포장방법 기준이 정합니다. 대부분 제품은 공간비율 20% 이하, 포장 횟수 2회 이내이고 가공식품은 더 엄격해 15%·1회입니다. 포장 횟수는 겉포장 한 겹마다 세므로 비닐봉투에 넣어 종이봉투에 담으면 이미 2회, 대지 프레임을 더하면 3회가 됩니다. 점검은 한국환경공단과 지방자치단체가 하며 초과 시 개선명령과 과징금이 따릅니다. 봉투에 '친환경', '재활용 가능' 같은 문구를 넣으면 표시광고법상 입증 책임이 따르고, 품질 표시 의무도 함께 적용됩니다. 의류는 대상 품목에 포함되지만 세부 품목은 환경부령 별표를 따르므로 출하 전에 자기 품목을 확인하십시오. 단위는 cm 와 g/m² 입니다.",
    }),
    ("h2", {
        "zh": "三、日本：不是「過度包裝」四個字，是兩份清單",
        "en": "3. Japan: not one rule but two lists",
        "fr": "3. Japon : non pas une règle mais deux listes",
        "es": "3. Japón: no una norma sino dos listas",
        "ja": "3. 日本：「過大包装」という一言ではなく二つのリスト",
        "ko": "3. 일본: '과대포장' 한마디가 아니라 두 개의 목록",
    }),
    ("p", {
        "zh": "日本沒有單一條「空隙率」法規，實際約束來自兩份清單。第一是《容器包裝回收法》：年使用容器包裝超過 50 噸的特定事業者負再商品化義務，包裝層數越多、材質越雜，再商品化費率與內部作業成本越高。第二是《塑膠資源循環促進法》（令和 3 年法律第 60 號）：衣類用カバー（衣架袋）與ハンガー（衣架）被列入 12 個特定塑膠使用製品，零售端必須收費或提供替代方案——這也是為什麼日本品牌近年把「衣架袋另收費」寫進門店手冊。至於袋上印的「簡易包裝」「環境にやさしい」這類字樣，受景品表示法約束，必須有合理依據；品質表示與原産国等標示義務則另由家庭用品品質表示法與相關法令管。",
        "en": "Japan has no single void-ratio statute; the pressure comes from two lists. The first is the Containers and Packaging Recycling Law: a specified business using more than 50 tonnes of containers and packaging a year carries a take-back and recycling obligation, and every extra layer or mixed material raises both the recycling fee and the internal handling cost. The second is the Act on Promotion of Resource Circulation for Plastics (Act No. 60 of 2021), which places the garment cover and the hanger among twelve specified single-use plastic products that retailers must charge for or replace, which is why Japanese brands now write the garment-cover charge into store manuals. Wording such as simple packaging or environmentally friendly on the bag falls under the Act against Unjustifiable Premiums and Misleading Representations, and needs a substantiated basis; labelling duties such as composition and country of origin sit under the Household Goods Quality Labelling Act and related rules.",
        "fr": "Le Japon n'a pas de loi unique sur le taux de vide ; la pression vient de deux listes. D'abord la loi sur le recyclage des emballages : une entreprise utilisant plus de 50 tonnes d'emballages par an porte une obligation de reprise et de recyclage, et chaque couche ou matériau supplémentaire augmente la redevance et le coût interne. Ensuite la loi sur la promotion de la circulation des ressources plastiques (loi n° 60 de 2021), qui inscrit la housse de vêtement et le cintre parmi douze produits plastiques à usage unique que le commerce doit facturer ou remplacer — d'où les frais de housse inscrits dans les manuels de magasin. Les mentions emballage simple ou respectueux de l'environnement relèvent de la loi contre les primes injustifiables et les représentations trompeuses et exigent une justification ; les obligations de composition et d'origine relèvent de la loi sur l'étiquetage de qualité des biens de consommation.",
        "es": "Japón no tiene una ley única de hueco; la presión viene de dos listas. Primero, la ley de reciclaje de envases: una empresa que usa más de 50 toneladas de envases al año asume obligación de recogida y reciclaje, y cada capa o material extra eleva la tasa y el coste interno. Segundo, la ley de promoción de la circulación de recursos plásticos (ley n.º 60 de 2021), que incluye la funda de prenda y la percha entre doce productos plásticos de un solo uso que el comercio debe cobrar o sustituir, de ahí que las marcas japonesas cobren la funda en tienda. Frases como embalaje simple o respetuoso con el medio ambiente caen bajo la ley contra primas injustificables y representaciones engañosas y exigen justificación; las obligaciones de composición y origen dependen de la ley de etiquetado de calidad de bienes de consumo.",
        "ja": "日本に空隙率だけを定める単一法はなく、実務上の圧力は二つのリストから来ます。一つは容器包装リサイクル法で、年間 50 トン超の容器包装を使う特定事業者に再商品化義務があり、層や材質が増えるほど再商品化費用と社内工数が上がります。もう一つはプラスチック資源循環促進法（令和3年法律第60号）で、衣類用カバーとハンガーが特定プラスチック使用製品 12 品目に入り、小売は有料化か代替提供が必要です。だから日本のブランドは店舗手順書にカバー有料化を書き込みます。袋の「簡易包装」「環境にやさしい」といった文言は景品表示法の対象で合理的根拠が必要です。組成や原産国などの表示義務は家庭用品品質表示法と関連法令が担います。",
        "ko": "일본에는 공간비율만 정한 단일법이 없고 실무 압력은 두 목록에서 옵니다. 하나는 용기포장 재활용법으로 연간 50톤 초과 용기포장을 쓰는 특정사업자에게 재상품화 의무가 있고, 층과 재질이 늘수록 재상품화 요율과 내부 공수가 올라갑니다. 다른 하나는 플라스틱 자원순환 촉진법(令和3年法律第60号)으로 의류 커버와 옷걸이가 특정 플라스틱 사용제품 12품목에 들어 소매는 유료화나 대체 제공이 필요합니다. 그래서 일본 브랜드는 매장 매뉴얼에 커버 유료화를 적습니다. 봉투의 '간이 포장', '환경 친화적' 같은 문구는 경품표시법 대상으로 합리적 근거가 필요하고, 조성·원산지 등 표시 의무는 가정용품 품질표시법과 관련 법령이 담당합니다.",
    }),
    ("h2", {
        "zh": "四、歐盟：2030 年 50% 空隙率，先把「假底」與「雙層壁」寫進禁令",
        "en": "4. EU: a 50 percent ceiling from 2030, and false bottoms on the way out",
        "fr": "4. UE : 50 % en 2030, et la fin des faux fonds",
        "es": "4. UE: 50 % desde 2030 y el fin de los falsos fondos",
        "ja": "4. EU：2030 年に 50%、偽底と二重壁は対象外へ",
        "ko": "4. EU: 2030년 50%, 가짜 바닥과 이중벽 퇴출",
    }),
    ("p", {
        "zh": "歐盟《包裝與包裝廢棄物條例》PPWR（Regulation (EU) 2025/40）自 2026 年 8 月 12 日起適用，把包裝減量從建議變成義務：2030 年 1 月 1 日起，電商包裝、組合包裝與運輸包裝的空隙率不得超過 50%；同時禁止僅為增加觀感而設計的雙層壁、假底與其他非功能性結構。對服裝袋的實際含義是：袋身不必再留「好拿」的餘量，但封口、透氣孔與懸掛孔屬於功能結構，可以保留。條例另要求可回收設計與材料最小化，兩者一起看，紙袋與膠袋的選擇會從「哪個好看」變成「哪個能同時滿足空隙率、可回收與成本」。",
        "en": "The EU Packaging and Packaging Waste Regulation, PPWR (Regulation (EU) 2025/40), applies from 12 August 2026 and turns packaging minimisation from advice into an obligation: from 1 January 2030, e-commerce, grouped and transport packaging must keep void space at or below 50 percent, and double walls, false bottoms and other non-functional features added only for appearance are banned. The practical reading for a garment bag is that the bag no longer needs slack for handling convenience, while the closure, vent holes and hanger hole remain functional and can stay. The regulation also requires design for recycling and material minimisation; read together, the paper-versus-poly decision stops being a look and becomes a question of which option satisfies void ratio, recyclability and cost at once.",
        "fr": "Le règlement (UE) 2025/40 (PPWR) s'applique depuis le 12 août 2026 et transforme la minimisation en obligation : à partir du 1er janvier 2030, les emballages e-commerce, groupés et de transport doivent garder un vide inférieur ou égal à 50 %, et les doubles parois, faux fonds et autres éléments non fonctionnels ajoutés pour l'apparence sont interdits. Pour une housse de vêtement, cela signifie que le mou destiné à la prise en main n'a plus lieu d'être, tandis que la fermeture, les trous d'aération et le passage cintre restent fonctionnels. Le règlement exige aussi l'écoconception et la minimisation des matériaux : lus ensemble, le choix papier ou plastique cesse d'être esthétique et devient celui qui satisfait à la fois le vide, la recyclabilité et le coût.",
        "es": "El Reglamento (UE) 2025/40 (PPWR) se aplica desde el 12 de agosto de 2026 y convierte la minimización en obligación: a partir del 1 de enero de 2030, los envases de comercio electrónico, agrupados y de transporte deben mantener el hueco en el 50 % o menos, y se prohíben las dobles paredes, los falsos fondos y otros elementos no funcionales añadidos solo por apariencia. Para una funda de prenda significa que ya no hay holgura para manipular, mientras que el cierre, los orificios de ventilación y el paso de percha siguen siendo funcionales. El reglamento exige además diseño para el reciclado y minimización de materiales: leídos juntos, papel o plástico deja de ser estética y pasa a ser cuál cumple hueco, reciclabilidad y coste a la vez.",
        "ja": "EU の包装・包装廃棄物規則 PPWR（Regulation (EU) 2025/40）は 2026 年 8 月 12 日から適用され、包装の最小化を義務に変えます。2030 年 1 月 1 日から、EC・組合せ・輸送包装の空隙率は 50% 以下とされ、見栄えのためだけの二重壁・偽底など非機能構造は禁止されます。衣類袋では、持ちやすさのための余裕は不要になる一方、封口・通気孔・ハンガー孔は機能構造として残せます。条例はリサイクル設計と材料最小化も求めるため、紙かポリかの選択は見た目ではなく、空隙率・リサイクル性・コストを同時に満たすかの問題になります。",
        "ko": "EU 포장·포장폐기물 규정 PPWR(Regulation (EU) 2025/40)은 2026년 8월 12일부터 적용되어 포장 최소화를 의무로 바꿉니다. 2030년 1월 1일부터 전자상거래·조합·운송 포장의 공간비율은 50% 이하여야 하며, 보기만을 위한 이중벽·가짜 바닥 등 비기능 구조는 금지됩니다. 의류 봉투에서는 들기 편한 여유는 필요 없어지고, 밀봉·통기공·행거 구멍은 기능 구조로 남길 수 있습니다. 규정은 재활용 설계와 재료 최소화도 요구하므로 종이냐 비닐이냐는 겉모양이 아니라 공간비율·재활용성·비용을 동시에 만족하는지의 문제가 됩니다.",
    }),
    ("h2", {
        "zh": "五、西班牙與法國：稅與標示把減量變成省錢",
        "en": "5. Spain and France: tax and marking turn reduction into savings",
        "fr": "5. Espagne et France : taxe et marquage font de la réduction une économie",
        "es": "5. España y Francia: impuesto y marcado convierten la reducción en ahorro",
        "ja": "5. スペインとフランス：税と表示が削減をコスト減に変える",
        "ko": "5. 스페인과 프랑스: 세금과 표시가 감축을 비용 절감으로",
    }),
    ("p", {
        "zh": "西班牙：Ley 7/2022 第 68 條對不可重複使用包裝中的非再生塑料按 0.45 歐元／公斤徵稅，一隻 30 g 的膠袋，稅負落在每千隻約 13.5 歐元；同法與 Real Decreto 1055/2022 另設生產者責任與標示義務，袋上要有分類投放資訊。法國：《反浪費與循環經濟法》（loi AGEC n° 2020-105）以 100% 可回收包裝為目標，並要求 Triman 分選標誌與材質說明；層數減少同時降低 EPR 費率與紙張用量，這是目前投入產出比最高的一個動作。兩國都把「盒中袋」視為兩次包裝分別計費，所以拆掉內襯不是少一道工序，而是少一筆錢。",
        "en": "Spain: article 68 of Ley 7/2022 taxes non-recycled plastic in non-reusable packaging at 0.45 euro per kilogram, so a 30 g poly bag carries about 13.5 euro of tax per thousand units, and the same law with Real Decreto 1055/2022 adds producer responsibility and marking duties, including sorting information on the bag. France: the anti-waste law (loi AGEC n° 2020-105) targets 100 percent recyclable packaging and requires the Triman sorting mark plus material information; cutting a layer lowers both the EPR fee and the paper use, which makes it the best return on effort available. Both countries treat a bag inside a box as two separately charged packages, so removing the insert is not one less step, it is one less charge.",
        "fr": "Espagne : l'article 68 de la Ley 7/2022 taxe le plastique non recyclé des emballages non réutilisables à 0,45 euro le kilo, soit environ 13,5 euros de taxe pour mille sacs de 30 g, et la même loi avec le Real Decreto 1055/2022 ajoute responsabilité du producteur et marquage, dont l'information de tri sur le sac. France : la loi AGEC n° 2020-105 vise 100 % d'emballages recyclables et impose la marque Triman avec l'information matériau ; supprimer une couche réduit à la fois la redevance REP et la consommation de papier, ce qui en fait le meilleur rapport effort/résultat. Les deux pays facturent séparément le sac dans la boîte : retirer l'insert, ce n'est pas une étape de moins, c'est une redevance de moins.",
        "es": "España: el artículo 68 de la Ley 7/2022 grava el plástico no reciclado de envases no reutilizables con 0,45 euros por kilo, así que una bolsa de 30 g lleva unos 13,5 euros de impuesto por millar, y la misma ley con el Real Decreto 1055/2022 añade responsabilidad del productor y marcado, incluida la información de recogida en la bolsa. Francia: la loi AGEC n° 2020-105 busca el 100 % de envases reciclables y exige la marca Triman con información de material; quitar una capa baja a la vez la tasa REP y el consumo de papel, lo que la convierte en el mejor retorno por esfuerzo. Ambos países cobran por separado la bolsa dentro de la caja: retirar el insert no es un paso menos, es una tasa menos.",
        "ja": "スペイン：Ley 7/2022 第 68 条は再使用不可の包装に含まれる非再生プラスチックに 1 キロ 0.45 ユーロを課税します。30 g のポリ袋なら千枚あたり約 13.5 ユーロです。同法と Real Decreto 1055/2022 は生産者責任と表示義務を加え、袋に分別排出情報が必要です。フランス：loi AGEC n° 2020-105 は包装 100% リサイクル可能を目標に Triman 分別表示と材質情報を義務づけます。層を一つ減らすと EPR 料率と紙使用量が同時に下がるため、現状で最も費用対効果の高い施策です。両国とも箱の中の袋を別々に課金するので、台紙を外すのは工程を一つ減らすことではなく、料金を一つ減らすことです。",
        "ko": "스페인: Ley 7/2022 제68조는 재사용 불가 포장의 비재생 플라스틱에 킬로그램당 0.45유로를 부과해 30 g 비닐봉투는 천 장당 약 13.5유로의 세금이 붙습니다. 같은 법과 Real Decreto 1055/2022는 생산자 책임과 표시 의무를 더해 봉투에 분리배출 정보가 필요합니다. 프랑스: loi AGEC n° 2020-105는 포장 100% 재활용 가능을 목표로 Triman 분리배출 표시와 재질 정보를 의무화합니다. 층을 하나 줄이면 EPR 요율과 종이 사용량이 동시에 내려가 현재 가장 효율이 높은 조치입니다. 두 나라 모두 상자 속 봉투를 따로 과금하므로 대지를 빼는 것은 공정 하나를 줄이는 게 아니라 요금 하나를 줄이는 일입니다.",
    }),
    ("h2", {
        "zh": "六、三個可以立刻做的減量動作",
        "en": "6. Three reductions you can make now",
        "fr": "6. Trois réductions applicables tout de suite",
        "es": "6. Tres reducciones aplicables ya",
        "ja": "6. すぐに実行できる三つの削減",
        "ko": "6. 지금 바로 할 수 있는 세 가지 감축",
    }),
    ("table", (
        [
            {"zh": "動作", "en": "Move", "fr": "Action", "es": "Acción", "ja": "施策", "ko": "조치"},
            {"zh": "典型改法", "en": "Typical change", "fr": "Changement type", "es": "Cambio típico", "ja": "典型的な変更", "ko": "전형적 변경"},
            {"zh": "省下什麼", "en": "What it saves", "fr": "Ce que cela économise", "es": "Qué ahorra", "ja": "削減できるもの", "ko": "절감 효과"},
        ],
        [
            [{"zh": "袋腔收窄", "en": "Tighten the cavity", "fr": "Resserrer la cavité", "es": "Ajustar la cavidad", "ja": "内容積を絞る", "ko": "내부 용적 축소"},
             {"zh": "袋寬按 10 mm 步進，30 → 26 cm；厚度 8 → 6.5 cm", "en": "Re-cut width in 10 mm steps, 30 to 26 cm, gusset 8 to 6.5 cm", "fr": "Largeur par pas de 10 mm, 30 à 26 cm ; soufflet 8 à 6,5 cm", "es": "Ancho en pasos de 10 mm, 30 a 26 cm; fuelle 8 a 6,5 cm", "ja": "幅を 10 mm 刻みで 30 → 26 cm、マチ 8 → 6.5 cm", "ko": "폭을 10 mm 단위로 30 → 26 cm, 거셋 8 → 6.5 cm"},
             {"zh": "空隙率、克重、運費同時下降", "en": "Void ratio, basis weight and freight all fall", "fr": "Vide, grammage et fret baissent ensemble", "es": "Bajan hueco, gramaje y flete", "ja": "空隙率・坪量・運賃が同時に下がる", "ko": "공간비율·평량·운임이 함께 감소"}],
            [{"zh": "合併吊牌與袋", "en": "Merge tag and bag", "fr": "Fusionner étiquette et sac", "es": "Fusionar etiqueta y bolsa", "ja": "吊り札と袋を統合", "ko": "행택과 봉투 통합"},
             {"zh": "把尺碼、材質、洗護資訊印在紙袋側面，取消獨立吊牌", "en": "Print size, composition and care data on the bag side and drop the separate tag", "fr": "Imprimer taille, composition et entretien sur le côté du sac et supprimer l'étiquette", "es": "Imprimir talla, composición y cuidado en el lateral y quitar la etiqueta", "ja": "サイズ・組成・取扱情報を袋の側面に刷り、吊り札を廃止", "ko": "사이즈·조성·취급 정보를 봉투 측면에 인쇄하고 별도 행택 제거"},
             {"zh": "一層包裝、一張紙、一次印刷", "en": "One layer, one sheet, one print run", "fr": "Une couche, une feuille, un tirage", "es": "Una capa, un papel, una tirada", "ja": "一層・一枚・一度の印刷", "ko": "한 겹·한 장·한 번 인쇄"}],
            [{"zh": "去掉非功能內襯", "en": "Drop the non-functional insert", "fr": "Supprimer l'insert non fonctionnel", "es": "Quitar el insert no funcional", "ja": "非機能の台紙を外す", "ko": "비기능 대지 제거"},
             {"zh": "卡紙框、假底、雙層壁改成印刷圖案或壓紋", "en": "Replace the card frame, false bottom or double wall with print or embossing", "fr": "Remplacer cadre, faux fond ou double paroi par de l'impression ou du gaufrage", "es": "Sustituir marco, falso fondo o doble pared por impresión o relieve", "ja": "台紙枠・偽底・二重壁を印刷やエンボスに置換", "ko": "대지 프레임·가짜 바닥·이중벽을 인쇄나 엠보싱으로 대체"},
             {"zh": "層數降一檔，EPR 費率與紙用量同時降", "en": "One layer less lowers both the EPR fee and paper use", "fr": "Une couche de moins réduit redevance REP et papier", "es": "Una capa menos baja tasa REP y papel", "ja": "層を一つ減らすと EPR 料率と紙が同時に減る", "ko": "층 하나 감소로 EPR 요율과 종이 동시 절감"}],
        ],
    )),
    ("h2", {
        "zh": "七、驗收：把空隙率與層數寫進規格書",
        "en": "7. Acceptance: put void ratio and layer count into the spec",
        "fr": "7. Réception : inscrire vide et couches dans la spécification",
        "es": "7. Recepción: hueco y capas en la especificación",
        "ja": "7. 受入：空隙率と層数を仕様書に入れる",
        "ko": "7. 입고: 공간비율과 층수를 사양서에 넣기",
    }),
    ("callout", {
        "zh": "規格書加三行就夠：① 內容積上限（cm³）與對應的袋內尺寸；② 包裝層數上限（1 或 2），並註明「袋中袋算兩層」；③ 內襯若為非功能結構，一律不計。驗收時用 5 件實物量內容積、按圖核層數，比看樣品照片可靠。韓國與日本客戶會要求提供「空隙率計算表」，歐盟客戶在 2030 年後會要求同一張表；現在就把它做成一頁 A4，之後每款袋都能直接填數字，不必每次重算。",
        "en": "Three lines in the specification are enough: an internal volume limit in cm³ with the matching inner dimensions, a layer cap of one or two with a note that a bag inside a bag counts as two, and a rule that non-functional inserts do not count. At acceptance, measure the internal volume on five units and count layers against the drawing; that is more reliable than judging from sample photos. Korean and Japanese buyers will ask for a void-ratio worksheet, and EU buyers will ask for the same sheet after 2030; build it once as a single A4 and every future style is just numbers in a table.",
        "fr": "Trois lignes suffisent dans la spécification : une limite de volume interne en cm³ avec les dimensions intérieures correspondantes, un plafond de une ou deux couches avec la mention qu'un sac dans un sac compte double, et une règle excluant les inserts non fonctionnels. À la réception, mesurez le volume sur cinq pièces et comptez les couches sur le plan : plus fiable que juger sur photo. Les acheteurs coréens et japonais demanderont une feuille de calcul du taux de vide, les acheteurs européens la même après 2030 ; faites-la une fois en A4, et chaque nouveau modèle n'est plus qu'une ligne de chiffres.",
        "es": "Bastan tres líneas en la especificación: un límite de volumen interno en cm³ con las dimensiones interiores correspondientes, un tope de una o dos capas con la nota de que una bolsa dentro de otra cuenta doble, y una regla que excluya los insertos no funcionales. En recepción, mida el volumen en cinco piezas y cuente capas contra el plano: es más fiable que juzgar por fotos. Los compradores coreanos y japoneses pedirán una hoja de cálculo del hueco, y los europeos la misma después de 2030; hágala una vez en A4 y cada modelo nuevo será solo una fila de cifras.",
        "ja": "仕様書に三行足せば足ります。内容積の上限（cm³）と対応する内寸、包装層数の上限（1 か 2、袋の中の袋は二層と明記）、非機能の台紙は数えないという規定。受入では 5 点で内容積を測り、図面どおりに層数を数えます。写真で判断するより確実です。韓国・日本の buyer は空隙率の計算シートを、EU の buyer は 2030 年以降に同じシートを求めます。A4 一枚に一度作っておけば、以後は新しい型番ごとに数字を入れるだけです。",
        "ko": "사양서에 세 줄이면 충분합니다. 내부 용적 상한(cm³)과 대응 내치수, 포장 층수 상한(1 또는 2, 봉투 속 봉투는 두 겹으로 명시), 비기능 대지는 계산하지 않는다는 규정. 입고 시 5개에서 내부 용적을 재고 도면대로 층수를 세면 사진 판단보다 확실합니다. 한국·일본 바이어는 공간비율 계산표를, EU 바이어는 2030년 이후 같은 표를 요구합니다. A4 한 장으로 한 번 만들어 두면 이후 새 모델은 숫자만 채우면 됩니다.",
    }),
    ("h2", {
        "zh": "相關文章",
        "en": "Related reading",
        "fr": "Articles liés",
        "es": "Artículos relacionados",
        "ja": "関連記事",
        "ko": "관련 글",
    }),
    ("ul", [
        {"zh": "<a href='garment-packaging-ecofriendly.html'>服裝包裝環保趨勢：歐盟要求與應對</a>",
         "en": "<a href='garment-packaging-ecofriendly.html'>Sustainable garment packaging and EU requirements</a>",
         "fr": "<a href='garment-packaging-ecofriendly.html'>Emballage textile durable et exigences UE</a>",
         "es": "<a href='garment-packaging-ecofriendly.html'>Embalaje textil sostenible y exigencias UE</a>",
         "ja": "<a href='garment-packaging-ecofriendly.html'>衣料包装の環境対応と EU 要求</a>",
         "ko": "<a href='garment-packaging-ecofriendly.html'>의류 포장 친환경 트렌드와 EU 요구</a>"},
        {"zh": "<a href='japan-plastic-recycling-law-garment-packaging-bags.html'>日本塑膠資源循環法：包裝袋與吊牌實務</a>",
         "en": "<a href='japan-plastic-recycling-law-garment-packaging-bags.html'>Japan's plastic recycling law in practice</a>",
         "fr": "<a href='japan-plastic-recycling-law-garment-packaging-bags.html'>La loi japonaise sur le plastique en pratique</a>",
         "es": "<a href='japan-plastic-recycling-law-garment-packaging-bags.html'>La ley japonesa del plástico en la práctica</a>",
         "ja": "<a href='japan-plastic-recycling-law-garment-packaging-bags.html'>プラスチック資源循環法の実務</a>",
         "ko": "<a href='japan-plastic-recycling-law-garment-packaging-bags.html'>일본 플라스틱 자원순환법 실무</a>"},
        {"zh": "<a href='korea-packaging-epr-garment-bags.html'>韓國包裝 EPR：標示、等級與申報</a>",
         "en": "<a href='korea-packaging-epr-garment-bags.html'>Korea packaging EPR: marks, grades, filings</a>",
         "fr": "<a href='korea-packaging-epr-garment-bags.html'>REP coréenne : marquage, grades, déclarations</a>",
         "es": "<a href='korea-packaging-epr-garment-bags.html'>REP coreana: marcado, grados y declaraciones</a>",
         "ja": "<a href='korea-packaging-epr-garment-bags.html'>韓国包装 EPR：表示・等級・申告</a>",
         "ko": "<a href='korea-packaging-epr-garment-bags.html'>한국 포장 EPR: 표시·등급·신고</a>"},
        {"zh": "<a href='apparel-unboxing-packaging-design-guide.html'>服裝開箱設計：合規與減量怎麼同時做到</a>",
         "en": "<a href='apparel-unboxing-packaging-design-guide.html'>Unboxing design with compliance and less material</a>",
         "fr": "<a href='apparel-unboxing-packaging-design-guide.html'>Design d'unboxing, conformité et moins de matière</a>",
         "es": "<a href='apparel-unboxing-packaging-design-guide.html'>Diseño de unboxing, cumplimiento y menos material</a>",
         "ja": "<a href='apparel-unboxing-packaging-design-guide.html'>開梱体験の設計と減量・適合</a>",
         "ko": "<a href='apparel-unboxing-packaging-design-guide.html'>언박싱 설계와 규정 준수·감량</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把您的袋內尺寸、承重與目標市場發給我們，我們回一份空隙率計算表與減量建議：袋腔收到多少、層數怎麼併、哪些結構算功能件可以留、以及該市場要印哪些標示。",
            "en": "Send your bag inner dimensions, load and destination market, and we return a void-ratio worksheet with reduction options: how far to tighten the cavity, how to merge layers, which features count as functional, and what marking that market requires.",
            "fr": "Envoyez les dimensions intérieures, la charge et le marché visé : nous renvoyons une feuille de calcul du vide et des options de réduction — cavité à resserrer, couches à fusionner, éléments fonctionnels à conserver et marquage exigé.",
            "es": "Envíe dimensiones interiores, carga y mercado destino: devolvemos una hoja de cálculo del hueco con opciones de reducción, cuánto ajustar la cavidad, cómo fusionar capas, qué elementos son funcionales y qué marcado exige ese mercado.",
            "ja": "袋の内寸、耐荷重、仕向市場をお送りください。空隙率の計算表と減量案を返します。内容積をどこまで絞るか、層をどう統合するか、どの構造が機能部として残せるか、その市場の表示要件まで整理します。",
            "ko": "봉투 내치수, 하중, 목적지 시장을 보내주시면 공간비율 계산표와 감축안을 회신합니다. 내부 용적을 어디까지 줄일지, 층을 어떻게 합칠지, 어떤 구조가 기능 부품으로 남을 수 있는지, 해당 시장 표시 요건까지 정리합니다.",
        },
        "btn": {"zh": "索取空隙率計算表與減量建議", "en": "Request a void-ratio worksheet", "fr": "Demander une feuille de calcul du vide",
                "es": "Pedir una hoja de cálculo del hueco", "ja": "空隙率シートと減量案を依頼", "ko": "공간비율 계산표와 감축안 요청"},
    }),
]

slug = "overpackaging-limits-korea-japan-garment-bags"
html = render(BODY2)
html = '  <section class="article-body">\n    <div class="container">\n\n' + html + "\n\n    </div>\n  </section>"
build_page(slug, T2, D2, CAT2, H1_2, M, html, "blog/%s.html" % slug)
print("  EN title len:", len(T2["en"]), "| EN desc len:", len(D2["en"]))
