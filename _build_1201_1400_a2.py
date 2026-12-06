# -*- coding: utf-8 -*-
"""2026-12-01 14:00 每日 FAQ #2：环保材料 × 胶袋（PCR / EN 15343）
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

T2 = {
    "zh": "再生膠袋的再生含量怎麼證明：EN 15343 追溯與 PCR 聲明",
    "en": "Recycled Content in Custom Poly Bags: EN 15343 Traceability Guide | TAGE",
    "fr": "Contenu recyclé des sacs polyéthylène personnalisés : la traçabilité EN 15343 | TAGE",
    "es": "Contenido reciclado en bolsas de polietileno: la trazabilidad EN 15343 | TAGE",
    "ja": "再生ポリ袋の再生含有率をどう証明するか：EN 15343 の追跡｜TAGE",
    "ko": "재생 비닐봉지의 재생 함량 증명: EN 15343 추적 체계｜TAGE",
}
D2 = {
    "zh": "「30% 再生」不是一句話，而是一條證書鏈。PCR 與 PIR 不同，質量平衡與物理隔離不同；加了再生料之後厚度、拉伸與落鏢都會變。本文講清 EN 15343 的證書要核對什麼，以及採購單該寫哪六項。",
    "en": "What 30% recycled content means on a custom poly bag: PCR versus PIR, how EN 15343 certificates work, and the tests that shift when recyclate goes in.",
    "fr": "Ce que signifie « 30 % recyclé » sur un sac : PCR ou PIR, comment fonctionnent les certificats EN 15343 et EuCertPlast, et les essais qui bougent quand le recyclat entre dans le film.",
    "es": "Qué significa «30 % reciclado» en una bolsa: PCR o PIR, cómo funcionan los certificados EN 15343 y EuCertPlast, y los ensayos que cambian al entrar reciclado en el film.",
    "ja": "「30% 再生」の意味は証書の連鎖にあります。PCR と PIR は別物で、マスバランスと物理分離も別。再生材を入れると厚さ・引張・落錘が変わります。EN 15343 で何を確認し、発注書に何を書くかを整理します。",
    "ko": "'30% 재생'은 문구가 아니라 인증서 연쇄입니다. PCR과 PIR은 다르고, 매스밸런스와 물리적 분리도 다릅니다. 재생 원료를 넣으면 두께·인장·다트 강도가 변합니다. EN 15343에서 무엇을 확인하고 발주서에 무엇을 쓸지 정리합니다.",
}
CAT2 = {
    "zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux et procédés",
    "es": "Materiales y procesos", "ja": "環境素材と加工", "ko": "친환경 소재와 공정",
}
H1_2 = {
    "zh": "膠袋上的「30% 再生」，要拿什麼來證明",
    "en": "What “30% Recycled” on a Poly Bag Actually Requires",
    "fr": "Ce qu'exige réellement la mention « 30 % recyclé » sur un sac",
    "es": "Lo que realmente exige el «30 % reciclado» en una bolsa",
    "ja": "ポリ袋の「30% 再生」に実際何が必要か",
    "ko": "비닐봉지의 '30% 재생'에 실제로 필요한 것",
}

BODY2 = [
    ("p", {
        "zh": "十年前客戶問「有沒有環保袋」，現在問的是「這只袋裡有多少再生料、誰驗的、證書編號是多少」。問題變了，因為再生含量已經從加分項變成申報項：歐盟包裝法規要算它，西班牙的塑膠稅按非再生塑膠重量計稅，品牌自己的碳與 EPR 申報也要用它。對輔料廠來說，能給出的不是一個百分比，而是一條從回收廠到成袋的證書鏈。",
        "en": "Ten years ago the question was whether an eco bag existed. Now it is how much recyclate is in this bag, who verified it, and what the certificate number is. The question changed because recycled content moved from a nice-to-have into a reporting figure: EU packaging rules calculate it, Spain's plastic tax is levied on the weight of non-recycled plastic, and brands need it for their own carbon and EPR filings. For a trim supplier the deliverable is not a percentage but a certificate chain running from the recycler to the finished bag.",
        "fr": "Il y a dix ans, la question était de savoir s'il existait un sac écologique. Aujourd'hui : quelle quantité de recyclat contient ce sac, qui l'a vérifiée, et quel est le numéro du certificat. La question a changé parce que le contenu recyclé est passé d'un argument à une donnée déclarative : les règles européennes sur les emballages le calculent, la taxe espagnole sur les plastiques frappe le poids de plastique non recyclé, et les marques en ont besoin pour leurs déclarations carbone et REP. Pour un façonnier, le livrable n'est pas un pourcentage mais une chaîne de certificats, du recycleur au sac fini.",
        "es": "Hace diez años la pregunta era si existía una bolsa ecológica. Hoy es cuánto reciclado lleva esta bolsa, quién lo verificó y cuál es el número de certificado. La pregunta cambió porque el contenido reciclado pasó de argumento a dato declarable: las normas europeas de envases lo calculan, el impuesto español sobre plásticos grava el peso de plástico no reciclado, y las marcas lo necesitan para sus declaraciones de carbono y de RAP. Para un proveedor de complementos el entregable no es un porcentaje sino una cadena de certificados, del reciclador a la bolsa terminada.",
        "ja": "十年前の質問は「環境に配慮した袋はあるか」でした。今は「この袋に再生材がどれだけ入り、誰が検証し、証明書番号は何か」です。再生含有率が加点要素から報告数値に変わったからです。EU の包装規則は算定対象とし、スペインのプラスチック税は非再生プラスチック重量に課税し、ブランドは炭素報告や EPR 申告で必要とします。副資材側の成果物は百分比ではなく、再資源化事業者から完成袋までの証明書の連鎖です。",
        "ko": "10년 전 질문은 '친환경 봉지가 있나'였습니다. 지금은 '이 봉지에 재생 원료가 얼마나 들었고, 누가 검증했고, 인증서 번호가 무엇인가'입니다. 재생 함량이 가점 요소에서 보고 수치로 바뀌었기 때문입니다. EU 포장 규정은 이를 산정하고, 스페인 플라스틱세는 비재생 플라스틱 중량에 과세하며, 브랜드는 탄소·EPR 신고에 이 수치를 씁니다. 부자재 공급사의 산출물은 백분율이 아니라 재활용업체에서 완성 봉지까지 이어지는 인증서 연쇄입니다.",
    }),
    ("h2", {
        "zh": "一、三種「再生」：PCR、PIR 與質量平衡",
        "en": "1. Three kinds of recycled: PCR, PIR and mass balance",
        "fr": "1. Trois sortes de recyclé : PCR, PIR et bilan massique",
        "es": "1. Tres tipos de reciclado: PCR, PIR y balance de masa",
        "ja": "1. 三つの「再生」：PCR・PIR・マスバランス",
        "ko": "1. 세 가지 '재생': PCR, PIR, 매스밸런스",
    }),
    ("p", {
        "zh": "PCR（消費後再生）來自家用或商業廢棄物，例如回收的包裝膜與購物袋；PIR（工業後再生）來自工廠邊角料，同一批次、成分已知，技術上更接近原生料，但減碳與循環的敘事較弱。第三種是質量平衡：把再生料與原生料一起投入，按帳面比例分配到某批產品上——它需要可審計的帳，否則只是換算，不是物理事實。這三者在同一句「30% 再生」下是完全不同的承諾，報價也不同。",
        "en": "PCR, post-consumer recycled, comes from household or commercial waste such as recovered film and carrier bags. PIR, post-industrial recycled, comes from factory offcuts of known composition — technically closer to virgin resin, but a weaker circularity story. The third is mass balance: recyclate and virgin resin are fed together and allocated to a batch on paper, which is only credible if the bookkeeping is auditable; otherwise it is a conversion, not a physical fact. Under one phrase, 30% recycled, these three are entirely different promises at different prices.",
        "fr": "Le PCR, recyclé post-consommation, provient de déchets ménagers ou commerciaux : films et sacs récupérés. Le PIR, post-industriel, vient de chutes d'usine de composition connue — techniquement plus proche de la résine vierge, mais avec un récit de circularité plus faible. Le troisième est le bilan massique : recyclat et résine vierge sont introduits ensemble et alloués à un lot sur le papier, ce qui n'est crédible que si la comptabilité est auditable ; sinon c'est une conversion, pas un fait physique. Sous la même mention « 30 % recyclé » se cachent trois promesses et trois prix.",
        "es": "El PCR, reciclado posconsumo, viene de residuos domésticos o comerciales: film y bolsas recuperadas. El PIR, postindustrial, viene de recortes de fábrica de composición conocida: técnicamente más cerca de la resina virgen, pero con un relato de circularidad más débil. El tercero es el balance de masa: reciclado y resina virgen se alimentan juntos y se asignan a un lote sobre el papel, lo que solo es creíble si la contabilidad es auditable; si no, es una conversión, no un hecho físico. Bajo la misma frase, 30 % reciclado, hay tres promesas y tres precios distintos.",
        "ja": "PCR（ポストコンシューマー再生）は家庭や事業系の廃棄物、たとえば回収フィルムや買い物袋由来です。PIR（ポストインダストリアル再生）は工場端材で組成が既知、技術的にはバージン樹脂に近いものの循環の説明力は弱くなります。第三がマスバランスで、再生材とバージン材を同時に投入し帳簿上で製品に配分する方式です。監査可能な帳簿がなければ、それは物理的事実ではなく換算です。同じ「30% 再生」の一語の下に、まったく別の約束と価格があります。",
        "ko": "PCR(포스트컨슈머 재생)은 가정·사업장 폐기물, 예컨대 회수 필름과 쇼핑백에서 나옵니다. PIR(포스트인더스트리얼 재생)은 공장 자투리로 조성이 알려져 있어 기술적으로 버진 수지에 가깝지만 순환성 서사는 약합니다. 세 번째는 매스밸런스로, 재생 원료와 버진 수지를 함께 투입해 장부상으로 제품에 배분합니다. 감사 가능한 장부가 없으면 이는 물리적 사실이 아니라 환산입니다. 같은 '30% 재생'이라는 한 마디 아래 전혀 다른 약속과 가격이 있습니다.",
    }),
    ("table", (
        [
            {"zh": "口徑", "en": "Basis", "fr": "Base", "es": "Base", "ja": "区分", "ko": "구분"},
            {"zh": "證明什麼", "en": "What it proves", "fr": "Ce qu'elle prouve", "es": "Qué demuestra", "ja": "何を証明するか", "ko": "무엇을 증명하는가"},
            {"zh": "誰能出證", "en": "Who can issue it", "fr": "Qui peut délivrer", "es": "Quién puede emitirlo", "ja": "誰が発行できるか", "ko": "누가 발급할 수 있는가"},
            {"zh": "常見誤用", "en": "Common misuse", "fr": "Usage abusif courant", "es": "Uso indebido habitual", "ja": "よくある誤用", "ko": "흔한 오용"},
        ],
        [
            [
                {"zh": "PCR（消費後再生）", "en": "PCR, post-consumer", "fr": "PCR, post-consommation", "es": "PCR, posconsumo", "ja": "PCR（ポストコンシューマー）", "ko": "PCR(포스트컨슈머)"},
                {"zh": "再生料來自消費後廢棄物流，且可追溯到批次", "en": "recyclate originates in post-consumer waste and traces to a batch", "fr": "le recyclat vient de déchets post-consommation et remonte à un lot", "es": "el reciclado proviene de residuos posconsumo y traza a un lote", "ja": "再生材が消費後廃棄物由来で、ロットまで追えること", "ko": "재생 원료가 소비 후 폐기물에서 나왔고 배치까지 추적됨"},
                {"zh": "回收廠（附 EN 15343 證書）＋薄膜廠聲明", "en": "the recycler with an EN 15343 certificate, plus the film converter's declaration", "fr": "le recycleur avec certificat EN 15343, plus la déclaration du producteur de film", "es": "el reciclador con certificado EN 15343, más la declaración del fabricante de film", "ja": "EN 15343 証明書を持つ再資源化事業者＋フィルム加工会社の宣言", "ko": "EN 15343 인증서를 가진 재활용업체 + 필름 가공사 선언"},
                {"zh": "拿 PIR 的批次當 PCR 賣", "en": "selling a PIR batch as PCR", "fr": "vendre un lot PIR comme du PCR", "es": "vender un lote PIR como PCR", "ja": "PIR のロットを PCR として販売", "ko": "PIR 배치를 PCR로 판매"},
            ],
            [
                {"zh": "PIR（工業後再生）", "en": "PIR, post-industrial", "fr": "PIR, post-industriel", "es": "PIR, postindustrial", "ja": "PIR（ポストインダストリアル）", "ko": "PIR(포스트인더스트리얼)"},
                {"zh": "再生料來自生產過程邊角料，成分可控", "en": "recyclate comes from production scrap with a controlled composition", "fr": "le recyclat vient de chutes de production à composition maîtrisée", "es": "el reciclado viene de recortes de producción de composición controlada", "ja": "再生材が生産工程の端材で、組成が管理されていること", "ko": "재생 원료가 생산 공정 자투리이고 조성이 관리됨"},
                {"zh": "薄膜廠或造粒廠的內部批次記錄", "en": "the converter's or pelletiser's internal batch records", "fr": "les registres internes du producteur de film ou du compoundeur", "es": "los registros internos del fabricante de film o del granulador", "ja": "フィルム会社またはペレット会社の社内ロット記録", "ko": "필름사 또는 펠릿사 내부 배치 기록"},
                {"zh": "把它寫成「消費後回收」", "en": "describing it as post-consumer recycled", "fr": "le présenter comme post-consommation", "es": "describirlo como posconsumo", "ja": "「使用後回収」と表記する", "ko": "'사용 후 회수'로 표기"},
            ],
            [
                {"zh": "質量平衡", "en": "Mass balance", "fr": "Bilan massique", "es": "Balance de masa", "ja": "マスバランス", "ko": "매스밸런스"},
                {"zh": "帳面上再生料的投入與分配比例可審計", "en": "the booked input and allocation of recyclate is auditable", "fr": "l'entrée et l'allocation comptables du recyclat sont auditables", "es": "la entrada y asignación contable del reciclado es auditable", "ja": "帳簿上の投入量と配分が監査可能であること", "ko": "장부상 투입량과 배분이 감사 가능함"},
                {"zh": "有第三方審核的體系證書（含站點與產品範圍）", "en": "a third-party audited system certificate naming site and product scope", "fr": "un certificat de système audité par un tiers, avec site et périmètre", "es": "un certificado de sistema auditado por terceros, con planta y alcance", "ja": "第三者監査済みのシステム証明書（拠点と製品範囲の明記）", "ko": "제3자 감사 시스템 인증서(사업장과 제품 범위 명시)"},
                {"zh": "說成「這只袋含 30% 回收塑膠」的物理事實", "en": "presenting it as a physical fact that this bag contains 30% recovered plastic", "fr": "le présenter comme un fait physique : ce sac contient 30 % de plastique récupéré", "es": "presentarlo como un hecho físico: esta bolsa contiene 30 % de plástico recuperado", "ja": "「この袋に 30% の回収プラが入っている」という物理的事実として語る", "ko": "'이 봉지에 회수 플라스틱 30%가 들어 있다'는 물리적 사실로 말하기"},
            ],
        ],
    )),
    ("h2", {
        "zh": "二、EN 15343 與 EuCertPlast：證書鏈長什麼樣",
        "en": "2. EN 15343 and EuCertPlast: what the certificate chain looks like",
        "fr": "2. EN 15343 et EuCertPlast : à quoi ressemble la chaîne de certificats",
        "es": "2. EN 15343 y EuCertPlast: cómo es la cadena de certificados",
        "ja": "2. EN 15343 と EuCertPlast：証明書の連鎖とは",
        "ko": "2. EN 15343와 EuCertPlast: 인증서 연쇄의 구조",
    }),
    ("p", {
        "zh": "紡織品走 GRS／RCS，塑料薄膜走的是另一套：EN 15343 是歐洲標準，規定了再生塑料的可追溯性與再生含量的評估方法；EuCertPlast 則是以它為基礎的認證方案，由認可機構對回收廠做現場審核。所以一張可用的文件通常長這樣：回收廠的 EuCertPlast（或等效）證書影本，加上薄膜廠開給我們的再生含量聲明，註明批次、比例、材料類型與對應的回收廠。三份文件缺一份，那句「30% 再生」就沒有落點。",
        "en": "Textiles travel on GRS or RCS; plastic film travels on a different track. EN 15343 is the European standard that sets out traceability for recycled plastics and the method for assessing recycled content. EuCertPlast is a certification scheme built on it, with accredited bodies auditing recyclers on site. A usable document set therefore looks like this: a copy of the recycler's EuCertPlast or equivalent certificate, plus the film converter's recycled content declaration issued to us, naming the batch, the percentage, the material type and the recycler it maps to. Remove any one of the three and the 30% claim has nothing to stand on.",
        "fr": "Les textiles circulent sous GRS ou RCS ; le film plastique suit une autre voie. L'EN 15343 est la norme européenne qui fixe la traçabilité des plastiques recyclés et la méthode d'évaluation du contenu recyclé. EuCertPlast est un référentiel de certification construit dessus, avec des organismes accrédités qui auditent les recycleurs sur site. Un dossier utilisable ressemble donc à ceci : copie du certificat EuCertPlast ou équivalent du recycleur, plus la déclaration de contenu recyclé du producteur de film, indiquant le lot, le pourcentage, le type de matière et le recycleur correspondant. Retirez l'un des trois et l'allégation de 30 % ne tient plus.",
        "es": "Los textiles viajan con GRS o RCS; el film plástico va por otra vía. La EN 15343 es la norma europea que fija la trazabilidad de los plásticos reciclados y el método de evaluación del contenido reciclado. EuCertPlast es un esquema de certificación construido sobre ella, con organismos acreditados que auditan a los recicladores en planta. Un expediente utilizable se ve así: copia del certificado EuCertPlast o equivalente del reciclador, más la declaración de contenido reciclado del fabricante de film, indicando lote, porcentaje, tipo de material y el reciclador al que corresponde. Quite uno de los tres y el «30 %» no se sostiene.",
        "ja": "繊維は GRS／RCS、プラスチックフィルムは別の体系です。EN 15343 は再生プラスチックの追跡性と再生含有率の評価方法を定める欧州規格で、EuCertPlast はそれを土台にした認証制度であり、認定機関が再資源化事業者を現地監査します。使える書類一式はこうなります。再資源化事業者の EuCertPlast（または同等）証明書の写し、フィルム加工会社が当社に発行する再生含有率宣言（ロット、比率、材質、対応する再資源化事業者を明記）。三つのうち一つ欠ければ「30% 再生」は根拠を持ちません。",
        "ko": "섬유는 GRS/RCS, 플라스틱 필름은 다른 체계를 탑니다. EN 15343은 재생 플라스틱의 추적성과 재생 함량 평가 방법을 정한 유럽 표준이고, EuCertPlast는 이를 토대로 한 인증 제도로 인정기관이 재활용업체를 현장 감사합니다. 쓸 수 있는 서류 세트는 이렇습니다. 재활용업체의 EuCertPlast(또는 동등) 인증서 사본, 필름 가공사가 당사에 발행하는 재생 함량 선언(배치, 비율, 재질, 대응 재활용업체 명시). 셋 중 하나가 빠지면 '30% 재생'은 근거가 없습니다.",
    }),
    ("p", {
        "zh": "核對證書時看四件事：認證範圍有沒有寫明材料類型（例如「消費後 LDPE 薄膜」）、證書有效期、發證與審核機構、以及聲明上的批次號能不能對上本次交貨的卷號。只看一張寫著「再生含量 30%」的紙是不夠的——那張紙可以由任何人打字生成。",
        "en": "When checking the certificate, look at four fields: whether the certification scope names the material type, such as post-consumer LDPE film; the validity date; the issuing and auditing body; and whether the batch number on the declaration maps to the reel numbers in this delivery. A sheet of paper saying 30% recycled content proves nothing on its own — anyone can type one.",
        "fr": "Pour vérifier le certificat, regardez quatre champs : le périmètre mentionne-t-il le type de matière, par exemple film LDPE post-consommation ; la date de validité ; l'organisme émetteur et l'auditeur ; et le lot de la déclaration correspond-il aux numéros de bobine de cette livraison. Une feuille indiquant « 30 % de contenu recyclé » ne prouve rien par elle-même : n'importe qui peut la taper.",
        "es": "Al revisar el certificado, mire cuatro campos: si el alcance nombra el tipo de material, por ejemplo film LDPE posconsumo; la fecha de validez; el organismo emisor y el auditor; y si el lote de la declaración coincide con los números de bobina de esta entrega. Una hoja que dice «30 % de contenido reciclado» no prueba nada por sí sola: cualquiera puede escribirla.",
        "ja": "証明書では四点を見ます。認証範囲に材質（例：ポストコンシューマー LDPE フィルム）が明記されているか、有効期限、発行・監査機関、そして宣言のロット番号が今回納品のロール番号と一致するか。「再生含有率 30%」とだけ書かれた紙一枚では足りません。誰でも作れるからです。",
        "ko": "인증서에서는 네 가지를 봅니다. 인증 범위에 재질(예: 포스트컨슈머 LDPE 필름)이 명시됐는지, 유효기간, 발급·감사 기관, 그리고 선언의 배치 번호가 이번 납품 롤 번호와 맞는지. '재생 함량 30%'라고만 적힌 종이 한 장으로는 부족합니다. 누구나 만들 수 있으니까요.",
    }),
    ("h2", {
        "zh": "三、加了再生料，物性會變：三項測試與一次打樣",
        "en": "3. Recyclate changes the film: three tests and one trial run",
        "fr": "3. Le recyclat change le film : trois essais et un essai de production",
        "es": "3. El reciclado cambia el film: tres ensayos y una prueba de producción",
        "ja": "3. 再生材を入れると物性が変わる：三つの試験と一度の試作",
        "ko": "3. 재생 원료를 넣으면 물성이 변한다: 세 가지 시험과 한 번의 시생산",
    }),
    ("p", {
        "zh": "再生料不是把原生料換個名字。來源不同、清洗程度不同，熔體流動速率（ISO 1133 測 MFI）會偏離，拉伸強度（ISO 527-3）與落鏢衝擊（ISO 7765-1）常下降。實務經驗是：以 30 cm × 40 cm、40 µm 的平袋為例，PCR 含量到 25–30% 時，落鏢強度可能掉一至三成，為了維持客戶的驗收標準往往要把厚度加到 42–45 µm，重量與體積跟著上升——這會抵掉一部分「減塑」的敘事，也會影響塑膠稅與 EPR 申報的重量基數。所以第一次務必打樣實測，不要憑配方單承諾。",
        "en": "Recyclate is not virgin resin under another name. Source and washing differ, so the melt flow rate measured to ISO 1133 drifts, and tensile strength (ISO 527-3) and dart impact (ISO 7765-1) commonly fall. In practice, on a flat bag of 30 cm × 40 cm at 40 µm, a PCR content of 25–30% can cost one to three tenths of dart strength, and keeping the buyer's acceptance criterion often means going to 42–45 µm. Weight and volume rise with it, which eats part of the plastic-reduction story and changes the weight base for the plastic tax and EPR filings. That is why the first order has to be a trial run, not a promise made from a formulation sheet.",
        "fr": "Le recyclat n'est pas de la résine vierge sous un autre nom. Selon la source et le lavage, l'indice de fluidité mesuré selon ISO 1133 dérive, et la résistance en traction (ISO 527-3) comme la résistance au choc par chute (ISO 7765-1) baissent souvent. En pratique, sur un sac plat de 30 cm × 40 cm en 40 µm, un taux de PCR de 25 à 30 % peut coûter un à trois dixièmes de résistance au choc, et respecter le critère d'acceptation du client impose souvent de passer à 42–45 µm. Le poids et le volume augmentent, ce qui ampute le discours de réduction du plastique et change la base de poids pour la taxe et les déclarations REP. D'où l'obligation d'un essai de production avant de promettre quoi que ce soit.",
        "es": "El reciclado no es resina virgen con otro nombre. Según el origen y el lavado, el índice de fluidez medido según ISO 1133 se desplaza, y la resistencia a la tracción (ISO 527-3) y al impacto por caída (ISO 7765-1) suelen bajar. En la práctica, en una bolsa plana de 30 cm × 40 cm y 40 µm, un contenido de PCR del 25–30 % puede costar de una a tres décimas de resistencia al impacto, y mantener el criterio de aceptación del cliente a menudo obliga a subir a 42–45 µm. El peso y el volumen suben con ello, lo que recorta parte del relato de reducción de plástico y cambia la base de peso para el impuesto y las declaraciones RAP. Por eso el primer pedido debe ser una prueba, no una promesa de ficha técnica.",
        "ja": "再生材は名前を変えたバージン樹脂ではありません。由来と洗浄の程度で ISO 1133 のメルトフローレートがずれ、引張強さ（ISO 527-3）と落錘衝撃（ISO 7765-1）は下がるのが普通です。実務では 30 cm × 40 cm、40 µm の平袋で PCR 25〜30% にすると落錘強度が一〜三割落ちることがあり、客先の合格基準を守るには 42〜45 µm へ厚くする必要が出ます。重量と体積が増え、減プラの説明の一部が帳消しになり、プラ税や EPR 申告の重量基数も変わります。だから初回は必ず試作で測り、配合表だけで約束しないことです。",
        "ko": "재생 원료는 이름만 바꾼 버진 수지가 아닙니다. 원료와 세척 정도에 따라 ISO 1133로 측정한 용융흐름지수가 어긋나고, 인장강도(ISO 527-3)와 다트 충격(ISO 7765-1)은 대개 떨어집니다. 실무에서는 30 cm × 40 cm, 40 µm 평면 봉지에서 PCR 25~30%를 넣으면 다트 강도가 10~30% 줄 수 있고, 고객 합격 기준을 지키려면 42~45 µm로 두께를 올려야 합니다. 중량과 부피가 함께 늘어 감플라 서사의 일부가 상쇄되고, 플라스틱세와 EPR 신고의 중량 기준도 달라집니다. 그래서 첫 주문은 반드시 시생산으로 측정하고 배합표만으로 약속하지 않습니다.",
    }),
    ("p", {
        "zh": "另外兩項容易被忽略：厚度均勻性與印刷附著力。再生膜常帶微小雜質，厚度公差會放大（厚度按 ISO 4593 測），印刷前最好確認電暈處理值與油墨相容性，否則環保袋的外觀問題會被歸因於「材質不穩定」，其實是工藝參數沒跟著調。",
        "en": "Two more items get missed: thickness uniformity and ink adhesion. Recycled film often carries fine contamination, so thickness tolerance widens — measured to ISO 4593 — and it is worth confirming corona treatment level and ink compatibility before printing, otherwise appearance problems get blamed on unstable material when the process settings were never adjusted.",
        "fr": "Deux points supplémentaires sont oubliés : l'uniformité d'épaisseur et l'adhérence de l'encre. Un film recyclé contient souvent des impuretés fines, donc la tolérance d'épaisseur s'élargit — mesurée selon ISO 4593 — et il vaut la peine de vérifier le niveau de traitement corona et la compatibilité d'encre avant impression, faute de quoi les défauts d'aspect seront imputés à une matière instable alors que les réglages n'ont pas suivi.",
        "es": "Dos puntos más se olvidan: la uniformidad de espesor y la adherencia de tinta. El film reciclado suele llevar impurezas finas, así que la tolerancia de espesor se amplía —medida según ISO 4593— y conviene confirmar el nivel de tratamiento corona y la compatibilidad de tinta antes de imprimir; si no, los defectos de aspecto se achacan a un material inestable cuando los parámetros no se ajustaron.",
        "ja": "見落としやすいのが厚さの均一性とインク密着です。再生フィルムは微細な異物を含みやすく、厚さ公差が広がります（厚さは ISO 4593 で測定）。印刷前にコロナ処理値とインク適合を確認しないと、外観不良が「材質が不安定」と誤解され、実際は工程条件が追随していないだけということが起こります。",
        "ko": "놓치기 쉬운 두 가지는 두께 균일성과 잉크 밀착입니다. 재생 필름은 미세 이물을 포함하기 쉬워 두께 공차가 커집니다(두께는 ISO 4593로 측정). 인쇄 전 코로나 처리값과 잉크 적합성을 확인하지 않으면 외관 불량이 '소재가 불안정하다'고 오해되지만 실제로는 공정 조건이 따라가지 못한 경우가 많습니다.",
    }),
    ("h2", {
        "zh": "四、法規與稅：一條袋子的再生含量連著四本帳",
        "en": "4. Rules and taxes: one bag's recycled content touches four ledgers",
        "fr": "4. Règles et taxes : le contenu recyclé d'un sac touche quatre registres",
        "es": "4. Normas e impuestos: el reciclado de una bolsa toca cuatro libros",
        "ja": "4. 規制と税：袋一つの再生含有率が四つの台帳につながる",
        "ko": "4. 규제와 세금: 봉지 하나의 재생 함량이 네 개의 장부에 연결된다",
    }),
    ("p", {
        "zh": "歐盟包裝與包裝廢棄物條例 (EU) 2025/40 對塑料包裝設了再生含量要求，計算細則由後續實施法案確定；品牌申報時要的是「這批包裝含多少再生塑料」的具體數字，所以供應商的聲明要能落到重量。西班牙依 Ley 7/2022 對不可重複使用的塑膠包裝課稅，稅基按非再生塑膠重量計（費率 0,45 €/kg），再生含量因此直接影響稅負。法國 AGEC 法要求包裝的分類標識（Triman）與再生含量政策，標識印錯同樣要重做刀版。",
        "en": "Regulation (EU) 2025/40 sets recycled content requirements for plastic packaging, with the calculation rules left to implementing acts. What a brand files is a concrete figure: how much recycled plastic this packaging contains, so a supplier's declaration has to resolve to weight. Spain taxes non-reusable plastic packaging under Ley 7/2022 with the base calculated on the weight of non-recycled plastic at 0,45 €/kg, so recycled content moves the tax directly. France's AGEC law requires sorting information (Triman) on packaging and carries recycled content policy, and a wrong mark means new dies.",
        "fr": "Le règlement (UE) 2025/40 fixe des exigences de contenu recyclé pour les emballages plastiques, les modalités de calcul étant renvoyées à des actes d'exécution. Ce qu'une marque déclare est un chiffre : quelle quantité de plastique recyclé contient cet emballage, donc la déclaration du fournisseur doit se résoudre en poids. L'Espagne taxe les emballages plastiques non réutilisables au titre de la Ley 7/2022, sur la base du poids de plastique non recyclé, à 0,45 €/kg : le contenu recyclé agit donc directement sur la taxe. La loi AGEC impose en France l'information de tri (Triman) et une politique de contenu recyclé ; un marquage erroné signifie de nouvelles formes de découpe.",
        "es": "El Reglamento (UE) 2025/40 fija requisitos de contenido reciclado para envases plásticos, con las reglas de cálculo remitidas a actos de ejecución. Lo que una marca declara es una cifra: cuánto plástico reciclado contiene este envase, así que la declaración del proveedor debe resolverse en peso. España grava los envases plásticos no reutilizables con la Ley 7/2022, con base en el peso de plástico no reciclado a 0,45 €/kg: el contenido reciclado mueve el impuesto directamente. El Real Decreto 1055/2022 añade obligaciones de etiquetado del envase y de registro del productor. La ley AGEC francesa exige información de clasificación (Triman) y política de contenido reciclado; un marcado erróneo implica nuevos troqueles.",
        "ja": "EU の包装・包装廃棄物規則 (EU) 2025/40 はプラスチック包装に再生含有率の要件を設け、算定の細目は実施法案に委ねています。ブランドが申告するのは具体的な数値、つまり「この包装に再生プラスチックがどれだけ入っているか」であり、供給側の宣言は重量に落ちる必要があります。スペインは Ley 7/2022 により非再利用プラスチック包装に課税し、非再生プラスチック重量を課税標準として 0,45 €/kg を適用します。再生含有率が税額を直接動かします。フランスの AGEC 法は分別表示（Triman）と再生含有率の政策を求め、表示を誤れば型の作り直しです。",
        "ko": "EU 포장·포장폐기물 규정 (EU) 2025/40은 플라스틱 포장에 재생 함량 요구를 두고, 산정 세칙은 시행법에 맡깁니다. 브랜드가 신고하는 것은 구체적 수치, 즉 '이 포장에 재생 플라스틱이 얼마나 들어 있는가'이므로 공급사 선언은 중량으로 환산돼야 합니다. 스페인은 Ley 7/2022에 따라 비재사용 플라스틱 포장에 과세하며, 비재생 플라스틱 중량을 과세표준으로 0,45 €/kg을 적용합니다. 재생 함량이 세액을 직접 움직입니다. 프랑스 AGEC법은 분리배출 표시(Triman)와 재생 함량 정책을 요구하고, 표시를 잘못하면 칼형을 다시 만들어야 합니다.",
    }),
    ("p", {
        "zh": "亞洲同樣有對應的帳：日本《プラスチック資源循環法》要求特定塑料製品的排出抑制與材質標識，袋類另有《容器包裝回收法》的標識；韓國依《資源節約與再生利用促進法》實行 EPR，包裝材質與結構要向生產者責任機構申報；中國的再生塑料有 GB/T 40006 系列標準，再生含量宣稱則受《廣告法》與 GB/T 24021 約束，寫了要有依據。",
        "en": "Asia has its own ledgers. Japan's plastic resource circulation act requires emission reduction and material marking for designated plastic products, and bags also fall under the containers and packaging recycling act's marking. Korea runs EPR under its resource saving and recycling act, with packaging material and structure reported to the producer responsibility body. China's recycled plastics follow the GB/T 40006 series, while recycled content claims fall under the Advertising Law and GB/T 24021 — if it is printed, it must be substantiated.",
        "fr": "L'Asie a ses propres registres. La loi japonaise sur la circulation des ressources plastiques impose la réduction des émissions et le marquage des matières pour certains produits, et les sacs relèvent aussi du marquage prévu par la loi sur le recyclage des emballages. La Corée applique une REP au titre de sa loi sur les ressources et le recyclage, avec déclaration des matières et structures d'emballage à l'organisme de responsabilité. En Chine, les plastiques recyclés suivent la série GB/T 40006, et les allégations de contenu recyclé relèvent de la loi sur la publicité et de GB/T 24021 : ce qui est imprimé doit être étayé.",
        "es": "Asia tiene sus propios libros. La ley japonesa de circulación de recursos plásticos exige reducción de emisiones y marcado de materiales para productos designados, y las bolsas también entran en el marcado de la ley de reciclaje de envases. Corea aplica una RAP conforme a su ley de recursos y reciclaje, con declaración de materiales y estructura del envase al organismo de responsabilidad. En China los plásticos reciclados siguen la serie GB/T 40006, y las alegaciones de contenido reciclado caen bajo la ley de publicidad y GB/T 24021: lo impreso debe sustentarse.",
        "ja": "アジアにも台帳があります。日本のプラスチック資源循環法は特定プラスチック使用製品に排出抑制と材質表示を求め、袋は容器包装リサイクル法の表示も対象です。再生含有率の表示は景品表示法の不実証広告規制の対象で、求められれば根拠を示せなければなりません。韓国は資源の節約と再活用促進に関する法律による EPR で、包装材質と構造を生産者責任機構へ申告します。中国の再生プラスチックは GB/T 40006 シリーズに従い、再生含有率の主張は広告法と GB/T 24021 の制約下にあり、印刷した以上は根拠が必要です。",
        "ko": "아시아에도 장부가 있습니다. 일본 플라스틱 자원순환법은 특정 플라스틱 제품에 배출 억제와 재질 표시를 요구하고, 봉지는 용기포장재활용법의 표시도 대상입니다. 한국은 자원의 절약과 재활용촉진에 관한 법률에 따른 EPR로 포장 재질과 구조를 생산자책임기구에 신고하며, 재생 함량 표시는 표시광고법상 입증 책임이 있고 포장재 표시 의무도 함께 적용됩니다. 중국의 재생 플라스틱은 GB/T 40006 시리즈를 따르고, 재생 함량 주장은 광고법과 GB/T 24021의 제약을 받으며, 인쇄한 이상 근거가 있어야 합니다.",
    }),
    ("h2", {
        "zh": "五、採購單上要寫的六件事",
        "en": "5. Six lines to put in the purchase order",
        "fr": "5. Six lignes à inscrire dans la commande",
        "es": "5. Seis líneas que deben ir en el pedido",
        "ja": "5. 発注書に書く六項目",
        "ko": "5. 발주서에 적어야 할 여섯 항목",
    }),
    ("ul", [
        {"zh": "口徑：寫明 PCR 還是 PIR，以及是否允許質量平衡；不寫清楚，收到的可能不是你以為的那種。",
         "en": "Basis: state PCR or PIR, and whether mass balance is acceptable. Left vague, what arrives may not be what you meant.",
         "fr": "Base : préciser PCR ou PIR, et si le bilan massique est accepté. Sans cela, ce qui arrive peut ne pas être ce que vous croyiez.",
         "es": "Base: indicar PCR o PIR, y si se acepta balance de masa. Sin eso, lo que llega puede no ser lo que creía.",
         "ja": "区分：PCR か PIR か、マスバランスを許容するかを明記。曖昧だと意図と違うものが届きます。",
         "ko": "구분: PCR인지 PIR인지, 매스밸런스 허용 여부를 명시. 모호하면 의도와 다른 것이 옵니다."},
        {"zh": "比例與基數：再生含量是按整只袋重、還是只按膜重？塗膠與印刷油墨算不算？",
         "en": "Percentage and denominator: recycled content by total bag weight or film weight only? Do adhesive and ink count?",
         "fr": "Pourcentage et dénominateur : sur le poids total du sac ou du film seul ? Colle et encre comptent-elles ?",
         "es": "Porcentaje y denominador: ¿sobre el peso total de la bolsa o solo del film? ¿Cuentan adhesivo y tinta?",
         "ja": "比率と分母：袋全体の重量か、フィルムのみか。接着剤やインクは算入するか。",
         "ko": "비율과 분모: 봉지 전체 중량인지 필름만인지. 접착제와 잉크를 포함하는지."},
        {"zh": "證書：要求提供回收廠證書影本、認證機構與有效期，並在交貨時附批次對應表。",
         "en": "Certificates: require a copy of the recycler's certificate, the certification body and validity, plus a batch mapping at delivery.",
         "fr": "Certificats : exiger la copie du certificat du recycleur, l'organisme et la validité, ainsi qu'une correspondance des lots à la livraison.",
         "es": "Certificados: exigir copia del certificado del reciclador, el organismo y la vigencia, más la correspondencia de lotes en la entrega.",
         "ja": "証明書：再資源化事業者の証明書写し、認証機関、有効期限を求め、納品時にロット対応表を付けます。",
         "ko": "인증서: 재활용업체 인증서 사본, 인증기관, 유효기간을 요구하고 납품 시 배치 대응표를 첨부합니다."},
        {"zh": "物性驗收：直接引用 ISO 527-3 拉伸、ISO 7765-1 落鏢與 ISO 4593 厚度的驗收值，而不是「同原樣品」。",
         "en": "Acceptance on properties: cite ISO 527-3 tensile, ISO 7765-1 dart and ISO 4593 thickness values rather than “same as the previous sample”.",
         "fr": "Acceptation des propriétés : citer les valeurs ISO 527-3 (traction), ISO 7765-1 (chute) et ISO 4593 (épaisseur) plutôt que « identique à l'échantillon précédent ».",
         "es": "Aceptación por propiedades: citar valores ISO 527-3 (tracción), ISO 7765-1 (caída) e ISO 4593 (espesor) en lugar de «igual que la muestra anterior».",
         "ja": "物性の合格基準：ISO 527-3 引張、ISO 7765-1 落錘、ISO 4593 厚さの値を明記し、「前回サンプルと同じ」で済ませない。",
         "ko": "물성 합격 기준: ISO 527-3 인장, ISO 7765-1 다트, ISO 4593 두께 값을 명시하고 '이전 샘플과 동일'로 대체하지 않습니다."},
        {"zh": "申報資料：交貨時一併給每千只重量與再生塑料重量，品牌才好填 EPR 與稅務申報。",
         "en": "Reporting data: supply weight per 1,000 bags and the recycled plastic weight with the delivery, so the brand can file EPR and tax returns.",
         "fr": "Données déclaratives : fournir le poids pour 1 000 sacs et le poids de plastique recyclé avec la livraison, pour permettre les déclarations REP et fiscales.",
         "es": "Datos declarables: entregar el peso por 1.000 bolsas y el peso de plástico reciclado con el envío, para que la marca pueda declarar RAP e impuestos.",
         "ja": "申告データ：1,000 枚あたりの重量と再生プラスチック重量を納品時に提出。ブランドが EPR と税務の申告に使えます。",
         "ko": "신고 데이터: 1,000장당 중량과 재생 플라스틱 중량을 납품 시 제공해 브랜드가 EPR·세무 신고에 쓸 수 있게 합니다."},
        {"zh": "標識：確認 Triman／回收標識與當地語言，並約定誰負責最終稿；標識重印的費用通常比膜本身高。",
         "en": "Marking: confirm Triman or the local recycling mark and the language, and agree who signs off the final artwork — reprinting marks usually costs more than the film.",
         "fr": "Marquage : confirmer Triman ou le logo local et la langue, et convenir qui valide le fichier final — réimprimer un marquage coûte souvent plus que le film.",
         "es": "Marcado: confirmar Triman o el símbolo local y el idioma, y acordar quién aprueba el arte final: reimprimir el marcado suele costar más que el film.",
         "ja": "表示：Triman や現地のリサイクル表示と言語を確認し、最終稿の承認者を決めます。表示の刷り直しはフィルム本体より高くつくのが普通です。",
         "ko": "표시: Triman 또는 현지 재활용 표시와 언어를 확인하고 최종 아트 승인 주체를 정합니다. 표시 재인쇄 비용은 필름 본체보다 큰 경우가 많습니다."},
    ]),
    ("callout", {
        "zh": "供應商說「我們是 100% 再生」時，先問三件事：是 PCR 還是 PIR？哪一張證書、誰審的？這批的卷號對得上嗎？三個問題問完，多半會得到一個誠實得多、也更有用的數字。",
        "en": "When a supplier says it is 100% recycled, ask three things: PCR or PIR? which certificate, audited by whom? do the reel numbers match this batch? After those three, what comes back is usually a more honest and far more useful number.",
        "fr": "Quand un fournisseur affirme « 100 % recyclé », posez trois questions : PCR ou PIR ? quel certificat, audité par qui ? les numéros de bobine correspondent-ils à ce lot ? Après cela, le chiffre obtenu est généralement plus honnête et bien plus utile.",
        "es": "Cuando un proveedor dice «100 % reciclado», pregunte tres cosas: ¿PCR o PIR?, ¿qué certificado y auditado por quién?, ¿los números de bobina coinciden con este lote? Tras esas tres, la cifra que vuelve suele ser más honesta y mucho más útil.",
        "ja": "「100% 再生です」と言われたら三つ尋ねます。PCR か PIR か、どの証明書を誰が監査したか、このロットのロール番号と合うか。三つ聞いた後に返ってくる数字のほうが、たいてい正直で役に立ちます。",
        "ko": "'100% 재생입니다'라고 하면 세 가지를 묻습니다. PCR인지 PIR인지, 어느 인증서를 누가 감사했는지, 이 배치의 롤 번호와 맞는지. 세 가지를 물은 뒤 돌아오는 숫자가 대개 더 정직하고 훨씬 유용합니다.",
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
        {"zh": "<a href='poly-bag-eco-options.html'>環保服裝包裝袋選項：可降解袋、再生 PE 與 PLA 怎麼選</a>", "en": "<a href='poly-bag-eco-options.html'>Eco garment bag options: degradable, recycled PE and PLA compared</a>", "fr": "<a href='poly-bag-eco-options.html'>Sacs écologiques : dégradables, PE recyclé et PLA</a>", "es": "<a href='poly-bag-eco-options.html'>Bolsas ecológicas: degradables, PE reciclado y PLA</a>", "ja": "<a href='poly-bag-eco-options.html'>環境配慮の衣料袋：分解性・再生 PE・PLA の比較</a>", "ko": "<a href='poly-bag-eco-options.html'>친환경 의류 봉지: 분해성·재생 PE·PLA 비교</a>"},
        {"zh": "<a href='recycled-content-mass-balance-poly-bags.html'>再生含量的質量平衡怎麼算：膠袋的帳怎麼對</a>", "en": "<a href='recycled-content-mass-balance-poly-bags.html'>Mass balance for recycled content in poly bags: how the books reconcile</a>", "fr": "<a href='recycled-content-mass-balance-poly-bags.html'>Bilan massique du contenu recyclé : comment les comptes se recoupent</a>", "es": "<a href='recycled-content-mass-balance-poly-bags.html'>Balance de masa del contenido reciclado: cómo cuadran las cuentas</a>", "ja": "<a href='recycled-content-mass-balance-poly-bags.html'>再生含有率のマスバランス：帳簿の突合方法</a>", "ko": "<a href='recycled-content-mass-balance-poly-bags.html'>재생 함량 매스밸런스: 장부 대사 방법</a>"},
        {"zh": "<a href='recycled-content-claims-trims-grs-rcs.html'>再生含量聲稱：GRS、RCS 與 ISO 14021 的差別</a>", "en": "<a href='recycled-content-claims-trims-grs-rcs.html'>Recycled content claims: GRS, RCS and ISO 14021 compared</a>", "fr": "<a href='recycled-content-claims-trims-grs-rcs.html'>Contenu recyclé : GRS, RCS et ISO 14021</a>", "es": "<a href='recycled-content-claims-trims-grs-rcs.html'>Contenido reciclado: GRS, RCS e ISO 14021</a>", "ja": "<a href='recycled-content-claims-trims-grs-rcs.html'>再生素材の主張：GRS・RCS・ISO 14021</a>", "ko": "<a href='recycled-content-claims-trims-grs-rcs.html'>재생 함량 주장: GRS·RCS·ISO 14021</a>"},
        {"zh": "<a href='plastic-packaging-tax-poly-bags-europe.html'>歐洲塑膠包裝稅與服裝膠袋：重量怎麼算</a>", "en": "<a href='plastic-packaging-tax-poly-bags-europe.html'>Europe's plastic packaging tax and garment bags: how the weight is calculated</a>", "fr": "<a href='plastic-packaging-tax-poly-bags-europe.html'>Taxe sur les emballages plastiques et sacs : comment se calcule le poids</a>", "es": "<a href='plastic-packaging-tax-poly-bags-europe.html'>Impuesto al plástico y bolsas: cómo se calcula el peso</a>", "ja": "<a href='plastic-packaging-tax-poly-bags-europe.html'>欧州のプラ包装税と衣料袋：重量の算定</a>", "ko": "<a href='plastic-packaging-tax-poly-bags-europe.html'>유럽 플라스틱 포장세와 의류 봉지: 중량 산정</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把袋型、尺寸、厚度與目標再生含量發給我們，我們回一份可執行方案：哪種口徑、要哪些文件、物性大概要犧牲多少、申報重量怎麼算。",
            "en": "Send the bag format, size, thickness and target recycled content, and we return a workable plan: which basis, which documents, roughly how much physical performance it costs, and how the reported weight works out.",
            "fr": "Envoyez le format, les dimensions, l'épaisseur et le taux de recyclé visé : nous renvoyons un plan réalisable — quelle base, quels documents, combien de performance cela coûte et comment se calcule le poids déclaré.",
            "es": "Envíe formato, medidas, espesor y contenido reciclado objetivo: devolvemos un plan ejecutable con la base elegida, los documentos necesarios, cuánto rendimiento cuesta y cómo se calcula el peso declarado.",
            "ja": "袋形状、寸法、厚さ、目標とする再生含有率をお送りください。どの区分か、必要な書類、物性の犠牲がどの程度か、申告重量の算定方法を実行案として返します。",
            "ko": "봉지 형태, 치수, 두께, 목표 재생 함량을 보내주시면 어떤 구분인지, 필요한 서류, 물성 손실 규모, 신고 중량 산정을 실행안으로 회신합니다.",
        },
        "btn": {"zh": "索取再生方案", "en": "Request a recycled-content plan", "fr": "Demander un plan recyclé",
                "es": "Pedir un plan de reciclado", "ja": "再生方案を依頼", "ko": "재생 방안 요청"},
    }),
]

body2 = render(BODY2)
body2 = '  <section class="article-body">\n    <div class="container">\n\n' + body2 + "\n\n    </div>\n  </section>"

build_page("pcr-poly-bag-en-15343-recycled-content", T2, D2, CAT2, H1_2, M, body2,
           "blog/pcr-poly-bag-en-15343-recycled-content.html")

print("EN desc2:", len(D2["en"]), "| zh desc:", len(D2["zh"]))
