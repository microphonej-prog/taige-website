# -*- coding: utf-8 -*-
"""2026-12-01 14:00 每日 FAQ #1：绿色声称 × 吊牌（日/韩/中）
英文主稿 → zh/fr/es/ja/ko 从英文翻译。
"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
TEMPLATE = "blog/cbam-metal-trims-carbon-data.html"
OLD_TITLE_ZH = "CBAM 與金屬輔料：鋼製鈕扣、鉚釘與氣眼的碳數據怎麼給"
OLD_SLUG = "cbam-metal-trims-carbon-data"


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


M = {
    "zh": "泰閣包裝 · 更新於 2026年12月1日", "en": "By TAGE Packaging · Updated December 1, 2026",
    "fr": "Par TAGE Packaging · Mis à jour le 1er décembre 2026",
    "es": "Por TAGE Packaging · Actualizado el 1 de diciembre de 2026",
    "ja": "泰閣包装 · 2026年12月1日更新", "ko": "TAGE 패키징 · 2026년 12월 1일 업데이트",
}

T1 = {
    "zh": "吊牌環保聲明的日韓中紅線：景品表示法、表示廣告法與廣告法怎麼管",
    "en": "Green Claims on Custom Hang Tags: Japan, Korea and China Rules | TAGE",
    "fr": "Allégations vertes sur étiquettes suspendues : Japon, Corée, Chine | TAGE",
    "es": "Alegaciones verdes en etiquetas colgantes: Japón, Corea y China | TAGE",
    "ja": "下げ札の環境表示：日本・韓国・中国のルール比較｜TAGE",
    "ko": "행택 환경 표시: 일본·한국·중국 규정 비교｜TAGE",
}
D1 = {
    "zh": "日本看景品表示法的優良誤認與不實證廣告訴規，韓國看表示廣告法的舉證責任，中國看廣告法第 28 條。同一句英文在三地的合規成本完全不同，本文給對照表與供應商可提供的證據。",
    "en": "How Japan, Korea and China police green claims on custom hang tags: what can be printed, the evidence each market expects, and the label duties behind it.",
    "fr": "Le Japon encadre les allégations vertes par l'obligation de preuve, la Corée par sa loi sur l'étiquetage et la publicité, la Chine par l'article 28 de sa loi sur la publicité. Tableau comparatif pour étiquettes personnalisées et les cinq preuves qu'un fournisseur peut remettre.",
    "es": "Japón exige prueba previa de las afirmaciones verdes, Corea aplica su ley de etiquetado y publicidad, China el artículo 28 de su ley de publicidad. Tabla comparativa para etiquetas personalizadas y las cinco pruebas que puede entregar un proveedor.",
    "ja": "日本は景品表示法の優良誤認と不実証広告規制、韓国は表示広告法の立証責任、中国は広告法第 28 条で環境表示を規律します。同じ英文が三市場でどう扱われるかの対照表と、供給側が出せる証拠を整理します。",
    "ko": "일본은 경품표시법의 우량오인과 불실증 광고 규제, 한국은 표시광고법의 입증 책임, 중국은 광고법 제28조로 환경 표시를 규율합니다. 같은 영문 문구가 세 시장에서 어떻게 달라지는지 대조표와 공급사가 제출할 수 있는 증거를 정리합니다.",
}
CAT1 = {
    "zh": "綠色聲明與綠色洗白", "en": "Green Claims &amp; Greenwashing", "fr": "Allégations et écoblanchiment",
    "es": "Alegaciones y lavado verde", "ja": "グリーン主張とグリーンウォッシュ", "ko": "그린워싱과 표시",
}
H1_1 = {
    "zh": "同一張吊牌，三個市場：日韓中怎麼管環保聲明",
    "en": "One Hang Tag, Three Markets: How Japan, Korea and China Police Green Claims",
    "fr": "Une étiquette, trois marchés : comment le Japon, la Corée et la Chine encadrent les allégations vertes",
    "es": "Una etiqueta, tres mercados: cómo regulan Japón, Corea y China las alegaciones verdes",
    "ja": "同じ下げ札、三つの市場：日本・韓国・中国の環境表示ルール",
    "ko": "같은 행택, 세 개의 시장: 일본·한국·중국의 환경 표시 규정",
}

BODY1 = [
    ("p", {
        "zh": "吊牌是品牌手上最便宜、也最容易被要求印上環保聲明的版面。歐洲現在有 (EU) 2024/825 統一處理，亞洲沒有單一規則：日本走《景品表示法》與《家庭用品品質表示法》，韓國走《表示廣告法》，中國走《廣告法》與 GB/T 24021。同一句英文，在三個市場裡的命運完全不同。本文講清哪類字能印、要備哪些證據，以及印前十分鐘該核對什麼。",
        "en": "A hang tag is the cheapest surface a brand owns, and the one most likely to be asked to carry an environmental claim. Europe now handles that with Directive (EU) 2024/825. Asia has no single rule: Japan works through its Act against Unjustifiable Premiums and Misleading Representations, Korea through its Act on Fair Labelling and Advertising, China through its Advertising Law and GB/T 24021. The same English sentence lands very differently in the three markets. Here is which words can be printed, which evidence has to exist behind them, and what to check in the ten minutes before the file goes to press.",
        "fr": "L'étiquette est la surface la moins chère dont dispose une marque, et celle sur laquelle on demande le plus souvent une allégation environnementale. L'Europe traite désormais ce sujet par la directive (UE) 2024/825. L'Asie n'a pas de règle unique : le Japon applique sa loi contre les représentations trompeuses, la Corée sa loi sur l'étiquetage et la publicité, la Chine sa loi sur la publicité et la norme GB/T 24021. La même phrase anglaise se comporte très différemment dans les trois marchés. Voici quels mots peuvent être imprimés, quelles preuves doivent exister derrière, et ce qu'il faut vérifier dans les dix minutes qui précèdent le bon à tirer.",
        "es": "La etiqueta es la superficie más barata que tiene una marca y la que más a menudo debe llevar una alegación ambiental. Europa lo resuelve con la Directiva (UE) 2024/825. Asia no tiene una regla única: Japón aplica su ley contra las representaciones engañosas, Corea su ley de etiquetado y publicidad, China su ley de publicidad y la norma GB/T 24021. La misma frase en inglés se comporta de forma muy distinta en los tres mercados. Aquí van qué palabras pueden imprimirse, qué pruebas deben existir detrás y qué revisar en los diez minutos previos a la aprobación de arte.",
        "ja": "下げ札はブランドが持つ最も安価な面であり、環境表示を求められやすい場所でもあります。欧州は (EU) 2024/825 で一元的に扱うようになりましたが、アジアに単一の規則はありません。日本は景品表示法と家庭用品品質表示法、韓国は表示広告法、中国は広告法と GB/T 24021 で規律します。同じ英文が三つの市場でまったく違う扱いになります。印刷できる語、その背後に必要な証拠、入稿前十分に確認すべき点を整理します。",
        "ko": "행택은 브랜드가 가진 가장 저렴한 면이며, 환경 표시를 요구받기 쉬운 위치입니다. 유럽은 (EU) 2024/825로 이를 통일해 다루지만 아시아에 단일 규칙은 없습니다. 일본은 경품표시법과 가정용품품질표시법, 한국은 표시광고법, 중국은 광고법과 GB/T 24021로 규율합니다. 같은 영문 문장이 세 시장에서 전혀 다르게 취급됩니다. 인쇄할 수 있는 문구, 그 뒤에 필요한 증거, 인쇄 전 10분에 확인할 항목을 정리합니다.",
    }),
    ("h2", {
        "zh": "一、三個市場，三套「不能寫」的清單",
        "en": "1. Three markets, three lists of what cannot be printed",
        "fr": "1. Trois marchés, trois listes de ce qui ne peut pas être imprimé",
        "es": "1. Tres mercados, tres listas de lo que no puede imprimirse",
        "ja": "1. 三つの市場、三つの「書けない」リスト",
        "ko": "1. 세 시장, 세 가지 '쓸 수 없는' 목록",
    }),
    ("p", {
        "zh": "日本的核心是「優良誤認」——讓消費者覺得商品在環保上明顯優於實際。景品表示法還有一條更厲害的「不實證廣告訴規」：消費者廳要求提出依據時，廣告主必須在 15 天內交出合理根據，交不出就認定違法。這裡的責任人是在日本銷售的品牌，不是印刷廠；但印在吊牌上的字就是那份「廣告」，所以文案一旦寫成絕對句，品牌幾乎沒有退路。",
        "en": "In Japan the core concept is 優良誤認 — making consumers believe a product is markedly better environmentally than it is. The Act also carries a prior-substantiation rule: when the Consumer Affairs Agency asks for the basis of a claim, the advertiser must produce reasonable grounds within 15 days or the claim is treated as unlawful. The responsible party is the brand selling in Japan, not the printer — but the words on the hang tag are the advertisement, so an absolute statement leaves the brand almost no room.",
        "fr": "Au Japon, le cœur du sujet est la 優良誤認 : faire croire au consommateur que le produit est nettement meilleur, sur le plan environnemental, qu'il ne l'est. La loi prévoit aussi une obligation de preuve préalable : si l'Agence des affaires des consommateurs demande le fondement d'une allégation, l'annonceur doit produire des éléments raisonnables sous 15 jours, faute de quoi l'allégation est jugée illicite. Le responsable est la marque qui vend au Japon, non l'imprimeur — mais les mots imprimés sur l'étiquette sont la publicité : une formulation absolue ne laisse presque aucune marge.",
        "es": "En Japón el concepto central es 優良誤認: hacer creer al consumidor que el producto es notablemente mejor en lo ambiental de lo que es. La ley incluye además una exigencia de prueba previa: si la Agencia de Asuntos del Consumidor pide la base de una alegación, el anunciante debe aportar fundamentos razonables en 15 días o la alegación se considera ilícita. El responsable es la marca que vende en Japón, no el impresor, pero las palabras de la etiqueta son la publicidad: una formulación absoluta no deja margen.",
        "ja": "日本の中心概念は「優良誤認」です。環境面で実際よりも著しく優れていると消費者に思わせる表示です。さらに景品表示法には不実証広告規制があり、消費者庁から根拠の提出を求められた広告主は 15 日以内に合理的根拠を示さなければならず、示せなければ違法とされます。責任主体は日本で販売するブランドであり印刷会社ではありませんが、下げ札の文字がその広告そのものです。断定的な表現はブランドの逃げ道をほぼ消します。",
        "ko": "일본의 핵심 개념은 '우량오인'입니다. 환경 면에서 실제보다 현저히 우수하다고 소비자를 오인시키는 표시입니다. 경품표시법에는 불실증 광고 규제도 있어, 소비자청이 근거 제출을 요구하면 광고주는 15일 이내에 합리적 근거를 내야 하고, 내지 못하면 위법으로 판단됩니다. 책임 주체는 일본에서 판매하는 브랜드이며 인쇄사가 아니지만, 행택의 문구가 곧 그 광고이므로 단정적 표현은 브랜드의 여지를 거의 없앱니다.",
    }),
    ("p", {
        "zh": "韓國走的是舉證與比較兩條線。《表示廣告法》禁止虛假、誇張與不公平的比較，公平交易委員會另有環境相關的表示廣告審查指南，重點是：用語要具體、依據要能出示、不能只拿一個好指標掩蓋整體。實務上最容易出事的是「親環境」「 Eco 」這類沒有範圍的泛稱，以及把業界慣例寫成絕對值（例如把「可回收」寫成「100% 回收」）。",
        "en": "Korea runs on two tracks: substantiation and comparison. The Act on Fair Labelling and Advertising bans false, exaggerated and unfairly comparative statements, and the Fair Trade Commission publishes environmental claims review guidelines whose emphasis is specificity: a defined scope, evidence that can be produced, and no single favourable indicator used to imply a whole-product verdict. In practice the exposures are vague cover-all terms such as eco-friendly, and turning a trade norm into an absolute — writing 100% recyclable where the real position is recyclable in some facilities.",
        "fr": "La Corée fonctionne sur deux axes : la preuve et la comparaison. La loi sur l'étiquetage et la publicité interdit les affirmations fausses, exagérées et les comparaisons déloyales, et la Commission de la concurrence publie des lignes directrices sur les allégations environnementales axées sur la précision : périmètre défini, preuve producible, et pas un seul indicateur favorable pour suggérer un verdict global. En pratique, les risques sont les termes génériques du type « respectueux de l'environnement » et la transformation d'un usage courant en absolu — écrire 100 % recyclable alors que le produit ne l'est que dans certaines filières.",
        "es": "Corea funciona en dos ejes: prueba y comparación. La ley de etiquetado y publicidad prohíbe afirmaciones falsas, exageradas y comparaciones desleales, y la Comisión de Comercio Justo publica guías sobre alegaciones ambientales centradas en la concreción: alcance definido, prueba disponible y no usar un solo indicador favorable para sugerir un veredicto global. En la práctica los riesgos son los términos genéricos tipo «respetuoso con el medio ambiente» y convertir una práctica habitual en absoluto: escribir 100 % reciclable cuando solo lo es en ciertas plantas.",
        "ja": "韓国は立証と比較の二本立てです。表示広告法は虚偽・誇張・不当な比較表示を禁じ、公正取引委員会は環境関連の表示広告審査指針を示しています。要点は具体性です。範囲を定めること、根拠を提示できること、一つの良い指標で全体を語らないこと。実務で危ないのは「環境にやさしい」のような範囲のない包括語と、業界の慣行を絶対値に変える書き方（一部施設で可能なのに「100% リサイクル可能」）です。",
        "ko": "한국은 입증과 비교, 두 축으로 움직입니다. 표시광고법은 허위·과장·부당한 비교 표시를 금지하고, 공정거래위원회는 환경 관련 표시·광고 심사지침을 제시합니다. 핵심은 구체성입니다. 범위를 정하고, 근거를 제시할 수 있어야 하며, 하나의 좋은 지표로 전체를 말해서는 안 됩니다. 실무에서 위험한 것은 '친환경'처럼 범위 없는 포괄어와 업계 관행을 절대값으로 바꾸는 표기입니다(일부 설비에서만 가능한데 '100% 재활용 가능').",
    }),
    ("p", {
        "zh": "中國的入口是《廣告法》。第 4 條要求廣告不得含有虛假或引人誤解的內容，第 28 條列了五種虛假廣告情形，其中「商品性能、功能、用途等信息與實際情況不符」與「以虛假內容欺騙、誤導消費者」最常被用在環保宣稱上；《反不正當競爭法》第 8 條另有虛假宣傳的規定。自我環境聲明可依 GB/T 24021（等同採用 ISO 14021）建立，這套標準明確要求：不得使用含糊的、無具體依據的環境聲明，且「可降解」「可回收」必須說明適用條件。",
        "en": "China's entry point is the Advertising Law. Article 4 requires that advertising contain nothing false or misleading, and Article 28 lists five forms of false advertising — two of which are used most often against green claims: performance, function or use that does not match reality, and content that deceives or misleads consumers. The Anti-Unfair Competition Law adds false publicity in Article 8. Self-declared environmental claims can be built on GB/T 24021, the national adoption of ISO 14021, which requires claims to be specific and substantiated: degradable and recyclable must state the conditions under which they hold.",
        "fr": "En Chine, la porte d'entrée est la loi sur la publicité. L'article 4 exige une publicité sans contenu faux ou trompeur, et l'article 28 énumère cinq formes de publicité mensongère, dont deux servent le plus souvent contre les allégations vertes : des performances ou usages qui ne correspondent pas à la réalité, et un contenu qui trompe le consommateur. La loi contre la concurrence déloyale ajoute la publicité mensongère à son article 8. Les auto-déclarations environnementales peuvent s'appuyer sur GB/T 24021, adoption nationale de l'ISO 14021, qui exige des déclarations précises et étayées : « dégradable » et « recyclable » doivent préciser les conditions.",
        "es": "En China la puerta de entrada es la Ley de Publicidad. El artículo 4 exige que la publicidad no contenga nada falso ni engañoso, y el artículo 28 enumera cinco formas de publicidad falsa, dos de las cuales se usan sobre todo contra alegaciones verdes: prestaciones o usos que no coinciden con la realidad, y contenidos que engañan al consumidor. La Ley Anticompetencia Desleal añade la publicidad falsa en su artículo 8. Las autodeclaraciones ambientales pueden apoyarse en GB/T 24021, adopción nacional de la ISO 14021, que exige declaraciones concretas y sustentadas: «degradable» y «reciclable» deben indicar sus condiciones.",
        "ja": "中国の入口は広告法です。第 4 条は虚偽または誤解を招く内容を禁じ、第 28 条は虚偽広告の五類型を列挙します。環境表示で最も使われるのは「性能・機能・用途が実際と異なる」と「虚偽の内容で消費者を欺く」の二つです。不正競争防止法第 8 条にも虚偽宣伝の規定があります。自己環境宣言は GB/T 24021（ISO 14021 の国内採用）で組み立てられ、あいまいで根拠のない宣言を禁じ、「分解可能」「リサイクル可能」には成立条件の明示を求めます。",
        "ko": "중국의 관문은 광고법입니다. 제4조는 허위 또는 오인하게 하는 내용을 금지하고, 제28조는 허위 광고의 다섯 유형을 열거합니다. 환경 표시에 가장 많이 적용되는 것은 '성능·기능·용도가 실제와 다름'과 '허위 내용으로 소비자를 기만'입니다. 부정경쟁방지법 제8조에도 허위 선전 규정이 있습니다. 자기 환경선언은 GB/T 24021(ISO 14021의 국가 채택)로 구성할 수 있으며, 모호하고 근거 없는 선언을 금지하고 '분해 가능', '재활용 가능'에는 성립 조건을 밝히도록 요구합니다.",
    }),
    ("h2", {
        "zh": "二、能印什麼、要備什麼：四個市場對照",
        "en": "2. What can be printed and what must exist: four markets side by side",
        "fr": "2. Ce qui peut être imprimé et ce qui doit exister : quatre marchés côte à côte",
        "es": "2. Qué puede imprimirse y qué debe existir: cuatro mercados en paralelo",
        "ja": "2. 何を印刷でき、何を用意するか：四市場の対照",
        "ko": "2. 무엇을 인쇄할 수 있고 무엇을 갖춰야 하는가: 네 시장 대조",
    }),
    ("table", (
        [
            {"zh": "市場與法源", "en": "Market and source", "fr": "Marché et source", "es": "Mercado y fuente", "ja": "市場と根拠法", "ko": "시장과 근거 법"},
            {"zh": "常踩線的寫法", "en": "Wording that trips", "fr": "Formulation à risque", "es": "Redacción que falla", "ja": "危ない書き方", "ko": "위험한 문구"},
            {"zh": "站得住的寫法", "en": "Wording that holds", "fr": "Formulation qui tient", "es": "Redacción que resiste", "ja": "耐える書き方", "ko": "견디는 문구"},
            {"zh": "誰擔責", "en": "Who is liable", "fr": "Qui est responsable", "es": "Quién responde", "ja": "責任主体", "ko": "책임 주체"},
        ],
        [
            [
                {"zh": "日本：景品表示法", "en": "Japan: premium and representation act", "fr": "Japon : loi sur les représentations", "es": "Japón: ley de representaciones", "ja": "日本：景品表示法", "ko": "일본: 경품표시법"},
                {"zh": "「對地球友善」「零污染」，無範圍的泛稱", "en": "“earth friendly”, “zero pollution”, cover-all terms", "fr": "« respectueux de la planète », « zéro pollution »", "es": "«amigable con el planeta», «cero contaminación»", "ja": "「地球にやさしい」「汚染ゼロ」など範囲のない語", "ko": "'지구에 친화적', '오염 제로' 같은 포괄어"},
                {"zh": "「再生紙 100%，FSC 回收標籤，證書號 FSC-Cxxxxxx」", "en": "“100% recycled paper, FSC Recycled, certificate no. …”", "fr": "« Papier 100 % recyclé, FSC Recycled, certificat n° … »", "es": "«Papel 100 % reciclado, FSC Recycled, certificado n.º …»", "ja": "「再生紙 100%、FSC リサイクル、証明書番号 …」", "ko": "'재생지 100%, FSC 리사이클, 인증서 번호 …'"},
                {"zh": "在日銷售的品牌", "en": "the brand selling in Japan", "fr": "la marque vendant au Japon", "es": "la marca que vende en Japón", "ja": "日本で販売するブランド", "ko": "일본에서 판매하는 브랜드"},
            ],
            [
                {"zh": "韓國：表示廣告法", "en": "Korea: labelling and advertising act", "fr": "Corée : loi étiquetage et publicité", "es": "Corea: ley de etiquetado y publicidad", "ja": "韓国：表示広告法", "ko": "한국: 표시광고법"},
                {"zh": "「親環境」單獨使用；只拿一項指標說整體", "en": "“eco-friendly” alone; one indicator stretched to the whole product", "fr": "« écologique » seul ; un indicateur étendu au produit entier", "es": "«ecológico» a secas; un indicador aplicado a todo el producto", "ja": "「親環境」の単独使用、一つの指標で全体を語る", "ko": "'친환경' 단독 사용, 한 지표로 전체를 말하기"},
                {"zh": "「本體 92% 再生聚酯，其餘為原生聚酯，依 GRS 交易憑證」", "en": "“92% recycled polyester body, remainder virgin, covered by a GRS transaction certificate”", "fr": "« corps en polyester recyclé à 92 %, le reste vierge, couvert par un certificat de transaction GRS »", "es": "«cuerpo 92 % poliéster reciclado, resto virgen, con certificado de transacción GRS»", "ja": "「本体は再生ポリエステル 92%、残りはバージン、GRS 取引証明書あり」", "ko": "'본체 재생 폴리에스터 92%, 나머지 버진, GRS 거래 인증서 보유'"},
                {"zh": "品牌；供應商需能提供依據", "en": "the brand; the supplier must be able to show the basis", "fr": "la marque ; le fournisseur doit pouvoir produire la preuve", "es": "la marca; el proveedor debe poder mostrar la base", "ja": "ブランド（供給側は根拠を出せる必要）", "ko": "브랜드(공급사는 근거 제시 필요)"},
            ],
            [
                {"zh": "中國：廣告法第 28 條", "en": "China: Advertising Law Art. 28", "fr": "Chine : loi publicité art. 28", "es": "China: ley de publicidad art. 28", "ja": "中国：広告法第 28 条", "ko": "중국: 광고법 제28조"},
                {"zh": "「100% 可降解」不寫條件；「環保材質」不寫材質", "en": "“100% degradable” with no conditions; “eco material” with no material", "fr": "« 100 % dégradable » sans conditions ; « matériau écologique » sans matériau", "es": "«100 % degradable» sin condiciones; «material ecológico» sin material", "ja": "条件なしの「100% 分解可能」、「環境素材」とだけ書く", "ko": "조건 없는 '100% 분해 가능', 소재 없이 '친환경 소재'"},
                {"zh": "「本吊牌紙漿為 FSC 認證，油墨為水性，依 GB/T 24021 自我聲明」", "en": "“tag stock FSC certified, water-based ink, self-declared under GB/T 24021”", "fr": "« carton FSC, encre aqueuse, auto-déclaration selon GB/T 24021 »", "es": "«cartón FSC, tinta al agua, autodeclaración según GB/T 24021»", "ja": "「台紙は FSC 認証、インクは水性、GB/T 24021 に基づく自己宣言」", "ko": "'행택지는 FSC 인증, 잉크는 수성, GB/T 24021에 따른 자기 선언'"},
                {"zh": "廣告主（品牌或代理商）", "en": "the advertiser (brand or agency)", "fr": "l'annonceur (marque ou agence)", "es": "el anunciante (marca o agencia)", "ja": "広告主（ブランドまたは代理店）", "ko": "광고주(브랜드 또는 대행사)"},
            ],
            [
                {"zh": "歐盟：(EU) 2024/825（2026-09-27 起）", "en": "EU: (EU) 2024/825, from 27 September 2026", "fr": "UE : (UE) 2024/825, dès le 27 septembre 2026", "es": "UE: (UE) 2024/825, desde el 27 de septiembre de 2026", "ja": "EU：(EU) 2024/825（2026 年 9 月 27 日から）", "ko": "EU: (EU) 2024/825(2026년 9월 27일부터)"},
                {"zh": "以抵消支撐的「氣候中和」；無驗證體系的永續標籤", "en": "offset-based “climate neutral”; sustainability labels without a scheme", "fr": "« neutre pour le climat » par compensation ; labels sans système", "es": "«climáticamente neutro» por compensación; sellos sin sistema", "ja": "相殺による「気候中立」、認証制度のない持続可能性ラベル", "ko": "상쇄에 근거한 '기후중립', 인증 체계 없는 지속가능성 라벨"},
                {"zh": "「依 ISO 14067 核算，每千張 x kg CO₂e，2025 年減排 y%」", "en": "“quantified under ISO 14067, x kg CO₂e per 1,000 tags, down y% in 2025”", "fr": "« quantifié selon ISO 14067, x kg CO₂e pour 1 000 étiquettes, − y % en 2025 »", "es": "«cuantificado según ISO 14067, x kg CO₂e por 1.000 etiquetas, −y % en 2025»", "ja": "「ISO 14067 で算定、1,000 枚あたり x kg CO₂e、2025 年に y% 削減」", "ko": "'ISO 14067로 산정, 1,000장당 x kg CO₂e, 2025년 y% 감축'"},
                {"zh": "在歐盟銷售的品牌", "en": "the brand placing it on the EU market", "fr": "la marque qui met sur le marché UE", "es": "la marca que lo pone en el mercado UE", "ja": "EU 市場に置くブランド", "ko": "EU 시장에 공급하는 브랜드"},
            ],
        ],
    )),
    ("h2", {
        "zh": "三、同一張吊牌上還有標籤義務",
        "en": "3. The same tag also carries labelling duties",
        "fr": "3. La même étiquette porte aussi des obligations d'étiquetage",
        "es": "3. La misma etiqueta también lleva obligaciones de etiquetado",
        "ja": "3. 同じ下げ札には表示義務も載っている",
        "ko": "3. 같은 행택에는 표시 의무도 함께 붙는다",
    }),
    ("p", {
        "zh": "環保聲明是自選動作，標籤義務是必選動作。一張 50 × 90 mm 的吊牌正面放品牌與環保文案，背面往往還得放產地、纖維成分或成分說明、洗護符號。這部分的錯誤比環保聲明更常見，也更難補救，因為它印在實物上、跟著貨走。",
        "en": "A green claim is optional; a labelling duty is not. On a 50 × 90 mm tag the front carries the brand and the environmental line, and the back often still owes origin, fibre composition or content statement, and care symbols. Mistakes here are more common than in green claims and harder to fix, because they are printed on the object and travel with the goods.",
        "fr": "Une allégation verte est facultative ; une obligation d'étiquetage ne l'est pas. Sur une étiquette de 50 × 90 mm, le recto porte la marque et la ligne environnementale, et le verso doit encore indiquer l'origine, la composition des fibres et les symboles d'entretien. Les erreurs y sont plus fréquentes que dans les allégations vertes et plus difficiles à corriger : elles sont imprimées sur l'objet et voyagent avec la marchandise.",
        "es": "Una alegación verde es opcional; una obligación de etiquetado no. En una etiqueta de 50 × 90 mm el anverso lleva la marca y la línea ambiental, y el reverso aún debe indicar origen, composición de fibras y símbolos de cuidado. Los errores aquí son más frecuentes que en las alegaciones verdes y más difíciles de corregir: van impresos en el objeto y viajan con la mercancía.",
        "ja": "環境表示は任意ですが、表示義務は必須です。50 × 90 mm の下げ札なら、表面にブランドと環境文言、裏面には原産国、繊維組成、取扱表示が要ります。ここでの誤りは環境表示より多く、しかも直しにくい。現物に印刷され、商品と一緒に動くからです。",
        "ko": "환경 표시는 선택이지만 표시 의무는 필수입니다. 50 × 90 mm 행택이라면 앞면에 브랜드와 환경 문구, 뒷면에는 원산지, 섬유 조성, 취급 표시가 필요합니다. 여기서의 오류는 환경 표시보다 흔하고 고치기도 어렵습니다. 실물에 인쇄되어 상품과 함께 움직이기 때문입니다.",
    }),
    ("ul", [
        {"zh": "日本：《家庭用品品質表示法》要求纖維組成與取扱表示，洗護符號依 JIS L 0001；原產國須標示。",
         "en": "Japan: the Household Goods Quality Labelling Act requires fibre composition and care labelling, care symbols follow JIS L 0001, and country of origin must be shown.",
         "fr": "Japon : la loi sur l'étiquetage de la qualité des biens de consommation exige la composition des fibres et l'entretien, les symboles suivent JIS L 0001, et l'origine doit être indiquée.",
         "es": "Japón: la ley de etiquetado de calidad de bienes de consumo exige composición de fibras y cuidado, los símbolos siguen JIS L 0001, y debe indicarse el país de origen.",
         "ja": "日本：家庭用品品質表示法が繊維組成と取扱表示を求め、洗濯表示は JIS L 0001 に従い、原産国を表示します。",
         "ko": "일본: 가정용품품질표시법이 섬유 조성과 취급 표시를 요구하며, 세탁 표시는 JIS L 0001을 따르고 원산지를 표시해야 합니다."},
        {"zh": "韓國：品質表示須寫混用率與 취급 표시，依《電器用品及生活用品安全管理法》；標示語言為韓文。",
         "en": "Korea: quality labelling must state the blend ratio and care instructions under the Electrical Appliances and Consumer Products Safety Control Act; the marking language is Korean.",
         "fr": "Corée : l'étiquetage de qualité doit indiquer le taux de mélange et l'entretien selon la loi sur la sécurité des appareils et produits de consommation ; la langue est le coréen.",
         "es": "Corea: el etiquetado de calidad debe indicar la proporción de mezcla y el cuidado según la ley de seguridad de aparatos y productos de consumo; el idioma es el coreano.",
         "ja": "韓国：品質表示は混用率と取扱表示を電気用品及び生活用品安全管理法に基づき記載し、表示言語は韓国語です。",
         "ko": "한국: 품질 표시는 혼용률과 취급 표시를 전기용품 및 생활용품 안전관리법에 따라 적고, 표시 언어는 한국어입니다."},
        {"zh": "中國：GB 5296.4 規定使用說明（成分、號型、洗護），洗護符號依 GB/T 8685；進口商品同樣適用。",
         "en": "China: GB 5296.4 governs the consumer instructions — composition, size designation, care — and care symbols follow GB/T 8685; imported goods are covered too.",
         "fr": "Chine : GB 5296.4 régit les instructions consommateur — composition, taille, entretien — et les symboles suivent GB/T 8685 ; les produits importés sont également visés.",
         "es": "China: GB 5296.4 regula las instrucciones al consumidor —composición, talla, cuidado— y los símbolos siguen GB/T 8685; también aplica a productos importados.",
         "ja": "中国：GB 5296.4 が表示内容（組成、号型、取扱）を定め、取扱記号は GB/T 8685 に従います。輸入品も対象です。",
         "ko": "중국: GB 5296.4가 표시 내용(조성, 호수, 취급)을 정하고 취급 기호는 GB/T 8685를 따릅니다. 수입품도 적용 대상입니다."},
        {"zh": "共通：尺寸寫 cm 或 mm，紙張克重寫 g/m²（如 350 g/m²），不要用「磅」這種地區性單位換算。",
         "en": "Across all three: sizes in cm or mm, paper weight in g/m² (350 g/m², say), never a regional unit such as lb that has to be converted.",
         "fr": "Dans les trois : dimensions en cm ou mm, grammage en g/m² (350 g/m² par exemple), jamais une unité régionale comme la livre à convertir.",
         "es": "En los tres: medidas en cm o mm, gramaje en g/m² (350 g/m², por ejemplo), nunca una unidad regional como la libra que haya que convertir.",
         "ja": "共通：寸法は cm または mm、紙の坪量は g/m²（例：350 g/m²）。換算が必要な地域単位は使いません。",
         "ko": "공통: 치수는 cm 또는 mm, 종이 평량은 g/m²(예: 350 g/m²). 환산이 필요한 지역 단위는 쓰지 않습니다."},
    ]),
    ("h2", {
        "zh": "四、把歐美規則放在同一張表上看",
        "en": "4. Put the European and American rules on the same sheet",
        "fr": "4. Mettre les règles européennes et américaines sur la même feuille",
        "es": "4. Poner las reglas europeas y americanas en la misma hoja",
        "ja": "4. 欧米のルールも同じ表に載せる",
        "ko": "4. 유럽·미국 규정도 같은 표에 올려놓기",
    }),
    ("p", {
        "zh": "法國的重點在《消費法典》：誤導性商業行為（L121-2 及後續條文）同樣涵蓋環保宣稱，加上 AGEC 法要求的分類標識與 Triman 標誌；西班牙依《反不正當競爭法》(Ley 3/1991) 處理誤導性宣稱，包裝另有《包裝與包裝廢棄物法》(Real Decreto 1055/2022) 的標識與登記義務。美國走 FTC《綠色指南》(16 CFR Part 260)，核心是「限定語」：可回收、可堆肥的宣稱必須說清適用範圍。",
        "en": "France centres on the Code de la consommation: misleading commercial practices (L121-2 and following) cover environmental claims, and the AGEC law adds sorting information and the Triman mark. Spain handles misleading claims through its Unfair Competition Act (Ley 3/1991), with packaging marking and registration duties under Real Decreto 1055/2022. The United States uses the FTC Green Guides (16 CFR Part 260), whose core is qualification: recyclable and compostable claims must state the applicable scope.",
        "fr": "La France s'appuie sur le Code de la consommation : les pratiques commerciales trompeuses (L121-2 et suivants) couvrent les allégations environnementales, et la loi AGEC ajoute l'information de tri et le Triman. L'Espagne traite les allégations trompeuses par sa loi sur la concurrence déloyale (Ley 3/1991), avec des obligations de marquage et d'enregistrement des emballages au titre du Real Decreto 1055/2022. Les États-Unis appliquent les Green Guides de la FTC (16 CFR Part 260), dont le cœur est la qualification : « recyclable » ou « compostable » doit préciser le périmètre.",
        "es": "Francia se apoya en el Code de la consommation: las prácticas comerciales engañosas (L121-2 y siguientes) cubren las alegaciones ambientales, y la ley AGEC añade la información de clasificación y el Triman. España trata las alegaciones engañosas con la Ley 3/1991 de Competencia Desleal, y el Real Decreto 1055/2022 añade marcado y registro de envases. Estados Unidos aplica las Green Guides de la FTC (16 CFR Part 260), cuyo núcleo es la cualificación: «reciclable» o «compostable» deben precisar el alcance.",
        "ja": "フランスは消費法典が中心です。誤認的商行為（L121-2 以下）が環境主張も対象とし、AGEC 法が分別表示と Triman を追加します。スペインは不正競争防止法（Ley 3/1991）で誤認的主張を扱い、包装は Real Decreto 1055/2022 により表示と登録の義務があります。米国は FTC グリーンガイド（16 CFR Part 260）で、要点は限定条件です。リサイクル可能・堆肥化可能は適用範囲を明示する必要があります。",
        "ko": "프랑스는 소비법전이 중심입니다. 기만적 상행위(L121-2 이하)가 환경 주장을 포함하고, AGEC법이 분리배출 정보와 Triman 표시를 추가합니다. 스페인은 불공정경쟁법(Ley 3/1991)으로 기만적 주장을 다루고, 포장은 Real Decreto 1055/2022에 따른 표시·등록 의무가 있습니다. 미국은 FTC 그린 가이드(16 CFR Part 260)를 적용하며 핵심은 한정 조건입니다. 재활용 가능·퇴비화 가능 주장은 적용 범위를 밝혀야 합니다.",
    }),
    ("p", {
        "zh": "同一個設計稿要同時賣到這幾個市場時，實務做法不是為每個市場做一版吊牌，而是把聲明寫成「可驗證的具體句」再統一使用：數字加依據，範圍寫清楚，避免任何需要解釋的形容詞。這樣一張吊牌可以走五個市場，不必備五套刀版。",
        "en": "When one artwork has to serve several of these markets, the practical route is not one tag per market but a claim written as a verifiable, specific sentence that works everywhere: a number plus its basis, a stated scope, and no adjective that needs explaining. One tag then travels through five markets without five sets of dies.",
        "fr": "Quand un même fichier doit servir plusieurs de ces marchés, la solution pratique n'est pas une étiquette par marché mais une allégation rédigée comme une phrase vérifiable et précise, valable partout : un chiffre et sa base, un périmètre explicite, aucun adjectif à expliquer. Une étiquette traverse alors cinq marchés sans cinq jeux de formes de découpe.",
        "es": "Cuando un mismo arte debe servir a varios de estos mercados, la vía práctica no es una etiqueta por mercado sino una alegación redactada como frase verificable y concreta que sirva en todos: una cifra con su base, un alcance explícito y ningún adjetivo que haya que explicar. Así una etiqueta recorre cinco mercados sin cinco juegos de troqueles.",
        "ja": "同じデータを複数市場に展開するとき、実務解は市場ごとの下げ札ではなく、どこでも通る「検証可能で具体的な一文」にすることです。数値と根拠、明示した範囲、説明の要らない形容詞ゼロ。これで一つの下げ札が五市場を回り、型を五組そろえる必要がありません。",
        "ko": "같은 아트워크를 여러 시장에 써야 할 때 실무 해법은 시장별 행택이 아니라 어디서나 통하는 '검증 가능한 구체적 문장'으로 주장을 쓰는 것입니다. 수치와 근거, 명시된 범위, 설명이 필요 없는 형용사 배제. 그러면 행택 한 장으로 다섯 시장을 커버하며 칼형을 다섯 벌 준비할 필요가 없습니다.",
    }),
    ("h2", {
        "zh": "五、供應商能給的五類證據",
        "en": "5. Five kinds of evidence a supplier can hand over",
        "fr": "5. Cinq types de preuves qu'un fournisseur peut remettre",
        "es": "5. Cinco tipos de pruebas que puede entregar un proveedor",
        "ja": "5. 供給側が出せる五種類の証拠",
        "ko": "5. 공급사가 제출할 수 있는 다섯 가지 증거",
    }),
    ("p", {
        "zh": "印廠不是聲明主體，也不可能替品牌承擔廣告法責任。我們能做的是：讓每一句印上去的話，背後都有一份能出示的文件。實務上就是這五類。",
        "en": "The printer is not the party making the claim and cannot carry the brand's advertising liability. What a supplier can do is make sure every sentence on the tag has a document behind it that can be produced on request. In practice that means five files.",
        "fr": "L'imprimeur n'est pas l'auteur de l'allégation et ne peut pas porter la responsabilité publicitaire de la marque. Ce qu'un fournisseur peut faire, c'est garantir que chaque phrase imprimée a un document derrière elle, produisible sur demande. En pratique, cinq dossiers.",
        "es": "El impresor no es quien hace la alegación ni puede asumir la responsabilidad publicitaria de la marca. Lo que sí puede hacer un proveedor es asegurar que cada frase impresa tenga un documento detrás, disponible si se pide. En la práctica, cinco archivos.",
        "ja": "印刷会社は主張の主体ではなく、ブランドの広告責任を負うこともできません。供給側にできるのは、印刷した一文ごとに、求められれば出せる文書を用意しておくことです。実務では次の五点です。",
        "ko": "인쇄사는 주장의 주체가 아니며 브랜드의 광고 책임을 대신할 수 없습니다. 공급사가 할 수 있는 일은 인쇄된 문장마다 요구 시 제시할 수 있는 문서를 갖추는 것입니다. 실무적으로 다섯 가지입니다.",
    }),
    ("ul", [
        {"zh": "材料證書：FSC 監管鏈、GRS／RCS 範圍、供應商證書編號與有效期，而不是一張標誌圖。",
         "en": "Material certificates: FSC chain of custody, GRS or RCS scope, the supplier's certificate number and expiry — not a logo file.",
         "fr": "Certificats matière : chaîne de contrôle FSC, périmètre GRS ou RCS, numéro et validité du certificat du fournisseur — pas un fichier de logo.",
         "es": "Certificados de material: cadena de custodia FSC, alcance GRS o RCS, número y vigencia del certificado del proveedor, no un archivo de logotipo.",
         "ja": "素材証明：FSC 加工流通、GRS／RCS の範囲、供給者の証明書番号と有効期限。ロゴ画像ではありません。",
         "ko": "소재 인증서: FSC 관리체계, GRS/RCS 범위, 공급사 인증서 번호와 유효기간. 로고 이미지가 아닙니다."},
        {"zh": "測試報告：由具資質實驗室出具，含方法與樣品描述；紙張克重按 EN ISO 536，厚度按 ISO 534。",
         "en": "Test reports from an accredited laboratory, with method and sample description: grammage to EN ISO 536, thickness to ISO 534.",
         "fr": "Rapports d'essai d'un laboratoire accrédité, avec méthode et description d'échantillon : grammage selon EN ISO 536, épaisseur selon ISO 534.",
         "es": "Informes de ensayo de un laboratorio acreditado, con método y descripción de muestra: gramaje según EN ISO 536, espesor según ISO 534.",
         "ja": "認定機関の試験報告書。方法とサンプル記述を含み、坪量は EN ISO 536、厚さは ISO 534 で測定します。",
         "ko": "공인 시험기관 성적서. 방법과 시료 설명을 포함하고 평량은 EN ISO 536, 두께는 ISO 534로 측정합니다."},
        {"zh": "聲明依據：按 GB/T 24021 或 ISO 14021 寫的自我聲明，含評估方法、適用範圍與有效期。",
         "en": "The claim basis: a self-declaration written to GB/T 24021 or ISO 14021, with the assessment method, scope and validity period.",
         "fr": "La base de l'allégation : une auto-déclaration rédigée selon GB/T 24021 ou ISO 14021, avec méthode d'évaluation, périmètre et durée de validité.",
         "es": "La base de la alegación: una autodeclaración redactada según GB/T 24021 o ISO 14021, con método de evaluación, alcance y periodo de validez.",
         "ja": "主張の根拠：GB/T 24021 または ISO 14021 に沿った自己宣言。評価方法、適用範囲、有効期間を含みます。",
         "ko": "주장 근거: GB/T 24021 또는 ISO 14021에 따른 자기 선언. 평가 방법, 적용 범위, 유효기간을 포함합니다."},
        {"zh": "批次鏈：再生料、紙卷、油墨的批次號與來料憑證，能對應到本次交貨；這是稽核最常追問的一段。",
         "en": "Batch chain: the batch numbers and incoming certificates for recyclate, paper reel and ink, traceable to this delivery — the link auditors ask about most.",
         "fr": "Chaîne des lots : numéros de lot et certificats d'entrée du recyclat, de la bobine et de l'encre, rattachables à cette livraison — le maillon le plus demandé en audit.",
         "es": "Cadena de lotes: números de lote y certificados de entrada del reciclado, la bobina y la tinta, trazables a esta entrega: el eslabón que más piden en auditoría.",
         "ja": "ロットの連鎖：再生原料、紙ロール、インクのロット番号と入荷証明。今回の納品まで追えることが、監査で最も問われる部分です。",
         "ko": "배치 연쇄: 재생 원료, 종이 롤, 잉크의 배치 번호와 입고 증명. 이번 납품까지 추적 가능해야 하며, 감사에서 가장 많이 요구되는 고리입니다."},
        {"zh": "文案審核紀錄：印前把六語文案與依據逐條核對的記錄，留檔以備客戶或監管詢問。",
         "en": "An artwork review record: the pre-press check of every claim against its evidence, in all six languages, kept on file for buyer or regulator questions.",
         "fr": "Un relevé de revue de fichiers : la vérification, avant impression, de chaque allégation contre sa preuve, dans les six langues, conservée en cas de question.",
         "es": "Un registro de revisión de arte: la comprobación previa de cada alegación contra su prueba, en los seis idiomas, archivada por si preguntan.",
         "ja": "文案レビュー記録：入稿前に六言語の各主張を根拠と突き合わせた記録。買い手や当局の照会に備えて保存します。",
         "ko": "문안 검토 기록: 입고 전 6개 언어의 주장을 근거와 하나씩 대조한 기록. 바이어나 당국 문의에 대비해 보관합니다."},
    ]),
    ("h2", {
        "zh": "六、印前十分鐘：六項核對",
        "en": "6. Ten minutes before press: six checks",
        "fr": "6. Dix minutes avant le tirage : six vérifications",
        "es": "6. Diez minutos antes de imprimir: seis comprobaciones",
        "ja": "6. 入稿前十分：六つの確認",
        "ko": "6. 인쇄 전 10분: 여섯 가지 확인",
    }),
    ("ul", [
        {"zh": "每一句環保文案，都指得出背後的證書號、報告號或標準條款。指不出，就刪。",
         "en": "Every environmental sentence must point to a certificate number, a report or a clause. If it cannot, delete it.",
         "fr": "Chaque phrase environnementale doit renvoyer à un numéro de certificat, un rapport ou une clause. Sinon, on la supprime.",
         "es": "Cada frase ambiental debe remitir a un número de certificado, un informe o una cláusula. Si no, se elimina.",
         "ja": "環境文言の一行ごとに、証明書番号・報告書・規格条項を指せること。指せなければ削ります。",
         "ko": "환경 문구마다 인증서 번호, 성적서, 규격 조항을 지목할 수 있어야 합니다. 못 하면 삭제합니다."},
        {"zh": "沒有範圍的形容詞（環保、綠色、友善）一律換成有主語的名詞（再生紙、水性油墨、FSC 紙漿）。",
         "en": "Adjectives with no scope — eco, green, friendly — become nouns with a subject: recycled paper, water-based ink, FSC pulp.",
         "fr": "Les adjectifs sans périmètre — écologique, vert, respectueux — deviennent des noms avec un sujet : papier recyclé, encre aqueuse, pâte FSC.",
         "es": "Los adjetivos sin alcance —ecológico, verde, respetuoso— pasan a sustantivos con sujeto: papel reciclado, tinta al agua, pasta FSC.",
         "ja": "範囲のない形容詞（エコ、グリーン、やさしい）は、主語のある名詞に置き換えます。再生紙、水性インク、FSC パルプ。",
         "ko": "범위 없는 형용사(에코, 그린, 친화적)는 주어가 있는 명사로 바꿉니다. 재생지, 수성 잉크, FSC 펄프."},
        {"zh": "百分比一定要有分母：是整張吊牌、還是只指紙張？兩者差很遠。",
         "en": "A percentage needs a denominator: the whole tag, or only the paper? The two are far apart.",
         "fr": "Un pourcentage exige un dénominateur : toute l'étiquette, ou seulement le papier ? L'écart est important.",
         "es": "Un porcentaje necesita denominador: ¿toda la etiqueta o solo el papel? La diferencia es grande.",
         "ja": "百分比には分母が必要です。下げ札全体か、紙だけか。両者は大きく違います。",
         "ko": "백분율에는 분모가 필요합니다. 행택 전체인지, 종이만인지. 둘은 크게 다릅니다."},
        {"zh": "六語版本必須同義：日文縮短了、韓文加了條件、中文留了舊句，都是同一張吊牌上的三個聲明。",
         "en": "The six language versions must say the same thing: a shortened Japanese line, an extra condition in Korean, an old Chinese sentence — these are three different claims on one tag.",
         "fr": "Les six versions doivent dire la même chose : un japonais raccourci, une condition ajoutée en coréen, une phrase chinoise ancienne — trois allégations différentes sur une étiquette.",
         "es": "Las seis versiones deben decir lo mismo: un japonés acortado, una condición añadida en coreano, una frase china antigua: tres alegaciones distintas en una etiqueta.",
         "ja": "六言語は同義でなければなりません。日本語だけ短い、韓国語だけ条件が増えた、中国語に旧文が残る。それは一枚の下げ札に三つの主張があるのと同じです。",
         "ko": "6개 언어가 같은 뜻이어야 합니다. 일본어만 짧아지고, 한국어에 조건이 붙고, 중국어에 옛 문장이 남으면 한 장의 행택에 세 가지 주장이 있는 셈입니다."},
        {"zh": "核對標籤義務是否齊全：產地、成分或混用率、洗護符號、進口商或責任方資訊。",
         "en": "Check that the labelling duties are complete: origin, composition or blend ratio, care symbols, importer or responsible party.",
         "fr": "Vérifier que les obligations d'étiquetage sont complètes : origine, composition ou taux de mélange, symboles d'entretien, importateur ou responsable.",
         "es": "Comprobar que el etiquetado está completo: origen, composición o mezcla, símbolos de cuidado, importador o responsable.",
         "ja": "表示義務の網羅を確認します。原産国、組成または混用率、取扱記号、輸入者または責任者。",
         "ko": "표시 의무가 빠짐없는지 확인합니다. 원산지, 조성 또는 혼용률, 취급 기호, 수입자 또는 책임자."},
        {"zh": "留一份簽核記錄：誰在什麼時候、依據哪份文件批准了這版文案。",
         "en": "Keep a sign-off record: who approved this wording, when, and against which document.",
         "fr": "Conserver une trace de validation : qui a approuvé cette formulation, quand, et sur quel document.",
         "es": "Guardar un registro de aprobación: quién aprobó esta redacción, cuándo y con qué documento.",
         "ja": "承認記録を残します。誰が、いつ、どの文書に基づいてこの文案を承認したか。",
         "ko": "승인 기록을 남깁니다. 누가, 언제, 어떤 문서를 근거로 이 문안을 승인했는지."},
    ]),
    ("callout", {
        "zh": "客戶遞來一句「可持續、對地球友善」時，最有用的回覆不是「可以印」，而是三個問題：這一%的分母是什麼？依據是哪張證書？這句在日韓中分別要寫成什麼？回答完，一半的返工就消失了。",
        "en": "When a buyer sends a line saying sustainable and earth friendly, the most useful reply is not “we can print that” but three questions: what is the denominator of that percentage, which certificate is behind it, and how must it read in Japan, Korea and China? Answer those and half the reprints disappear.",
        "fr": "Quand un client envoie une ligne « durable et respectueux de la planète », la réponse utile n'est pas « on peut imprimer », mais trois questions : quel est le dénominateur de ce pourcentage, quel certificat le soutient, et comment faut-il l'écrire au Japon, en Corée et en Chine ? Une fois répondu, la moitié des retirages disparaît.",
        "es": "Cuando un cliente envía una línea que dice sostenible y amigable con el planeta, la respuesta útil no es «podemos imprimirlo» sino tres preguntas: ¿cuál es el denominador de ese porcentaje?, ¿qué certificado lo respalda?, ¿cómo debe leerse en Japón, Corea y China? Al responderlas, desaparece la mitad de las reimpresiones.",
        "ja": "「サステナブルで地球にやさしい」という一文が届いたとき、有用な返信は「印刷できます」ではなく三つの質問です。その百分比の分母は何か、根拠はどの証明書か、日本・韓国・中国ではどう書くべきか。答えが出れば、刷り直しの半分は消えます。",
        "ko": "'지속가능하고 지구에 친화적'이라는 문구가 오면 유용한 답은 '인쇄 가능합니다'가 아니라 세 가지 질문입니다. 그 백분율의 분모가 무엇인지, 근거가 어느 인증서인지, 일본·한국·중국에서 각각 어떻게 써야 하는지. 답이 나오면 재인쇄의 절반이 사라집니다.",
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
        {"zh": "<a href='eu-green-claims-apparel-labels.html'>歐盟綠色聲明新規：哪些說法不能再印</a>", "en": "<a href='eu-green-claims-apparel-labels.html'>EU green claims rules: what can no longer be printed</a>", "fr": "<a href='eu-green-claims-apparel-labels.html'>Allégations vertes UE : ce qui ne peut plus être imprimé</a>", "es": "<a href='eu-green-claims-apparel-labels.html'>Alegaciones verdes UE: qué ya no puede imprimirse</a>", "ja": "<a href='eu-green-claims-apparel-labels.html'>EU のグリーン主張規制：書けなくなった表現</a>", "ko": "<a href='eu-green-claims-apparel-labels.html'>EU 그린 클레임 규정: 더 이상 쓸 수 없는 표현</a>"},
        {"zh": "<a href='hang-tag-green-claims-ftc-eu-guide.html'>吊牌環保聲明：FTC 綠色指南與歐盟規則對照</a>", "en": "<a href='hang-tag-green-claims-ftc-eu-guide.html'>Eco claims on hang tags: FTC Green Guides vs EU rules</a>", "fr": "<a href='hang-tag-green-claims-ftc-eu-guide.html'>Allégations sur étiquettes : Green Guides et règles UE</a>", "es": "<a href='hang-tag-green-claims-ftc-eu-guide.html'>Alegaciones en etiquetas: Green Guides y normas UE</a>", "ja": "<a href='hang-tag-green-claims-ftc-eu-guide.html'>下げ札の環境表示：FTC と EU の違い</a>", "ko": "<a href='hang-tag-green-claims-ftc-eu-guide.html'>행택 환경 표시: FTC와 EU 규정 비교</a>"},
        {"zh": "<a href='certification-claims-label-guide.html'>認證標誌怎麼印：使用條件與責任劃分</a>", "en": "<a href='certification-claims-label-guide.html'>Printing certification marks: conditions of use and liability</a>", "fr": "<a href='certification-claims-label-guide.html'>Imprimer des marques de certification : conditions et responsabilité</a>", "es": "<a href='certification-claims-label-guide.html'>Imprimir sellos de certificación: condiciones y responsabilidad</a>", "ja": "<a href='certification-claims-label-guide.html'>認証マークの印刷：使用条件と責任分担</a>", "ko": "<a href='certification-claims-label-guide.html'>인증 마크 인쇄: 사용 조건과 책임 구분</a>"},
        {"zh": "<a href='douyin-xiaohongshu-tag-label-compliance.html'>抖音小紅書電商的吊牌與標籤合規</a>", "en": "<a href='douyin-xiaohongshu-tag-label-compliance.html'>Hang tag and label compliance for Douyin and Xiaohongshu sellers</a>", "fr": "<a href='douyin-xiaohongshu-tag-label-compliance.html'>Conformité des étiquettes pour les vendeurs Douyin et Xiaohongshu</a>", "es": "<a href='douyin-xiaohongshu-tag-label-compliance.html'>Conformidad de etiquetas para vendedores de Douyin y Xiaohongshu</a>", "ja": "<a href='douyin-xiaohongshu-tag-label-compliance.html'>抖音・小紅書販売者の下げ札とラベルの適合</a>", "ko": "<a href='douyin-xiaohongshu-tag-label-compliance.html'>더우인·샤오홍슈 판매자를 위한 행택·라벨 적합성</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把您要印的環保文案與目標市場發給我們，我們回一份對照表：這句在日、韓、中各要怎麼寫，背後要備哪份文件，哪些字建議直接刪掉。",
            "en": "Send us the environmental wording you want to print and the target markets, and we return a comparison: how the line must read in Japan, Korea and China, which document has to sit behind it, and which words are better deleted.",
            "fr": "Envoyez-nous la formulation environnementale à imprimer et les marchés visés : nous renvoyons un comparatif — comment la phrase doit se lire au Japon, en Corée et en Chine, quel document doit la soutenir, et quels mots mieux vaut supprimer.",
            "es": "Envíenos el texto ambiental que quiere imprimir y los mercados destino: devolvemos una comparativa de cómo debe leerse en Japón, Corea y China, qué documento debe respaldarlo y qué palabras conviene eliminar.",
            "ja": "印刷したい環境文言と対象市場をお送りください。日本・韓国・中国での書き方、背後に必要な文書、削ったほうがよい語を対照表で返します。",
            "ko": "인쇄하려는 환경 문구와 대상 시장을 보내주시면 일본·한국·중국에서의 표기 방식, 뒷받침 문서, 삭제를 권하는 표현을 대조표로 회신합니다.",
        },
        "btn": {"zh": "索取文案對照表", "en": "Request the wording matrix", "fr": "Demander le comparatif",
                "es": "Pedir la comparativa", "ja": "文案対照表を依頼", "ko": "문안 대조표 요청"},
    }),
]

body1 = render(BODY1)
body1 = '  <section class="article-body">\n    <div class="container">\n\n' + body1 + "\n\n    </div>\n  </section>"

build_page("green-claims-hang-tags-japan-korea-china", T1, D1, CAT1, H1_1, M, body1,
           "blog/green-claims-hang-tags-japan-korea-china.html")

print("EN desc1:", len(D1["en"]), "| zh desc:", len(D1["zh"]))
