# -*- coding: utf-8 -*-
"""2026-12-02 14:00 每日 FAQ（环保×辅料）第二篇：
② 衣架的循环账：再生 PP / FSC 木 / 纸浆模塑与回收趟数（循环与减量）
slug=sustainable-garment-hanger-material-guide
英文主稿 → zh/fr/es/ja/ko 从英文翻译。de/pt 已下线，不生成。
"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
TEMPLATE = "blog/cbam-metal-trims-carbon-data.html"
OLD_TITLE_ZH = "CBAM 與金屬輔料：鋼製鈕扣、鉚釘與氣眼的碳數據怎麼給"
OLD_SLUG = "cbam-metal-trims-carbon-data"

M = {
    "zh": "泰閣包裝 · 更新於 2026年12月2日",
    "en": "By TAGE Packaging · Updated December 2, 2026",
    "fr": "Par TAGE Packaging · Mis à jour le 2 décembre 2026",
    "es": "Por TAGE Packaging · Actualizado el 2 de diciembre de 2026",
    "ja": "泰閣包装 · 2026年12月2日更新",
    "ko": "TAGE 패키징 · 2026년 12월 2일 업데이트",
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


# ══════════════════════ 文章二：衣架的循环账 ══════════════════════
T2 = {
    "zh": "永續衣架怎麼選：再生 PP、FSC 木與回收趟數｜TAGE",
    "en": "Custom Sustainable Garment Hangers: Recycled PP vs FSC Wood | TAGE",
    "fr": "Cintres durables sur mesure : PP recyclé ou bois FSC | TAGE",
    "es": "Perchas sostenibles a medida: PP reciclado o madera FSC | TAGE",
    "ja": "サステナブルハンガー：再生 PP と FSC 木材の選び方｜TAGE",
    "ko": "지속가능 옷걸이: 재생 PP와 FSC 목재 선택 | TAGE",
}
D2 = {
    "zh": "衣架為什麼最難做環保聲稱：材質結構、再生 PP 與 FSC 木的取捨、ISO 2233 承重測試、回收趟數的損益平衡，以及包裝 EPR 為什麼管不到它。",
    "en": "Custom garment hangers compared: recycled PP, FSC wood and molded pulp, load testing to ISO 2233, take-back break-even and where packaging EPR stops.",
    "fr": "Cintres sur mesure : PP recyclé, bois FSC et pâte moulée, essai de charge ISO 2233, seuil de rentabilité de la reprise et limites de la REP emballages.",
    "es": "Perchas a medida: PP reciclado, madera FSC y pulpa moldeada, ensayo de carga ISO 2233, equilibrio de la recogida y límites de la RAP de envases.",
    "ja": "オーダーハンガーの比較：再生 PP・FSC 木材・パルプモールド、ISO 2233 の荷重試験、回収の損益分岐、包装 EPR が及ばない範囲を整理します。",
    "ko": "맞춤 옷걸이 비교: 재생 PP·FSC 목재·펄프 몰드, ISO 2233 하중 시험, 회수 손익분기, 포장 EPR이 미치지 않는 범위를 정리합니다.",
}
CAT2 = {
    "zh": "循環與減量", "en": "Circularity and Reduction", "fr": "Circularité et réduction",
    "es": "Circularidad y reducción", "ja": "循環と削減", "ko": "순환과 감축",
}
H1_2 = {
    "zh": "沒人回收的衣架：材質、承重與回收趟數",
    "en": "The Hanger Nobody Collects: Material, Load Test and Take-Back Math",
    "fr": "Le cintre que personne ne collecte : matière, charge et nombre de rotations",
    "es": "La percha que nadie recoge: material, carga y número de rotaciones",
    "ja": "誰も回収しないハンガー：素材、荷重、回収回数",
    "ko": "아무도 회수하지 않는 옷걸이: 소재, 하중, 회수 횟수",
}

BODY2 = [
    ("p", {
        "zh": "一件成衣出廠時通常掛在衣架上交到門店，成交後衣架多半留在店裡，或被顧客順手帶回家——這是輔料裡最容易被「留下」的一件。於是它同時是品牌物件、廢棄物與一項常被忽視的採購成本。永續衣架的討論常常從材質開始，但真正的分水嶺在三個問題：這支衣架最後進哪個垃圾桶、它能不能被回收系統識別、以及它在門店與顧客之間循環幾次才划算。",
        "en": "A finished garment usually leaves the factory on a hanger, reaches the store on it, and then the hanger is either kept by the retailer or carried home by the customer. Of all the trims, it is the one most likely to be kept, which makes it a brand object, a waste item and a purchasing line at the same time. Sustainability discussions usually start with material, but three questions decide the outcome: which bin the hanger ends up in, whether the sorting system can identify it, and how many trips it makes between store and customer before reuse pays off.",
        "fr": "Un vêtement fini quitte l'usine sur un cintre, arrive en magasin sur ce cintre, puis le cintre reste au point de vente ou part chez le client. C'est l'accessoire le plus souvent conservé : à la fois objet de marque, déchet et poste d'achat négligé. Le débat sur le cintre durable commence par la matière, mais trois questions décident du résultat : dans quelle poubelle il finit, si le centre de tri peut l'identifier, et combien de rotations entre magasin et client il faut pour que la réutilisation soit rentable.",
        "es": "Una prenda terminada sale de fábrica en una percha, llega a la tienda en ella y luego la percha se queda en el comercio o se la lleva el cliente. Es el complemento que más se conserva: a la vez objeto de marca, residuo y línea de compra desatendida. El debate sobre la percha sostenible empieza por el material, pero tres preguntas deciden el resultado: en qué contenedor acaba, si la planta de selección puede identificarla y cuántos viajes entre tienda y cliente hacen falta para que la reutilización sea rentable.",
        "ja": "完成した衣料は通常ハンガーに掛けたまま工場を出て、店頭に届き、その後ハンガーは店に残るか客の手に渡ります。副資材の中で最も「持ち去られる」品であり、ブランドの物体であり、廃棄物であり、見過ごされがちな調達費目でもあります。サステナブルハンガーの議論は素材から始まりがちですが、結果を決めるのは三つの問いです。どのごみ箱に入るのか、選別システムが識別できるのか、店と客の間を何回往復すれば再使用が採算に合うのか。",
        "ko": "완성된 의류는 보통 옷걸이에 걸린 채 공장을 나와 매장에 도착하고, 그 뒤 옷걸이는 매장에 남거나 고객이 집으로 가져갑니다. 부자재 중 가장 '가져가는' 품목이며, 브랜드 오브제이자 폐기물이고, 흔히 놓치는 구매 항목입니다. 지속가능 옷걸이 논의는 대개 소재에서 시작하지만 결과를 결정하는 것은 세 가지 질문입니다. 어느 쓰레기통으로 가는지, 선별 시스템이 식별할 수 있는지, 매장과 고객 사이를 몇 번 왕복해야 재사용이 이익이 되는지.",
    }),
    ("h2", {
        "zh": "一、為什麼衣架最難做環保聲稱",
        "en": "1. Why the hanger is the hardest trim to claim",
        "fr": "1. Pourquoi le cintre est l'accessoire le plus difficile à revendiquer",
        "es": "1. Por qué la percha es el complemento más difícil de alegar",
        "ja": "1. ハンガーが最も表示しにくい副資材である理由",
        "ko": "1. 옷걸이가 가장 주장하기 어려운 부자재인 이유",
    }),
    ("p", {
        "zh": "三件事讓它難：一是複合結構——塑膠本體加金屬掛鉤、再加夾片或泡棉，任何一個零件都能把「單一材質」的聲稱打掉；二是它在多數市場不算包裝，所以你的膠袋要繳包裝生產者責任費，衣架卻不在同一個 EPR 清單裡，很多人以為它被管著、其實沒有；三是它留在零售端，品牌對它的去向沒有控制權。"
              "所以在寫「可回收衣架」之前，先問一句：門店所在的市政系統收不收它？收不了，可回收就只是材料屬性，不是廢棄物屬性。",
        "en": "Three things make it hard. First, it is a composite: a plastic body, a metal hook, sometimes a clip or foam pad, and any one of those parts defeats a mono-material claim. Second, in most markets a hanger is not packaging, so while your poly bag attracts a packaging producer-responsibility fee, the hanger sits outside the same EPR list; many brands assume it is covered when it is not. Third, it stays at retail, so the brand has no control over where it goes. Before printing recyclable hanger, ask one question: does the municipal system where the store sits actually accept it? If not, recyclable is a material property, not an end-of-life fact.",
        "fr": "Trois points compliquent la chose. D'abord c'est un composite : corps plastique, crochet métallique, parfois pince ou mousse, et un seul de ces éléments suffit à ruiner une allégation monomatériau. Ensuite, dans la plupart des marchés, un cintre n'est pas un emballage : votre sachet supporte une contribution REP emballages, le cintre non ; beaucoup de marques le croient couvert alors qu'il ne l'est pas. Enfin il reste en magasin, donc la marque ne maîtrise pas sa destination. Avant d'imprimer cintre recyclable, posez une question : la collecte municipale du lieu du magasin l'accepte-t-elle réellement ? Sinon, recyclable décrit une matière, pas une fin de vie.",
        "es": "Tres cosas lo complican. Primero es un compuesto: cuerpo plástico, gancho metálico y a veces pinza o espuma, y cualquiera de esas piezas anula una alegación monomaterial. Segundo, en la mayoría de mercados una percha no es envase: su bolsa paga la responsabilidad ampliada del productor de envases y la percha queda fuera de esa lista; muchas marcas creen que está cubierta y no lo está. Tercero, se queda en el comercio, así que la marca no controla su destino. Antes de imprimir percha reciclable, haga una pregunta: ¿la recogida municipal del lugar donde está la tienda la acepta de verdad? Si no, reciclable describe un material, no un fin de vida.",
        "ja": "難しい理由は三つあります。第一に複合構造です。プラスチック本体に金属フック、さらにクリップや発泡パッドが付き、どれか一つで単一素材の主張が崩れます。第二に、多くの市場でハンガーは包装ではありません。ポリ袋は包装の生産者責任がかかりますが、ハンガーは同じ EPR の対象外です。対象だと思い込んでいるブランドが多いのです。第三に店頭に残るため、ブランドは行き先を管理できません。「リサイクル可能ハンガー」と印刷する前に一问ください。店舗所在地の自治体収集は実際に受け入れますか。受け入れなければ、リサイクル可能は素材の性質であって、廃棄段階の事実ではありません。",
        "ko": "어려운 이유는 세 가지입니다. 첫째 복합 구조입니다. 플라스틱 본체에 금속 고리, 때로 클립이나 폼 패드가 붙어 어느 하나만으로도 단일 소재 주장이 무너집니다. 둘째, 대부분 시장에서 옷걸이는 포장이 아닙니다. 비닐봉지는 포장 생산자 책임 분담금이 붙지만 옷걸이는 같은 EPR 목록 밖입니다. 대상이라고 믿는 브랜드가 많습니다. 셋째, 매장에 남기 때문에 브랜드가 행방을 통제하지 못합니다. '재활용 가능 옷걸이'를 인쇄하기 전에 한 가지를 물으십시오. 매장 소재지 지자체 수거가 실제로 받아줍니까? 받지 않으면 재활용 가능은 소재 특성일 뿐 폐기 단계의 사실이 아닙니다.",
    }),
    ("h2", {
        "zh": "二、四種主流材質，能拿出什麼、最後去哪",
        "en": "2. Four mainstream materials: what you can document, where they end up",
        "fr": "2. Quatre matières courantes : ce qui est documentable, où elles finissent",
        "es": "2. Cuatro materiales habituales: qué se documenta y dónde acaban",
        "ja": "2. 主要四素材：何を証明でき、どこへ行くか",
        "ko": "2. 주요 네 가지 소재: 무엇을 증명하고 어디로 가는가",
    }),
    ("table", (
        [
            {"zh": "材質", "en": "Material", "fr": "Matière", "es": "Material", "ja": "素材", "ko": "소재"},
            {"zh": "能拿出的文件", "en": "What you can document", "fr": "Ce qui est documentable", "es": "Qué se puede documentar", "ja": "証明できること", "ko": "증명할 수 있는 것"},
            {"zh": "實務上的去向", "en": "Where it actually ends up", "fr": "Où il finit en pratique", "es": "Dónde acaba en la práctica", "ja": "実際の行き先", "ko": "실제 행방"},
        ],
        [
            [{"zh": "透明 PS／壓克力", "en": "Clear PS or acrylic", "fr": "PS ou acrylique transparent", "es": "PS o acrílico transparente", "ja": "透明 PS・アクリル", "ko": "투명 PS·아크릴"},
             {"zh": "材質標示（ISO 11469），無再生含量憑證", "en": "Material marking to ISO 11469, no recycled-content proof", "fr": "Marquage ISO 11469, aucune preuve de contenu recyclé", "es": "Marcado ISO 11469, sin prueba de contenido reciclado", "ja": "ISO 11469 の材質表示、再生含有の証明なし", "ko": "ISO 11469 소재 표시, 재생 함량 증빙 없음"},
             {"zh": "易碎、混色，多數市政不收，進一般垃圾", "en": "Brittle and mixed colour; most schemes reject it, general waste", "fr": "Cassant et multicolore ; la plupart des filières le refusent", "es": "Frágil y multicolor; la mayoría de sistemas lo rechazan", "ja": "割れやすく混色、多くは自治体不収集で一般ごみ", "ko": "깨지기 쉽고 혼색이라 대부분 수거 거부, 일반 폐기물"}],
            [{"zh": "PP（含 30–100% 再生）", "en": "PP, including 30 to 100 percent recycled", "fr": "PP, dont 30 à 100 % recyclé", "es": "PP, incluido 30 a 100 % reciclado", "ja": "PP（再生 30〜100%）", "ko": "PP(재생 30~100% 포함)"},
             {"zh": "GRS／RCS 交易憑證 + ISO 11469 標示 >PP<", "en": "GRS or RCS transaction certificate plus ISO 11469 marking >PP<", "fr": "Certificat de transaction GRS ou RCS et marquage ISO 11469 >PP<", "es": "Certificado de transacción GRS o RCS y marcado ISO 11469 >PP<", "ja": "GRS／RCS 取引証明書と ISO 11469 の >PP< 表示", "ko": "GRS·RCS 거래 인증서와 ISO 11469 >PP< 표시"},
             {"zh": "若當地收硬塑膠則可回收；掛鉤要先拆", "en": "Recyclable where rigid plastics are collected; hook must be removed", "fr": "Recyclable si les plastiques rigides sont collectés ; crochet à retirer", "es": "Reciclable donde se recogen rígidos; hay que quitar el gancho", "ja": "硬質プラ収集があれば再生可、フックは分離が必要", "ko": "경질 플라스틱 수거 지역은 재활용 가능, 고리 분리 필요"}],
            [{"zh": "FSC 認證山毛櫸／松木", "en": "FSC-certified beech or pine", "fr": "Hêtre ou pin certifié FSC", "es": "Haya o pino certificado FSC", "ja": "FSC 認証のブナ・パイン", "ko": "FSC 인증 너도밤나무·소나무"},
             {"zh": "FSC 產銷監管鏈聲明（發票上的 claim code）", "en": "FSC chain-of-custody claim code on the invoice", "fr": "Code d'allégation FSC sur la facture", "es": "Código de alegación FSC en la factura", "ja": "請求書の FSC 表示コード", "ko": "인보이스의 FSC 주장 코드"},
             {"zh": "可堆肥或焚化回收能量；受潮變形要先處理", "en": "Compostable or energy recovery; moisture warping must be handled", "fr": "Compostable ou valorisation énergétique ; le gauchissement à l'humidité doit être géré", "es": "Compostable o valorización energética; la deformación por humedad hay que gestionarla", "ja": "堆肥化または熱回収。吸湿変形の対策が必要", "ko": "퇴비화 또는 에너지 회수, 흡습 변형 대책 필요"}],
            [{"zh": "紙漿模塑（含再生紙漿）", "en": "Molded pulp, including recycled fibre", "fr": "Pâte moulée, y compris fibres recyclées", "es": "Pulpa moldeada, incluidas fibras recicladas", "ja": "パルプモールド（再生パルプ含む）", "ko": "펄프 몰드(재생 펄프 포함)"},
             {"zh": "再生纖維比例聲明 + 無 PFAS 聲明", "en": "Recycled-fibre percentage declaration plus a PFAS-free statement", "fr": "Déclaration du taux de fibres recyclées et attestation sans PFAS", "es": "Declaración del porcentaje de fibra reciclada y declaración sin PFAS", "ja": "再生繊維比率の宣言と PFAS 不使用の証明", "ko": "재생 섬유 비율 선언과 PFAS 무첨가 확인"},
             {"zh": "紙類回收；潮濕與油污會降級", "en": "Paper recycling; moisture and oil reduce the grade", "fr": "Recyclage papier ; humidité et huile dégradent la qualité", "es": "Reciclaje de papel; humedad y aceite bajan la calidad", "ja": "紙リサイクル。湿気と油分で品質が下がる", "ko": "종이 재활용, 습기와 유분은 등급을 낮춤"}],
        ],
    )),
    ("h2", {
        "zh": "三、承重與耐久：衣架也要有測試口徑",
        "en": "3. Load and durability: a hanger needs a test spec too",
        "fr": "3. Charge et durabilité : un cintre aussi mérite un protocole",
        "es": "3. Carga y durabilidad: la percha también necesita protocolo",
        "ja": "3. 荷重と耐久：ハンガーにも試験仕様が必要",
        "ko": "3. 하중과 내구성: 옷걸이에도 시험 기준이 필요",
    }),
    ("p", {
        "zh": "衣架沒有國際統一的承重標準，所以更要自己寫清楚，否則客訴時雙方各說各話。我們的固定做法是：樣品先在 ISO 2233 條件（23 °C、50% 相對濕度）下調節 24 小時，再掛 3 倍成衣重量的靜載 24 小時，卸載後永久變形不超過 2 mm；可重複使用的款式加做 30 次裝卸循環，每次循環後檢查掛鉤與本體的接合。若衣架會在櫥窗受日照，補一項 ISO 4892-2 氙燈老化，看 200 小時後是否泛黃或脆化。這些數字寫進採購單，比寫「高強度」有用。",
        "en": "There is no single international load standard for hangers, which is exactly why the spec has to be written down; otherwise a complaint becomes one person's word against another's. Our fixed protocol: condition samples for 24 hours at 23 °C and 50 percent relative humidity per ISO 2233, hang a static load of three times the garment weight for 24 hours, and require permanent deformation of no more than 2 mm after unloading. For reusable formats add 30 load-and-unload cycles, checking the hook-to-body joint after each one. If the hanger sits in a sunlit window, add xenon-arc ageing to ISO 4892-2 and check for yellowing or embrittlement after 200 hours. These numbers belong in the purchase order; high strength does not.",
        "fr": "Il n'existe pas de norme internationale unique de charge pour les cintres : c'est précisément pourquoi le protocole doit être écrit, sinon une réclamation devient parole contre parole. Notre protocole : conditionner 24 h à 23 °C et 50 % d'humidité relative selon ISO 2233, suspendre une charge statique de trois fois le poids du vêtement pendant 24 h, et exiger une déformation permanente inférieure à 2 mm après déchargement. Pour les modèles réutilisables, ajouter 30 cycles de chargement, en contrôlant l'assemblage crochet-corps après chacun. Si le cintre reste en vitrine, ajouter un vieillissement xénon selon ISO 4892-2 et vérifier le jaunissement ou la fragilisation après 200 heures. Ces chiffres vont dans la commande ; « haute résistance » non.",
        "es": "No existe una norma internacional única de carga para perchas, y por eso el protocolo debe quedar escrito; si no, una reclamación es palabra contra palabra. Nuestro protocolo: acondicionar 24 h a 23 °C y 50 % de humedad relativa según ISO 2233, colgar una carga estática de tres veces el peso de la prenda durante 24 h y exigir una deformación permanente no superior a 2 mm tras descargar. En formatos reutilizables, añadir 30 ciclos de carga y descarga, revisando la unión gancho-cuerpo tras cada uno. Si la percha va en escaparate, añadir envejecimiento con xenón según ISO 4892-2 y comprobar amarilleo o fragilización a las 200 horas. Estas cifras van en el pedido; «alta resistencia» no.",
        "ja": "ハンガーの荷重に関する国際統一規格はありません。だからこそ仕様を書く必要があり、書かなければクレームは水掛け論になります。当社の固定手順は次のとおりです。ISO 2233 の条件（23 °C、相対湿度 50%）で 24 時間調湿し、衣料重量の 3 倍の静的荷重を 24 時間掛け、除荷後の永久変形を 2 mm 以下とします。再使用型は 30 回の着脱サイクルを追加し、毎回フックと本体の接合を確認します。ショーウィンドウで日射を受ける場合は ISO 4892-2 のキセノン劣化試験を追加し、200 時間後の黄変・脆化を見ます。これらの数値を発注書に書くことが「高強度」より役に立ちます。",
        "ko": "옷걸이 하중에 대한 단일 국제 기준은 없습니다. 그래서 사양을 반드시 문서로 써야 하며, 쓰지 않으면 클레임은 말싸움이 됩니다. 당사 고정 절차는 이렇습니다. ISO 2233 조건(23 °C, 상대습도 50%)에서 24시간 조습하고, 의류 중량의 3배 정하중을 24시간 걸고, 하중 제거 후 영구 변형 2 mm 이하를 요구합니다. 재사용형은 30회 장탈착 사이클을 추가하고 매회 고리와 본체 결합을 확인합니다. 쇼윈도에서 햇빛을 받는 경우 ISO 4892-2 크세논 노화 시험을 추가해 200시간 후 황변·취화를 봅니다. 이 숫자를 발주서에 쓰는 것이 '고강도'보다 유용합니다.",
    }),
    ("h2", {
        "zh": "四、回收趟數：什麼時候重複使用真的划算",
        "en": "4. Take-back math: when reuse actually pays",
        "fr": "4. Calcul de reprise : quand la réutilisation paie vraiment",
        "es": "4. Cálculo de retorno: cuándo compensa reutilizar",
        "ja": "4. 回収回数：再使用が本当に得になる条件",
        "ko": "4. 회수 횟수: 재사용이 실제로 이익이 되는 조건",
    }),
    ("p", {
        "zh": "重複使用的損益平衡可以算，不必靠感覺：損益平衡趟數 ≈ 一次性衣架的碳足跡 ÷（每趟逆向物流 + 清潔的碳足跡）。實務上，門店內部循環（收銀台回收、店內再掛）的平衡點常在 3–5 趟；跨城市或跨國的寄件回收，因為運輸占比高，常要 8–15 趟才追得上。影響最大的不是衣架本身的重量，而是三項：回收箱的填充率（空箱運輸等於白跑）、清潔方式（濕洗的能耗遠高於擦拭）、以及損耗率（每趟丟失的比例）。所以在報價前要問的是「你打算怎麼收」，不是「要哪種材質」。",
        "en": "The break-even is calculable rather than a matter of feeling: break-even trips is roughly the carbon footprint of one single-use hanger divided by the footprint of reverse logistics plus cleaning per trip. In practice, in-store loops where the hanger is collected at the till and re-hung on site tend to break even at 3 to 5 trips, while parcel-based returns across cities or borders, where transport dominates, often need 8 to 15. The biggest levers are not the hanger's own weight but three things: the fill rate of the return box, because shipping air is a wasted trip; the cleaning method, because wet washing uses far more energy than wiping; and the loss rate per cycle. So the question before quoting is how you intend to collect, not which material you prefer.",
        "fr": "Le seuil est calculable, pas une affaire de feeling : nombre de rotations à l'équilibre ≈ empreinte d'un cintre à usage unique ÷ (empreinte de la logistique inverse + nettoyage par rotation). En pratique, les boucles en magasin (reprise en caisse, remise en rayon) s'équilibrent souvent en 3 à 5 rotations, tandis que les retours par colis inter-villes ou transfrontaliers, dominés par le transport, demandent souvent 8 à 15. Les vrais leviers ne sont pas le poids du cintre mais trois facteurs : le taux de remplissage du bac de retour, car transporter du vide est un trajet perdu ; la méthode de nettoyage, le lavage humide consommant bien plus que l'essuyage ; et le taux de perte par cycle. La question avant devis est donc comment vous comptez collecter, pas quelle matière vous préférez.",
        "es": "El punto de equilibrio se calcula, no se intuye: rotaciones de equilibrio ≈ huella de una percha de un solo uso ÷ (huella de la logística inversa + limpieza por rotación). En la práctica, los circuitos en tienda (recogida en caja y recolgado) suelen equilibrarse en 3 a 5 rotaciones, mientras que las devoluciones por paquete entre ciudades o países, dominadas por el transporte, suelen necesitar de 8 a 15. Las palancas reales no son el peso de la percha sino tres: la tasa de llenado del contenedor de retorno, porque transportar aire es un viaje perdido; el método de limpieza, ya que el lavado húmedo consume mucho más que la limpieza por frotado; y la tasa de pérdida por ciclo. Así que la pregunta antes de cotizar es cómo piensa recoger, no qué material prefiere.",
        "ja": "損益分岐は感覚ではなく計算できます。分岐回数 ≈ 使い捨てハンガー1本の炭素排出量 ÷（1回あたりの逆物流＋洗浄の排出量）。実際には、レジで回収して店内で掛け直す店内ループは 3〜5 回で分岐することが多く、都市間・国際の宅配回収は輸送の比率が高く 8〜15 回必要になりがちです。効くのはハンガー自体の重さではなく三つです。回収ボックスの充填率（空気を運ぶのは空振り）、洗浄方法（湿式洗浄は拭き取りよりはるかにエネルギーを使う）、そして1回あたりの損失率。見積もりの前に聞くべきは「どの素材か」ではなく「どう回収するつもりか」です。",
        "ko": "손익분기는 감이 아니라 계산입니다. 분기 횟수 ≈ 일회용 옷걸이 1개의 탄소배출량 ÷ (1회당 역물류 + 세척 배출량). 실제로 계산대에서 회수해 매장에서 다시 거는 매장 내 순환은 3~5회에서 분기하는 경우가 많고, 도시 간·국제 택배 회수는 운송 비중이 커서 8~15회가 필요합니다. 효과가 큰 것은 옷걸이 자체 무게가 아니라 세 가지입니다. 회수 박스 충전율(빈 공기를 운반하는 것은 헛걸음), 세척 방식(습식 세척은 닦기보다 에너지가 훨씬 큼), 그리고 회당 손실률입니다. 견적 전에 물어야 할 것은 '어떤 소재냐'가 아니라 '어떻게 회수할 것이냐'입니다.",
    }),
    ("h2", {
        "zh": "五、標示與聲稱：衣架本身也要能被識別",
        "en": "5. Marking and claims: the hanger has to be identifiable",
        "fr": "5. Marquage et allégations : le cintre doit être identifiable",
        "es": "5. Marcado y alegaciones: la percha debe ser identificable",
        "ja": "5. 表示と主張：ハンガー自体が識別できること",
        "ko": "5. 표시와 주장: 옷걸이 자체가 식별되어야 한다",
    }),
    ("ul", [
        {"zh": "材質標識：塑膠衣架按 ISO 11469 打上 >PP< 或 >PS<，這是分選端唯一認得懂的語言。標在掛鉤內側或本體背面，不要只標在外包裝上。",
         "en": "Material marking: mould >PP< or >PS< into the plastic per ISO 11469. It is the only language the sorting line reads. Put it on the inside of the hook or the back of the body, not only on the outer carton.",
         "fr": "Marquage matière : mouler >PP< ou >PS< selon ISO 11469. C'est la seule langue que lit la ligne de tri. Placez-le à l'intérieur du crochet ou au dos du corps, pas seulement sur le carton.",
         "es": "Marcado de material: moldear >PP< o >PS< según ISO 11469. Es el único idioma que lee la línea de selección. Póngalo dentro del gancho o en la parte posterior del cuerpo, no solo en la caja.",
         "ja": "材質表示：ISO 11469 に従い >PP< または >PS< を成形時に刻印します。選別ラインが読む唯一の言語です。フック内側か本体背面に入れ、外箱だけに表示しないこと。",
         "ko": "소재 표시: ISO 11469에 따라 >PP< 또는 >PS<를 성형 시 각인합니다. 선별 라인이 읽는 유일한 언어입니다. 고리 안쪽이나 본체 뒤에 넣고, 외박스에만 표시하지 마십시오."},
        {"zh": "再生含量：PCR-PP 要 GRS 或 RCS 交易憑證，且憑證上的百分比要與報價單一致；「環保料」不是含量聲稱。",
         "en": "Recycled content: PCR-PP needs a GRS or RCS transaction certificate, and the percentage on it must match the quotation. Eco material is not a content claim.",
         "fr": "Contenu recyclé : le PCR-PP exige un certificat de transaction GRS ou RCS, dont le pourcentage doit correspondre au devis. Matière écologique n'est pas une allégation de contenu.",
         "es": "Contenido reciclado: el PCR-PP necesita certificado de transacción GRS o RCS y su porcentaje debe coincidir con la cotización. Material ecológico no es una alegación de contenido.",
         "ja": "再生含有率：PCR-PP は GRS か RCS の取引証明書が必要で、記載率が見積と一致していること。「環境配慮素材」は含有率の表示ではありません。",
         "ko": "재생 함량: PCR-PP는 GRS 또는 RCS 거래 인증서가 필요하고 기재된 비율이 견적서와 일치해야 합니다. '친환경 소재'는 함량 표시가 아닙니다."},
        {"zh": "「可回收」的條件是當地有收集，不是材質可回收；在歐盟，這句話受 Directive (EU) 2024/825 管，泛稱的環保形容詞 2026 年 9 月 27 日起不可單獨使用。",
         "en": "Recyclable requires local collection, not just a recyclable material; in the EU the wording falls under Directive (EU) 2024/825, where generic green adjectives cannot stand alone from 27 September 2026.",
         "fr": "Recyclable suppose une collecte locale, pas seulement une matière recyclable ; dans l'UE, la formulation relève de la directive (UE) 2024/825, où les adjectifs verts génériques ne tiennent plus seuls depuis le 27 septembre 2026.",
         "es": "Reciclable exige recogida local, no solo un material reciclable; en la UE la formulación se rige por la Directiva (UE) 2024/825, donde los adjetivos verdes genéricos ya no se sostienen solos desde el 27 de septiembre de 2026.",
         "ja": "「リサイクル可能」の条件は地域の回収であって、素材の性質だけでは足りません。EU では Directive (EU) 2024/825 の対象で、漠然とした環境形容詞は 2026 年 9 月 27 日以降単独では使えません。",
         "ko": "'재활용 가능'의 조건은 지역 수거이지 소재 특성만으로는 부족합니다. EU에서는 Directive (EU) 2024/825 대상이며, 막연한 환경 형용사는 2026년 9월 27일부터 단독 사용할 수 없습니다."},
    ]),
    ("h2", {
        "zh": "六、各市場：包裝 EPR 管到哪裡為止",
        "en": "6. Market notes: where packaging EPR stops",
        "fr": "6. Repères par marché : où s'arrête la REP emballages",
        "es": "6. Notas por mercado: dónde termina la RAP de envases",
        "ja": "6. 市場別：包装 EPR が及ぶ範囲",
        "ko": "6. 시장별: 포장 EPR이 미치는 범위",
    }),
    ("p", {
        "zh": "歐盟：包裝與包裝廢棄物條例 PPWR（Regulation (EU) 2025/40）管的是包裝，衣架在多数成員國被視為產品而非包裝，所以不會計入你的包裝回收目標；但若衣架與服裝一起作為零售展示單元、且成員國把它定性為包裝，就要按當地口徑申報，務必向所在國的生產者責任組織書面確認。法國：AGEC 法下的 Triman 分類標識只適用於包裝與特定品类，衣架不在其列，別把 Triman 印到衣架上。西班牙：包裝按 Real Decreto 1055/2022 與 Ley 7/2022 課生產者責任，衣架不在包裝定義內，但屬於廢棄物法管轄。日本：プラスチック資源循環法要求事業者抑制塑膠製品排放，衣架的材質表示與耐用設計屬「配慮」項目；聲稱受景品表示法約束，承重標示牽涉製造物責任法。韓國：衣架不在 EPR 分擔金項目內，環境聲稱受 표시광고법 管，進口商資訊與原産地標示要齊。中國：塑膠衣架可按 GB/T 1040.2 做拉伸性能驗收，雙碳政策下再生料比例建議留檢測報告。",
        "en": "EU: the Packaging and Packaging Waste Regulation, PPWR (Regulation (EU) 2025/40), covers packaging, and in most member states a hanger is a product rather than packaging, so it does not count toward your packaging recycling targets. Where a hanger travels with the garment as a retail display unit and a member state classifies it as packaging, it must be reported under that national scheme; confirm in writing with the producer responsibility organisation. France: the Triman sorting mark under the AGEC law applies to packaging and specified categories, not to hangers, so do not print Triman on the hanger. Spain: packaging carries producer responsibility under Real Decreto 1055/2022 and Ley 7/2022, and the hanger sits outside the packaging definition but inside waste law. Japan: the Plastic Resource Circulation Act requires businesses to restrain plastic product emissions, making material marking and durable design a consideration item; claims fall under the Act against Unjustifiable Premiums and Misleading Representations, and load declarations touch product liability law. Korea: hangers are not an EPR fee item, environmental claims fall under the Act on Fair Labelling and Advertising, and importer information and origin marking must be complete. China: plastic hangers can be accepted on tensile properties per GB/T 1040.2, and under the dual-carbon policy a recycled-content test report is worth keeping on file.",
        "fr": "UE : le règlement emballages et déchets d'emballages PPWR (règlement (UE) 2025/40) vise les emballages, et dans la plupart des États membres un cintre est un produit, pas un emballage : il n'entre donc pas dans vos objectifs de recyclage des emballages. Lorsqu'un cintre accompagne le vêtement comme unité de présentation et qu'un État le qualifie d'emballage, il doit être déclaré selon le régime national ; faites confirmer par écrit auprès de l'éco-organisme. France : le marquage Triman de la loi AGEC vise les emballages et certaines catégories, pas les cintres ; ne l'imprimez pas sur le cintre. Espagne : les emballages relèvent de la responsabilité élargie (Real Decreto 1055/2022, Ley 7/2022) et le cintre, hors définition d'emballage, reste soumis au droit des déchets. Japon : la loi sur la circulation des ressources plastiques impose de limiter les émissions de produits plastiques, ce qui fait du marquage matière et de la durabilité des points à considérer ; les allégations relèvent de la loi contre les primes injustifiables et représentations trompeuses, et l'annonce de charge touche la responsabilité du fait des produits. Corée : le cintre n'est pas une ligne de contribution REP, les allégations environnementales relèvent de la loi sur l'étiquetage et la publicité équitables, et les mentions d'importateur et d'origine doivent être complètes. Chine : la résistance en traction des cintres plastiques se contrôle selon GB/T 1040.2 et, dans le cadre de la politique double carbone, un rapport d'essai de contenu recyclé mérite d'être conservé.",
        "es": "UE: el Reglamento de envases y residuos de envases PPWR (Reglamento (UE) 2025/40) regula los envases, y en la mayoría de Estados miembros una percha es un producto, no un envase, por lo que no computa en sus objetivos de reciclado de envases. Cuando la percha acompaña a la prenda como unidad de presentación y un Estado la califica como envase, debe declararse en el régimen nacional; confírmelo por escrito con el sistema de responsabilidad ampliada. Francia: la marca Triman de la ley AGEC se aplica a envases y categorías concretas, no a las perchas; no la imprima en la percha. España: los envases soportan la responsabilidad ampliada (Real Decreto 1055/2022, Ley 7/2022) y la percha, fuera de la definición de envase, queda sujeta a la ley de residuos. Japón: la ley de circulación de recursos plásticos exige contener las emisiones de productos plásticos, lo que convierte el marcado de material y la durabilidad en puntos a considerar; las alegaciones se rigen por la ley contra primas injustificables y representaciones engañosas, y la declaración de carga toca la responsabilidad por producto. Corea: la percha no es concepto de contribución EPR, las alegaciones ambientales se rigen por la ley de etiquetado y publicidad justos, y deben constar importador y origen. China: la resistencia a tracción de perchas plásticas se controla según GB/T 1040.2 y, en el marco del doble carbono, conviene guardar un informe de contenido reciclado.",
        "ja": "EU：包装・包装廃棄物規則 PPWR（Regulation (EU) 2025/40）は包装を対象とし、多くの加盟国でハンガーは製品であって包装ではないため、包装の再資源化目標には算入されません。ただし小売展示単位として衣料とともに流通し、加盟国が包装と位置づける場合は各国制度での申告が必要です。生産者責任機関に書面で確認してください。フランス：AGEC 法の Triman 表示は包装および特定カテゴリーが対象で、ハンガーは対象外です。ハンガーに Triman を印刷しないこと。スペイン：包装は Real Decreto 1055/2022 と Ley 7/2022 の生産者責任、ハンガーは包装の定義外だが廃棄物法の対象です。日本：プラスチック資源循環法は事業者にプラスチック使用製品の排出抑制を求め、材質表示と耐久設計は配慮項目になります。表示は景品表示法、耐荷重表示は製造物責任法に関わります。韓国：ハンガーは EPR 分担金の対象ではなく、環境表示は 표시광고법, 輸入者情報と原産地表示が必要です。中国：プラスチックハンガーは GB/T 1040.2 の引張特性で受入でき、双炭政策の下では再生含有率の試験報告書を保管しておく価値があります。",
        "ko": "EU: 포장·포장폐기물 규정 PPWR(Regulation (EU) 2025/40)은 포장을 대상으로 하며, 대부분 회원국에서 옷걸이는 제품이지 포장이 아니므로 포장 재활용 목표에 산입되지 않습니다. 다만 소매 진열 단위로 의류와 함께 유통되고 회원국이 포장으로 규정하면 국가 제도에 따라 신고해야 합니다. 생산자 책임 기구에 서면으로 확인하십시오. 프랑스: AGEC법의 Triman 표시는 포장과 특정 품목이 대상이며 옷걸이는 제외입니다. 옷걸이에 Triman을 인쇄하지 마십시오. 스페인: 포장은 Real Decreto 1055/2022와 Ley 7/2022 생산자 책임, 옷걸이는 포장 정의 밖이지만 폐기물법 대상입니다. 일본: 플라스틱 자원순환법은 사업자에게 플라스틱 제품 배출 억제를 요구하며 소재 표시와 내구 설계가 고려 항목입니다. 표시는 景品表示法, 하중 표시는 제조물책임법과 관련됩니다. 한국: 옷걸이는 EPR 분담금 항목이 아니며 환경 표시는 표시광고법 대상이고 수입자 정보와 원산지 표시가 필요합니다. 중국: 플라스틱 옷걸이는 GB/T 1040.2 인장 특성으로 검수할 수 있고, 탄소중립 정책 아래 재생 함량 시험 성적서를 보관할 가치가 있습니다.",
    }),
    ("h2", {
        "zh": "七、寫進 RFQ 的五個問題",
        "en": "7. Five questions for the RFQ",
        "fr": "7. Cinq questions à mettre dans l'appel d'offres",
        "es": "7. Cinco preguntas para la solicitud",
        "ja": "7. RFQ に入れる五つの質問",
        "ko": "7. RFQ에 넣을 다섯 가지 질문",
    }),
    ("ul", [
        {"zh": "這款衣架的回收路徑是什麼？掛鉤能不能在不破壞本體的情況下拆下？",
         "en": "What is the end-of-life route for this hanger, and can the hook be removed without destroying the body?",
         "fr": "Quelle est la fin de vie de ce cintre, et le crochet peut-il être retiré sans détruire le corps ?",
         "es": "¿Cuál es el fin de vida de esta percha y se puede quitar el gancho sin destruir el cuerpo?",
         "ja": "このハンガーの廃棄経路は何か。フックは本体を壊さずに外せますか。",
         "ko": "이 옷걸이의 폐기 경로는 무엇이며, 고리를 본체를 훼손하지 않고 분리할 수 있습니까?"},
        {"zh": "承重數字是怎麼測的？有沒有按 ISO 2233 調節、3 倍重量、24 小時的報告？",
         "en": "How was the load figure measured? Is there a report conditioned to ISO 2233 at three times the weight for 24 hours?",
         "fr": "Comment la charge a-t-elle été mesurée ? Existe-t-il un rapport conditionné selon ISO 2233, à trois fois le poids pendant 24 h ?",
         "es": "¿Cómo se midió la carga? ¿Hay informe acondicionado según ISO 2233 con tres veces el peso durante 24 h?",
         "ja": "耐荷重はどう測定したのか。ISO 2233 で調湿し、3 倍荷重を 24 時間掛けた報告はありますか。",
         "ko": "하중 수치는 어떻게 측정했습니까? ISO 2233 조습, 3배 하중, 24시간 시험 성적서가 있습니까?"},
        {"zh": "塑膠本體上有沒有 ISO 11469 的材質標識？打在哪個位置？",
         "en": "Is the plastic body marked with ISO 11469 material identification, and where is it moulded?",
         "fr": "Le corps plastique porte-t-il un marquage ISO 11469, et à quel endroit est-il moulé ?",
         "es": "¿El cuerpo plástico lleva marcado ISO 11469 y en qué posición está moldeado?",
         "ja": "プラスチック本体に ISO 11469 の材質表示はありますか。どこに成形されていますか。",
         "ko": "플라스틱 본체에 ISO 11469 소재 표시가 있습니까? 어디에 성형되어 있습니까?"},
        {"zh": "再生 PP 的 GRS 交易憑證編號與百分比是多少？顏色批次差怎麼控制？",
         "en": "What are the GRS transaction certificate number and percentage for the recycled PP, and how is colour variation between lots controlled?",
         "fr": "Quel est le numéro de certificat de transaction GRS du PP recyclé et son pourcentage ? Comment la variation de couleur entre lots est-elle maîtrisée ?",
         "es": "¿Cuál es el número de certificado de transacción GRS del PP reciclado y su porcentaje? ¿Cómo se controla la variación de color entre lotes?",
         "ja": "再生 PP の GRS 取引証明書番号と比率はいくらですか。ロット間の色差はどう管理しますか。",
         "ko": "재생 PP의 GRS 거래 인증서 번호와 비율은 얼마이며, 로트 간 색차는 어떻게 관리합니까?"},
        {"zh": "如果我們要回收再用，你們能不能隨貨提供回收箱規格與清潔方法建議？",
         "en": "If we run a take-back loop, can you supply return-box specifications and cleaning guidance with the order?",
         "fr": "Si nous lançons une boucle de reprise, pouvez-vous fournir les spécifications des bacs de retour et des consignes de nettoyage ?",
         "es": "Si montamos un circuito de retorno, ¿pueden entregar especificaciones de contenedores y pautas de limpieza con el pedido?",
         "ja": "回収ループを回す場合、回収ボックスの仕様と洗浄方法の指針を納品時に提供できますか。",
         "ko": "회수 순환을 운영한다면 회수 박스 사양과 세척 지침을 납품 시 제공할 수 있습니까?"},
    ]),
    ("callout", {
        "zh": "挑衣架只需要五個數字：本體材質與標識、承重測試方法、再生含量百分比、每趟回收的填充率、以及每趟的損失率。有這五個，「永續衣架」才是規格；沒有這五個，它只是形容詞。",
        "en": "Choosing a hanger needs five numbers: body material and its marking, the load test method, the recycled content percentage, the fill rate per return trip, and the loss rate per cycle. With those five, a sustainable hanger is a specification; without them it is an adjective.",
        "fr": "Choisir un cintre demande cinq chiffres : matière et marquage, méthode d'essai de charge, pourcentage de contenu recyclé, taux de remplissage par rotation et taux de perte par cycle. Avec eux, un cintre durable est une spécification ; sans eux, c'est un adjectif.",
        "es": "Elegir una percha exige cinco cifras: material y marcado, método de ensayo de carga, porcentaje de contenido reciclado, tasa de llenado por viaje y tasa de pérdida por ciclo. Con ellas, una percha sostenible es una especificación; sin ellas es un adjetivo.",
        "ja": "ハンガー選びに必要な数字は五つです。本体素材と表示、荷重試験の方法、再生含有率、1 回の回収あたりの充填率、1 サイクルあたりの損失率。この五つがあれば「サステナブルハンガー」は仕様になり、なければ形容詞にすぎません。",
        "ko": "옷걸이 선택에 필요한 숫자는 다섯입니다. 본체 소재와 표시, 하중 시험 방법, 재생 함량 비율, 회수 1회당 충전율, 사이클당 손실률. 이 다섯이 있으면 '지속가능 옷걸이'는 사양이 되고, 없으면 형용사일 뿐입니다.",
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
        {"zh": "<a href='garment-hanger-types-guide.html'>衣架類型全解：尺寸、材質與門店選擇</a>",
         "en": "<a href='garment-hanger-types-guide.html'>Garment hanger types: size, material and retail choice</a>",
         "fr": "<a href='garment-hanger-types-guide.html'>Types de cintres : taille, matière et choix retail</a>",
         "es": "<a href='garment-hanger-types-guide.html'>Tipos de perchas: talla, material y elección retail</a>",
         "ja": "<a href='garment-hanger-types-guide.html'>ハンガーの種類：サイズ・素材・店頭での選び方</a>",
         "ko": "<a href='garment-hanger-types-guide.html'>옷걸이 유형: 사이즈·소재·매장 선택</a>"},
        {"zh": "<a href='apparel-packaging-recyclability-guide.html'>服裝包裝的可回收性：從分選端倒推</a>",
         "en": "<a href='apparel-packaging-recyclability-guide.html'>Apparel packaging recyclability, read from the sorting line</a>",
         "fr": "<a href='apparel-packaging-recyclability-guide.html'>Recyclabilité des emballages, vue du centre de tri</a>",
         "es": "<a href='apparel-packaging-recyclability-guide.html'>Reciclabilidad de envases, vista desde la planta de selección</a>",
         "ja": "<a href='apparel-packaging-recyclability-guide.html'>衣料包装の再資源化性を選別工程から考える</a>",
         "ko": "<a href='apparel-packaging-recyclability-guide.html'>의류 포장 재활용성, 선별 공정에서 보기</a>"},
        {"zh": "<a href='recycled-content-claims-trims-grs-rcs.html'>再生含量聲稱：GRS 與 RCS 怎麼用</a>",
         "en": "<a href='recycled-content-claims-trims-grs-rcs.html'>Recycled content claims: how GRS and RCS work</a>",
         "fr": "<a href='recycled-content-claims-trims-grs-rcs.html'>Allégations de contenu recyclé : GRS et RCS</a>",
         "es": "<a href='recycled-content-claims-trims-grs-rcs.html'>Alegaciones de contenido reciclado: GRS y RCS</a>",
         "ja": "<a href='recycled-content-claims-trims-grs-rcs.html'>再生含有率の表示：GRS と RCS の使い方</a>",
         "ko": "<a href='recycled-content-claims-trims-grs-rcs.html'>재생 함량 표시: GRS와 RCS 활용</a>"},
        {"zh": "<a href='garment-disassembly-recyclable-trims.html'>可拆設計：讓輔料在回收時不再是障礙</a>",
         "en": "<a href='garment-disassembly-recyclable-trims.html'>Design for disassembly: trims that stop blocking recycling</a>",
         "fr": "<a href='garment-disassembly-recyclable-trims.html'>Éco-conception : des accessoires qui ne bloquent plus le recyclage</a>",
         "es": "<a href='garment-disassembly-recyclable-trims.html'>Diseño para desmontaje: complementos que dejan de bloquear el reciclaje</a>",
         "ja": "<a href='garment-disassembly-recyclable-trims.html'>分解設計：再資源化を妨げない副資材</a>",
         "ko": "<a href='garment-disassembly-recyclable-trims.html'>분해 설계: 재활용을 막지 않는 부자재</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把您的門店回收方式、年用量與服裝重量區間發給我們，我們回一份衣架規格建議：材質怎麼選、承重與老化測試怎麼寫、哪些聲稱能印。",
            "en": "Send your in-store collection model, annual volume and garment weight range, and we return a hanger specification: which material, how to write the load and ageing tests, and which claims can be printed.",
            "fr": "Envoyez votre modèle de collecte en magasin, vos volumes annuels et la plage de poids des vêtements : nous renvoyons une spécification de cintre — matière, rédaction des essais de charge et de vieillissement, allégations imprimables.",
            "es": "Envíe su modelo de recogida en tienda, el volumen anual y el rango de peso de las prendas: devolvemos una especificación de percha, material, redacción de los ensayos de carga y envejecimiento, y alegaciones imprimibles.",
            "ja": "店頭回収の方式、年間使用量、衣料重量の範囲をお送りください。素材選定、荷重・劣化試験の書き方、印刷できる表現をまとめたハンガー仕様を返します。",
            "ko": "매장 회수 방식, 연간 사용량, 의류 중량 범위를 보내주시면 옷걸이 사양서를 회신합니다. 소재 선택, 하중·노화 시험 기재 방식, 인쇄 가능한 문구를 정리합니다.",
        },
        "btn": {"zh": "索取衣架規格建議", "en": "Request a hanger specification", "fr": "Demander une spécification de cintre",
                "es": "Pedir una especificación de percha", "ja": "ハンガー仕様の提案を依頼", "ko": "옷걸이 사양 제안 요청"},
    }),
]

for body, slug, T, D, CAT, H1 in [
    (BODY2, "sustainable-garment-hanger-material-guide", T2, D2, CAT2, H1_2),
]:
    html = render(body)
    html = '  <section class="article-body">\n    <div class="container">\n\n' + html + "\n\n    </div>\n  </section>"
    build_page(slug, T, D, CAT, H1, M, html, "blog/%s.html" % slug)
    print("  EN desc len:", len(D["en"]), "| FR:", len(D["fr"]), "| ES:", len(D["es"]))
