# -*- coding: utf-8 -*-
"""2026-12-04 08:00 每日 FAQ（环保×辅料）第一篇：
① EU ESPR 第 25 条未售服装销毁禁令（2026-07-19）× 吊牌/包装库存处置（环保法规与合规）
slug=espr-unsold-stock-destruction-ban-trims
英文主稿 → zh/fr/es/ja/ko 从英文翻译。de/pt 已下线，不生成。
"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
TEMPLATE = "blog/nir-sortable-garment-bag-hang-tag.html"
OLD_SLUG = "nir-sortable-garment-bag-hang-tag"
OLD_TITLE_ZH = "近紅外可分選的包裝：黑膠袋與黑吊牌為什麼在分選線上消失｜TAGE"

M = {
    "zh": "泰閣包裝 · 更新於 2026年12月4日",
    "en": "By TAGE Packaging · Updated December 4, 2026",
    "fr": "Par TAGE Packaging · Mis à jour le 4 décembre 2026",
    "es": "Por TAGE Packaging · Actualizado el 4 de diciembre de 2026",
    "ja": "泰閣包装 · 2026年12月4日更新",
    "ko": "TAGE 패키징 · 2026년 12월 4일 업데이트",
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


T1 = {
    "zh": "歐盟 2026 年起禁止銷毀未售服裝：吊牌與包裝供應商要準備什麼｜TAGE",
    "en": "EU Unsold Apparel Ban 2026: Sustainable Hang Tag and Packaging Supplier Guide | TAGE",
    "fr": "Interdiction UE de détruire les invendus 2026 : guide étiquettes et emballages | TAGE",
    "es": "Prohibición UE de destruir invendidos 2026: guía de etiquetas y envases | TAGE",
    "ja": "EU 2026年 未販売衣料の廃棄禁止：吊り札と包装の供給者向け実務ガイド｜TAGE",
    "ko": "EU 2026년 미판매 의류 폐기 금지: 행택·포장 공급사 실무 가이드 | TAGE",
}
D1 = {
    "zh": "歐盟自 2026 年 7 月 19 日起禁止銷毀未售服裝。品牌如何處置過期吊牌、織嘜與包裝，供應商要留下哪些文件。",
    "en": "The EU bans destroying unsold apparel from 19 July 2026. What brands do with obsolete hang tags, labels and packaging, and what suppliers must document.",
    "fr": "L'UE interdit de détruire les invendus textiles dès le 19 juillet 2026. Que faire des étiquettes et emballages obsolètes, et quels documents fournir.",
    "es": "La UE prohíbe destruir prendas invendidas desde el 19 de julio de 2026. Qué hacer con etiquetas y envases obsoletos y qué documentar.",
    "ja": "EU は2026年7月19日から未販売衣料の廃棄を禁じます。期限切れの吊り札・ネーム・包装の扱いと、供給者が残すべき書類を整理します。",
    "ko": "EU는 2026년 7월 19일부터 미판매 의류 폐기를 금지합니다. 만료된 행택·라벨·포장 처리와 공급사가 남겨야 할 서류를 정리합니다.",
}
CAT1 = {
    "zh": "環保法規與合規", "en": "Environmental Regulation", "fr": "Réglementation environnementale",
    "es": "Normativa ambiental", "ja": "環境法規と適合", "ko": "환경 규제와 적합성",
}
H1_1 = {
    "zh": "歐盟 2026 年銷毀禁令對輔料真正改變了什麼",
    "en": "What the EU's 2026 Destruction Ban Actually Changes for Trims",
    "fr": "Ce que l'interdiction européenne de 2026 change vraiment pour les accessoires",
    "es": "Qué cambia de verdad la prohibición europea de 2026 para los complementos",
    "ja": "EU 2026年廃棄禁止が副資材に実際に変えるもの",
    "ko": "EU 2026년 폐기 금지가 부자재에 실제로 바꾸는 것",
}

BODY1 = [
    ("p", {
        "zh": "從 2026 年 7 月 19 日起，歐盟大型企業不得銷毀未售出的服裝。多數報導停在零售商這一層，真正的工作其實落在輔料上：一張印了季節、價格或特定市場法規文字的吊牌，在款式取消的那一刻就變成廢料；而你今天怎麼處置它，往後是可以被審計的。本文說明《永續產品生態設計條例》第 25 條的要求、過期輔料可走的四條路，以及供應商該留下哪些文件。",
        "en": "From 19 July 2026, large businesses in the EU may no longer destroy unsold apparel. Most coverage stops at the retailer; the practical work lands on trims. A hang tag printed with a season, a price or market-specific legal text becomes waste the moment a style is cancelled, and how you handle it now is auditable later. This guide covers Article 25 of the Ecodesign for Sustainable Products Regulation, the four routes for obsolete trims, and the documents a supplier should keep.",
        "fr": "À compter du 19 juillet 2026, les grandes entreprises de l'UE ne peuvent plus détruire les articles textiles invendus. La plupart des analyses s'arrêtent au distributeur ; le travail réel retombe sur les accessoires. Une étiquette pendante imprimée avec une saison, un prix ou une mention légale propre à un marché devient un déchet dès qu'un modèle est annulé, et la façon dont vous la traitez aujourd'hui sera auditable plus tard. Ce guide couvre l'article 25 du règlement sur l'écoconception des produits durables, les quatre voies pour les accessoires obsolètes et les documents à conserver.",
        "es": "Desde el 19 de julio de 2026, las grandes empresas de la UE no pueden destruir prendas invendidas. Casi todos los análisis se detienen en el minorista; el trabajo real recae en los complementos. Una etiqueta impresa con temporada, precio o texto legal específico de un mercado se convierte en residuo en cuanto se cancela un modelo, y cómo la gestione hoy será auditable mañana. Esta guía cubre el artículo 25 del Reglamento de Diseño Ecológico, las cuatro vías para complementos obsoletos y los documentos que conviene guardar.",
        "ja": "2026年7月19日から、EU の大企業は未販売の衣料品を廃棄できなくなります。多くの解説は小売業者の話で止まりますが、実務は副資材に落ちてきます。シーズン・価格・市場固有の法規文言を印刷した吊り札は、型が中止になった瞬間に廃棄物になります。そして、いまの処理方法は後から監査されます。本稿では、エコデザイン規則第25条の要件、期限切れ副資材の四つの処理経路、供給者が残すべき書類を整理します。",
        "ko": "2026년 7월 19일부터 EU 대기업은 미판매 의류를 폐기할 수 없습니다. 대부분의 해설은 소매업자에서 멈추지만 실무는 부자재로 내려옵니다. 시즌·가격·시장별 법규 문구를 인쇄한 행택은 스타일이 취소되는 순간 폐기물이 되고, 지금의 처리 방식은 나중에 감사 대상이 됩니다. 이 글은 에코디자인 규정 제25조의 요건, 만료 부자재의 네 가지 처리 경로, 공급자가 남겨야 할 서류를 정리합니다.",
    }),
    ("h2", {
        "zh": "一、第 25 條禁止什麼，又不管什麼",
        "en": "1. What Article 25 bans, and what it leaves alone",
        "fr": "1. Ce que l'article 25 interdit, et ce qu'il laisse de côté",
        "es": "1. Qué prohíbe el artículo 25 y qué deja fuera",
        "ja": "1. 第25条が禁じるもの、禁じないもの",
        "ko": "1. 제25조가 금지하는 것과 금지하지 않는 것",
    }),
    ("p", {
        "zh": "《永續產品生態設計條例》（ESPR，Regulation (EU) 2024/1781）第 25 條禁止銷毀未售出的消費品，附件 VII 點名服裝與鞋類，自 2026 年 7 月 19 日起適用。此處的「銷毀」指把退回、滯銷或超量生產的商品送去焚化或掩埋；大型企業還須逐年揭露銷毀的數量、重量與原因。微型與小型企業不在禁令範圍，中型企業另有過渡安排，實際門檻與期限請以官方條文核對。關鍵一點：輔料本身不是消費品，一箱兩萬張過期吊牌並不受這條禁令直接管轄。但影響仍是真的——品牌不能再靠銷毀成衣清庫存，於是「吊牌怎麼辦」被迫提前解決。",
        "en": "Article 25 of the Ecodesign for Sustainable Products Regulation (ESPR), Regulation (EU) 2024/1781, prohibits the destruction of unsold consumer products, with apparel and footwear named in Annex VII, from 19 July 2026. Destruction here means sending returned, unsold or overproduced goods to incineration or landfill; large enterprises must also disclose each year how much was destroyed, by weight, and why. Micro and small enterprises sit outside the prohibition and medium-sized firms have transitional treatment, so check the official text and your own size classification. The key point: trims are not consumer products. A carton of twenty thousand obsolete hang tags is not covered by the ban. The effect is still real, because a brand that can no longer clear stock by destroying it has to answer the tag question earlier.",
        "fr": "L'article 25 du règlement sur l'écoconception des produits durables (ESPR), règlement (UE) 2024/1781, interdit la destruction des produits de consommation invendus, les articles d'habillement et les chaussures étant nommés à l'annexe VII, à compter du 19 juillet 2026. Détruire signifie ici envoyer des marchandises retournées, invendues ou surproduites à l'incinération ou à la mise en décharge ; les grandes entreprises doivent en outre déclarer chaque année les quantités détruites, en poids, et les raisons. Les micro et petites entreprises sont hors du champ et les entreprises de taille moyenne bénéficient d'un régime transitoire : vérifiez le texte officiel et votre propre classement. Point essentiel : les accessoires ne sont pas des produits de consommation. Un carton de vingt mille étiquettes obsolètes n'est pas visé par l'interdiction. L'effet reste réel, car une marque qui ne peut plus écouler ses stocks en détruisant doit régler la question des étiquettes plus tôt.",
        "es": "El artículo 25 del Reglamento de Diseño Ecológico (ESPR), Reglamento (UE) 2024/1781, prohíbe destruir productos de consumo invendidos, con prendas y calzado citados en el anexo VII, desde el 19 de julio de 2026. Destruir significa aquí enviar mercancía devuelta, invendida o sobreproducida a incineración o vertedero; las grandes empresas deben declarar cada año cuánto se destruyó, en peso, y por qué. Las micro y pequeñas empresas quedan fuera y las medianas tienen régimen transitorio: compruebe el texto oficial y su propia clasificación. Clave: los complementos no son productos de consumo. Una caja de veinte mil etiquetas obsoletas no entra en la prohibición. El efecto sigue siendo real, porque una marca que ya no puede liquidar stock destruyéndolo debe resolver antes la cuestión de las etiquetas.",
        "ja": "エコデザイン規則（ESPR、Regulation (EU) 2024/1781）第25条は、未販売の消費財の廃棄を禁じ、附属書 VII で衣料品と履物を名指ししています。適用は2026年7月19日からです。ここでの廃棄とは、返品・売れ残り・過剰生産品を焼却または埋立に回すことを指し、大企業は毎年、廃棄した数量・重量・理由を開示する義務も負います。マイクロ企業と小企業は対象外、中企業には経過措置があり、実際の要件は公式条文と自社の区分で確認してください。要点は、副資材自体が消費財ではないことです。期限切れ吊り札2万枚の箱は、この禁令の直接の対象ではありません。それでも影響は現実で、廃棄で在庫を落とせなくなったブランドは、吊り札の処理を前倒しで決めざるを得ません。",
        "ko": "에코디자인 규정(ESPR, Regulation (EU) 2024/1781) 제25조는 미판매 소비재의 폐기를 금지하며, 부속서 VII에 의류와 신발이 명시되어 2026년 7월 19일부터 적용됩니다. 여기서 폐기란 반품·재고·과잉 생산품을 소각 또는 매립으로 보내는 것을 뜻하고, 대기업은 매년 폐기 수량·중량·사유를 공개해야 합니다. 소기업·영세기업은 대상에서 빠지고 중기업은 경과 조치가 적용되므로 공식 조문과 자사 규모 구분을 확인하십시오. 핵심은 부자재 자체가 소비재가 아니라는 점입니다. 만료 행택 2만 장이 든 상자는 이 금지의 직접 대상이 아닙니다. 그래도 영향은 실제입니다. 폐기로 재고를 정리할 수 없게 된 브랜드는 행택 처리 문제를 더 앞당겨 결정해야 합니다.",
    }),
    ("h2", {
        "zh": "二、輔料在哪裡被牽進來",
        "en": "2. Where trims get pulled in",
        "fr": "2. Où les accessoires entrent en jeu",
        "es": "2. Dónde entran los complementos",
        "ja": "2. 副資材が関与する場面",
        "ko": "2. 부자재가 개입되는 지점",
    }),
    ("p", {
        "zh": "禁令管的是成品，壓力卻沿著三條路徑傳到輔料。第一，已經掛在衣服上的吊牌：成衣改走折扣、outlet 或捐贈時，吊牌上的價格、季節與「不得轉售」字樣必須覆蓋或移除。第二，法規面板：纖維成分、進口商地址、分類標誌在換市場或換通路後可能不再正確，把貨捐到另一個國家並不自動等於合規。第三，庫存：上一季活動的吊牌、印了取消款號的包裝袋。這三類都不會出現在企業的銷毀申報裡，但品牌為了完成 ESG 揭露，越來越常回頭要求供應商出示自己的處置紀錄。",
        "en": "The ban applies to finished goods, and the pressure reaches trims along three paths. First, tags already attached: when a garment moves to discount, outlet or donation, the price, season and not-for-resale wording on the tag has to be covered or removed. Second, the legal panel: fibre composition, importer address and sorting marks may no longer be correct for the new channel, and donating to another country is not automatically compliant. Third, stock: tags carrying last season's campaign, packaging printed with a cancelled SKU. None of these appears in the company's destruction disclosure, yet brands chasing ESG reporting increasingly ask suppliers for their own disposal records.",
        "fr": "L'interdiction vise les produits finis, et la pression atteint les accessoires par trois chemins. D'abord les étiquettes déjà attachées : quand un vêtement part en déstockage, en outlet ou en don, le prix, la saison et la mention de non-revente doivent être masqués ou retirés. Ensuite le panneau légal : composition des fibres, adresse de l'importateur et marquage de tri peuvent ne plus être exacts pour le nouveau circuit, et un don vers un autre pays n'est pas automatiquement conforme. Enfin le stock : étiquettes d'une campagne passée, emballages imprimés avec une référence annulée. Rien de tout cela n'apparaît dans la déclaration de destruction de l'entreprise, pourtant les marques qui préparent leur reporting ESG demandent de plus en plus au fournisseur ses propres justificatifs d'élimination.",
        "es": "La prohibición afecta al producto terminado y la presión llega a los complementos por tres vías. Primero, etiquetas ya colocadas: cuando una prenda pasa a descuento, outlet o donación, el precio, la temporada y la mención de no reventa deben cubrirse o retirarse. Segundo, el panel legal: composición de fibras, dirección del importador y marcas de triaje pueden dejar de ser correctos para el nuevo canal, y donar a otro país no es automáticamente conforme. Tercero, el stock: etiquetas de la campaña anterior, envases impresos con una referencia cancelada. Nada de esto aparece en la declaración de destrucción de la empresa, pero las marcas que preparan informes ESG piden cada vez más al proveedor sus propios justificantes de gestión.",
        "ja": "禁令の対象は完成品ですが、圧力は三つの経路で副資材に届きます。第一に、すでに付いている吊り札です。衣料が値下げ・アウトレット・寄贈に回るとき、価格・シーズン・再販不可の文言は隠すか除去する必要があります。第二に、法規パネルです。繊維組成、輸入者住所、分別表示は新しい販路では正しくないことがあり、他国への寄贈が自動的に適合になるわけではありません。第三に、在庫です。前シーズンの施策を刷った吊り札、中止した型番を印刷した包装袋。いずれも企業の廃棄開示には出てきませんが、ESG 開示を進めるブランドは、供給者自身の処理記録を求めるようになっています。",
        "ko": "금지는 완제품에 적용되지만 압력은 세 경로로 부자재에 도달합니다. 첫째, 이미 부착된 행택입니다. 의류가 할인·아울렛·기부로 넘어가면 가격·시즌·재판매 금지 문구를 가리거나 제거해야 합니다. 둘째, 법규 패널입니다. 섬유 조성, 수입자 주소, 분리배출 표시가 새 판로에서는 맞지 않을 수 있고, 다른 나라로 기부한다고 자동으로 적합해지지 않습니다. 셋째, 재고입니다. 지난 시즌 캠페인을 인쇄한 행택, 취소된 품번이 찍힌 포장 봉투. 이 셋은 기업의 폐기 공개에는 나오지 않지만, ESG 공시를 준비하는 브랜드는 공급사에 자체 처리 기록을 요구하는 경우가 늘고 있습니다.",
    }),
    ("h2", {
        "zh": "三、過期輔料四條路，按回收價值排",
        "en": "3. Four routes for obsolete trims, in order of value recovered",
        "fr": "3. Quatre voies pour les accessoires obsolètes, par valeur récupérée",
        "es": "3. Cuatro vías para complementos obsoletos, por valor recuperado",
        "ja": "3. 期限切れ副資材の四つの経路（回収価値の順）",
        "ko": "3. 만료 부자재의 네 가지 경로(회수 가치 순)",
    }),
    ("table", (
        [
            {"zh": "路徑", "en": "Route", "fr": "Voie", "es": "Vía", "ja": "経路", "ko": "경로"},
            {"zh": "能回收什麼", "en": "What it recovers", "fr": "Ce que cela récupère", "es": "Qué recupera", "ja": "回収できるもの", "ko": "회수되는 것"},
            {"zh": "要留下的憑據", "en": "Evidence to keep", "fr": "Justificatifs à garder", "es": "Pruebas a conservar", "ja": "残すべき証拠", "ko": "남길 증빙"},
        ],
        [
            [{"zh": "轉用於生產", "en": "Reuse in production", "fr": "Réemploi en production", "es": "Reutilizar en producción", "ja": "生産への転用", "ko": "생산 재투입"},
             {"zh": "材料價值全額", "en": "Full material value", "fr": "Valeur matière complète", "es": "Valor íntegro del material", "ja": "素材価値の全額", "ko": "소재 가치 전액"},
             {"zh": "庫存異動紀錄、重檢報告（AQL 抽樣）", "en": "Stock ledger, re-inspection report with AQL sampling", "fr": "Journal de stock, rapport de re-contrôle avec échantillonnage AQL", "es": "Registro de stock e informe de reinspección con muestreo AQL", "ja": "在庫異動記録、再検査報告（AQL 抜取）", "ko": "재고 변동 기록, 재검사 성적서(AQL 샘플링)"}],
            [{"zh": "覆蓋印刷或換標", "en": "Overprint or relabel", "fr": "Surimpression ou ré-étiquetage", "es": "Sobrescribir o reetiquetar", "ja": "追い刷り・貼り替え", "ko": "덧인쇄 또는 라벨 교체"},
             {"zh": "約七到九成材料價值，但需新法規面板", "en": "Roughly 70 to 90 percent of material value, plus a new legal panel", "fr": "Environ 70 à 90 % de la valeur matière, plus un nouveau panneau légal", "es": "En torno al 70–90 % del valor del material, más un panel legal nuevo", "ja": "素材価値の約7〜9割。ただし法規パネルは新規", "ko": "소재 가치의 약 70~90%, 단 법규 패널은 새로"},
             {"zh": "新稿核准、簽樣", "en": "Approved artwork, signed sample", "fr": "BAT validé, échantillon signé", "es": "Arte aprobado y muestra firmada", "ja": "新デザイン承認、署名見本", "ko": "신규 시안 승인, 서명 샘플"}],
            [{"zh": "當原料出售或捐贈", "en": "Sell or donate as material", "fr": "Vendre ou donner comme matière", "es": "Vender o donar como material", "ja": "原料として売却・寄贈", "ko": "원료로 판매 또는 기부"},
             {"zh": "回漿或造粒的價值", "en": "Pulp or regranulate value", "fr": "Valeur de mise en pâte ou de regranulation", "es": "Valor de repulpado o regranulado", "ja": "離解・再生ペレットの価値", "ko": "해리 또는 재생 펠릿 가치"},
             {"zh": "買方資質、磅單", "en": "Buyer's permit, weighbridge ticket", "fr": "Autorisation de l'acheteur, ticket de pesée", "es": "Autorización del comprador y ticket de báscula", "ja": "買い手の許可、計量票", "ko": "매입처 허가, 계량표"}],
            [{"zh": "附證明銷毀", "en": "Destroy with a certificate", "fr": "Détruire avec certificat", "es": "Destruir con certificado", "ja": "証明付きで廃棄", "ko": "증명서와 함께 폐기"},
             {"zh": "只有合規，沒有價值", "en": "Compliance only, no value", "fr": "Conformité seulement, aucune valeur", "es": "Solo cumplimiento, sin valor", "ja": "適合性のみ、価値なし", "ko": "적합성만 확보, 가치 없음"},
             {"zh": "銷毀證明：重量、方式、日期、見證人", "en": "Destruction certificate: weight, method, date, witness", "fr": "Certificat : poids, méthode, date, témoin", "es": "Certificado: peso, método, fecha y testigo", "ja": "廃棄証明：重量・方法・日付・立会人", "ko": "폐기 증명서: 중량·방법·일자·입회자"}],
        ],
    )),
    ("h2", {
        "zh": "四、再標籤：禁令真正創造的輔料工作",
        "en": "4. Relabelling is the trims work the ban creates",
        "fr": "4. Le ré-étiquetage, le vrai travail créé par l'interdiction",
        "es": "4. El reetiquetado es el trabajo que crea la prohibición",
        "ja": "4. 再ラベリングこそ禁令が生む副資材の仕事",
        "ko": "4. 재라벨링이야말로 금지가 만든 부자재 업무",
    }),
    ("p", {
        "zh": "一個款式從正價轉到 outlet，或從一個市場轉到另一個市場，決定它能不能賣的往往是標籤組。實務順序是：先找出承載價格與季節的那一面，決定覆蓋印刷（便宜，但需要至少 15 mm 的平整留白）還是整張換掉；再確認法規面板仍符合目的地市場——《纖維名稱條例》(EU) No 1007/2011 要求以該市場語言標示纖維成分，洗護符號依 EN ISO 3758；最後重新包裝，若目的地要求分類標誌，新袋子上要有。吊牌常見規格是 300–350 g/m² 卡紙、55 × 90 mm，覆蓋印刷的最小留白就是從這個尺寸算出來的。",
        "en": "When a style moves from full price to outlet, or from one market to another, the label set usually decides whether it can be sold at all. The practical order: find the panel carrying price and season, then decide between overprinting, which is cheaper but needs at least 15 mm of flat clear space, and replacing the tag outright; confirm the legal panel still fits the destination, since Regulation (EU) No 1007/2011 requires fibre composition in the language of that market and care symbols follow EN ISO 3758; then repack, with the sorting mark on the new bag where the market demands one. Hang tags commonly run 300 to 350 g/m² board at 55 by 90 mm, and the overprint margin is calculated from exactly that footprint.",
        "fr": "Quand un modèle passe du plein tarif à l'outlet, ou d'un marché à un autre, c'est souvent le jeu d'étiquettes qui décide de la vente. L'ordre pratique : repérer le panneau qui porte le prix et la saison, puis choisir entre surimpression — moins chère mais exigeant au moins 15 mm de blanc à plat — et remplacement complet ; vérifier que le panneau légal correspond encore à la destination, le règlement (UE) n° 1007/2011 imposant la composition des fibres dans la langue du marché et les symboles d'entretien suivant EN ISO 3758 ; enfin remballer, avec la marque de tri sur le nouveau sac lorsque le marché l'exige. Une étiquette pendante mesure couramment 300 à 350 g/m² pour 55 × 90 mm, et la marge de surimpression se calcule sur exactement ce format.",
        "es": "Cuando un modelo pasa de precio completo a outlet, o de un mercado a otro, el juego de etiquetas suele decidir si se puede vender. El orden práctico: localizar el panel que lleva precio y temporada, y elegir entre sobrescribir, más barato pero necesita al menos 15 mm de zona plana libre, o sustituir la etiqueta; confirmar que el panel legal encaja con el destino, ya que el Reglamento (UE) n.º 1007/2011 exige la composición de fibras en el idioma de ese mercado y los símbolos de cuidado siguen EN ISO 3758; por último reenvasar, con la marca de triaje en la bolsa nueva cuando el mercado la exige. Una etiqueta suele ser cartón de 300 a 350 g/m² en 55 × 90 mm, y el margen de sobrescritura se calcula sobre ese formato exacto.",
        "ja": "型が定価からアウトレットへ、あるいは別市場へ移るとき、売れるかどうかを決めるのは多くの場合ラベル一式です。実務の順序は、価格とシーズンを載せた面を特定し、追い刷り（安価だが 15 mm 以上の平らな余白が必要）か全交換かを選ぶ。次に法規パネルが仕向地に合うか確認する。繊維名称規則 (EU) No 1007/2011 は市場言語での繊維組成表示を求め、洗濯表示は EN ISO 3758 に従います。最後に再包装し、分別表示が必要な市場では新しい袋に表示を入れます。吊り札は 300〜350 g/m² の板紙、55 × 90 mm が一般的で、追い刷りの余白はこの寸法から計算します。",
        "ko": "스타일이 정가에서 아울렛으로, 또는 다른 시장으로 옮겨갈 때 팔 수 있는지를 결정하는 것은 대개 라벨 세트입니다. 실무 순서는 가격과 시즌이 있는 면을 찾아 덧인쇄(저렴하지만 최소 15 mm의 평평한 여백 필요)와 전면 교체 중에서 고르는 것입니다. 다음으로 법규 패널이 목적지에 맞는지 확인합니다. 섬유명칭 규정 (EU) No 1007/2011은 해당 시장 언어로 섬유 조성을 표시하도록 요구하고, 취급 표시는 EN ISO 3758을 따릅니다. 마지막으로 재포장하며, 분리배출 표시가 필요한 시장에서는 새 봉투에 표시를 넣습니다. 행택은 보통 300~350 g/m² 판지, 55 × 90 mm이며 덧인쇄 여백은 이 치수에서 계산합니다.",
    }),
    ("h2", {
        "zh": "五、各市場另外加什麼",
        "en": "5. What each market adds on top",
        "fr": "5. Ce que chaque marché ajoute",
        "es": "5. Qué añade cada mercado",
        "ja": "5. 市場ごとに加わる要件",
        "ko": "5. 시장별로 추가되는 요건",
    }),
    ("p", {
        "zh": "法國：《反浪費與循環經濟法》（loi AGEC n° 2020-105）與 Triman 標誌，包裝與印刷品都在範圍內。西班牙：Ley 7/2022 與 Real Decreto 1055/2022，袋類要進統一分選。德國：VerpackG 與 LUCID 註冊。日本：《家庭用品品質表示法》要求以日文標示組成（混用率）與取扱表示，尺寸用 cm。韓國：包裝的分類排放標示是法定義務，誇大環保表述受《表示廣告法》管。中國：再生塑料按 GB/T 40006 系列分級，處置與再利用參照《固體廢物污染環境防治法》與循環經濟相關規定。同一批貨轉往不同市場，標籤面板就得重做，這正是再標籤成本的來源。",
        "en": "France adds loi AGEC n° 2020-105 and the Triman mark, which covers packaging and printed items. Spain adds Ley 7/2022 and Real Decreto 1055/2022, with bags feeding the unified sorting system. Germany adds VerpackG and LUCID registration. Japan's Household Goods Quality Labelling Act requires composition, mixing ratio and care labelling in Japanese, with sizes in cm. Korea makes the separate-discharge mark a legal duty and polices overstated environmental wording under its labelling and advertising act. China grades recycled plastics under the GB/T 40006 series, with disposal and reuse governed by the solid waste law and circular economy rules. Move one shipment between markets and the label panel has to be rebuilt, which is exactly where relabelling cost comes from.",
        "fr": "La France ajoute la loi AGEC n° 2020-105 et la marque Triman, qui couvre emballages et imprimés. L'Espagne ajoute la Ley 7/2022 et le Real Decreto 1055/2022, les sacs devant rejoindre la filière de tri unifiée. L'Allemagne ajoute la VerpackG et l'enregistrement LUCID. Le Japon impose, via la loi sur l'étiquetage de qualité des articles ménagers, la composition, le taux de mélange et l'entretien en japonais, avec des tailles en cm. La Corée fait du marquage de tri sélectif une obligation légale et encadre les formulations environnementales exagérées par sa loi sur l'étiquetage et la publicité. La Chine classe les plastiques recyclés selon la série GB/T 40006, l'élimination et le réemploi relevant de la loi sur les déchets solides. Déplacez une expédition d'un marché à l'autre et le panneau doit être refait : c'est précisément l'origine du coût de ré-étiquetage.",
        "es": "Francia añade la ley AGEC n.º 2020-105 y la marca Triman, que cubre envases e impresos. España añade la Ley 7/2022 y el Real Decreto 1055/2022, con las bolsas integradas en el sistema de triaje unificado. Alemania añade la VerpackG y el registro LUCID. Japón exige, vía la ley de etiquetado de calidad de artículos domésticos, composición, porcentaje de mezcla y cuidado en japonés, con tallas en cm. Corea convierte la marca de vertido separado en obligación legal y vigila las expresiones ambientales exageradas con su ley de etiquetado y publicidad. China clasifica los plásticos reciclados según la serie GB/T 40006, con la eliminación y reutilización bajo la ley de residuos sólidos. Mueva un envío de un mercado a otro y el panel debe rehacerse: ahí está exactamente el coste del reetiquetado.",
        "ja": "フランスは loi AGEC n° 2020-105 と Triman 表示を追加し、包装と印刷物が対象です。スペインは Ley 7/2022 と Real Decreto 1055/2022 で、袋は統一分別回収に載せます。ドイツは VerpackG と LUCID 登録。日本は家庭用品品質表示法により、組成（混用率）と取扱表示を日本語で、サイズは cm で示します。韓国は包装の分別排出表示を法的義務とし、誇大な環境表現を表示広告法で規制します。中国は再生プラスチックを GB/T 40006 シリーズで格付けし、処理と再利用は固体廃棄物法と循環経済の規定に従います。同じ出荷を別市場へ回すとパネルを作り直す必要があり、これが再ラベリング費用の正体です。",
        "ko": "프랑스는 loi AGEC n° 2020-105와 Triman 표시를 더하며 포장과 인쇄물이 대상입니다. 스페인은 Ley 7/2022와 Real Decreto 1055/2022로 봉투를 통합 분리배출 체계에 넣습니다. 독일은 VerpackG와 LUCID 등록. 일본은 가정용품품질표시법에 따라 조성(혼용률)과 취급 표시를 일본어로, 사이즈는 cm로 표시합니다. 한국은 포장 분리배출 표시를 법정 의무로 두고 과장 환경 표현을 표시광고법으로 규제합니다. 중국은 재생 플라스틱을 GB/T 40006 시리즈로 등급화하고, 처분·재이용은 고체폐기물법과 순환경제 규정을 따릅니다. 같은 선적을 다른 시장으로 돌리면 패널을 다시 만들어야 하고, 이것이 재라벨링 비용의 정체입니다.",
    }),
    ("callout", {
        "zh": "最省錢的一步不是換材料，是「不印會過期的資訊」。把季節、價格與活動留白，或做成可撕貼紙，一張吊牌就能跨季、跨通路使用；真正需要重做的只剩法規面板，而那部分本來就該按市場分版。",
        "en": "The cheapest move is not a new material but refusing to print information that expires. Leave season, price and campaign blank, or put them on a peel-off sticker, and one tag serves several seasons and channels; the only thing that must be rebuilt is the legal panel, which should have been market-specific from the start.",
        "fr": "Le geste le moins coûteux n'est pas un nouveau matériau mais le refus d'imprimer ce qui périme. Laissez saison, prix et opération vierges, ou mettez-les sur un autocollant détachable : une étiquette sert plusieurs saisons et circuits, et seul le panneau légal doit être refait — ce qui aurait dû être décliné par marché dès le départ.",
        "es": "Lo más barato no es un material nuevo sino negarse a imprimir lo que caduca. Deje temporada, precio y campaña en blanco, o póngalos en una pegatina despegable: una etiqueta sirve varias temporadas y canales, y solo hay que rehacer el panel legal, que debía ser específico por mercado desde el principio.",
        "ja": "最も安上がりなのは素材替えではなく、期限切れする情報を刷らないことです。シーズン・価格・施策を空けるか、剥がせるシールにすれば、1枚の吊り札が複数シーズンと販路に使えます。作り直すのは法規パネルだけで、そこは元々市場別にすべき部分です。",
        "ko": "가장 저렴한 방법은 소재 교체가 아니라 만료되는 정보를 인쇄하지 않는 것입니다. 시즌·가격·캠페인을 비워 두거나 떼어내는 스티커로 만들면 행택 한 장이 여러 시즌과 판로에 쓰입니다. 다시 만들어야 하는 것은 법규 패널뿐이며, 그 부분은 처음부터 시장별로 나눠야 했던 것입니다.",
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
        {"zh": "<a href='trim-dead-stock-guide.html'>取消款之後的輔料庫存：四條去路</a>",
         "en": "<a href='trim-dead-stock-guide.html'>Leftover trims after a cancelled style: four routes</a>",
         "fr": "<a href='trim-dead-stock-guide.html'>Stocks d'accessoires après annulation : quatre voies</a>",
         "es": "<a href='trim-dead-stock-guide.html'>Stock de complementos tras cancelar un modelo: cuatro vías</a>",
         "ja": "<a href='trim-dead-stock-guide.html'>型中止後の副資材在庫：四つの処理経路</a>",
         "ko": "<a href='trim-dead-stock-guide.html'>스타일 취소 후 부자재 재고: 네 가지 경로</a>"},
        {"zh": "<a href='trim-scrap-destruction-certificate-guide.html'>輔料銷毀：方法、證明與證據鏈</a>",
         "en": "<a href='trim-scrap-destruction-certificate-guide.html'>Scrapping trims: methods, certificates and evidence</a>",
         "fr": "<a href='trim-scrap-destruction-certificate-guide.html'>Destruction d'accessoires : méthodes et preuves</a>",
         "es": "<a href='trim-scrap-destruction-certificate-guide.html'>Destrucción de complementos: métodos y pruebas</a>",
         "ja": "<a href='trim-scrap-destruction-certificate-guide.html'>副資材の廃棄：方法・証明・証拠の連鎖</a>",
         "ko": "<a href='trim-scrap-destruction-certificate-guide.html'>부자재 폐기: 방법·증명·증거 사슬</a>"},
        {"zh": "<a href='apparel-relabeling-service-guide.html'>再標籤服務：換市場、換價時的標籤作業</a>",
         "en": "<a href='apparel-relabeling-service-guide.html'>Relabelling services: tags when markets or prices change</a>",
         "fr": "<a href='apparel-relabeling-service-guide.html'>Ré-étiquetage : changer de marché ou de prix</a>",
         "es": "<a href='apparel-relabeling-service-guide.html'>Reetiquetado: cambiar de mercado o de precio</a>",
         "ja": "<a href='apparel-relabeling-service-guide.html'>再ラベリング：市場・価格変更時の表示作業</a>",
         "ko": "<a href='apparel-relabeling-service-guide.html'>재라벨링: 시장·가격 변경 시 라벨 작업</a>"},
        {"zh": "<a href='eu-ppwr-packaging-compliance.html'>歐盟包裝條例 PPWR：服裝包裝的義務時間表</a>",
         "en": "<a href='eu-ppwr-packaging-compliance.html'>EU PPWR: the obligations timeline for garment packaging</a>",
         "fr": "<a href='eu-ppwr-packaging-compliance.html'>PPWR : le calendrier des obligations pour l'emballage</a>",
         "es": "<a href='eu-ppwr-packaging-compliance.html'>PPWR: calendario de obligaciones del envase</a>",
         "ja": "<a href='eu-ppwr-packaging-compliance.html'>EU 包装規則 PPWR：衣料包装の義務スケジュール</a>",
         "ko": "<a href='eu-ppwr-packaging-compliance.html'>EU PPWR: 의류 포장 의무 일정</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把款式數、目標市場與現有庫存規模發給我們，我們回一份處置方案：哪些吊牌可以覆蓋印刷續用、哪些必須重做面板、每一條路要留什麼文件。",
            "en": "Send your style count, destination markets and how much stock is sitting, and we return a disposal plan: which tags can be overprinted and reused, which need a new panel, and what evidence each route requires.",
            "fr": "Envoyez le nombre de modèles, les marchés visés et le stock immobilisé : nous renvoyons un plan d'élimination — quelles étiquettes peuvent être surimprimées, lesquelles exigent un nouveau panneau, et quelles preuves chaque voie demande.",
            "es": "Envíe el número de modelos, los mercados destino y el stock inmovilizado: devolvemos un plan de gestión, qué etiquetas pueden sobrescribirse, cuáles exigen panel nuevo y qué pruebas pide cada vía.",
            "ja": "型数、仕向市場、滞留在庫の規模をお送りください。処理案を返します。追い刷りで使える吊り札、パネルを作り直すべき札、経路ごとに必要な証拠まで整理します。",
            "ko": "스타일 수, 목적지 시장, 적체 재고 규모를 보내주시면 처리안을 회신합니다. 덧인쇄로 재사용할 행택, 패널을 새로 만들어야 할 행택, 경로별 필요 증빙까지 정리합니다.",
        },
        "btn": {"zh": "索取輔料處置方案", "en": "Request a trims disposal plan", "fr": "Demander un plan d'élimination",
                "es": "Pedir un plan de gestión", "ja": "副資材の処理案を依頼", "ko": "부자재 처리안 요청"},
    }),
]

slug = "espr-unsold-stock-destruction-ban-trims"
html = render(BODY1)
html = '  <section class="article-body">\n    <div class="container">\n\n' + html + "\n\n    </div>\n  </section>"
build_page(slug, T1, D1, CAT1, H1_1, M, html, "blog/%s.html" % slug)
print("  EN title len:", len(T1["en"]), "| EN desc len:", len(D1["en"]))
