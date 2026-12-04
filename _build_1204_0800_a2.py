# -*- coding: utf-8 -*-
"""2026-12-04 08:00 每日 FAQ（环保×辅料）第二篇：
② Amazon Climate Pledge Friendly 认证 × 辅料证据链（认证与碳）
slug=amazon-climate-pledge-friendly-trims-evidence
英文主稿 → zh/fr/es/ja/ko 从英文翻译。de/pt 已下线，不生成。
"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
TEMPLATE = "blog/espr-unsold-stock-destruction-ban-trims.html"
OLD_SLUG = "espr-unsold-stock-destruction-ban-trims"
OLD_TITLE_ZH = "歐盟 2026 年起禁止銷毀未售服裝：吊牌與包裝供應商要準備什麼｜TAGE"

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


T2 = {
    "zh": "Amazon 氣候友善承諾的輔料證據：客製包裝供應商要拿得出什麼｜TAGE",
    "en": "Amazon Climate Pledge Friendly: Sustainable Trim Evidence for Custom Packaging Suppliers | TAGE",
    "fr": "Climate Pledge Friendly Amazon : les preuves exigées d'un fournisseur d'accessoires | TAGE",
    "es": "Climate Pledge Friendly de Amazon: pruebas que debe aportar el proveedor de complementos | TAGE",
    "ja": "Amazon 気候変動対策認証：副資材サプライヤーが示すべき証拠｜TAGE",
    "ko": "Amazon 기후 친화 인증: 부자재 공급사가 준비할 증빙 | TAGE",
}
D2 = {
    "zh": "Amazon 的氣候友善標章建立在第三方認證上。哪些證書能支撐再生膠袋、FSC 吊牌與織嘜，供應商要準備什麼。",
    "en": "Amazon's Climate Pledge Friendly badge is a certification claim. Which certificates cover recycled bags, FSC tags and labels, and what proof a supplier needs.",
    "fr": "Le badge Climate Pledge Friendly repose sur une certification tierce. Quels certificats couvrent sacs recyclés, étiquettes FSC et labels, et ce que doit détenir le fournisseur.",
    "es": "La insignia Climate Pledge Friendly se apoya en certificación de terceros. Qué certificados cubren bolsas recicladas, etiquetas FSC y labels, y qué debe tener el proveedor.",
    "ja": "Amazon の気候変動対策認証は第三者認証が土台です。再生袋・FSC 吊り札・ネームを支える証明と、供給者が持つべき書類を整理します。",
    "ko": "Amazon 기후 친화 배지는 제3자 인증이 토대입니다. 재생 봉투·FSC 행택·라벨을 뒷받침하는 증명과 공급사가 갖춰야 할 서류를 정리합니다.",
}
CAT2 = {
    "zh": "認證與碳", "en": "Certification and Carbon", "fr": "Certification et carbone",
    "es": "Certificación y carbono", "ja": "認証と炭素", "ko": "인증과 탄소",
}
H1_2 = {
    "zh": "氣候友善標章：輔料供應商到底能證明什麼",
    "en": "The Climate Pledge Friendly Badge: What a Trim Supplier Can Actually Prove",
    "fr": "Le badge Climate Pledge Friendly : ce qu'un fournisseur peut réellement prouver",
    "es": "La insignia Climate Pledge Friendly: qué puede demostrar de verdad un proveedor",
    "ja": "気候変動対策認証：副資材サプライヤーが実際に証明できること",
    "ko": "기후 친화 배지: 부자재 공급사가 실제로 증명할 수 있는 것",
}

BODY2 = [
    ("p", {
        "zh": "Amazon 的「氣候友善承諾」（Climate Pledge Friendly）不是一種包裝風格，而是一個認證聲稱：商品必須由 Amazon 認可清單中的第三方認證背書。對服裝賣家而言，可用的認證大多落在包裝與標籤上——紙袋與吊牌的 FSC、再生膠袋與織嘜的 GRS 或 RCS、紡織品的 OEKO-TEX。棘手的地方在於，證書持有人往往不是品牌，而是印廠或薄膜廠；一旦供應商換人，同一條 listing 的證據鏈就斷了。本文說明這條鏈怎麼接。",
        "en": "Amazon's Climate Pledge Friendly programme is not a packaging style but a certification claim: a product has to be backed by a third-party certification drawn from Amazon's approved list. For apparel sellers the usable certifications usually sit on packaging and labels: FSC for paper bags and hang tags, GRS or RCS for recycled poly bags and woven labels, OEKO-TEX for textiles. The difficulty is that the certificate holder is often not the brand but the printer or the film converter, so changing supplier can break the evidence chain behind a live listing. This guide shows how to keep that chain intact.",
        "fr": "Climate Pledge Friendly n'est pas un style d'emballage mais une allégation de certification : le produit doit être adossé à une certification tierce figurant sur la liste agréée par Amazon. Pour les vendeurs de textile, les certifications utilisables portent surtout sur l'emballage et les étiquettes : FSC pour sacs papier et étiquettes pendantes, GRS ou RCS pour sacs en polyéthylène recyclé et labels tissés, OEKO-TEX pour le textile. La difficulté est que le titulaire du certificat est souvent l'imprimeur ou le transformateur de film, pas la marque : changer de fournisseur peut rompre la chaîne de preuves d'une fiche produit active. Voici comment la maintenir.",
        "es": "Climate Pledge Friendly no es un estilo de embalaje sino una alegación de certificación: el producto debe respaldarse con una certificación de terceros de la lista aprobada por Amazon. Para vendedores de moda, las certificaciones utilizables suelen estar en el envase y las etiquetas: FSC para bolsas de papel y etiquetas, GRS o RCS para bolsas de polietileno reciclado y etiquetas tejidas, OEKO-TEX para textil. La dificultad es que el titular del certificado suele ser el impresor o el transformador de film, no la marca, de modo que cambiar de proveedor puede romper la cadena de pruebas de una ficha activa. Esta guía explica cómo mantenerla.",
        "ja": "Climate Pledge Friendly は包装の様式ではなく「認証の表示」です。製品は Amazon が認める第三者認証で裏づけられている必要があります。アパレル売り手にとって使える認証は、多くが包装とラベルに載ります。紙袋と吊り札の FSC、再生ポリ袋と織りネームの GRS または RCS、繊維製品の OEKO-TEX です。難しいのは、証明書の保有者がブランドではなく印刷会社やフィルム加工会社であることが多く、供給先を変えると出品中の証拠の連鎖が切れる点です。本稿はそのつなぎ方を整理します。",
        "ko": "Climate Pledge Friendly는 포장 스타일이 아니라 인증 표시입니다. 제품이 Amazon이 인정한 제3자 인증으로 뒷받침되어야 합니다. 의류 판매자에게 쓸 수 있는 인증은 대개 포장과 라벨에 있습니다. 종이봉투와 행택의 FSC, 재생 비닐봉투와 직조 라벨의 GRS 또는 RCS, 섬유 제품의 OEKO-TEX입니다. 문제는 인증서 보유자가 브랜드가 아니라 인쇄사나 필름 가공사인 경우가 많아, 공급사를 바꾸면 판매 중인 리스팅의 증거 사슬이 끊긴다는 점입니다. 이 글은 그 사슬을 유지하는 방법을 정리합니다.",
    }),
    ("h2", {
        "zh": "一、標章是認證聲稱，不是設計選擇",
        "en": "1. The badge is a certification claim, not a design choice",
        "fr": "1. Le badge est une allégation de certification, pas un choix de design",
        "es": "1. La insignia es una alegación de certificación, no una decisión de diseño",
        "ja": "1. バッジは認証表示であり、デザインの選択ではない",
        "ko": "1. 배지는 인증 표시이지 디자인 선택이 아니다",
    }),
    ("p", {
        "zh": "Amazon 以一份認可認證清單判斷資格，清單會隨站點與時間調整，最終以賣家後台顯示為準。這帶來兩個實務後果。第一，認證有「範圍」：一張 GRS 範圍證書（SC）只覆蓋證書上列明的產品類別與工廠，你的膠袋如果是在另一家吹膜廠生產，那張證書就不涵蓋它。第二，認證有「持有人」：品牌可以借用供應鏈上的認證，但必須能拿出交易證書（TC）把這批貨連回那張 SC，否則審核時只看到一段無法閉環的敘述。環保效能與認證合規是兩件事：認證證明程序，不證明這隻袋子一定比另一隻更低碳。",
        "en": "Amazon decides eligibility against a list of approved certifications, and that list shifts by marketplace and over time, so the seller back end is the final reference. Two practical consequences follow. First, a certification has a scope: a GRS scope certificate covers only the product categories and sites named on it, so a bag blown at a different film plant is not covered by that certificate. Second, a certification has a holder: a brand can lean on a certificate in its supply chain, but it must be able to produce a transaction certificate tying this shipment back to that scope certificate, or the review sees a story with no closing link. Environmental performance and certification compliance are also two different things: a certificate proves a process, not that one bag has a lower footprint than another.",
        "fr": "Amazon statue sur une liste de certifications agréées, qui évolue selon la place de marché et dans le temps : le back-office vendeur fait foi. Deux conséquences pratiques. D'abord, une certification a un périmètre : un certificat de portée GRS ne couvre que les catégories de produits et les sites qui y figurent, donc un sac soufflé dans une autre usine n'est pas couvert. Ensuite, une certification a un titulaire : une marque peut s'appuyer sur un certificat de sa chaîne, mais doit produire un certificat de transaction reliant cet envoi au certificat de portée, sinon l'audit ne voit qu'un récit sans maillon final. Performance environnementale et conformité de certification sont d'ailleurs deux choses : un certificat prouve un processus, pas qu'un sac a une empreinte plus faible qu'un autre.",
        "es": "Amazon decide la elegibilidad con una lista de certificaciones aprobadas que cambia según el marketplace y con el tiempo, por lo que el panel de vendedor es la referencia final. Dos consecuencias prácticas. Primera, una certificación tiene alcance: un certificado de alcance GRS solo cubre las categorías y plantas que figuran en él, así que una bolsa soplada en otra planta de film no está cubierta. Segunda, una certificación tiene titular: la marca puede apoyarse en un certificado de su cadena, pero debe poder emitir un certificado de transacción que ligue este envío a ese certificado de alcance, o la revisión verá un relato sin eslabón final. Además, desempeño ambiental y cumplimiento de certificación son cosas distintas: el certificado prueba un proceso, no que una bolsa tenga menor huella que otra.",
        "ja": "Amazon は認可認証の一覧で適格性を判断し、その一覧は市場や時期で変わります。最終的な基準はセラーセントラルの表示です。実務上の帰結は二つあります。第一に、認証には範囲があります。GRS の範囲証明書（SC）は記載された品目と工場のみを対象とし、別のフィルム工場で成形した袋は対象外です。第二に、認証には保有者がいます。ブランドは供給網の認証を利用できますが、この出荷をその SC に結びつける取引証明書（TC）を出せなければ、審査には最後の環がない説明に見えます。環境性能と認証適合は別物で、証明書は工程を証明するのであって、ある袋が別の袋より低炭素だと証明するものではありません。",
        "ko": "Amazon은 승인 인증 목록으로 적격성을 판단하며, 목록은 마켓플레이스와 시기에 따라 달라집니다. 최종 기준은 셀러센트럴 표시입니다. 실무적 결과는 두 가지입니다. 첫째, 인증에는 범위가 있습니다. GRS 범위 증명서(SC)는 거기에 적힌 품목과 공장만 대상으로 하므로, 다른 필름 공장에서 성형한 봉투는 그 증명서의 대상이 아닙니다. 둘째, 인증에는 보유자가 있습니다. 브랜드는 공급망의 인증을 활용할 수 있지만, 이 선적을 그 SC에 연결하는 거래 증명서(TC)를 제출할 수 있어야 하며, 그렇지 않으면 심사에는 마지막 연결고리가 없는 설명으로 보입니다. 환경 성과와 인증 적합성은 별개입니다. 증명서는 공정을 증명할 뿐, 어떤 봉투가 다른 봉투보다 저탄소임을 증명하지는 않습니다.",
    }),
    ("h2", {
        "zh": "二、把標章對應到你真正在買的輔料",
        "en": "2. Map the badge to the trims you actually buy",
        "fr": "2. Relier le badge aux accessoires réellement achetés",
        "es": "2. Vincular la insignia a los complementos que compra",
        "ja": "2. バッジを実際に買う副資材に対応させる",
        "ko": "2. 배지를 실제 구매 부자재에 대응시키기",
    }),
    ("table", (
        [
            {"zh": "輔料", "en": "Trim", "fr": "Accessoire", "es": "Complemento", "ja": "副資材", "ko": "부자재"},
            {"zh": "常用來支撐聲稱的認證", "en": "Certification usually used as evidence", "fr": "Certification souvent utilisée comme preuve", "es": "Certificación que suele servir de prueba", "ja": "証拠として使われる認証", "ko": "증빙으로 쓰이는 인증"},
            {"zh": "證書持有人", "en": "Who holds it", "fr": "Qui la détient", "es": "Quién la posee", "ja": "保有者", "ko": "보유자"},
        ],
        [
            [{"zh": "牛皮紙吊牌、紙袋（300–350 g/m²）", "en": "Kraft hang tag, paper bag (300–350 g/m²)", "fr": "Étiquette kraft, sac papier (300–350 g/m²)", "es": "Etiqueta kraft, bolsa de papel (300–350 g/m²)", "ja": "クラフト吊り札・紙袋（300〜350 g/m²）", "ko": "크라프트 행택·종이봉투(300~350 g/m²)"},
             {"zh": "FSC 100%／Mix／Recycled，鏈式監管依 FSC-STD-40-004", "en": "FSC 100%, Mix or Recycled, chain of custody to FSC-STD-40-004", "fr": "FSC 100 %, Mix ou Recycled, chaîne de contrôle selon FSC-STD-40-004", "es": "FSC 100 %, Mix o Recycled, cadena de custodia según FSC-STD-40-004", "ja": "FSC 100%／Mix／Recycled、CoC は FSC-STD-40-004", "ko": "FSC 100%·Mix·Recycled, CoC는 FSC-STD-40-004"},
             {"zh": "印廠（紙廠不簽弔牌）", "en": "The printer, not the mill", "fr": "L'imprimeur, pas la papeterie", "es": "El impresor, no la papelera", "ja": "印刷会社（製紙工場ではない）", "ko": "인쇄사(제지 공장 아님)"}],
            [{"zh": "再生 LDPE／rPET 膠袋（30–70 μm）", "en": "Recycled LDPE or rPET bag (30–70 μm)", "fr": "Sac LDPE ou rPET recyclé (30–70 μm)", "es": "Bolsa de LDPE o rPET reciclado (30–70 μm)", "ja": "再生 LDPE・rPET 袋（30〜70 μm）", "ko": "재생 LDPE·rPET 봉투(30~70 μm)"},
             {"zh": "GRS（再生含量 ≥20%）或 RCS（≥5%）；歐盟追溯用 EN 15343", "en": "GRS (20% recycled minimum) or RCS (5%); EN 15343 for EU traceability", "fr": "GRS (20 % minimum) ou RCS (5 %) ; EN 15343 pour la traçabilité UE", "es": "GRS (mínimo 20 %) o RCS (5 %); EN 15343 para trazabilidad UE", "ja": "GRS（再生20%以上）または RCS（5%以上）。EU は EN 15343", "ko": "GRS(재생 20% 이상) 또는 RCS(5% 이상). EU는 EN 15343"},
             {"zh": "吹膜廠或貿易商", "en": "The film converter or trader", "fr": "Le transformateur ou le négociant", "es": "El transformador o el comerciante", "ja": "フィルム加工会社または商社", "ko": "필름 가공사 또는 상사"}],
            [{"zh": "織嘜、洗水標（再生聚酯紗）", "en": "Woven and care labels (recycled polyester yarn)", "fr": "Labels tissés et étiquettes d'entretien (fil polyester recyclé)", "es": "Etiquetas tejidas y de cuidado (hilo de poliéster reciclado)", "ja": "織りネーム・洗濯表示（再生ポリエステル糸）", "ko": "직조 라벨·취급 표시(재생 폴리에스터 사)"},
             {"zh": "GRS（含量）＋ OEKO-TEX STANDARD 100（化學安全）", "en": "GRS for content plus OEKO-TEX STANDARD 100 for chemical safety", "fr": "GRS pour la teneur, OEKO-TEX STANDARD 100 pour la sécurité chimique", "es": "GRS para contenido y OEKO-TEX STANDARD 100 para seguridad química", "ja": "GRS（含有率）＋ OEKO-TEX STANDARD 100（化学安全）", "ko": "GRS(함량) + OEKO-TEX STANDARD 100(화학 안전)"},
             {"zh": "織造廠與染廠各自持證", "en": "Weaver and dyehouse, separately", "fr": "Tissage et teinture, séparément", "es": "Tejeduría y tintorería, por separado", "ja": "織布工場と染色工場がそれぞれ", "ko": "직조 공장과 염색 공장이 각각"}],
        ],
    )),
    ("h2", {
        "zh": "三、再生含量：範圍證書、交易證書，以及兩者之間的缺口",
        "en": "3. Recycled content: scope certificate, transaction certificate, and the gap between them",
        "fr": "3. Contenu recyclé : certificat de portée, certificat de transaction et le vide entre les deux",
        "es": "3. Contenido reciclado: certificado de alcance, certificado de transacción y el hueco entre ambos",
        "ja": "3. 再生含有率：範囲証明書・取引証明書・その間の隙間",
        "ko": "3. 재생 함량: 범위 증명서, 거래 증명서, 그 사이의 틈",
    }),
    ("p", {
        "zh": "GRS 的認證門檻是再生含量至少 20%，RCS 是 5%，兩者都屬自願性標準，但買方與平台把它們當硬門檻。真正的舉證材料有兩張：範圍證書（SC）證明某工廠有能力生產該類認證產品，交易證書（TC）則逐批證明這批貨的數量與再生比例，並能對應到你的採購單。實務上最常見的缺口是「有 SC 沒有 TC」——膠袋上印了 GRS 標誌，卻拿不出對應批次的 TC；另一個缺口是數量對不上，TC 寫 3,000 公斤、發票開 5,000 公斤，多出的 2,000 公斤在審核眼裡就是未經證明的再生含量。歐盟市場還多一層：EN 15343 要求把再生含量追溯到回收來源，EuCertPlast 之類的稽核就是查這條線。",
        "en": "GRS certifies at a minimum of 20 percent recycled content and RCS at 5 percent; both are voluntary standards, but buyers and platforms treat them as hard gates. Two documents do the actual proving: the scope certificate shows a site is approved to make that class of certified product, and the transaction certificate proves, shipment by shipment, the quantity and recycled share and ties it to your purchase order. The most common gap is a scope certificate with no transaction certificate behind it: the bag carries the GRS mark but no TC exists for that batch. The second gap is arithmetic, where a TC states 3,000 kg against a 5,000 kg invoice, leaving 2,000 kg of unproven content in the auditor's view. The EU adds a layer: EN 15343 requires recycled content to be traced back to the waste source, which is what an EuCertPlast-style audit checks.",
        "fr": "GRS certifie à partir de 20 % de contenu recyclé, RCS à partir de 5 % ; deux référentiels volontaires que les acheteurs et plateformes traitent comme des seuils fermes. Deux documents font la preuve : le certificat de portée montre qu'un site est autorisé à produire cette classe de produit certifié, le certificat de transaction prouve, envoi par envoi, la quantité et la part recyclée, et le relie à votre bon de commande. Le manque le plus courant est un certificat de portée sans certificat de transaction : le sac porte la marque GRS mais aucun TC n'existe pour ce lot. Le second est arithmétique : un TC de 3 000 kg pour une facture de 5 000 kg laisse 2 000 kg de contenu non prouvé aux yeux de l'auditeur. L'UE ajoute une couche : EN 15343 exige de remonter jusqu'à la source du déchet, ce que vérifie un audit de type EuCertPlast.",
        "es": "GRS certifica desde un 20 % de contenido reciclado y RCS desde un 5 %; ambos son estándares voluntarios, pero compradores y plataformas los tratan como umbrales firmes. Dos documentos hacen la prueba real: el certificado de alcance muestra que una planta está aprobada para fabricar esa clase de producto certificado, y el certificado de transacción prueba, envío a envío, la cantidad y la proporción reciclada, y lo liga a su pedido. La laguna más común es un certificado de alcance sin certificado de transacción: la bolsa lleva la marca GRS pero no hay TC de ese lote. La segunda es aritmética: un TC de 3.000 kg frente a una factura de 5.000 kg deja 2.000 kg sin probar a ojos del auditor. La UE añade una capa: EN 15343 exige rastrear el contenido reciclado hasta el origen del residuo, que es lo que audita un esquema tipo EuCertPlast.",
        "ja": "GRS は再生含有率 20% 以上、RCS は 5% 以上で認証します。どちらも任意規格ですが、買い手とプラットフォームは厳格な要件として扱います。実際の立証は二つの書類です。範囲証明書（SC）はその工場が当該の認証製品を作れることを示し、取引証明書（TC）は出荷ごとに数量と再生比率を証明して購買発注書につなぎます。最も多い欠落は「SC はあるが TC がない」ケースで、袋に GRS マークはあるものの、そのロットの TC が出てきません。二つ目は数量の不一致です。TC が 3,000 kg、請求書が 5,000 kg なら、2,000 kg は監査者から見て未証明の再生含有率です。EU はさらに一段加え、EN 15343 で再生含量を廃棄物の発生源まで遡ることを求めます。EuCertPlast などの監査はこの線を確認します。",
        "ko": "GRS는 재생 함량 20% 이상, RCS는 5% 이상에서 인증합니다. 둘 다 자발적 표준이지만 구매자와 플랫폼은 사실상의 필수 요건으로 다룹니다. 실제 입증은 두 문서가 합니다. 범위 증명서(SC)는 해당 공장이 그 인증 제품을 만들 수 있음을 보여 주고, 거래 증명서(TC)는 선적마다 수량과 재생 비율을 증명해 구매발주서에 연결합니다. 가장 흔한 결손은 SC는 있으나 TC가 없는 경우로, 봉투에는 GRS 마크가 있지만 해당 로트의 TC가 없습니다. 두 번째는 수량 불일치입니다. TC에 3,000 kg, 인보이스에 5,000 kg이면 2,000 kg은 감사자 눈에 미증명 재생 함량입니다. EU는 한 겹 더 요구합니다. EN 15343은 재생 함량을 폐기물 발생원까지 추적하도록 하며, EuCertPlast 같은 심사가 이 선을 확인합니다.",
    }),
    ("h2", {
        "zh": "四、紙：授權在印廠，不在紙廠",
        "en": "4. Paper: the licence sits with the printer, not the mill",
        "fr": "4. Papier : la licence est chez l'imprimeur, pas à la papeterie",
        "es": "4. Papel: la licencia está en el impresor, no en la papelera",
        "ja": "4. 紙：ライセンスは印刷会社にあり、製紙工場にはない",
        "ko": "4. 종이: 라이선스는 인쇄사에 있고 제지 공장에 없다",
    }),
    ("p", {
        "zh": "FSC 有三種標籤，含義不同：FSC 100% 全部纖維來自認證林，FSC Recycled 要求 100% 回收纖維，FSC Mix 則是認證纖維、回收纖維與受控木材的混合。供應鏈端的鏈式監管依 FSC-STD-40-004，商標使用另受 FSC-STD-50-001 規範：品牌若要在自己投放市場的包裝上印 FSC 標誌，通常需要自己持有商標許可，或由印廠在其證書與許可下承接並出具授權文件。採購時要核對三件事：發票上的 FSC 證書號與有效期、送貨單上的 FSC 聲稱、以及實際印在吊牌上的標籤版本是否與文件一致。三者只要有一項對不上，這個聲稱在審核裡就站不住。",
        "en": "FSC has three labels with different meanings: FSC 100% means all fibre from certified forests, FSC Recycled requires 100 percent recovered fibre, and FSC Mix blends certified, recycled and controlled wood. Chain of custody on the supply side follows FSC-STD-40-004, while trademark use is governed separately by FSC-STD-50-001: a brand that prints the FSC mark on packaging it places on the market usually needs its own trademark licence, or the printer must produce under its certificate and licence and issue the authorisation. Check three things at purchase: the FSC certificate number and expiry on the invoice, the FSC claim on the delivery note, and whether the label version actually printed on the hang tag matches the paperwork. If one of the three does not line up, the claim does not survive review.",
        "fr": "FSC compte trois labels aux sens différents : FSC 100 % signifie toutes fibres issues de forêts certifiées, FSC Recycled exige 100 % de fibres récupérées, et FSC Mix mélange fibres certifiées, recyclées et bois contrôlé. La chaîne de contrôle côté fournisseur suit FSC-STD-40-004, l'usage de la marque relevant de FSC-STD-50-001 : une marque qui imprime le logo FSC sur un emballage qu'elle met sur le marché doit en principe détenir sa propre licence, ou l'imprimeur produit sous son certificat et sa licence et délivre l'autorisation. Vérifiez trois points à l'achat : numéro et validité du certificat sur la facture, mention FSC sur le bon de livraison, et version du label réellement imprimée sur l'étiquette. Si l'un des trois ne concorde pas, l'allégation ne tient pas en audit.",
        "es": "FSC tiene tres etiquetas con significados distintos: FSC 100 % significa toda la fibra de bosques certificados, FSC Recycled exige un 100 % de fibra recuperada, y FSC Mix mezcla fibra certificada, reciclada y madera controlada. La cadena de custodia en el proveedor sigue FSC-STD-40-004, mientras el uso de la marca se rige por FSC-STD-50-001: una marca que imprime el logo FSC en envases que pone en el mercado normalmente necesita su propia licencia, o el impresor produce bajo su certificado y licencia y emite la autorización. Compruebe tres cosas al comprar: número y vigencia del certificado en la factura, la declaración FSC en el albarán y si la versión del sello impresa coincide con los papeles. Si una de las tres no cuadra, la alegación no sobrevive a la revisión.",
        "ja": "FSC には意味の異なる三つのラベルがあります。FSC 100% は全繊維が認証林由来、FSC Recycled は回収繊維 100%、FSC Mix は認証材・回収材・管理木材の混合です。供給側の CoC は FSC-STD-40-004 に従い、商標使用は FSC-STD-50-001 で別に規律されます。自社が市場に出す包装に FSC マークを印刷するブランドは、通常みずからの商標ライセンスが必要か、印刷会社が自社の証明書とライセンスの下で受託し授権書を発行する必要があります。発注時に三つを確認してください。請求書の証明書番号と有効期限、納品書の FSC 表示、そして吊り札に実際に印刷されたラベルの版が書類と一致するか。一つでも合わなければ、その表示は審査で持ちません。",
        "ko": "FSC에는 의미가 다른 세 가지 라벨이 있습니다. FSC 100%는 모든 섬유가 인증림에서, FSC Recycled는 회수 섬유 100%, FSC Mix는 인증재·재생재·관리목재의 혼합입니다. 공급 측 CoC는 FSC-STD-40-004를 따르고, 상표 사용은 FSC-STD-50-001로 별도 규율됩니다. 자사가 시장에 내놓는 포장에 FSC 마크를 인쇄하는 브랜드는 보통 자체 상표 라이선스가 필요하거나, 인쇄사가 자사 증명서와 라이선스 아래 수주하고 승인서를 발급해야 합니다. 구매 시 세 가지를 확인하십시오. 인보이스의 FSC 증명서 번호와 유효기간, 납품서의 FSC 표시, 그리고 행택에 실제 인쇄된 라벨 버전이 서류와 일치하는지. 하나라도 맞지 않으면 그 표시는 심사에서 버티지 못합니다.",
    }),
    ("h2", {
        "zh": "五、標章不會替你滿足的當地規則",
        "en": "5. The local rules the badge does not replace",
        "fr": "5. Les règles locales que le badge ne remplace pas",
        "es": "5. Las normas locales que la insignia no sustituye",
        "ja": "5. バッジが代わりにならない現地規則",
        "ko": "5. 배지가 대신해 주지 않는 현지 규칙",
    }),
    ("p", {
        "zh": "通過認證不等於可以出貨。歐盟：包裝須符合 PPWR（Regulation (EU) 2025/40）的設計與標示要求，法國另有 Triman 分選標誌，德國要 VerpackG／LUCID 註冊，西班牙依 Ley 7/2022 與 Real Decreto 1055/2022 把袋類納入統一分選。日本：《家庭用品品質表示法》要求日文標示組成（混用率）與取扱表示，尺寸以 cm 表示；《プラスチック資源循環法》則管一次性塑料的削減。韓國：包裝的分類排放標示是法定義務，環保表述受《表示廣告法》約束，尺碼用韓國規格（예: 66、77 號）。中國：GB/T 40006 系列管再生塑料分級，電商包裝另有快遞封裝用品要求。這些義務與 Amazon 的標章是兩套系統，缺一項，貨到不了架上。",
        "en": "Certification is not a shipping pass. EU: packaging must meet the design and labelling requirements of PPWR, Regulation (EU) 2025/40, with the Triman mark in France, VerpackG and LUCID registration in Germany, and bag collection under Ley 7/2022 and Real Decreto 1055/2022 in Spain. Japan requires composition, mixing ratio and care labelling in Japanese under the Household Goods Quality Labelling Act, with sizes stated in cm, while the Plastic Resource Circulation Act governs single-use plastic reduction. Korea makes the separate-discharge mark a legal duty, polices environmental wording under its labelling and advertising act, and sizes follow Korean designations. China grades recycled plastics under the GB/T 40006 series, with separate rules for e-commerce parcel packaging. These are different systems from Amazon's badge, and missing one stops the goods at the shelf.",
        "fr": "Une certification n'est pas un laissez-passer. UE : l'emballage doit respecter les exigences de conception et d'étiquetage du PPWR, règlement (UE) 2025/40, avec la marque Triman en France, l'enregistrement VerpackG et LUCID en Allemagne, et la collecte des sacs selon la Ley 7/2022 et le Real Decreto 1055/2022 en Espagne. Le Japon impose composition, taux de mélange et entretien en japonais via la loi sur l'étiquetage des articles ménagers, tailles en cm, la loi sur la circulation des ressources plastiques encadrant le jetable. La Corée fait du marquage de tri une obligation, surveille les formulations environnementales par sa loi sur l'étiquetage et la publicité, et utilise ses propres tailles. La Chine classe les plastiques recyclés selon GB/T 40006, avec des règles propres aux colis e-commerce. Autant de systèmes distincts du badge : il en manque un et la marchandise s'arrête en rayon.",
        "es": "Una certificación no es un salvoconducto. UE: el envase debe cumplir diseño y etiquetado del PPWR, Reglamento (UE) 2025/40, con la marca Triman en Francia, registro VerpackG y LUCID en Alemania, y recogida de bolsas según Ley 7/2022 y Real Decreto 1055/2022 en España. Japón exige composición, porcentaje de mezcla y cuidado en japonés vía la ley de etiquetado de artículos domésticos, tallas en cm, y la ley de circulación de recursos plásticos regula el usar y tirar. Corea convierte la marca de vertido separado en obligación, vigila las expresiones ambientales con su ley de etiquetado y publicidad, y usa sus propias tallas. China clasifica plásticos reciclados según GB/T 40006, con reglas propias para paquetería de comercio electrónico. Son sistemas distintos de la insignia: si falta uno, la mercancía se detiene en el lineal.",
        "ja": "認証は出荷許可証ではありません。EU では包装が PPWR（Regulation (EU) 2025/40）の設計・表示要件を満たす必要があり、フランスは Triman、ドイツは VerpackG と LUCID 登録、スペインは Ley 7/2022 と Real Decreto 1055/2022 で袋を統一分別回収に載せます。日本は家庭用品品質表示法により組成（混用率）と取扱表示を日本語で、サイズは cm で示し、プラスチック資源循環法がワンウェイ削減を扱います。韓国は分別排出表示を義務とし、環境表現を表示広告法で規制し、寸法は韓国サイズ表記を用います。中国は GB/T 40006 シリーズで再生プラスチックを格付けし、EC 荷物には別の規定があります。いずれもバッジとは別系統で、一つ欠ければ棚に載りません。",
        "ko": "인증은 출하 허가증이 아닙니다. EU에서는 포장이 PPWR(Regulation (EU) 2025/40)의 설계·표시 요건을 충족해야 하고, 프랑스는 Triman, 독일은 VerpackG와 LUCID 등록, 스페인은 Ley 7/2022와 Real Decreto 1055/2022로 봉투를 통합 분리배출에 넣습니다. 일본은 가정용품품질표시법에 따라 조성(혼용률)과 취급 표시를 일본어로, 사이즈는 cm로 표기하며, 플라스틱 자원순환법이 일회용 감축을 다룹니다. 한국은 분리배출 표시를 의무로 두고 환경 표현을 표시광고법으로 규제하며, 치수는 한국 사이즈 표기를 씁니다. 중국은 GB/T 40006 시리즈로 재생 플라스틱을 등급화하고 전자상거래 택배 포장에 별도 규정을 둡니다. 모두 배지와 다른 체계이며, 하나가 빠지면 매대에 오르지 못합니다.",
    }),
    ("callout", {
        "zh": "標章不證明環保性能，只證明程序。同一條 listing 換一家吹膜廠、換一家印廠，舊的範圍證書就不再覆蓋，必須重開交易證書；這也是為什麼「換供應商先問證書範圍」比「先比價格」更省事。",
        "en": "The badge does not prove environmental performance, only process. Change the film plant or the printer behind a listing and the old scope certificate no longer covers it, so a new transaction certificate is required. That is why asking for the certificate scope before comparing price saves more time than it costs.",
        "fr": "Le badge ne prouve pas une performance environnementale, seulement un processus. Changer de souffleur ou d'imprimeur derrière une fiche rend le certificat de portée caduc : il faut un nouveau certificat de transaction. D'où l'intérêt de demander le périmètre du certificat avant de comparer les prix.",
        "es": "La insignia no prueba desempeño ambiental, solo proceso. Cambiar la planta de film o el impresor detrás de una ficha deja obsoleto el certificado de alcance y exige un certificado de transacción nuevo. Por eso pedir el alcance del certificado antes de comparar precio ahorra más de lo que cuesta.",
        "ja": "バッジが証明するのは工程であり、環境性能ではありません。出品の背後でフィルム工場や印刷会社を変えれば範囲証明書は対象外になり、新しい取引証明書が必要です。価格比較の前に証明書の範囲を確認するほうが、結局は安くつきます。",
        "ko": "배지는 환경 성과가 아니라 공정을 증명합니다. 리스팅 뒤의 필름 공장이나 인쇄사를 바꾸면 기존 범위 증명서가 더는 적용되지 않아 새 거래 증명서가 필요합니다. 가격 비교 전에 증명서 범위를 확인하는 편이 결과적으로 더 저렴합니다.",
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
        {"zh": "<a href='certification-claims-label-guide.html'>認證標誌怎麼印：誰的證書、誰的責任</a>",
         "en": "<a href='certification-claims-label-guide.html'>Printing certification marks: whose certificate, whose liability</a>",
         "fr": "<a href='certification-claims-label-guide.html'>Imprimer les marques de certification : quel certificat, quelle responsabilité</a>",
         "es": "<a href='certification-claims-label-guide.html'>Imprimir sellos de certificación: qué certificado y qué responsabilidad</a>",
         "ja": "<a href='certification-claims-label-guide.html'>認証マークの印刷：誰の証明書、誰の責任</a>",
         "ko": "<a href='certification-claims-label-guide.html'>인증 마크 인쇄: 누구의 증명서, 누구의 책임</a>"},
        {"zh": "<a href='recycled-content-claims-trims-grs-rcs.html'>再生含量聲稱：GRS 與 RCS 的差別</a>",
         "en": "<a href='recycled-content-claims-trims-grs-rcs.html'>Recycled content claims: GRS versus RCS</a>",
         "fr": "<a href='recycled-content-claims-trims-grs-rcs.html'>Allégations de contenu recyclé : GRS ou RCS</a>",
         "es": "<a href='recycled-content-claims-trims-grs-rcs.html'>Alegaciones de contenido reciclado: GRS o RCS</a>",
         "ja": "<a href='recycled-content-claims-trims-grs-rcs.html'>再生含有率の表示：GRS と RCS の違い</a>",
         "ko": "<a href='recycled-content-claims-trims-grs-rcs.html'>재생 함량 표시: GRS와 RCS의 차이</a>"},
        {"zh": "<a href='fsc-certified-hang-tags.html'>FSC 吊牌：100%、Mix 與 Recycled 的差別</a>",
         "en": "<a href='fsc-certified-hang-tags.html'>FSC hang tags: 100%, Mix and Recycled compared</a>",
         "fr": "<a href='fsc-certified-hang-tags.html'>Étiquettes FSC : 100 %, Mix et Recycled</a>",
         "es": "<a href='fsc-certified-hang-tags.html'>Etiquetas FSC: 100 %, Mix y Recycled</a>",
         "ja": "<a href='fsc-certified-hang-tags.html'>FSC 吊り札：100%・Mix・Recycled の違い</a>",
         "ko": "<a href='fsc-certified-hang-tags.html'>FSC 행택: 100%·Mix·Recycled 비교</a>"},
        {"zh": "<a href='amazon-fba-apparel-packaging-guide.html'>Amazon FBA 服裝包裝：袋規、標籤與入倉規則</a>",
         "en": "<a href='amazon-fba-apparel-packaging-guide.html'>Amazon FBA apparel packaging: bags, labels and inbound rules</a>",
         "fr": "<a href='amazon-fba-apparel-packaging-guide.html'>Emballage FBA : sacs, étiquettes et règles d'entrée</a>",
         "es": "<a href='amazon-fba-apparel-packaging-guide.html'>Embalaje FBA: bolsas, etiquetas y reglas de entrada</a>",
         "ja": "<a href='amazon-fba-apparel-packaging-guide.html'>Amazon FBA 衣料包装：袋・ラベル・入庫規則</a>",
         "ko": "<a href='amazon-fba-apparel-packaging-guide.html'>Amazon FBA 의류 포장: 봉투·라벨·입고 규칙</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把要申請的認證、輔料品類與生產工廠告訴我們，我們回一份證據清單：每個項目由誰持證、要開哪張交易證書、包裝上該印哪一版標誌。",
            "en": "Tell us the certification you are applying for, the trims involved and where they are made, and we return an evidence list: who holds each certificate, which transaction certificate to request, and which label version belongs on the packaging.",
            "fr": "Indiquez la certification visée, les accessoires concernés et leur lieu de production : nous renvoyons une liste de preuves — qui détient chaque certificat, quel certificat de transaction demander, et quelle version de label imprimer.",
            "es": "Indique la certificación que solicita, los complementos implicados y dónde se fabrican: devolvemos una lista de pruebas, quién posee cada certificado, qué certificado de transacción pedir y qué versión del sello imprimir.",
            "ja": "申請する認証、対象の副資材、生産工場をお知らせください。証拠リストを返します。各証明書の保有者、取るべき取引証明書、包装に印刷すべきラベルの版まで整理します。",
            "ko": "신청할 인증, 대상 부자재, 생산 공장을 알려주시면 증빙 목록을 회신합니다. 항목별 보유자, 요청할 거래 증명서, 포장에 인쇄할 라벨 버전까지 정리합니다.",
        },
        "btn": {"zh": "索取認證證據清單", "en": "Request a certification evidence list", "fr": "Demander une liste de preuves",
                "es": "Pedir una lista de pruebas", "ja": "認証証拠リストを依頼", "ko": "인증 증빙 목록 요청"},
    }),
]

slug = "amazon-climate-pledge-friendly-trims-evidence"
html = render(BODY2)
html = '  <section class="article-body">\n    <div class="container">\n\n' + html + "\n\n    </div>\n  </section>"
build_page(slug, T2, D2, CAT2, H1_2, M, html, "blog/%s.html" % slug)
print("  EN title len:", len(T2["en"]), "| EN desc len:", len(D2["en"]))
