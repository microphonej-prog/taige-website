# -*- coding: utf-8 -*-
"""2026-12-01 20:00 每日 FAQ #1：环保材料与工艺 × 纸袋覆膜（残溶/VOC/回浆）
英文主稿 → zh/fr/es/ja/ko 从英文翻译。
"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
TEMPLATE = "blog/green-claims-hang-tags-japan-korea-china.html"
OLD_TITLE_ZH = "吊牌環保聲明的日韓中紅線：景品表示法、表示廣告法與廣告法怎麼管"
OLD_SLUG = "green-claims-hang-tags-japan-korea-china"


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
    "zh": "紙袋覆膜怎麼選：三種膠系、殘留溶劑與 PPWR 可回收性 | TAGE",
    "en": "Custom Paper Bags: Lamination Choice and PPWR Recyclability | TAGE",
    "fr": "Sacs papier personnalisés : contrecollage et recyclabilité PPWR | TAGE",
    "es": "Bolsas de papel personalizadas: laminado y reciclabilidad PPWR | TAGE",
    "ja": "紙袋のラミネート選択と PPWR 再資源化｜TAGE",
    "ko": "종이백 라미네이팅 선택과 PPWR 재활용성｜TAGE",
}
D1 = {
    "zh": "紙袋覆膜的三種膠系怎麼選：溶劑型、水性與無溶劑在殘留溶劑、VOC、纖維回用率與成本上的差異，附 PPWR (EU) 2025/40 可回收性要求與採購單該寫的六行核對表。",
    "en": "Solvent-based, water-based or solventless: how each lamination system changes residual solvent, VOC, repulpability and cost on custom paper bags under PPWR.",
    "fr": "Contrecollage solvant, aqueux ou sans solvant : ce que chaque système change sur les solvants résiduels, les COV, la repulpabilité et le coût des sacs papier.",
    "es": "Laminado con disolvente, al agua o sin disolvente: qué cambia cada sistema en disolventes residuales, COV, repulpabilidad y coste de las bolsas de papel.",
    "ja": "溶剤型・水性・無溶剤の三つの接着系が、残留溶剤、VOC、パルプ化適性、コストをどう変えるかを紙袋の仕様単位で整理します。",
    "ko": "용제형·수성·무용제 접착계가 잔류용제, VOC, 재펄프화 적성, 원가를 어떻게 바꾸는지 종이백 사양 기준으로 정리합니다.",
}
CAT1 = {
    "zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux durables",
    "es": "Materiales sostenibles", "ja": "環境配慮素材と加工", "ko": "친환경 소재와 공정",
}
H1_1 = {
    "zh": "紙袋覆膜：殘留溶劑、VOC 與能不能回漿",
    "en": "Paper Bag Lamination: Residual Solvent, VOC and Whether It Repulps",
    "fr": "Contrecollage du sac papier : solvants résiduels, COV et repulpabilité",
    "es": "Laminado de la bolsa de papel: disolventes residuales, COV y repulpabilidad",
    "ja": "紙袋のラミネート：残留溶剤、VOC、そしてパルプに戻せるか",
    "ko": "종이백 라미네이팅: 잔류용제, VOC, 재펄프화 가능성",
}

BODY1 = [
    ("p", {
        "zh": "覆膜紙袋是兩種材料假裝成一種。紙承擔品牌與手感，薄薄一層膠、連同一層膜或少數情況下的重塗層，承擔防水與耐磨。這一層決定了三件買家最在意的事：袋子能不能回到紙纖維流、裝進密閉紙箱打開後有沒有溶劑味、加工廠要燒多少能源把它烘乾。只比克重與單價的採購，最後往往拿到不能回漿的那一款。本文比較客製紙袋主流的三種膠系、值得寫進詢價單的殘留溶劑數值，以及真正能決定結論的回漿測試。",
        "en": "A laminated paper bag is two materials pretending to be one. The paper carries the brand and the hand feel; a thin adhesive layer plus, in most cases, a film or a heavy coating carries the water and scuff resistance. That second layer decides the three things buyers end up arguing about: whether the bag can go back into the fibre stream, whether it smells of solvent when a carton is opened, and how much energy the converter burns drying it. A purchasing decision made on grammage and unit price alone usually lands on the version that cannot be repulped. This guide compares the three adhesive systems that dominate custom paper bag production, the residual solvent figure worth writing into a purchase order, and the repulpability test that actually settles the question.",
        "fr": "Un sac papier contrecollé, ce sont deux matériaux qui font semblant d'en être un. Le papier porte la marque et le toucher ; une fine couche de colle, plus dans la plupart des cas un film ou un couchage lourd, porte la résistance à l'eau et aux frottements. Cette seconde couche décide de ce dont les acheteurs finissent par discuter : le sac peut-il revenir dans le flux de fibres, sent-il le solvant à l'ouverture du carton, et combien d'énergie le transformateur brûle-t-il pour le sécher. Un achat décidé sur le seul grammage et le seul prix unitaire aboutit en général à la version non repulpable. Ce guide compare les trois systèmes de colle dominants, la valeur de solvants résiduels à inscrire noir sur blanc, et le test de repulpabilité qui tranche réellement.",
        "es": "Una bolsa de papel laminada son dos materiales que fingen ser uno. El papel lleva la marca y el tacto; una fina capa de adhesivo y, casi siempre, una película o un recubrimiento pesado llevan la resistencia al agua y al roce. Esa segunda capa decide las tres cosas que los compradores acaban discutiendo: si la bolsa puede volver al flujo de fibra, si huele a disolvente al abrir la caja y cuánta energía consume el transformador al secarla. Una compra decidida solo por gramaje y precio unitario suele terminar en la versión que no se puede repulpar. Esta guía compara los tres sistemas de adhesivo dominantes, la cifra de disolvente residual que conviene escribir en el pedido y el ensayo de repulpabilidad que resuelve la duda.",
        "ja": "ラミネート紙袋は、二つの材料が一つに見えるようにできています。紙がブランドと手触りを担い、薄い接着層と、多くの場合はフィルムまたは厚いコート層が耐水・耐摩耗を担います。この二層目が、バイヤーが最後に議論する三つの論点を決めます。袋が紙繊維の流れに戻せるか、段ボールを開けたときに溶剤臭がするか、加工工場が乾燥にどれだけエネルギーを使うか。坪量と単価だけで決めた購買は、パルプ化できない版に行き着きがちです。本稿では紙袋で主流の三つの接着系、発注書に書く価値のある残留溶剤の数値、そして結論を実際に決めるパルプ化試験を比較します。",
        "ko": "라미네이트 종이백은 두 재료가 하나인 척하는 구조입니다. 종이가 브랜드와 촉감을 담당하고, 얇은 접착층과 대부분의 경우 필름 또는 두꺼운 코팅층이 방수와 내스크래치를 담당합니다. 이 두 번째 층이 구매자가 마지막에 논쟁하는 세 가지를 결정합니다. 백이 종이 섬유 흐름으로 돌아갈 수 있는지, 박스를 열었을 때 용제 냄새가 나는지, 가공 공장이 건조에 얼마나 많은 에너지를 쓰는지. 평량과 단가만으로 내린 구매 결정은 재펄프화가 안 되는 버전으로 귀결되기 쉽습니다. 이 글은 종이백에서 주류인 세 가지 접착계, 발주서에 적어 둘 가치가 있는 잔류용제 수치, 결론을 실제로 결정하는 재펄프화 시험을 비교합니다.",
    }),
    ("h2", {
        "zh": "1. 規格書上的「覆膜」兩個字藏了什麼",
        "en": "1. What the word lamination hides in a bag spec",
        "fr": "1. Ce que le mot contrecollage cache dans un cahier des charges",
        "es": "1. Lo que la palabra laminado esconde en una ficha técnica",
        "ja": "1. 「ラミネート」という一語が仕様書から隠すもの",
        "ko": "1. '라미네이팅'이라는 한 단어가 사양서에서 감추는 것",
    }),
    ("p", {
        "zh": "嚴格說，覆膜（lamination）指貼一層膜；紙袋廠口語裡的「啞膜」「亮膜」多半真的是膜，而「過油」「上光」是液體塗佈。真正決定可回收性的是貼膜用的膠系：溶劑型聚氨酯、水性丙烯酸或水性 PU 分散液、無溶劑雙組份 PU，少數高階產品用熱熔膠或預塗膜。四種做法在紙袋外觀上可以做到幾乎一樣，在殘留溶劑與回漿結果上差得很遠。",
        "en": "Strictly, lamination means bonding a film. What a bag factory calls matte or gloss lamination usually is a film; what it calls varnish or coating is a liquid. The item that decides recyclability is the adhesive used to bond it: solvent-based polyurethane, a water-based acrylic or PU dispersion, a solventless two-component PU, and for a few premium jobs a hot melt or a pre-coated film. All four can look identical on a finished bag and behave very differently on residual solvent and in the pulper.",
        "fr": "Strictement, le contrecollage consiste à coller un film. Ce qu'une usine appelle mat ou brillant est en général bien un film ; ce qu'elle appelle vernis est un liquide. Ce qui décide de la recyclabilité, c'est la colle : polyuréthane solvant, dispersion acrylique ou PU aqueuse, PU bicomposant sans solvant, et pour quelques travaux haut de gamme un hot melt ou un film préencollé. Les quatre peuvent être identiques sur un sac fini et se comporter très différemment en solvants résiduels et au pulpeur.",
        "es": "En rigor, laminar significa adherir una película. Lo que una fábrica llama mate o brillo suele ser película; lo que llama barniz es un líquido. Lo que decide la reciclabilidad es el adhesivo: poliuretano con disolvente, dispersión acrílica o de PU al agua, PU bicomponente sin disolvente y, en algunos trabajos premium, hot melt o película preencolada. Los cuatro pueden verse idénticos en una bolsa acabada y comportarse de forma muy distinta en disolvente residual y en el pulper.",
        "ja": "厳密には、ラミネートはフィルムを貼ることを指します。工場がマット・グロスと呼ぶものは多くの場合フィルムで、ニスやコートと呼ぶものは液体です。再資源化を決めるのは接着剤です。溶剤型ポリウレタン、水性アクリルまたは水性 PU ディスパージョン、無溶剤二液型 PU、一部の高級案件ではホットメルトや予備接着フィルム。四つは完成した袋では見分けがつかず、残留溶剤とパルプ化では大きく違います。",
        "ko": "엄밀히 라미네이팅은 필름을 붙이는 공정입니다. 공장이 무광·유광이라고 부르는 것은 대부분 필름이고, 바니시나 코팅이라고 부르는 것은 액체입니다. 재활용성을 결정하는 것은 접착제입니다. 용제형 폴리우레탄, 수성 아크릴 또는 수성 PU 분산액, 무용제 2액형 PU, 일부 고급 제품의 핫멜트나 예비접착 필름. 네 가지는 완성된 백에서는 구분되지 않지만 잔류용제와 재펄프화에서는 크게 다릅니다.",
    }),
    ("table", (
        [
            {"zh": "膠系", "en": "Adhesive system", "fr": "Système de colle", "es": "Sistema de adhesivo",
             "ja": "接着系", "ko": "접착계"},
            {"zh": "固含量與乾燥需求", "en": "Solids and drying", "fr": "Extrait sec et séchage",
             "es": "Sólidos y secado", "ja": "固形分と乾燥", "ko": "고형분과 건조"},
            {"zh": "殘留溶劑 / VOC", "en": "Residual solvent / VOC", "fr": "Solvants résiduels / COV",
             "es": "Disolvente residual / COV", "ja": "残留溶剤／VOC", "ko": "잔류용제 / VOC"},
            {"zh": "回漿與分離", "en": "Repulping and separation", "fr": "Repulpabilité et séparation",
             "es": "Repulpabilidad y separación", "ja": "パルプ化と分離", "ko": "재펄프화와 분리"},
        ],
        [
            [
                {"zh": "溶劑型 PU", "en": "Solvent-based PU", "fr": "PU solvant", "es": "PU con disolvente",
                 "ja": "溶剤型 PU", "ko": "용제형 PU"},
                {"zh": "固含量約 30–40%，須加熱風乾燥並回收或焚化溶劑", "en": "About 30–40% solids, needs heated drying plus solvent recovery or incineration",
                 "fr": "Environ 30–40 % d'extrait sec, séchage chaud et récupération ou incinération du solvant",
                 "es": "Un 30–40 % de sólidos, secado caliente y recuperación o incineración del disolvente",
                 "ja": "固形分 30–40% 程度、加熱乾燥と溶剤回収または焼却が必要",
                 "ko": "고형분 약 30~40%, 가열 건조와 용제 회수 또는 소각 필요"},
                {"zh": "最高風險：殘留溶劑與氣味投訴主要來源", "en": "Highest risk: the main source of residual-solvent and odour complaints",
                 "fr": "Risque le plus élevé : principale source de réclamations odeur et solvants",
                 "es": "Riesgo más alto: principal origen de reclamaciones por olor y disolvente",
                 "ja": "リスク最大：残留溶剤と臭気クレームの主因", "ko": "위험 최대: 잔류용제·냄새 클레임의 주원인"},
                {"zh": "膜可機械分離，殘膠易成膠黏物（stickies）", "en": "Film separates mechanically; residual adhesive tends to form stickies",
                 "fr": "Le film se sépare mécaniquement ; la colle résiduelle forme des stickies",
                 "es": "La película se separa mecánicamente; el adhesivo residual forma stickies",
                 "ja": "フィルムは機械分離できるが、残膠がスティッキーズになりやすい",
                 "ko": "필름은 기계적으로 분리되나 잔류 접착제가 스티키를 형성"},
            ],
            [
                {"zh": "水性丙烯酸 / 水性 PU", "en": "Water-based acrylic or PU", "fr": "Acrylique ou PU aqueux",
                 "es": "Acrílico o PU al agua", "ja": "水性アクリル／水性 PU", "ko": "수성 아크릴 / 수성 PU"},
                {"zh": "固含量約 35–50%，乾燥能耗高、車速較慢", "en": "About 35–50% solids, high drying energy, slower line speed",
                 "fr": "Environ 35–50 % d'extrait sec, séchage énergivore, vitesse plus lente",
                 "es": "Un 35–50 % de sólidos, secado con alto consumo y línea más lenta",
                 "ja": "固形分 35–50% 程度、乾燥エネルギー大でライン速度は低下",
                 "ko": "고형분 약 35~50%, 건조 에너지가 크고 라인 속도 저하"},
                {"zh": "低：以水為載體，VOC 主要來自助劑", "en": "Low: water is the carrier, VOC comes mainly from additives",
                 "fr": "Faible : l'eau est le vecteur, les COV viennent surtout des additifs",
                 "es": "Bajo: el agua es el vehículo, los COV vienen de aditivos",
                 "ja": "低い：水が担体で、VOC は主に添加剤由来", "ko": "낮음: 물이 담체이고 VOC는 주로 첨가제에서 발생"},
                {"zh": "膠層較易分散，回漿表現優於溶劑型", "en": "Adhesive disperses more easily; better in the pulper than solvent-based",
                 "fr": "La colle se disperse mieux ; meilleur au pulpeur que le solvant",
                 "es": "El adhesivo se dispersa mejor; mejor en el pulper que el disolvente",
                 "ja": "膠層が分散しやすく、パルプ化は溶剤型より良好",
                 "ko": "접착층 분산이 쉬워 재펄프화는 용제형보다 양호"},
            ],
            [
                {"zh": "無溶劑雙組份 PU", "en": "Solventless two-component PU", "fr": "PU bicomposant sans solvant",
                 "es": "PU bicomponente sin disolvente", "ja": "無溶剤二液型 PU", "ko": "무용제 2액형 PU"},
                {"zh": "固含量 100%，塗布量約 1.2–2.5 g/m²，無乾燥隧道", "en": "100% solids, coat weight about 1.2–2.5 g/m², no drying tunnel",
                 "fr": "100 % d'extrait sec, grammage de colle 1,2–2,5 g/m², sans tunnel de séchage",
                 "es": "100 % sólidos, gramaje de adhesivo 1,2–2,5 g/m², sin túnel de secado",
                 "ja": "固形分 100%、塗布量 1.2–2.5 g/m²、乾燥トンネル不要",
                 "ko": "고형분 100%, 도포량 1.2~2.5 g/m², 건조 터널 불필요"},
                {"zh": "理論上無溶劑殘留；須控熟化與配比", "en": "No solvent to leave behind in theory; curing and mix ratio must be controlled",
                 "fr": "Aucun solvant résiduel en théorie ; maîtrise du mûrissement et du ratio",
                 "es": "Sin disolvente residual en teoría; hay que controlar curado y proporción",
                 "ja": "理論上は溶剤残留なし。熟成と配合比の管理が条件", "ko": "이론상 용제 잔류 없음. 숙성과 배합비 관리가 관건"},
                {"zh": "塗布量最低，膠層薄、對回漿最友善", "en": "Lowest coat weight, thinnest adhesive layer, kindest to repulping",
                 "fr": "Plus faible grammage de colle, couche mince, la plus favorable au repulpage",
                 "es": "Menor gramaje de adhesivo, capa fina, la más favorable al repulpado",
                 "ja": "塗布量が最小で膠層が薄く、パルプ化に最も有利", "ko": "도포량이 가장 적고 접착층이 얇아 재펄프화에 가장 유리"},
            ],
            [
                {"zh": "熱熔膠 / 預塗膜", "en": "Hot melt or pre-coated film", "fr": "Hot melt ou film préencollé",
                 "es": "Hot melt o película preencolada", "ja": "ホットメルト／予備接着フィルム", "ko": "핫멜트 / 예비접착 필름"},
                {"zh": "固含量 100%，常溫固化，無乾燥", "en": "100% solids, sets at room temperature, no drying",
                 "fr": "100 % d'extrait sec, prise à température ambiante, sans séchage",
                 "es": "100 % sólidos, fragua a temperatura ambiente, sin secado",
                 "ja": "固形分 100%、常温で固化、乾燥不要", "ko": "고형분 100%, 상온 경화, 건조 불필요"},
                {"zh": "極低；氣味多來自樹脂本身", "en": "Very low; any odour comes from the resin itself",
                 "fr": "Très faible ; l'odeur vient de la résine elle-même",
                 "es": "Muy bajo; el olor viene de la propia resina",
                 "ja": "極めて低い。臭気は樹脂自体に由来", "ko": "매우 낮음. 냄새는 수지 자체에서 발생"},
                {"zh": "膠層厚且熱塑，回漿時易成片狀篩出", "en": "Thick thermoplastic layer, screens out as flakes in repulping",
                 "fr": "Couche thermoplastique épaisse, ressort en flocons au pulpage",
                 "es": "Capa termoplástica gruesa, se criba en escamas al repulpar",
                 "ja": "熱可塑性の厚い層がパルプ化でフレーク状に除去される", "ko": "열가소성 두꺼운 층이 재펄프화에서 플레이크로 걸러짐"},
            ],
        ],
    )),
    ("h2", {
        "zh": "2. 殘留溶劑：寫進採購單的那個數字",
        "en": "2. Residual solvent: the number worth writing into the PO",
        "fr": "2. Solvants résiduels : le chiffre à inscrire au bon de commande",
        "es": "2. Disolvente residual: la cifra que conviene poner en el pedido",
        "ja": "2. 残留溶剤：発注書に書く価値のある数値",
        "ko": "2. 잔류용제: 발주서에 적어 둘 가치가 있는 수치",
    }),
    ("p", {
        "zh": "中國乾式複合包裝膜的國家標準 GB/T 10004-2008 把殘留溶劑總量限定在 5 mg/m²，並要求苯類溶劑不得檢出；檢測方法是從成品卷膜取樣、以頂空進樣氣相色譜測定。服裝包裝袋不屬於食品包裝，這套限值對它不是強制要求——這正是它適合當自願性規格的原因：它是一個公開、可複現、供應商無法辯駁的數值。紙張克重 100–157 g/m² 的袋子，通常配 12–18 μm 膜，同樣的膠系在這兩個參數下差異很小，數字可以橫向比較。",
        "en": "China's national standard for dry-laminated packaging film, GB/T 10004-2008, caps total residual solvent at 5 mg/m² and requires benzene-class solvents to be below detection; the test is headspace gas chromatography on a sample taken from the finished roll. Apparel bags are not food packaging, so the limit is not mandatory for them, which is exactly what makes it a good voluntary spec: a published, repeatable number a converter cannot argue with. On a bag with 100–157 g/m² paper and a 12–18 μm film, the same adhesive system behaves consistently at those two parameters, so the figures compare across suppliers.",
        "fr": "En Chine, la norme GB/T 10004-2008 sur les complexes secs pour emballage plafonne les solvants résiduels totaux à 5 mg/m² et exige que les solvants benzéniques soient sous le seuil de détection ; la méthode est la chromatographie en phase gazeuse par espace de tête sur un prélèvement du rouleau fini. Les sacs d'habillement ne sont pas des emballages alimentaires : la limite n'y est pas obligatoire, et c'est justement pourquoi elle fait une bonne spécification volontaire — un chiffre publié, reproductible, que le transformateur ne peut pas contester. Sur un sac de 100–157 g/m² avec un film de 12–18 μm, un même système de colle se comporte de façon cohérente, ce qui rend les valeurs comparables entre fournisseurs.",
        "es": "La norma china GB/T 10004-2008 para laminados secos de envase limita el disolvente residual total a 5 mg/m² y exige que los disolventes bencénicos queden por debajo del límite de detección; el método es cromatografía de gases con espacio de cabeza sobre una muestra del rollo acabado. Las bolsas de prendas no son envase alimentario, así que el límite no es obligatorio para ellas: justo por eso sirve como especificación voluntaria, una cifra publicada y reproducible que el transformador no puede discutir. En una bolsa de 100–157 g/m² con película de 12–18 μm, un mismo sistema de adhesivo se comporta de forma coherente, lo que hace comparables los valores entre proveedores.",
        "ja": "中国のドライラミネート包装フィルムの国家規格 GB/T 10004-2008 は、残留溶剤の総量を 5 mg/m² 以下に制限し、ベンゼン系溶剤は不検出としています。試験方法は完成ロールから採取した試料のヘッドスペースガスクロマトグラフィーです。衣料用袋は食品包装ではないため、この上限は義務ではありません。だからこそ自主規格として有効で、公開され再現可能な数値は加工工場側が反論できません。坪量 100〜157 g/m² の紙に 12〜18 μm のフィルムを貼る構成なら、同じ接着系の挙動は安定し、サプライヤー間で数値を比較できます。",
        "ko": "중국 드라이 라미네이트 포장 필름 국가규격 GB/T 10004-2008은 잔류용제 총량을 5 mg/m² 이하로 제한하고 벤젠계 용제는 불검출로 요구합니다. 시험법은 완성 롤에서 채취한 시료의 헤드스페이스 가스크로마토그래피입니다. 의류용 백은 식품 포장이 아니어서 이 한도가 강제는 아닙니다. 바로 그 점이 자율 규격으로 적합한 이유입니다. 공개되고 재현 가능한 수치는 가공 공장이 반박하기 어렵습니다. 평량 100~157 g/m² 종이에 12~18 μm 필름을 붙이는 구성이라면 같은 접착계의 거동이 일정해 공급사 간 수치 비교가 가능합니다.",
    }),
    ("ul", [
        {"zh": "驗收條款寫「殘留溶劑總量 ≤ 5 mg/m²，苯類不得檢出，依 GB/T 10004-2008 頂空 GC 法」，並註明取樣自成品卷。",
         "en": "Write the acceptance line as total residual solvent not above 5 mg/m² with benzene-class solvents non-detectable, tested by headspace GC per GB/T 10004-2008, sampled from the finished roll.",
         "fr": "Rédiger la clause ainsi : solvants résiduels totaux inférieurs ou égaux à 5 mg/m², solvants benzéniques non détectables, méthode GC espace de tête selon GB/T 10004-2008, sur prélèvement du rouleau fini.",
         "es": "Redactar la cláusula así: disolvente residual total no superior a 5 mg/m², disolventes bencénicos no detectables, método GC de espacio de cabeza según GB/T 10004-2008, sobre muestra del rollo acabado.",
         "ja": "受入条項は「残留溶剤総量 5 mg/m² 以下、ベンゼン系不検出、GB/T 10004-2008 のヘッドスペース GC 法、完成ロールから採取」と明記します。",
         "ko": "검수 조항은 '잔류용제 총량 5 mg/m² 이하, 벤젠계 불검출, GB/T 10004-2008 헤드스페이스 GC법, 완성 롤에서 채취'로 명시합니다."},
        {"zh": "測試對象是成品卷，不是膠桶。膠的檢驗報告漂亮，不代表複合後的膜沒問題。",
         "en": "Test the finished roll, not the adhesive drum. A clean adhesive certificate does not mean the laminated film is clean.",
         "fr": "Tester le rouleau fini, pas le seau de colle. Un certificat de colle propre ne garantit pas un complexe propre.",
         "es": "Ensayar el rollo acabado, no el cubo de adhesivo. Un certificado limpio del adhesivo no garantiza el laminado.",
         "ja": "試験対象は完成ロールであり、接着剤の缶ではありません。接着剤の証明書がきれいでも、複合後のフィルムが安全とは限りません。",
         "ko": "시험 대상은 완성 롤이며 접착제 통이 아닙니다. 접착제 성적서가 깨끗해도 복합 필름이 안전하다는 뜻은 아닙니다."},
        {"zh": "再加一道氣味關：三人在 23 °C ± 2 的密閉袋中聞 24 小時，任一人判定明顯溶劑味即退。",
         "en": "Add an odour gate: three people assess the bag after 24 hours sealed at 23 °C ± 2, and any clear solvent note fails the lot.",
         "fr": "Ajouter un seuil olfactif : trois personnes évaluent le sac après 24 h en sachet fermé à 23 °C ± 2 ; une note de solvant nette suffit à refuser le lot.",
         "es": "Añadir un criterio de olor: tres personas evalúan la bolsa tras 24 h en bolsa cerrada a 23 °C ± 2; una nota clara de disolvente rechaza el lote.",
         "ja": "臭気の関門も追加します。23 °C ± 2 の密閉袋で 24 時間後に三人が確認し、明らかな溶剤臭があれば不合格です。",
         "ko": "냄새 관문도 추가합니다. 23 °C ± 2 밀봉 백에서 24시간 후 세 명이 확인해 뚜렷한 용제 냄새가 있으면 불합격입니다."},
    ]),
    ("h2", {
        "zh": "3. 可回收性：碎漿機裡實際發生的事",
        "en": "3. Recyclability: what actually happens in the pulper",
        "fr": "3. Recyclabilité : ce qui se passe réellement au pulpeur",
        "es": "3. Reciclabilidad: lo que pasa de verdad en el pulper",
        "ja": "3. 再資源化：パルプ化設備で実際に起きていること",
        "ko": "3. 재활용성: 펄퍼에서 실제로 일어나는 일",
    }),
    ("p", {
        "zh": "紙廠把袋子丟進水力碎漿機，纖維散開、膜與膠被篩出成為廢棄物。真正要看兩件事：膜能不能在篩選段被分離，膠會不會重新分散或形成黏性團塊（stickies）黏在網上。產業上有兩份公開文件可以直接引用——4evergreen 的《Fibre-Based Packaging Recyclability Guidelines》給的是設計判準，Cepi 的可回收性測試方法（如 PTS-RH 021 系列）給的是實驗室判定。歐洲 PPWR (EU) 2025/40 第 6 條把可回收性變成 2030 年起生效的設計要求，紙塑複合結構因此從「可以商量」變成「要能拿文件說明」。",
        "en": "The mill drops the bag into a hydrapulper; the fibre disperses and the film and adhesive are screened out as rejects. Two things decide the outcome: whether the film can be separated on the screening stage, and whether the adhesive re-disperses or turns into stickies that foul the wire. Two public documents are worth citing directly: the 4evergreen Fibre-Based Packaging Recyclability Guidelines, which give design criteria, and Cepi's recyclability test method (the PTS-RH 021 series), which gives a laboratory verdict. Article 6 of PPWR (EU) 2025/40 turns recyclability into a design requirement from 2030, which moves paper-plastic composites from negotiable to documented.",
        "fr": "L'usine jette le sac dans un pulpeur hydraulique ; la fibre se disperse, le film et la colle sont retenus par les tamis et deviennent des refus. Deux points décident du résultat : le film se sépare-t-il au criblage, et la colle se redisperse-t-elle ou forme-t-elle des stickies qui encrassent la toile. Deux documents publics sont citables : les lignes directrices de recyclabilité des emballages fibreux de 4evergreen, qui donnent des critères de conception, et la méthode d'essai de recyclabilité du Cepi (série PTS-RH 021), qui donne un verdict de laboratoire. L'article 6 du PPWR (UE) 2025/40 fait de la recyclabilité une exigence de conception à partir de 2030, ce qui transforme le complexe papier-plastique d'objet négociable en objet documenté.",
        "es": "La fábrica introduce la bolsa en un pulper hidráulico; la fibra se dispersa y la película y el adhesivo se criban como rechazo. Dos cosas deciden el resultado: si la película se separa en la etapa de cribado y si el adhesivo se redispersa o forma stickies que ensucian la tela. Hay dos documentos públicos citables: las directrices de reciclabilidad de envases fibrosos de 4evergreen, que dan criterios de diseño, y el método de ensayo de reciclabilidad de Cepi (serie PTS-RH 021), que da un veredicto de laboratorio. El artículo 6 del PPWR (UE) 2025/40 convierte la reciclabilidad en requisito de diseño desde 2030, lo que obliga a documentar el compuesto papel-plástico.",
        "ja": "工場は袋を水力パルパーに入れ、繊維が分散し、フィルムと接着剤はスクリーンで除かれ排棄物になります。結果を決めるのは二点です。フィルムがスクリーニング段で分離できるか、接着剤が再分散するか、ワイヤーを汚すスティッキーズになるか。公開文書は二つ引用できます。4evergreen の繊維系包装リサイクル指針は設計基準を、Cepi のリサイクル性試験法（PTS-RH 021 シリーズ）は実験室判定を与えます。PPWR (EU) 2025/40 第 6 条は 2030 年から再資源化を設計要件とするため、紙とプラスチックの複合構成は「相談事項」から「文書で説明する事項」に変わります。",
        "ko": "공장은 백을 수력 펄퍼에 넣고 섬유는 분산되며 필름과 접착제는 스크린에서 걸러져 폐기물이 됩니다. 결과를 결정하는 것은 두 가지입니다. 필름이 스크리닝 단계에서 분리되는지, 접착제가 재분산되는지 아니면 와이어를 오염시키는 스티키를 만드는지. 공개 문서 두 개를 인용할 수 있습니다. 4evergreen의 섬유계 포장 재활용 지침은 설계 기준을, Cepi의 재활용성 시험법(PTS-RH 021 계열)은 실험실 판정을 제공합니다. PPWR (EU) 2025/40 제6조는 2030년부터 재활용성을 설계 요건으로 만들기 때문에 종이·플라스틱 복합 구조는 '협의 사항'에서 '문서로 설명할 사항'이 됩니다.",
    }),
    ("callout", {
        "zh": "誠實的結論是：覆膜紙袋本質上是複合材料，回漿率天生低於未塗佈紙袋。若市場要求「紙類可回收」的表述，最穩的規格是低塗布量的水性分散塗層或乾脆不覆膜；若產品必須防水，就別用「可回收」這類籠統詞，改寫成「紙纖維可回收，膜需分離」這種帶條件的句子。",
        "en": "The honest answer is that a laminated bag is a composite, and its fibre yield is inherently below that of an uncoated bag. If the market needs a paper-recyclable statement, the safest spec is a low coat weight water-based dispersion coating, or no coating at all; if the product must be water resistant, drop the generic word recyclable and write the conditional sentence instead: fibre recyclable, film must be separated.",
        "fr": "La réponse honnête : un sac contrecollé est un composite et son rendement en fibres reste inférieur à celui d'un sac non couché. Si le marché exige une mention « recyclable papier », la spécification la plus sûre est un couchage aqueux à faible grammage, ou aucun couchage ; si le produit doit résister à l'eau, abandonner le mot générique recyclable et écrire la phrase conditionnelle : fibres recyclables, film à séparer.",
        "es": "La respuesta honesta: una bolsa laminada es un compuesto y su rendimiento en fibra es inferior al de una bolsa sin recubrimiento. Si el mercado exige una mención de papel reciclable, la especificación más segura es un recubrimiento acuoso de bajo gramaje, o ninguno; si el producto debe resistir el agua, hay que abandonar la palabra genérica reciclable y escribir la frase condicional: fibra reciclable, película a separar.",
        "ja": "正直な結論として、ラミネート袋は複合材であり、繊維回収率は未コート袋より本質的に低くなります。市場が「紙としてリサイクル可能」という表現を求めるなら、最も安全な仕様は低塗布量の水性分散コート、またはコートなしです。防水が必要なら「リサイクル可能」という包括語をやめ、「紙繊維は回収可能、フィルムは分離が必要」という条件付きの文に書き換えます。",
        "ko": "정직한 결론은 라미네이트 백이 복합재이며 섬유 회수율이 코팅 없는 백보다 본질적으로 낮다는 것입니다. 시장이 '종이 재활용 가능' 표현을 요구하면 가장 안전한 사양은 낮은 도포량의 수성 분산 코팅 또는 무코팅입니다. 방수가 필요하면 '재활용 가능'이라는 포괄어를 버리고 '섬유는 재활용 가능, 필름은 분리 필요'라는 조건문으로 씁니다.",
    }),
    ("h2", {
        "zh": "4. 水性 vs 無溶劑：能耗、車速與各自擅長的場景",
        "en": "4. Water-based vs solventless: energy, line speed and where each wins",
        "fr": "4. Aqueux ou sans solvant : énergie, vitesse et cas gagnants",
        "es": "4. Al agua o sin disolvente: energía, velocidad y dónde gana cada uno",
        "ja": "4. 水性と無溶剤：エネルギー、ライン速度、それぞれの勝ち筋",
        "ko": "4. 수성과 무용제: 에너지, 라인 속도, 각각의 강점",
    }),
    ("p", {
        "zh": "報價單上看不到的那一行是乾燥能耗。溶劑型產線要加熱乾燥，還要溶劑回收或蓄熱焚化（RTO）；水性要蒸發水，水的汽化潛熱高，乾燥能耗大、車速降；無溶劑沒有乾燥隧道，每千個袋的能耗最低，代價是雙組份膠有適用期（通常 30–60 分鐘）與更嚴的塗布公差，且需熟化——40 °C 下 24–48 小時，或常溫 3–7 天——才能分切。成本只給因素不給數字：膠的單價、塗布量、車速、能耗、熟化佔用空間、最小起訂量與換膠清洗時間。一般規律是起訂量越大、袋型越簡單，無溶劑越划算；小批量、多花色，水性更容易排產。",
        "en": "The line missing from the quotation is drying energy. A solvent-based line needs heated drying plus solvent recovery or a thermal oxidizer; a water-based line has to evaporate water, whose latent heat is high, so drying energy rises and line speed falls; a solventless line has no drying tunnel at all and therefore the lowest energy per thousand bags, at the price of a two-component adhesive with a pot life of typically 30–60 minutes, tighter coating tolerances, and a curing period — 24–48 hours at 40 °C, or 3–7 days at room temperature — before slitting. On cost, only the factors: adhesive unit price, coat weight, line speed, energy, curing space, minimum order and wash-up time between adhesives. The usual pattern is that larger runs and simpler bag shapes favour solventless, while small runs with many print variants schedule more easily on water-based.",
        "fr": "La ligne absente du devis, c'est l'énergie de séchage. Une ligne solvant exige un séchage chaud plus récupération de solvant ou oxydateur thermique ; une ligne aqueuse doit évaporer de l'eau, dont la chaleur latente est élevée, d'où une consommation et une vitesse dégradées ; une ligne sans solvant n'a pas de tunnel et affiche donc la plus faible énergie par millier de sacs, au prix d'une colle bicomposant à pot life de 30–60 minutes, de tolérances de couchage plus serrées et d'un mûrissement de 24–48 h à 40 °C, ou 3–7 jours à température ambiante, avant refente. Sur le coût, seulement les facteurs : prix de la colle, grammage, vitesse, énergie, surface de mûrissement, minimum de commande et temps de nettoyage entre colles. La tendance : les grandes séries et les formes simples favorisent le sans solvant ; les petites séries à variantes multiples se planifient mieux en aqueux.",
        "es": "La línea que no aparece en la cotización es la energía de secado. Una línea con disolvente necesita secado caliente más recuperación o un oxidante térmico; una línea al agua debe evaporar agua, cuya calor latente es alto, así que sube el consumo y baja la velocidad; una línea sin disolvente no tiene túnel y logra la menor energía por millar de bolsas, a cambio de un adhesivo bicomponente con vida útil de 30–60 minutos, tolerancias de aplicación más estrechas y un curado de 24–48 h a 40 °C, o 3–7 días a temperatura ambiente, antes de cortar. En coste, solo los factores: precio del adhesivo, gramaje, velocidad, energía, espacio de curado, pedido mínimo y tiempo de limpieza entre adhesivos. La pauta: series grandes y formas simples favorecen el sistema sin disolvente; series pequeñas con muchas variantes se programan mejor en agua.",
        "ja": "見積書に出てこない項目が乾燥エネルギーです。溶剤型は加熱乾燥に加えて溶剤回収または蓄熱式燃焼（RTO）が要ります。水性は水を蒸発させる必要があり、水の蒸発潜熱が大きいため乾燥エネルギーが増え、ライン速度が落ちます。無溶剤は乾燥トンネルがなく、千袋あたりのエネルギーは最小ですが、二液型接着剤の可使時間が通常 30〜60 分、塗布公差が厳しく、スリット前に 40 °C で 24〜48 時間、常温で 3〜7 日の熟成が必要です。コストは要因のみ挙げます。接着剤単価、塗布量、ライン速度、エネルギー、熟成スペース、最小ロット、接着剤切替の洗浄時間。一般に大口・単純形状は無溶剤、小ロット多品種は水性が組みやすいです。",
        "ko": "견적서에 보이지 않는 항목이 건조 에너지입니다. 용제형 라인은 가열 건조에 용제 회수나 축열식 소각(RTO)이 필요합니다. 수성은 물을 증발시켜야 하고 물의 기화 잠열이 커서 건조 에너지가 늘고 라인 속도가 떨어집니다. 무용제는 건조 터널이 없어 1,000장당 에너지가 가장 낮지만, 2액형 접착제의 사용 가능 시간이 보통 30~60분이고 도포 공차가 더 엄격하며, 슬리팅 전에 40 °C에서 24~48시간, 상온에서 3~7일 숙성이 필요합니다. 원가는 요인만 제시합니다. 접착제 단가, 도포량, 라인 속도, 에너지, 숙성 공간, 최소 주문량, 접착제 교체 세척 시간. 대체로 대량·단순 형태는 무용제, 소량 다품종은 수성이 배치하기 쉽습니다.",
    }),
    ("h2", {
        "zh": "5. 同一只袋子，不同市場要交代什麼",
        "en": "5. The same bag, and what each market wants explained",
        "fr": "5. Le même sac, et ce que chaque marché veut voir justifié",
        "es": "5. La misma bolsa y lo que cada mercado quiere ver justificado",
        "ja": "5. 同じ袋でも、市場ごとに説明を求められること",
        "ko": "5. 같은 백이라도 시장마다 설명을 요구하는 것",
    }),
    ("p", {
        "zh": "在中國，買家通常要三份東西：包裝減量與過度包裝的內部審核（袋體、貼紙、吊牌逐部件列重量，以公克計）、依 GB/T 10004-2008 出具的殘留溶劑檢測報告，以及一份可回收性說明。紙張以 g/m²、膜以 μm（常見 12–18 μm）表達，換算重量時要含膠層塗布量；《固體廢物污染環境防治法》與雙碳政策下，品牌方也開始要求供應商說明包裝減量措施。",
        "en": "An EU buyer usually wants three things: per-component weights for the packaging EPR declaration, with the bag body, the sticker and the hang tag listed separately; the French Triman mark and sorting guidance; and a recyclability design statement under PPWR. Declared weight is in grams, paper is expressed in g/m² and film in μm, and the conversion has to include the adhesive coat weight.",
        "fr": "En France, trois pièces reviennent systématiquement : les poids par composant pour la filière REP (loi AGEC n° 2020-105), la marque Triman avec la consigne de tri, et une note de conception au titre du Règlement (UE) 2025/40. Le poids déclaré s'exprime en grammes — le papier en g/m², le film en μm, avec le grammage de colle intégré — et les prix se lisent en 1 000,00 pour mille sacs. Le Code de la consommation impose par ailleurs que toute allégation de recyclabilité soit vérifiable, ce qui suppose de nommer la filière.",
        "es": "En España hay tres piezas que se piden siempre: los pesos por componente para el SCRAP de envases según el Real Decreto 1055/2022, la declaración del Impuesto especial sobre los envases de plástico no reutilizables cuando la bolsa lleva film plástico, y una nota de diseño conforme al Reglamento (UE) 2025/40. El peso se declara en gramos —papel en g/m², película en μm, con el gramaje de adhesivo incluido— y la Ley 7/2022 añade el etiquetado y la información obligatoria sobre el envase. Sin esos datos, la declaración se presenta mal y se corrige con recargo.",
        "ja": "日本では、容器包装リサイクル法に基づく分別収集・再商品化の対象かどうか、プラスチック資源循環法の該当性、そして景品表示法上の表示義務の三点が実務の論点になります。坪量は g/m²、フィルムは μm（12〜18 μm が一般的）で示し、重量換算には接着剤の塗布量を含めます。「環境に配慮」と書く場合は優良誤認を避けるため、根拠となる試験報告の有無を先に確認します。",
        "ko": "한국에서는 자원의 절약과 재활용촉진에 관한 법률에 따른 생산자책임재활용(EPR) 분담금, 환경부의 포장재 재질·구조 개선 기준, 그리고 표시광고법상 표시 의무가 실무 쟁점입니다. 평량은 g/m², 필름은 μm(보통 12~18 μm)로 표기하고 중량 환산에는 접착제 도포량을 포함합니다. '친환경' 문구를 넣으려면 표시 의무상 근거 자료를 먼저 확보해야 합니다.",
    }),
    ("h2", {
        "zh": "6. 採購單上該寫的六行",
        "en": "6. Six lines to put on the purchase order",
        "fr": "6. Six lignes à inscrire au bon de commande",
        "es": "6. Seis líneas para el pedido",
        "ja": "6. 発注書に書く六行",
        "ko": "6. 발주서에 적을 여섯 줄",
    }),
    ("ul", [
        {"zh": "膠系與品牌：溶劑型、水性、無溶劑，寫明是哪一種，不接受「同類替代」。",
         "en": "Adhesive system and brand: solvent-based, water-based or solventless, named, with no equivalent substitution.",
         "fr": "Système et marque de colle : solvant, aqueux ou sans solvant, nommés, sans substitution équivalente.",
         "es": "Sistema y marca de adhesivo: con disolvente, al agua o sin disolvente, nombrados y sin sustitución equivalente.",
         "ja": "接着系と銘柄：溶剤型・水性・無溶剤のいずれかを明記し、同等品への変更は不可とします。",
         "ko": "접착계와 브랜드: 용제형·수성·무용제 중 무엇인지 명시하고 동등품 대체는 불가로 합니다."},
        {"zh": "紙張克重與膜厚：例如 120 g/m² 牛皮紙 + 15 μm BOPP，兩者都影響回漿判定。",
         "en": "Paper grammage and film gauge: for example 120 g/m² kraft with 15 μm BOPP, both of which affect the repulpability verdict.",
         "fr": "Grammage du papier et épaisseur du film : par exemple kraft 120 g/m² avec BOPP 15 μm, deux paramètres qui pèsent sur la repulpabilité.",
         "es": "Gramaje del papel y espesor de película: por ejemplo kraft de 120 g/m² con BOPP de 15 μm, ambos afectan al veredicto de repulpabilidad.",
         "ja": "紙の坪量とフィルム厚：例としてクラフト 120 g/m² に BOPP 15 μm。どちらもパルプ化判定に影響します。",
         "ko": "종이 평량과 필름 두께: 예를 들어 크라프트 120 g/m²에 BOPP 15 μm. 둘 다 재펄프화 판정에 영향을 줍니다."},
        {"zh": "殘留溶劑指標與測試方法，含取樣位置與抽樣比例。",
         "en": "The residual solvent limit and test method, including sampling point and sampling ratio.",
         "fr": "La limite de solvants résiduels et la méthode d'essai, avec point et taux de prélèvement.",
         "es": "El límite de disolvente residual y el método de ensayo, con punto y proporción de muestreo.",
         "ja": "残留溶剤の基準値と試験方法、採取位置と抜取比率まで記載します。",
         "ko": "잔류용제 기준과 시험법, 채취 위치와 샘플링 비율까지 기재합니다."},
        {"zh": "氣味驗收方式與判定人數，避免到貨後各說各話。",
         "en": "The odour acceptance method and the number of assessors, so the argument does not start at goods-in.",
         "fr": "La méthode d'acceptation olfactive et le nombre d'évaluateurs, pour éviter le débat à la réception.",
         "es": "El método de aceptación de olor y el número de evaluadores, para no discutir en la recepción.",
         "ja": "臭気の受入方法と判定人数を決め、入荷後の水掛け論を避けます。",
         "ko": "냄새 검수 방법과 판정 인원을 정해 입고 후 공방을 피합니다."},
        {"zh": "熟化與分切時間，無溶劑膠沒熟化就分切，複合強度會不穩。",
         "en": "Curing and slitting timing; slitting solventless laminate before cure leaves bond strength unstable.",
         "fr": "Mûrissement et refente : refendre un sans-solvant non mûri laisse une force de collage instable.",
         "es": "Curado y corte: cortar un laminado sin disolvente sin curar deja la adherencia inestable.",
         "ja": "熟成とスリットの時期。無溶剤は熟成前にスリットすると接着強度が不安定になります。",
         "ko": "숙성과 슬리팅 시점. 무용제는 숙성 전 슬리팅하면 접착 강도가 불안정해집니다."},
        {"zh": "可回收性文件由誰出：供應商出檢測報告，還是買家自行送 4evergreen / Cepi 方法測試，先講清楚。",
         "en": "Who supplies the recyclability document: the converter's test report, or the buyer sending samples to a 4evergreen or Cepi method test. Decide before the order.",
         "fr": "Qui fournit le document de recyclabilité : rapport du transformateur, ou échantillons envoyés par l'acheteur selon la méthode 4evergreen ou Cepi. À trancher avant commande.",
         "es": "Quién aporta el documento de reciclabilidad: informe del transformador, o muestras enviadas por el comprador según método 4evergreen o Cepi. Decidirlo antes del pedido.",
         "ja": "再資源化の文書を誰が出すか。加工工場の試験報告か、バイヤーが 4evergreen／Cepi 法で外部試験に出すか。発注前に決めます。",
         "ko": "재활용성 문서를 누가 제공하는지: 가공 공장 성적서인지, 바이어가 4evergreen·Cepi 방법으로 외부 시험을 의뢰하는지. 발주 전에 정합니다."},
    ]),
    ("callout", {
        "zh": "最容易被忽略的一條：同一張採購單上，膠系與油墨要一起談。油墨負載過高時，即使膠選對了，袋子照樣在碎漿機裡成不了紙漿；反過來，膠很乾淨但油墨面積過大，也一樣。",
        "en": "The item most often missed: adhesive and ink have to be decided on the same purchase order. A high ink load keeps the bag out of the pulp even with the right adhesive, and a clean adhesive with full-coverage ink lands in the same place.",
        "fr": "Le point le plus souvent oublié : colle et encre se décident sur le même bon de commande. Une charge d'encre élevée bloque le sac au pulpeur même avec la bonne colle, et une colle propre avec une encre pleine surface aboutit au même résultat.",
        "es": "El punto que más se olvida: adhesivo y tinta se deciden en el mismo pedido. Una carga alta de tinta deja la bolsa fuera de la pasta aun con el adhesivo correcto, y un adhesivo limpio con tinta a toda superficie acaba igual.",
        "ja": "最も見落とされる点は、接着剤とインキを同じ発注書で決めることです。インキ量が多ければ正しい接着剤でもパルプになりにくく、逆に接着剤がきれいでもベタ刷りなら同じ結果になります。",
        "ko": "가장 자주 놓치는 항목은 접착제와 잉크를 같은 발주서에서 결정해야 한다는 점입니다. 잉크 피복량이 많으면 올바른 접착제라도 펄프가 되기 어렵고, 접착제가 깨끗해도 베타 인쇄면 결과는 같습니다.",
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
        {"zh": "<a href='paper-bag-lamination-finishing.html'>紙袋覆膜與表面處理：五種工藝怎麼取捨</a>",
         "en": "<a href='paper-bag-lamination-finishing.html'>Paper bag lamination and finishing: five processes compared</a>",
         "fr": "<a href='paper-bag-lamination-finishing.html'>Contrecollage et finitions du sac papier : cinq procédés</a>",
         "es": "<a href='paper-bag-lamination-finishing.html'>Laminado y acabados de la bolsa de papel: cinco procesos</a>",
         "ja": "<a href='paper-bag-lamination-finishing.html'>紙袋のラミネートと表面加工：五つの工法の比較</a>",
         "ko": "<a href='paper-bag-lamination-finishing.html'>종이백 라미네이팅과 표면가공: 다섯 공정 비교</a>"},
        {"zh": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>PE 淋膜與水性塗佈紙袋：防水與回收的取捨</a>",
         "en": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>PE-coated vs water-based coated paper bags</a>",
         "fr": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>Sacs papier PE ou couchage aqueux</a>",
         "es": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>Bolsas de papel con PE o recubrimiento acuoso</a>",
         "ja": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>PE ラミネートと水性コート紙袋</a>",
         "ko": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>PE 코팅과 수성 코팅 종이백</a>"},
        {"zh": "<a href='paper-bag-window-guide.html'>紙袋開窗：紙塑複合件的回收說明怎麼寫</a>",
         "en": "<a href='paper-bag-window-guide.html'>Paper bag windows: writing the recycling note for a composite</a>",
         "fr": "<a href='paper-bag-window-guide.html'>Fenêtre de sac papier : décrire le recyclage d'un composite</a>",
         "es": "<a href='paper-bag-window-guide.html'>Ventana de bolsa de papel: describir el reciclaje de un compuesto</a>",
         "ja": "<a href='paper-bag-window-guide.html'>紙袋の窓：複合材のリサイクル表示の書き方</a>",
         "ko": "<a href='paper-bag-window-guide.html'>종이백 창: 복합재 재활용 표기 방법</a>"},
        {"zh": "<a href='eu-ppwr-packaging-compliance.html'>EU PPWR 包裝合規：時間表與落地清單</a>",
         "en": "<a href='eu-ppwr-packaging-compliance.html'>EU PPWR packaging compliance: timeline and checklist</a>",
         "fr": "<a href='eu-ppwr-packaging-compliance.html'>Conformité PPWR : calendrier et liste de contrôle</a>",
         "es": "<a href='eu-ppwr-packaging-compliance.html'>Conformidad con el PPWR: calendario y lista</a>",
         "ja": "<a href='eu-ppwr-packaging-compliance.html'>EU PPWR 対応：スケジュールと確認項目</a>",
         "ko": "<a href='eu-ppwr-packaging-compliance.html'>EU PPWR 대응: 일정과 점검 목록</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把您現在用的紙袋規格（紙張克重、膜厚、膠系、印刷面積）發給我們，我們回一份對照：這個組合在碎漿機裡的表現、需要補哪些文件、以及換膠或換塗層會影響多少成本。",
            "en": "Send us the spec you are running now — paper grammage, film gauge, adhesive system, print coverage — and we return a comparison: how that combination performs in the pulper, which documents need to exist, and what changing the adhesive or coating does to cost.",
            "fr": "Envoyez-nous votre spécification actuelle — grammage, épaisseur de film, système de colle, couverture d'encre — et nous renvoyons un comparatif : comportement au pulpeur, documents à produire, et effet d'un changement de colle ou de couchage sur le coût.",
            "es": "Envíenos la especificación que usa hoy —gramaje del papel, espesor de película, sistema de adhesivo, cobertura de tinta— y devolvemos una comparativa: comportamiento en el pulper, documentos necesarios y efecto del cambio de adhesivo o recubrimiento en el coste.",
            "ja": "現在お使いの紙袋仕様（坪量、フィルム厚、接着系、印刷面積）をお送りください。パルプ化での挙動、必要な文書、接着剤やコートの変更がコストに与える影響を対照表で返します。",
            "ko": "현재 사용하는 종이백 사양(평량, 필름 두께, 접착계, 인쇄 면적)을 보내주시면 펄퍼에서의 거동, 필요한 문서, 접착제나 코팅 변경이 원가에 미치는 영향을 대조표로 회신합니다.",
        },
        "btn": {"zh": "索取覆膜對照表", "en": "Request the lamination matrix", "fr": "Demander le comparatif",
                "es": "Pedir la comparativa", "ja": "ラミネート対照表を依頼", "ko": "라미네이트 대조표 요청"},
    }),
]

body1 = render(BODY1)
body1 = '  <section class="article-body">\n    <div class="container">\n\n' + body1 + "\n\n    </div>\n  </section>"

build_page("laminated-paper-bag-adhesive-recyclability", T1, D1, CAT1, H1_1, M, body1,
           "blog/laminated-paper-bag-adhesive-recyclability.html")

print("EN desc1:", len(D1["en"]), "| zh desc:", len(D1["zh"]))
