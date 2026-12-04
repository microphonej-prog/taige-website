# -*- coding: utf-8 -*-
"""2026-12-04 14:00 每日 FAQ（环保×辅料）第一篇：
① EU 微塑膠限制 (EU) 2023/2055 × 亮粉吊牌 / 亮片膠袋 / 3 mm 亮片 / 燙鑽
slug=eu-microplastics-restriction-glitter-hang-tags
英文主稿 → zh/fr/es/ja/ko 从英文翻译。de/pt 已下线，不生成。
"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
TEMPLATE = "blog/espr-unsold-stock-destruction-ban-trims.html"
OLD_TITLE_ZH = "歐盟 2026 年起禁止銷毀未售服裝：吊牌與包裝供應商要準備什麼｜TAGE"
OLD_SLUG = "espr-unsold-stock-destruction-ban-trims"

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
    "zh": "亮粉吊牌與歐盟微塑膠限制：5 毫米門檻怎麼判｜TAGE 輔料指南",
    "en": "Glitter Hang Tags and the EU Microplastics Restriction: A Custom Trim Supplier Guide | TAGE",
    "fr": "Étiquettes à paillettes et restriction UE sur les microplastiques : guide fournisseur | TAGE",
    "es": "Etiquetas con purpurina y la restricción UE de microplásticos: guía del proveedor | TAGE",
    "ja": "ラメ入り吊り札とEU微プラスチック規制：5mmの線はどこか｜TAGE 副資材ガイド",
    "ko": "글리터 행택과 EU 미세플라스틱 규제: 5mm 기준은 어디인가 | TAGE 부자재 가이드",
}
D1 = {
    "zh": "歐盟 (EU) 2023/2055 限制故意添加的合成聚合物微粒。亮粉吊牌、亮片膠袋、3 毫米亮片與燙鑽各自離 5 毫米門檻多遠，以及該向供應商索取什麼。",
    "en": "EU Regulation 2023/2055 restricts intentionally added microplastic particles. How glitter hang tags, glitter bags and 3 mm sequins sit against the 5 mm line.",
    "fr": "Le règlement (UE) 2023/2055 encadre les microparticules de polymère synthétique ajoutées intentionnellement. Où se situent paillettes, sacs glitter, sequins de 3 mm et strass face au seuil de 5 mm, et quels documents demander.",
    "es": "El Reglamento (UE) 2023/2055 limita las micropartículas de polímero sintético añadidas intencionadamente. Dónde quedan la purpurina, las bolsas glitter, las lentejuelas de 3 mm y los pedrería termoadhesiva frente al umbral de 5 mm.",
    "ja": "EU 規則 2023/2055 は意図的に添加された合成高分子微粒子を規制します。ラメ印刷の吊り札、グリッター袋、3mm スパンコール、ホットフィックスストーンが 5mm の線からどこにあるか、供給者に何を求めるかを整理します。",
    "ko": "EU 규정 2023/2055는 의도적으로 첨가된 합성 고분자 미세입자를 규제합니다. 글리터 인쇄 행택, 글리터 봉투, 3mm 스팽글, 핫픽스 스톤이 5mm 기준에서 어디에 놓이는지, 공급사에 무엇을 요구할지 정리합니다.",
}
CAT1 = {
    "zh": "環保法規與合規", "en": "Environmental Regulation", "fr": "Réglementation environnementale",
    "es": "Normativa ambiental", "ja": "環境法規と適合", "ko": "환경 규제와 적합성",
}
H1_1 = {
    "zh": "亮粉吊牌與歐盟微塑膠限制：5 毫米門檻怎麼判",
    "en": "Glitter Hang Tags and the EU Microplastics Restriction: Reading the 5 mm Line",
    "fr": "Étiquettes à paillettes et restriction UE : lire le seuil de 5 mm",
    "es": "Etiquetas con purpurina y la restricción UE: leer el umbral de 5 mm",
    "ja": "ラメ入り吊り札とEU微プラスチック規制：5mm の線の読み方",
    "ko": "글리터 행택과 EU 미세플라스틱 규제: 5mm 기준 읽기",
}

BODY1 = [
    ("p", {
        "zh": "從 2025 年 10 月 17 日起，歐盟對「故意添加」到產品中的合成聚合物微粒設下限制。對輔料供應商來說，這個題目很窄也很實際：吊牌、膠袋與裝飾件上，有沒有 5 毫米以下的塑膠微粒？吊牌上的亮粉印刷、亮片膠袋、3 毫米亮片與燙鑽，各自離這條線的距離並不一樣。本文拆解條文的三道門檻、指出哪些部位被暴露，並列出該向供應商索取的五份資料。",
        "en": "From 17 October 2025 the EU restricts synthetic polymer microparticles that are intentionally added to products. For a trim supplier the question is narrow and practical: does anything on the tag, the bag or the decoration contain plastic particles under 5 mm? Glitter printed over a hang tag, a glitter-laminated bag, a 3 mm sequin and a hot-fix stone all sit at different distances from that line. This guide takes the three tests in the regulation, shows which trim components are exposed, and lists the five documents to request.",
        "fr": "Depuis le 17 octobre 2025, l'UE encadre les microparticules de polymère synthétique ajoutées intentionnellement aux produits. Pour un fournisseur d'accessoires, la question est étroite et concrète : y a-t-il, sur l'étiquette, le sac ou la décoration, des particules plastiques de moins de 5 mm ? Paillettes imprimées sur une étiquette, sac complexé glitter, sequin de 3 mm et strass thermocollant ne sont pas à la même distance de cette ligne. Ce guide reprend les trois critères du texte, montre quels composants sont exposés et liste les cinq documents à demander.",
        "es": "Desde el 17 de octubre de 2025 la UE limita las micropartículas de polímero sintético añadidas intencionadamente a los productos. Para un proveedor de complementos la pregunta es estrecha y práctica: ¿hay en la etiqueta, la bolsa o la decoración partículas plásticas de menos de 5 mm? La purpurina impresa en una etiqueta, una bolsa laminada glitter, una lentejuela de 3 mm y una piedra termoadhesiva no están a la misma distancia de esa línea. Esta guía repasa los tres criterios del texto, señala qué componentes quedan expuestos y enumera los cinco documentos que hay que pedir.",
        "ja": "2025年10月17日から、EU は製品に意図的に添加される合成高分子微粒子を規制しています。副資材の供給者にとって問いは狭く具体的です。吊り札、袋、装飾に 5mm 未満のプラスチック粒子が入っているか。吊り札のラメ印刷、グリッターラミネート袋、3mm のスパンコール、ホットフィックスストーンは、それぞれこの線からの距離が違います。本稿では条文の三つの判定基準、影響を受ける部位、そして供給者に求めるべき五つの書類を整理します。",
        "ko": "2025년 10월 17일부터 EU는 제품에 의도적으로 첨가되는 합성 고분자 미세입자를 규제합니다. 부자재 공급사에게 질문은 좁고 실무적입니다. 행택, 봉투, 장식에 5mm 미만 플라스틱 입자가 들어 있는가. 행택의 글리터 인쇄, 글리터 라미네이트 봉투, 3mm 스팽글, 핫픽스 스톤은 각각 이 기준선에서 거리가 다릅니다. 이 글은 조문의 세 가지 판정 기준, 영향을 받는 부위, 공급사에 요구할 다섯 가지 서류를 정리합니다.",
    }),
    ("h2", {
        "zh": "一、三道門檻：粒徑、聚合物身份、是否故意添加",
        "en": "1. Three tests: particle size, polymer identity, intentional addition",
        "fr": "1. Trois critères : taille, nature du polymère, ajout intentionnel",
        "es": "1. Tres criterios: tamaño, identidad del polímero, adición intencionada",
        "ja": "1. 三つの判定基準：粒径・ポリマー同定・意図的添加",
        "ko": "1. 세 가지 판정 기준: 입자 크기, 고분자 정체, 의도적 첨가",
    }),
    ("p", {
        "zh": "《REACH》附件 XVII 第 78 條（由 (EU) 2023/2055 引入）把「合成聚合物微粒」定義為同時滿足條件的固體粒子：粒徑小於 5 毫米、在水中難溶、且難降解。判斷順序建議照這樣走：先量粒徑，如果全部大於 5 毫米就不在範圍內；再看是不是合成聚合物（玻璃珠、雲母、天然礦物不是）；最後確認是否通過 OECD 301 或 ISO 14851／14852 這類生物降解測試。三個條件缺一，就不構成條文所稱的微粒。濃度方面，混合物中的通用門檻是 0.01%（重量比），但產品層面是「不得在市場上投放故意添加微粒的產品」，不要拿濃度門檻當護身符。",
        "en": "Entry 78 of Annex XVII to REACH, introduced by Regulation (EU) 2023/2055, defines a synthetic polymer microparticle as a solid particle that meets all of these at once: under 5 mm, insoluble in water, and non-degradable. Work through them in that order. Measure the size first; if every particle is above 5 mm the material is out of scope. Then check whether it is a synthetic polymer at all — glass beads, mica and mineral pigments are not. Finally confirm degradability: the test route is OECD 301 or ISO 14851 / 14852 type biodegradation. Miss one of the three and the particle is not a microparticle as the text defines it. On concentration, 0.01% by weight is the general threshold for mixtures, but at product level the rule is that products with intentionally added microparticles may not be placed on the market, so do not treat the 0.01% figure as a safe harbour.",
        "fr": "L'entrée 78 de l'annexe XVII de REACH, introduite par le règlement (UE) 2023/2055, définit la microparticule de polymère synthétique comme une particule solide réunissant trois conditions : moins de 5 mm, insoluble dans l'eau, non dégradable. Suivez cet ordre. Mesurez d'abord la taille : si toutes les particules dépassent 5 mm, le matériau sort du champ. Vérifiez ensuite la nature chimique : perles de verre, mica et pigments minéraux ne sont pas des polymères synthétiques. Confirmez enfin la dégradabilité, par une méthode de type OCDE 301 ou ISO 14851 / 14852. Il suffit qu'une condition manque pour sortir de la définition. Côté concentration, 0,01 % en masse est le seuil général pour les mélanges, mais au niveau du produit la règle interdit la mise sur le marché de produits contenant des microparticules ajoutées intentionnellement : ne prenez pas ce 0,01 % pour un refuge.",
        "es": "La entrada 78 del anexo XVII de REACH, introducida por el Reglamento (UE) 2023/2055, define la micropartícula de polímero sintético como una partícula sólida que cumple tres cosas a la vez: menos de 5 mm, insoluble en agua y no degradable. Conviene seguir ese orden. Primero el tamaño: si todas las partículas superan 5 mm, el material queda fuera. Después la naturaleza química: las microesferas de vidrio, la mica y los pigmentos minerales no son polímeros sintéticos. Por último la degradabilidad, mediante un ensayo tipo OCDE 301 o ISO 14851 / 14852. Basta con que falte una condición para salir de la definición. En concentración, el 0,01 % en peso es el umbral general para mezclas, pero a nivel de producto la norma prohíbe comercializar productos con micropartículas añadidas intencionadamente: no tome ese 0,01 % como salvoconducto.",
        "ja": "REACH 附属書 XVII の第78項（規則 (EU) 2023/2055 で導入）は、合成高分子微粒子を「5mm 未満」「水に難溶」「難分解性」の三つを同時に満たす固体粒子と定義しています。この順で確認してください。まず粒径を測り、すべて 5mm 超なら対象外です。次に化学的な正体で、ガラスビーズ、マイカ、鉱物顔料は合成高分子ではありません。最後に分解性で、OECD 301 や ISO 14851 / 14852 のような生分解試験で確認します。一つ欠ければ条文上の微粒子に当たりません。濃度については、混合物では 0.01 重量% が一般しきい値ですが、製品レベルでは「意図的に微粒子を添加した製品は市場に投入できない」という規律であり、0.01% を安全圏と考えるのは危険です。",
        "ko": "REACH 부속서 XVII 제78항(규정 (EU) 2023/2055로 도입)은 합성 고분자 미세입자를 '5mm 미만', '물에 난용', '난분해성' 세 가지를 동시에 만족하는 고체 입자로 정의합니다. 이 순서로 확인하십시오. 먼저 입자 크기를 재고, 모두 5mm를 넘으면 대상이 아닙니다. 다음은 화학적 정체로, 유리 비즈·운모·광물 안료는 합성 고분자가 아닙니다. 마지막으로 분해성이며, OECD 301이나 ISO 14851 / 14852 같은 생분해 시험으로 확인합니다. 하나라도 빠지면 조문상 미세입자가 아닙니다. 농도는 혼합물에서 0.01 중량%가 일반 기준이지만, 제품 수준에서는 '미세입자를 의도적으로 첨가한 제품은 시장에 출시할 수 없다'는 규율이므로 0.01%를 안전지대로 보면 안 됩니다.",
    }),
    ("h2", {
        "zh": "二、輔料上誰踩線：一張對照表",
        "en": "2. Which trim components are exposed",
        "fr": "2. Quels composants d'accessoires sont concernés",
        "es": "2. Qué componentes quedan expuestos",
        "ja": "2. どの副資材部位が対象になるか",
        "ko": "2. 어떤 부자재 부위가 대상인가",
    }),
    ("table", (
        [
            {"zh": "輔料部位", "en": "Trim component", "fr": "Composant", "es": "Componente", "ja": "部位", "ko": "부위"},
            {"zh": "離 5 毫米門檻的距離", "en": "Distance from the 5 mm line", "fr": "Distance au seuil de 5 mm", "es": "Distancia al umbral de 5 mm", "ja": "5 mm の線からの距離", "ko": "5 mm 기준과의 거리"},
            {"zh": "要先問什麼", "en": "What to ask first", "fr": "Question à poser", "es": "Qué preguntar", "ja": "最初に確認すること", "ko": "먼저 물을 것"},
        ],
        [
            [
                {"zh": "吊牌亮粉印刷（UV 亮油撒粉）", "en": "Glitter print on hang tag (sprinkle over UV varnish)", "fr": "Impression pailletée sur étiquette (poudrage sur vernis UV)", "es": "Impresión con purpurina (espolvoreo sobre barniz UV)", "ja": "吊り札のラメ印刷（UVニスへの粉体散布）", "ko": "행택 글리터 인쇄(UV 바니시 위 파우더)"},
                {"zh": "高風險：亮粉粒徑常 0.1–1 mm", "en": "High risk: glitter flakes are often 0.1–1 mm", "fr": "Risque élevé : paillettes souvent de 0,1 à 1 mm", "es": "Riesgo alto: copos de 0,1 a 1 mm", "ja": "高リスク：ラメ片は通常 0.1〜1mm", "ko": "고위험: 글리터 입자 0.1~1mm"},
                {"zh": "亮粉的聚合物種類、是否為生物可分解亮粉", "en": "Polymer type, and whether it is a biodegradable glitter", "fr": "Type de polymère, caractère biodégradable", "es": "Tipo de polímero y si es purpurina biodegradable", "ja": "ポリマー種と生分解性ラメか", "ko": "폴리머 종류, 생분해 글리터 여부"},
            ],
            [
                {"zh": "亮片膠袋／雷射膜袋", "en": "Glitter or holographic poly bag", "fr": "Sachet glitter ou holographique", "es": "Bolsa glitter u holográfica", "ja": "グリッター／ホログラム袋", "ko": "글리터·홀로그램 봉투"},
                {"zh": "邊緣：膜是連續體，表面掉粉才是微粒", "en": "Borderline: the film is continuous; only shed powder counts", "fr": "Limite : le film est continu, seule la poudre détachée compte", "es": "Límite: el film es continuo, solo cuenta el polvo desprendido", "ja": "境界：フィルムは連続体で、脱落粉のみが粒子", "ko": "경계: 필름은 연속체, 탈락 분말만 입자"},
                {"zh": "表面耐磨測試（是否掉粉）、膜厚（µm）", "en": "Abrasion test for shedding, film thickness in µm", "fr": "Test d'abrasion, épaisseur en µm", "es": "Ensayo de abrasión, espesor en µm", "ja": "耐摩耗試験（粉落ち）、厚さ µm", "ko": "내마모 시험(분말 탈락), 두께 µm"},
            ],
            [
                {"zh": "3 mm 亮片（PET/PVC 圓片）", "en": "3 mm sequin (PET or PVC disc)", "fr": "Sequin 3 mm (disque PET ou PVC)", "es": "Lentejuela de 3 mm (disco PET o PVC)", "ja": "3mm スパンコール（PET/PVC 円盤）", "ko": "3mm 스팽글(PET·PVC 원판)"},
                {"zh": "高風險：整片小於 5 mm", "en": "High risk: the whole disc is under 5 mm", "fr": "Risque élevé : le disque entier est sous 5 mm", "es": "Riesgo alto: el disco entero mide menos de 5 mm", "ja": "高リスク：円盤全体が 5mm 未満", "ko": "고위험: 원판 전체가 5mm 미만"},
                {"zh": "實際粒徑分布、是否含增塑劑", "en": "Real size distribution, plasticiser content", "fr": "Distribution réelle des tailles, plastifiants", "es": "Distribución real de tamaños, plastificantes", "ja": "実測の粒径分布、可塑剤の有無", "ko": "실측 입도 분포, 가소제 함유 여부"},
            ],
            [
                {"zh": "6 mm 以上亮片、玻璃燙鑽", "en": "Sequins above 6 mm, glass hot-fix stones", "fr": "Sequins de plus de 6 mm, strass en verre", "es": "Lentejuelas de más de 6 mm, pedrería de vidrio", "ja": "6mm 超のスパンコール、ガラスストーン", "ko": "6mm 이상 스팽글, 유리 스톤"},
                {"zh": "低風險：粒徑超過門檻，材質亦非合成聚合物", "en": "Low risk: above the size threshold and not a synthetic polymer", "fr": "Risque faible : au-dessus du seuil et matériau non polymère", "es": "Riesgo bajo: supera el umbral y no es polímero sintético", "ja": "低リスク：粒径超過かつ合成高分子でない", "ko": "저위험: 크기 초과이며 합성 고분자 아님"},
                {"zh": "留一份實測粒徑記錄即可", "en": "Keep a measured size record on file", "fr": "Conserver un relevé de mesure", "es": "Guardar un registro de medición", "ja": "実測記録を保管", "ko": "실측 기록 보관"},
            ],
            [
                {"zh": "壓克力（塑料）燙鑽 3–4 mm", "en": "Acrylic hot-fix stone, 3–4 mm", "fr": "Strass acrylique 3–4 mm", "es": "Piedra acrílica de 3 a 4 mm", "ja": "アクリルストーン 3〜4mm", "ko": "아크릴 스톤 3~4mm"},
                {"zh": "高風險：塑料材質且小於 5 mm", "en": "High risk: plastic and under 5 mm", "fr": "Risque élevé : plastique et sous 5 mm", "es": "Riesgo alto: plástico y menos de 5 mm", "ja": "高リスク：プラスチックかつ 5mm 未満", "ko": "고위험: 플라스틱이며 5mm 미만"},
                {"zh": "能否改用玻璃或金屬替代，成本影響", "en": "Whether glass or metal can replace it, and the cost delta", "fr": "Remplacement par verre ou métal, écart de coût", "es": "Si se puede sustituir por vidrio o metal y su coste", "ja": "ガラス・金属への代替可否とコスト差", "ko": "유리·금속 대체 가능성과 비용 차이"},
            ],
        ]
    )),
    ("h2", {
        "zh": "三、核驗清單：向供應商索取五份資料",
        "en": "3. The verification pack: five documents to request",
        "fr": "3. Le dossier de vérification : cinq documents à demander",
        "es": "3. El expediente de verificación: cinco documentos",
        "ja": "3. 確認資料：供給者に求める五つの書類",
        "ko": "3. 확인 자료: 공급사에 요구할 다섯 가지 서류",
    }),
    ("ul", [
        {"zh": "粒徑分布實測報告（雷射粒度儀或篩分），要寫測試方法與儀器，不接受只寫「小顆粒」。",
         "en": "A measured particle size distribution (laser diffraction or sieving) naming the method and instrument — not a line saying 'fine particles'.",
         "fr": "Une distribution granulométrique mesurée (diffraction laser ou tamisage) précisant méthode et appareil — pas une mention « particules fines ».",
         "es": "Una distribución granulométrica medida (difracción láser o tamizado) con método e instrumento, no una línea que diga «partículas finas».",
         "ja": "実測の粒径分布（レーザー回折または篩分け）で、方法と装置を明記したもの。「微粒」の一言では不可。",
         "ko": "실측 입도 분포(레이저 회절 또는 체가름)로 방법과 장비를 명시한 자료. '미립자' 한 줄로는 불가."},
        {"zh": "聚合物身份：IR 光譜或供應商聲明，註明樹脂型號，例如 PET、PMMA、PLA 各有不同結論。",
         "en": "Polymer identity by IR spectrum or a supplier declaration naming the resin grade — PET, PMMA and PLA do not lead to the same answer.",
         "fr": "Identité du polymère par spectre IR ou déclaration nommant la résine : PET, PMMA et PLA ne donnent pas la même réponse.",
         "es": "Identidad del polímero por espectro IR o declaración que nombre la resina: PET, PMMA y PLA no llevan a la misma respuesta.",
         "ja": "IR スペクトルまたは樹脂銘柄を明記した供給者宣言。PET、PMMA、PLA では結論が変わります。",
         "ko": "IR 스펙트럼 또는 수지 등급을 명시한 공급사 선언. PET, PMMA, PLA는 결론이 다릅니다."},
        {"zh": "降解測試：OECD 301 系列或 ISO 14851／14852 的報告，注意報告上的樣品名稱要對得上實際用的那一批。",
         "en": "A degradation report under OECD 301 or ISO 14851 / 14852, with the sample name on the report matching the grade actually used.",
         "fr": "Un rapport de biodégradation OCDE 301 ou ISO 14851 / 14852, dont l'échantillon correspond à la qualité réellement utilisée.",
         "es": "Un informe de biodegradación OCDE 301 o ISO 14851 / 14852, con la muestra del informe coincidiendo con el grado usado.",
         "ja": "OECD 301 系または ISO 14851 / 14852 の分解試験報告。報告の試料名が実際に使う銘柄と一致しているか確認。",
         "ko": "OECD 301 계열 또는 ISO 14851 / 14852 분해 시험 성적서. 성적서의 시료명이 실제 사용 등급과 일치하는지 확인."},
        {"zh": "添加比例與位置：微粒是混在油墨、塗層還是膠層裡，這決定它會不會在洗滌與摩擦中釋出。",
         "en": "Addition rate and location: whether the particles sit in the ink, the coating or the adhesive decides whether they release in washing and abrasion.",
         "fr": "Taux et localisation : dans l'encre, le revêtement ou l'adhésif — cela décide de la libération au lavage et à l'abrasion.",
         "es": "Dosificación y ubicación: si están en la tinta, el recubrimiento o el adhesivo, eso decide la liberación en lavado y abrasión.",
         "ja": "添加率と存在位置。インキ、コーティング、粘着層のどこにあるかで、洗濯や摩擦での脱落が決まります。",
         "ko": "첨가율과 위치. 잉크·코팅·접착층 중 어디에 있는지가 세탁과 마찰에서의 탈락을 결정합니다."},
        {"zh": "變更通知承諾：換亮粉供應商要重新送檢，這條寫進品質協議比事後補救便宜。",
         "en": "A change-notification clause: switching glitter supplier means re-testing, and writing that into the quality agreement is cheaper than fixing it later.",
         "fr": "Une clause de notification de changement : changer de fournisseur de paillettes impose de retester, et l'écrire dans l'accord qualité coûte moins cher qu'un rattrapage.",
         "es": "Una cláusula de notificación de cambios: cambiar de proveedor de purpurina obliga a repetir ensayos, y escribirlo en el acuerdo de calidad sale más barato que corregirlo después.",
         "ja": "変更通知条項。ラメの供給先を変えたら再試験が必要になる旨を品質契約に書く方が、後から直すより安く済みます。",
         "ko": "변경 통지 조항. 글리터 공급사를 바꾸면 재시험이 필요하다는 내용을 품질 협약에 넣는 편이 나중에 수습하는 것보다 저렴합니다."},
    ]),
    ("h2", {
        "zh": "四、替代方案與代價",
        "en": "4. Substitution options and what they cost",
        "fr": "4. Options de substitution et leur coût",
        "es": "4. Opciones de sustitución y su coste",
        "ja": "4. 代替案とそのコスト",
        "ko": "4. 대체안과 비용",
    }),
    ("p", {
        "zh": "第一條路是改規格而不是換材料：把亮片從 3 mm 提到 6 mm，粒徑離開門檻，圖案設計要重畫，成本主要落在打樣與刀模，單價影響有限。第二條路是換材質：玻璃燙鑽、金屬化膜、雲母珠光粉都不屬於合成聚合物微粒，但金屬化膜仍是塑膠，回收端會抗議；雲母珠光粉在深色底上遮蓋力弱，需要多一道白底。第三條路是減量：把整面撒粉改成局部點綴，亮粉用量可能降一半以上，這是唯一同時降低材料成本與合規風險的做法。真正會漲價的是生物可分解亮粉與玻璃燙鑽，通常以倍數計，建議先確認目標市場是否真的查這條，再決定要不要全面換料。",
        "en": "The first route changes the specification rather than the material: moving sequins from 3 mm to 6 mm takes the particle off the threshold, artwork has to be redrawn, and the cost lands in sampling and dies rather than unit price. The second route changes material: glass stones, metallised film and mica pearl are not synthetic polymer microparticles, but metallised film is still plastic and recyclers will object, while mica needs an extra white base to cover on dark stock. The third route is reduction: replacing an all-over glitter sprinkle with spot decoration can cut glitter consumption by more than half, and it is the only option that lowers material cost and compliance risk at the same time. What genuinely costs more is biodegradable glitter and glass hot-fix stones, usually by a multiple, so confirm the destination market actually enforces this before repricing the whole range.",
        "fr": "La première voie change la spécification, pas la matière : passer les sequins de 3 à 6 mm sort la particule du seuil, il faut redessiner le motif, et le coût se loge dans les échantillons et les formes de découpe plutôt que dans le prix unitaire. La deuxième change de matière : strass de verre, film métallisé et nacre de mica ne sont pas des microparticules de polymère synthétique, mais le film métallisé reste du plastique et les recycleurs le refuseront, tandis que le mica demande une sous-couche blanche pour couvrir sur fond sombre. La troisième est la réduction : remplacer un poudrage intégral par une décoration localisée peut diviser la consommation de paillettes par deux, et c'est la seule option qui baisse à la fois le coût matière et le risque. Ce qui coûte réellement plus cher, ce sont les paillettes biodégradables et les strass de verre, souvent du simple au multiple : vérifiez que le marché visé applique vraiment le texte avant de reprixer toute la gamme.",
        "es": "La primera vía cambia la especificación, no el material: pasar las lentejuelas de 3 a 6 mm saca la partícula del umbral, hay que redibujar el motivo y el coste se va en muestras y troqueles más que en precio unitario. La segunda cambia de material: pedrería de vidrio, film metalizado y nácar de mica no son micropartículas de polímero sintético, pero el film metalizado sigue siendo plástico y los recicladores lo rechazan, y la mica necesita una base blanca para cubrir sobre fondo oscuro. La tercera es reducción: sustituir el espolvoreo total por decoración localizada puede bajar el consumo de purpurina más de la mitad, y es la única opción que reduce a la vez coste de material y riesgo. Lo que de verdad encarece son la purpurina biodegradable y la pedrería de vidrio, a menudo por múltiplos: confirme que el mercado destino aplica realmente la norma antes de recalcular toda la gama.",
        "ja": "第一の道は素材ではなく仕様を変えることです。スパンコールを 3mm から 6mm に上げれば粒径はしきい値の外に出ます。図案の描き直しが必要で、コストは単価よりも試作と抜き型に乗ります。第二の道は素材変更です。ガラスストーン、金属化フィルム、マイカパールは合成高分子微粒子ではありませんが、金属化フィルムはプラスチックのままで回収側が難色を示し、マイカは濃色地で隠すための白下地が一枚増えます。第三の道は削減です。全面散布を部分装飾に変えればラメ使用量は半分以下になり、素材コストと法令リスクを同時に下げられる唯一の案です。本当に値が上がるのは生分解性ラメとガラスストーンで、しばしば数倍になります。全品番を値上げする前に、仕向市場が実際にこの条文を運用しているか確認してください。",
        "ko": "첫째 길은 소재가 아니라 사양을 바꾸는 것입니다. 스팽글을 3mm에서 6mm로 올리면 입자가 기준선 밖으로 나가고, 도안을 다시 그려야 하며, 비용은 단가보다 샘플과 금형에 붙습니다. 둘째 길은 소재 교체입니다. 유리 스톤, 금속화 필름, 운모 펄은 합성 고분자 미세입자가 아니지만 금속화 필름은 여전히 플라스틱이라 재활용 업계가 반대하고, 운모는 어두운 바탕에서 덮으려면 흰 바탕 인쇄가 한 번 더 필요합니다. 셋째 길은 감축입니다. 전면 살포를 부분 장식으로 바꾸면 글리터 사용량이 절반 이하로 줄고, 소재비와 규제 리스크를 동시에 낮추는 유일한 방법입니다. 실제로 값이 오르는 것은 생분해 글리터와 유리 스톤이며 흔히 몇 배입니다. 전 품번 가격을 다시 계산하기 전에 목적지 시장이 이 조항을 실제로 집행하는지 먼저 확인하십시오.",
    }),
    ("h2", {
        "zh": "五、各市場的本地要求與標示",
        "en": "5. Local requirements in each market",
        "fr": "5. Exigences locales par marché",
        "es": "5. Requisitos locales por mercado",
        "ja": "5. 市場ごとの現地要件と表示",
        "ko": "5. 시장별 현지 요건과 표시",
    }),
    ("p", {
        "zh": "法國走 AGEC 這條線，包裝與紡織品的分類標誌（Triman）與標示義務（étiquetage）本來就要求把「哪個部件要丟哪一桶」寫清楚；亮片與燙鑽屬「可拆卸小件」的爭議區，產品說明（fiche produit）上最好直接寫明不可分離。西班牙除了歐盟條文，還有 Ley 7/2022 的塑料稅與 RD 1055/2022 的包裝標示，含塑膠的裝飾件在重量申報上要單獨列。日本沒有對應的微粒禁令，但《プラスチック資源循環法》要求事業者減量與再資源化，加上《景品表示法》對「環境に優しい」這類表示的規制，宣稱要保守；吊牌若附洗水標，仍受《家庭用品品質表示法》與 JIS L 0001 洗濯表示管。韓國可用《화학물질의 등록 및 평가 등에 관한 법률》（화평법）要求化學成分資訊，宣稱則看《표시광고법》。中國方面，《關於進一步加強塑料污染治理的意見》（發改環資〔2020〕80 號）管的是塑料製品减量，纖維成分與洗護標示則依 GB 5296.4。",
        "en": "France runs this through AGEC: the Triman sorting mark and the labelling duty already require you to state which bin each component goes in, and sequins and stones sit in the awkward 'detachable small part' zone, so the product sheet is the right place to say clearly that they are not separable. Spain adds Ley 7/2022 and its plastic tax plus the packaging marking rules of RD 1055/2022: plastic-bearing decorations must be declared separately by weight. Japan has no equivalent particle ban, but the Plastic Resource Circulation Act pushes reduction and recycling, and the Act against Unjustifiable Premiums and Misleading Representations restricts broad 'eco-friendly' wording, so keep claims narrow; a hang tag carrying a care label still falls under the Household Goods Quality Labelling Act and JIS L 0001 care symbols. Korea can require chemical composition data under K-REACH (화평법) while advertising claims fall under the Act on Fair Labelling and Advertising (표시광고법). In China, the 2020 opinion on strengthening plastic pollution control (发改环资〔2020〕80号) drives plastic reduction, and fibre content plus care labelling follow GB 5296.4.",
        "fr": "La France passe par AGEC : la signalétique Triman et l'obligation d'étiquetage imposent déjà d'indiquer la filière de chaque composant, et sequins comme strass tombent dans la zone inconfortable des « petites pièces détachables » — la fiche produit est le bon endroit pour dire clairement qu'ils ne se séparent pas. L'Espagne ajoute la Ley 7/2022 et sa taxe plastique, plus le marquage des emballages du RD 1055/2022 : les décors contenant du plastique se déclarent séparément en poids. Le Japon n'a pas d'interdiction équivalente, mais la loi sur la circulation des ressources plastiques pousse à la réduction et au recyclage, et la loi sur les représentations (景品表示法) encadre les mentions « respectueux de l'environnement » : restez précis. Une étiquette portant un marquage d'entretien relève de la loi sur l'étiquetage des biens de consommation et des symboles JIS L 0001. La Corée peut exiger la composition chimique via K-REACH (화평법), les allégations relevant de la loi 표시광고법. En Chine, l'avis de 2020 sur la lutte contre la pollution plastique (发改环资〔2020〕80号) encadre la réduction, la composition et l'entretien suivant GB 5296.4.",
        "es": "Francia lo canaliza por AGEC: la señalización Triman y la obligación de etiquetado ya exigen indicar a qué contenedor va cada componente, y lentejuelas y pedrería caen en la zona incómoda de «pieza pequeña desmontable», así que la ficha de producto es el lugar para decir con claridad que no se separan. España añade la Ley 7/2022 con su impuesto al plástico y el marcado de envases del RD 1055/2022: las decoraciones con plástico se declaran aparte por peso. Japón no tiene una prohibición equivalente, pero la ley de circulación de recursos plásticos impulsa reducción y reciclaje, y la ley contra representaciones engañosas limita el «respetuoso con el medio ambiente» genérico, así que conviene ser preciso; una etiqueta con símbolos de cuidado sigue bajo la ley de etiquetado de bienes de consumo y JIS L 0001. Corea puede exigir composición química vía K-REACH (화평법) y las alegaciones se rigen por la ley 표시광고법. En China, el dictamen de 2020 sobre contaminación plástica (发改环资〔2020〕80号) marca la reducción, y la composición y el cuidado siguen GB 5296.4.",
        "ja": "フランスは AGEC の枠組みで、Triman の分別表示と étiquetage（表示義務）が「どの部品をどの分別に出すか」を書くことを既に求めています。スパンコールやストーンは「取り外し可能な小片」という微妙な位置にあり、分離不可であることを fiche produit（製品情報）に明記するのが安全です。スペインは Ley 7/2022 のプラスチック税と RD 1055/2022 の包装表示が加わり、プラスチックを含む装飾は重量申告を分けて行います。日本に対応する粒子禁令はありませんが、プラスチック資源循環法が減量と再資源化を求め、景品表示法が「環境に優しい」といった表示を規制するため、表現は狭く保つべきです。洗濯表示を伴う吊り札は家庭用品品質表示法と JIS L 0001 の対象でもあります。韓国は 화평법（化学物質の登録及び評価に関する法律）で化学成分情報を求められ、表示は 표시광고법 の対象です。中国は 2020 年のプラスチック汚染対策意見（发改环资〔2020〕80号）が減量を促し、繊維組成と取扱表示は GB 5296.4 に従います。",
        "ko": "프랑스는 AGEC 체계로, Triman 분리배출 표시와 étiquetage(표시 의무)가 이미 '어느 부품을 어디에 버리는지'를 적도록 요구합니다. 스팽글과 스톤은 '분리 가능한 작은 부품'이라는 애매한 위치에 있으므로 분리되지 않는다는 점을 fiche produit(제품 정보)에 명확히 쓰는 편이 안전합니다. 스페인은 Ley 7/2022의 플라스틱세와 RD 1055/2022의 포장 표시가 더해져, 플라스틱이 포함된 장식은 중량 신고를 따로 합니다. 일본에는 대응하는 입자 금지가 없지만 플라스틱 자원순환법이 감축과 재자원화를 요구하고, 景品表示法이 '환경에 친화적' 같은 표현을 규제하므로 표현은 좁게 유지해야 합니다. 취급 표시가 붙는 행택은 家庭用品品質表示法과 JIS L 0001의 대상이기도 합니다. 한국은 화평법으로 화학 성분 정보를 요구받을 수 있고, 표시 의무와 환경 문구는 표시광고법의 적용을 받습니다. 중국은 2020년 플라스틱 오염 대책 의견(发改环资〔2020〕80号)이 감축을 이끌고, 섬유 조성과 취급 표시는 GB 5296.4를 따릅니다.",
    }),
    ("callout", {
        "zh": "不要寫「零微塑膠」或「100% 可降解」這種無法證明的字。可以寫的是具體事實：粒徑分佈、聚合物種類、通過哪一項測試、以及在什麼條件下可分解。品牌方的合規部門看的是報告編號，不是形容詞。",
        "en": "Do not print 'zero microplastics' or '100% degradable' — neither can be proven on a tag. What you can state is specific: the size distribution, the polymer type, which test was passed, and under what conditions it degrades. A brand's compliance team reads report numbers, not adjectives.",
        "fr": "N'imprimez ni « zéro microplastique » ni « 100 % dégradable » : rien de tout cela ne se prouve sur une étiquette. Ce que vous pouvez affirmer est factuel : distribution granulométrique, type de polymère, test réussi, conditions de dégradation. Le service conformité d'une marque lit des numéros de rapport, pas des adjectifs.",
        "es": "No imprima «cero microplásticos» ni «100 % degradable»: ninguna de las dos cosas se puede demostrar en una etiqueta. Lo que sí puede afirmar es concreto: distribución de tamaños, tipo de polímero, qué ensayo se superó y en qué condiciones se degrada. El equipo de cumplimiento de una marca lee números de informe, no adjetivos.",
        "ja": "「マイクロプラスチックゼロ」「100% 分解」は書かないでください。吊り札の上では証明できません。書けるのは具体的事実です。粒径分布、ポリマー種、どの試験に通ったか、どの条件で分解するか。ブランドのコンプライアンス部門が見るのは報告書番号で、形容詞ではありません。",
        "ko": "'미세플라스틱 제로', '100% 분해'는 쓰지 마십시오. 행택 위에서 증명할 수 없습니다. 쓸 수 있는 것은 구체적 사실입니다. 입도 분포, 폴리머 종류, 어떤 시험을 통과했는지, 어떤 조건에서 분해되는지. 브랜드 컴플라이언스 팀이 보는 것은 성적서 번호이지 형용사가 아닙니다.",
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
        {"zh": "<a href='sequin-rhinestone-trims-guide.html'>亮片與燙鑽輔料：規格、附著力與檢驗</a>",
         "en": "<a href='sequin-rhinestone-trims-guide.html'>Sequins and rhinestones: specification, adhesion and inspection</a>",
         "fr": "<a href='sequin-rhinestone-trims-guide.html'>Sequins et strass : spécification, adhérence, contrôle</a>",
         "es": "<a href='sequin-rhinestone-trims-guide.html'>Lentejuelas y pedrería: especificación, adherencia, inspección</a>",
         "ja": "<a href='sequin-rhinestone-trims-guide.html'>スパンコールとストーン：仕様・接着・検査</a>",
         "ko": "<a href='sequin-rhinestone-trims-guide.html'>스팽글과 스톤: 사양·접착·검사</a>"},
        {"zh": "<a href='pfas-restrictions-apparel-trims-guide.html'>PFAS 限制與輔料：哪些塗層要先換</a>",
         "en": "<a href='pfas-restrictions-apparel-trims-guide.html'>PFAS restrictions and trims: which coatings to change first</a>",
         "fr": "<a href='pfas-restrictions-apparel-trims-guide.html'>Restrictions PFAS : quels revêtements changer d'abord</a>",
         "es": "<a href='pfas-restrictions-apparel-trims-guide.html'>Restricciones PFAS: qué recubrimientos cambiar primero</a>",
         "ja": "<a href='pfas-restrictions-apparel-trims-guide.html'>PFAS 規制と副資材：先に替えるコーティング</a>",
         "ko": "<a href='pfas-restrictions-apparel-trims-guide.html'>PFAS 규제와 부자재: 먼저 바꿀 코팅</a>"},
        {"zh": "<a href='hang-tag-green-claims-ftc-eu-guide.html'>吊牌上的環保宣稱：FTC 與歐盟的口徑</a>",
         "en": "<a href='hang-tag-green-claims-ftc-eu-guide.html'>Green claims on hang tags: FTC and EU wording</a>",
         "fr": "<a href='hang-tag-green-claims-ftc-eu-guide.html'>Allégations vertes sur étiquettes : FTC et UE</a>",
         "es": "<a href='hang-tag-green-claims-ftc-eu-guide.html'>Alegaciones verdes en etiquetas: FTC y UE</a>",
         "ja": "<a href='hang-tag-green-claims-ftc-eu-guide.html'>吊り札の環境表示：FTC と EU の考え方</a>",
         "ko": "<a href='hang-tag-green-claims-ftc-eu-guide.html'>행택 환경 표시: FTC와 EU 기준</a>"},
        {"zh": "<a href='poly-bag-eco-options.html'>膠袋的環保選項：材質、厚度與回收</a>",
         "en": "<a href='poly-bag-eco-options.html'>Eco options for poly bags: material, thickness, recycling</a>",
         "fr": "<a href='poly-bag-eco-options.html'>Options écologiques pour sachets : matière, épaisseur, recyclage</a>",
         "es": "<a href='poly-bag-eco-options.html'>Opciones ecológicas para bolsas: material, espesor, reciclaje</a>",
         "ja": "<a href='poly-bag-eco-options.html'>ポリ袋の環境対応：素材・厚さ・リサイクル</a>",
         "ko": "<a href='poly-bag-eco-options.html'>비닐봉투 친환경 옵션: 소재·두께·재활용</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把您現在用的亮粉、亮片或燙鑽規格、目標市場與年用量發給我們，我們回一份對照判斷：哪些項目需要改粒徑、哪些只要換材質、哪些應該直接減量，並附上要向供應商索取的文件清單。",
            "en": "Send the glitter, sequin or hot-fix specification you use today, the destination market and annual volume, and we return a mapped assessment: what needs a size change, what only needs a material change, what should simply be reduced, plus the document list to request.",
            "fr": "Envoyez la spécification de paillettes, sequins ou strass utilisée, le marché visé et le volume annuel : nous renvoyons une évaluation composant par composant — ce qui exige un changement de taille, de matière, ou une simple réduction — avec la liste des documents à demander.",
            "es": "Envíe la especificación de purpurina, lentejuela o pedrería que usa hoy, el mercado destino y el volumen anual: devolvemos una evaluación por componente, qué requiere cambiar de tamaño, de material o simplemente reducir, con la lista de documentos que hay que pedir.",
            "ja": "現在お使いのラメ・スパンコール・ストーンの仕様、仕向市場、年間使用量をお送りください。部位ごとの判定案を返します。粒径を変えるべき項目、素材を変えるべき項目、単純に減らすべき項目と、求めるべき書類リストを整理します。",
            "ko": "현재 쓰는 글리터·스팽글·핫픽스 사양, 목적지 시장, 연간 사용량을 보내주시면 부위별 판정안을 회신합니다. 입도를 바꿔야 할 항목, 소재를 바꿔야 할 항목, 단순히 줄여야 할 항목과 요구할 서류 목록을 정리합니다.",
        },
        "btn": {"zh": "索取微塑膠合規對照", "en": "Request a microplastics compliance map", "fr": "Demander une cartographie de conformité",
                "es": "Pedir un mapa de cumplimiento", "ja": "微プラスチック適合の整理を依頼", "ko": "미세플라스틱 적합성 정리 요청"},
    }),
]

slug = "eu-microplastics-restriction-glitter-hang-tags"
html = render(BODY1)
html = '  <section class="article-body">\n    <div class="container">\n\n' + html + "\n\n    </div>\n  </section>"
build_page(slug, T1, D1, CAT1, H1_1, M, html, "blog/%s.html" % slug)
print("  EN title len:", len(T1["en"]), "| EN desc len:", len(D1["en"]))
