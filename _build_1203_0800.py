# -*- coding: utf-8 -*-
"""2026-12-03 08:00 每日 FAQ（环保×辅料）两篇：
① EUDR 与纸制吊牌/纸袋的尽职调查（环保法规与合规）
   slug = eudr-paper-hang-tags-due-diligence
② 环保拉链选型：链带/齿/拉头分段（环保材料与工艺）
   slug = eco-friendly-zipper-material-guide
英文主稿 → zh/fr/es/ja/ko 从英文翻译。de/pt 已下线，不生成。
"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
TEMPLATE = "blog/cbam-metal-trims-carbon-data.html"
OLD_TITLE_ZH = "CBAM 與金屬輔料：鋼製鈕扣、鉚釘與氣眼的碳數據怎麼給"
OLD_SLUG = "cbam-metal-trims-carbon-data"


def T(zh, en, fr, es, ja, ko):
    return {"zh": zh, "en": en, "fr": fr, "es": es, "ja": ja, "ko": ko}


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
        elif kind == "cta":
            pd, bd = data["p"], data["btn"]
            out.append('      <div class="cta-box">')
            out.append('        <p %s>%s</p>' % (A(pd), esc(pd["zh"])))
            out.append('        <a class="cta-btn" href="../contact.html" %s>%s</a>' % (A(bd), esc(bd["zh"])))
            out.append('      </div>')
    return "\n".join(out)


def build_page(slug, title, desc, crumb_cat, h1, meta_line, body_html, out_path):
    t = open(TEMPLATE, encoding="utf-8").read()
    body_html = body_html.rstrip()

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


M = T("泰閣包裝 · 更新於 2026年12月3日",
      "By TAGE Packaging · Updated December 3, 2026",
      "Par TAGE Packaging · Mis à jour le 3 décembre 2026",
      "Por TAGE Packaging · Actualizado el 3 de diciembre de 2026",
      "泰閣包装 · 2026年12月3日更新",
      "TAGE 패키징 · 2026년 12월 3일 업데이트")

# =====================================================================
# ① EUDR × 紙質吊牌 / 紙袋
# =====================================================================
T1 = T("EUDR 與紙質吊牌：FSC 證書之外，買家還要地塊座標",
       "Custom FSC Hang Tags Under EUDR: Due Diligence Data for Suppliers | TAGE",
       "Étiquettes papier FSC et EUDR : les données à fournir | TAGE",
       "Etiquetas de papel FSC y EUDR: datos de diligencia debida | TAGE",
       "EUDRと紙製吊り札：FSC証明書の先に求められる区画座標｜TAGE",
       "EUDR와 종이 행택: FSC 인증서 너머 요구되는 필지 좌표 | TAGE")

D1 = T("EUDR 覆蓋原生木漿製的紙吊牌與紙袋，100% 再生紙板一般不在範圍。買家會要哪五項資料、為什麼 FSC 證書不等於盡職調查，以及混入原生漿後整批回到範圍的判法。",
       "EUDR covers virgin-fibre paper hang tags and bags, not recycled board. Five data points buyers request, and why an FSC certificate is not due diligence.",
       "L'EUDR couvre les étiquettes et sacs en papier de fibre vierge, pas le carton 100 % recyclé. Les cinq données exigées par l'acheteur et pourquoi le FSC ne suffit pas.",
       "El EUDR cubre etiquetas y bolsas de papel de fibra virgen, no el cartón reciclado. Los cinco datos que pide el comprador y por qué el FSC no basta.",
       "EUDRはバージン繊維の紙製吊り札と紙袋が対象で、100%再生紙は原則対象外です。買い手が求める五つのデータと、FSCだけでは尽職調査にならない理由を整理します。",
       "EUDR은 신규 섬유 종이 행택과 종이봉투가 대상이며 100% 재생 판지는 대체로 제외됩니다. 바이어가 요구하는 다섯 가지 자료와 FSC만으로는 실사가 되지 않는 이유를 정리합니다.")

CAT1 = T("環保法規與合規", "Regulation and Compliance", "Réglementation et conformité",
         "Normativa y cumplimiento", "環境規制とコンプライアンス", "환경 규제와 컴플라이언스")

H1_1 = T("為什麼一張紙吊牌會被海關問到地塊座標",
         "Why a Paper Hang Tag Can Trigger a Plot Coordinate Request",
         "Pourquoi une étiquette papier peut déclencher une demande de coordonnées de parcelle",
         "Por qué una etiqueta de papel puede provocar una petición de coordenadas de parcela",
         "紙の吊り札が区画座標を求められる理由",
         "종이 행택이 필지 좌표를 요구받는 이유")

BODY1 = [
    ("p", T(
        "從 2025 年 12 月 30 日起，歐盟森林砍伐條例（EUDR）對大型營運者生效，而吊牌用紙就在範圍內。一張用原生木漿做的客製 FSC 吊牌或紙袋，現在要帶著盡職調查聲明走，聲明編號必須在清關前送到歐盟進口商手上。多數供應商一天內能給 FSC 證書；幾乎沒有幾家能給出證書背後的地塊座標，差距就在這裡。",
        "Since 30 December 2025 the EU deforestation regulation (EUDR) has applied to large operators, and the paper in a hang tag is inside its scope. A custom FSC hang tag or paper bag made from virgin wood pulp now travels with a due diligence statement, and that reference number must reach the EU importer before the goods clear. Most suppliers can send an FSC certificate within a day. Very few can send the plot coordinates behind it, and that gap is the whole problem.",
        "Depuis le 30 décembre 2025, le règlement européen sur la déforestation (EUDR) s'applique aux grands opérateurs, et le papier d'une étiquette est concerné. Une étiquette FSC ou un sac en papier de fibre vierge voyage désormais avec une déclaration de diligence raisonnée, dont la référence doit parvenir à l'importateur européen avant le dédouanement. La plupart des fournisseurs envoient un certificat FSC en une journée ; très peu fournissent les coordonnées des parcelles derrière ce certificat.",
        "Desde el 30 de diciembre de 2025 el reglamento europeo sobre deforestación (EUDR) se aplica a los grandes operadores, y el papel de una etiqueta entra en su ámbito. Una etiqueta FSC o una bolsa de papel de fibra virgen viaja ahora con una declaración de diligencia debida, y su referencia debe llegar al importador europeo antes del despacho. Casi todos los proveedores envían un certificado FSC en un día; muy pocos envían las coordenadas de las parcelas que hay detrás.",
        "2025年12月30日から、EU森林破壊規則（EUDR）は大規模事業者に適用され、吊り札の紙も対象です。バージン材のFSC吊り札や紙袋はデューデリジェンス声明とともに流通し、その参照番号を通関前にEU輸入者へ届ける必要があります。FSC証明書は一日で出せても、その背後の区画座標を出せる供給者はほとんどいません。",
        "2025년 12월 30일부터 EU 산림파괴규정(EUDR)이 대규모 사업자에 적용되며 행택용 종이도 대상입니다. 신규 목재 펄프로 만든 FSC 행택이나 종이봉투는 이제 실사 선언과 함께 유통되고, 그 참조번호는 통관 전에 EU 수입자에게 전달되어야 합니다. 대부분의 공급자는 FSC 인증서를 하루 만에 보내지만, 그 뒤의 필지 좌표를 보내는 곳은 거의 없습니다.")),

    ("h2", T("一、EUDR 到底管不管一張吊牌",
             "1. Does EUDR Actually Reach a Paper Hang Tag?",
             "1. L'EUDR concerne-t-il vraiment une étiquette ?",
             "1. ¿El EUDR llega de verdad a una etiqueta?",
             "1. EUDRは吊り札に本当に適用されるのか",
             "1. EUDR이 행택까지 적용되는가")),

    ("p", T(
        "條例 (EU) 2023/1115 的附件一名單按 CN 海關碼寫，不按產品名寫：第 47 章的紙漿與第 48 章的紙、紙板及其製品在範圍內，第 49 章的印刷品（書籍、雜誌、宣傳冊）不在。一張 350 g/m² 紙板印的吊牌、一只扭繩提手的紙袋，都落在第 48 章。兩個日期要記住：大型營運者 2025 年 12 月 30 日、微型與小型企業 2026 年 6 月 30 日，這是 (EU) 2024/3234 延後一年後的結果。申報義務在歐盟進口商身上，但資料只存在於紙廠——所以最後還是要從你這裡出來。",
        "Annex I of Regulation (EU) 2023/1115 is written in CN codes, not product names: pulp of Chapter 47 and paper, paperboard and articles thereof of Chapter 48 are inside, while printed products of Chapter 49 — books, magazines, brochures — are outside. A hang tag printed on 350 g/m² board, or a paper bag with a twisted handle, sits in Chapter 48. Two dates matter: 30 December 2025 for large operators and 30 June 2026 for micro and small enterprises, after the one-year postponement in Regulation (EU) 2024/3234. The filing duty sits with the EU importer, but the data only exists at the paper mill, so it still has to come through you.",
        "L'annexe I du règlement (UE) 2023/1115 est rédigée en codes NC, pas en noms de produits : la pâte du chapitre 47 et le papier, carton et ouvrages en ces matières du chapitre 48 sont visés, tandis que les imprimés du chapitre 49 — livres, revues, brochures — ne le sont pas. Une étiquette imprimée sur carton 350 g/m² ou un sac à poignée torsadée relèvent du chapitre 48. Deux dates comptent : 30 décembre 2025 pour les grands opérateurs, 30 juin 2026 pour les micro et petites entreprises, après le report d'un an du règlement (UE) 2024/3234. L'obligation de déclaration pèse sur l'importateur, mais la donnée n'existe qu'à la papeterie : elle doit donc passer par vous.",
        "El anexo I del Reglamento (UE) 2023/1115 está redactado en códigos NC, no en nombres de producto: la pasta del capítulo 47 y el papel, cartón y sus manufacturas del capítulo 48 están dentro, mientras que los impresos del capítulo 49 —libros, revistas, folletos— quedan fuera. Una etiqueta impresa en cartón de 350 g/m² o una bolsa de papel con asa retorcida pertenecen al capítulo 48. Dos fechas importan: 30 de diciembre de 2025 para grandes operadores y 30 de junio de 2026 para micro y pequeñas empresas, tras el aplazamiento de un año del Reglamento (UE) 2024/3234. La obligación de declarar recae en el importador, pero el dato solo existe en la fábrica de papel: tiene que llegar por usted.",
        "規則 (EU) 2023/1115 の附属書 I は製品名ではなく CN コードで書かれています。第47類のパルプ、第48類の紙・板紙およびその製品が対象で、第49類の印刷物（書籍・雑誌・パンフレット）は対象外です。350 g/m² の板紙に印刷した吊り札も、より縄手を付けた紙袋も第48類に入ります。押さえるべき日付は二つ、大規模事業者が2025年12月30日、零細・中小企業が2026年6月30日で、これは規則 (EU) 2024/3234 による一年延期後の日程です。申告義務はEU輸入者にありますが、データは製紙工場にしかなく、結局あなたを通って出てきます。",
        "규정 (EU) 2023/1115의 부속서 I은 품목명이 아니라 CN 코드로 쓰여 있습니다. 제47류 펄프와 제48류 종이·판지 및 그 제품은 대상이고, 제49류 인쇄물(서적·잡지·브로슈어)은 제외입니다. 350 g/m² 판지에 인쇄한 행택도, 꼰 손잡이를 단 종이봉투도 제48류입니다. 기억할 날짜는 두 개로, 대규모 사업자 2025년 12월 30일, 영세·중소기업 2026년 6월 30일이며 규정 (EU) 2024/3234의 1년 연기 결과입니다. 신고 의무는 EU 수입자에게 있지만 데이터는 제지 공장에만 있어 결국 공급자를 거쳐 나옵니다.")),

    ("h2", T("二、再生紙不在範圍，混入一點原生漿就整批回來",
             "2. Recycled Board Is Out of Scope, Until You Add Virgin Pulp",
             "2. Le carton recyclé est hors champ, jusqu'au moindre apport de fibre vierge",
             "2. El cartón reciclado queda fuera, hasta que añade fibra virgen",
             "2. 再生紙は対象外、ただしバージン材を混ぜた瞬間に戻る",
             "2. 재생 판지는 제외, 신규 펄프를 섞으면 다시 대상")),

    ("p", T(
        "這條對輔料供應商最有用：完全由回收纖維製成的產品，依歐委會指引與業界解讀視為不在範圍，因為沒有為它砍樹。但只要為強度或厚度加入一小部分原生漿，整個產品就回到範圍，而且需要地塊級資料。實務上 FSC Recycled 100% 紙板站一邊，FSC Mix 紙板站另一邊；90% 消費後回收（PCR）加一層原生面紙的吊牌，是完全在範圍內。纖維組成可以驗，不必相信：ISO 9184（紙與紙板的纖維配比分析）與 TAPPI T 401 用顯微鏡區分機械漿與化學漿、原生與回收纖維。",
        "This is the most useful sentence in the regulation for a trim supplier: a product made entirely from recovered fibre is treated as out of scope under Commission guidance, because no tree was felled for it. Add even a small share of virgin pulp for strength or bulk and the whole product returns to scope with plot-level data required. In practice FSC Recycled 100% board sits on one side and FSC Mix board on the other; a tag that is 90 percent post-consumer recycled with a virgin top ply is fully in scope. Fibre furnish can be tested rather than believed: ISO 9184, fibre furnish analysis of paper and board, and TAPPI T 401 separate mechanical from chemical pulp and virgin from recovered fibre under the microscope.",
        "C'est la phrase la plus utile du règlement pour un fournisseur : un produit entièrement fabriqué à partir de fibres récupérées est considéré comme hors champ selon les orientations de la Commission, car aucun arbre n'a été abattu pour lui. Ajoutez une faible part de fibre vierge pour la résistance ou l'épaisseur et tout le produit revient dans le champ, avec des données au niveau de la parcelle. En pratique, le carton FSC Recycled 100 % est d'un côté et le carton FSC Mix de l'autre ; une étiquette à 90 % de fibres post-consommation avec une couche vierge est pleinement concernée. La composition fibreuse se vérifie : ISO 9184 (analyse de la composition fibreuse du papier et du carton) et TAPPI T 401 distinguent pâte mécanique et chimique, fibre vierge et récupérée, au microscope.",
        "Es la frase más útil del reglamento para un proveedor: un producto fabricado íntegramente con fibra recuperada se considera fuera del ámbito según las orientaciones de la Comisión, porque no se taló ningún árbol para él. Basta añadir una pequeña parte de fibra virgen por resistencia o cuerpo para que todo el producto vuelva al ámbito con datos a nivel de parcela. En la práctica, el cartón FSC Recycled 100 % está a un lado y el FSC Mix al otro; una etiqueta con 90 % de fibra posconsumo y una capa virgen está plenamente incluida. La composición fibrosa se ensaya: ISO 9184 (análisis de composición fibrosa de papel y cartón) y TAPPI T 401 separan pasta mecánica de química y fibra virgen de recuperada al microscopio.",
        "供給者にとって最も実務的な一文です。回収繊維だけで作られた製品は、木を伐っていないため、欧州委員会の指針と業界の解釈では対象外とされます。しかし強度や厚みのためにバージン材を少しでも加えると、製品全体が対象に戻り、区画レベルのデータが必要になります。実際には FSC Recycled 100% の板紙と FSC Mix の板紙が両側に分かれ、90% ポストコンシューマー再生にバージン表層を重ねた吊り札は完全に対象です。繊維構成は信じるものではなく試験するもので、ISO 9184（紙・板紙の繊維組成分析）と TAPPI T 401 が顕微鏡下で機械パルプと化学パルプ、バージンと回収繊維を区別します。",
        "공급자에게 가장 실용적인 문장입니다. 회수 섬유만으로 만든 제품은 나무를 베지 않았으므로 유럽위원회 지침과 업계 해석상 제외로 봅니다. 다만 강도나 두께를 위해 신규 펄프를 조금이라도 넣으면 제품 전체가 다시 대상이 되어 필지 단위 자료가 필요합니다. 실제로 FSC Recycled 100% 판지와 FSC Mix 판지가 양쪽에 갈리고, 90% 소비후 재생에 신규 표층을 얹은 행택은 완전히 대상입니다. 섬유 조성은 믿을 것이 아니라 시험할 것이며, ISO 9184(종이·판지 섬유 조성 분석)와 TAPPI T 401이 현미경으로 기계펄프와 화학펄프, 신규와 회수 섬유를 구분합니다.")),

    ("h2", T("三、買家會要的五項資料",
             "3. The Five Data Points a Buyer Will Ask For",
             "3. Les cinq données que l'acheteur demandera",
             "3. Los cinco datos que pedirá el comprador",
             "3. 買い手が求める五つのデータ",
             "3. 바이어가 요구하는 다섯 가지 자료")),

    ("ul", [
        T("樹種與產地國／地區：不是「亞洲漿」，要拉丁學名或商業材種加國家。",
          "Species and country or region of harvest: not Asian pulp, but a commercial species or Latin name plus a country.",
          "Essence et pays ou région de récolte : pas « pâte asiatique », mais une essence commerciale ou un nom latin et un pays.",
          "Especie y país o región de recolección: no pasta asiática, sino una especie comercial o nombre latino más un país.",
          "樹種と産地国・地域：アジアパルプではなく、商業樹種名か学名に国を添えて。",
          "수종과 산지 국가·지역: 아시아 펄프가 아니라 상업 수종명이나 학명에 국가를 붙여야 합니다."),
        T("地塊座標：4 公頃以下給一個點，超過 4 公頃要邊界多邊形，小數點後六位。",
          "Plot geolocation: a single point for plots up to 4 hectares, a boundary polygon above 4 hectares, six decimal places.",
          "Géolocalisation : un point jusqu'à 4 hectares, un polygone au-delà, avec six décimales.",
          "Geolocalización: un punto hasta 4 hectáreas, un polígono por encima, con seis decimales.",
          "区画座標：4 ヘクタール以下は点、超える場合は境界ポリゴン、小数点以下六桁。",
          "필지 좌표: 4헥타르 이하는 점, 초과 시 경계 폴리곤, 소수점 여섯 자리."),
        T("採伐日期或期間：與該批漿的投料時間對得上。",
          "Harvest date or date range: it has to line up with when that pulp lot was consumed.",
          "Date ou période de récolte : elle doit correspondre à la consommation du lot de pâte.",
          "Fecha o periodo de recolección: debe cuadrar con el consumo de ese lote de pasta.",
          "伐採日または期間：そのパルプの投入時期と整合する必要があります。",
          "벌채일 또는 기간: 해당 펄프 로트의 투입 시점과 맞아야 합니다."),
        T("TRACES NT 裡的盡職調查聲明編號：進口商要靠它清關。",
          "The due diligence statement reference filed in TRACES NT: the importer needs it to clear the goods.",
          "La référence de la déclaration de diligence déposée dans TRACES NT : l'importateur en a besoin pour dédouaner.",
          "La referencia de la declaración de diligencia presentada en TRACES NT: el importador la necesita para despachar.",
          "TRACES NT に提出したデューデリジェンス声明の参照番号：輸入者の通関に必要です。",
          "TRACES NT에 제출한 실사 선언 참조번호: 수입자가 통관에 필요로 합니다."),
        T("該聲明覆蓋的數量，要與訂單批號對得上，不能拿別的訂單的聲明來套。",
          "The quantity that statement covers, matched to the order batch — a statement from another order cannot be reused.",
          "La quantité couverte par cette déclaration, rattachée au lot commandé : celle d'une autre commande ne se réutilise pas.",
          "La cantidad cubierta por esa declaración, casada con el lote del pedido: la de otro pedido no se reutiliza.",
          "その声明が覆う数量は発注ロットと対応させること。別注文の声明の流用はできません。",
          "그 선언이 포괄하는 수량은 발주 로트와 맞춰야 하며, 다른 주문의 선언을 돌려쓸 수 없습니다."),
    ]),

    ("h2", T("四、FSC 管的是監管鏈，不是地塊",
             "4. FSC Is Chain of Custody, Not a Plot",
             "4. Le FSC certifie une chaîne de contrôle, pas une parcelle",
             "4. El FSC certifica una cadena de custodia, no una parcela",
             "4. FSCは監管連鎖であり区画ではない",
             "4. FSC는 관리체인이며 필지가 아니다")),

    ("p", T(
        "FSC 產銷監管鏈（CoC）證明纖維在認證體系裡流轉，不攜帶 EUDR 要的地理座標；歐委會指引把自願性認證定位為風險評估的輔助證據，不能替代盡職調查。證書號幾分鐘就能在 info.fsc.org 查到，這一步務必做——報價單上過期或超範圍的證書號很常見。要看的是證書的產品範圍頁，不是封面。另外 FSC Mix 有百分比與信用帳戶的差別：同一個標籤可以代表不同實際投入，所以還是要回到纖維配比與地塊。",
        "FSC chain of custody proves the fibre moved through certified hands; it does not carry the geographic coordinates EUDR asks for, and the Commission's guidance frames voluntary certification as supporting evidence for risk assessment rather than a substitute for due diligence. A certificate number can be verified in minutes at info.fsc.org, and that step is worth the time: expired and out-of-scope certificate numbers are common in trading quotes. Ask for the product scope page of the certificate, not the cover. Note also that FSC Mix distinguishes percentage-based from credit-based claims, so two identical labels can hide different physical inputs — which takes you back to fibre furnish and plots.",
        "La chaîne de contrôle FSC prouve que la fibre a circulé entre des mains certifiées ; elle ne porte pas les coordonnées géographiques exigées par l'EUDR, et les orientations de la Commission présentent la certification volontaire comme un élément d'appréciation du risque, non comme un substitut à la diligence. Un numéro de certificat se vérifie en quelques minutes sur info.fsc.org, et l'étape vaut la peine : les certificats expirés ou hors périmètre abondent dans les devis. Demandez la page de périmètre produits, pas la couverture. À noter : FSC Mix distingue le pourcentage et le système de crédits, donc deux étiquettes identiques peuvent recouvrir des apports physiques différents.",
        "La cadena de custodia FSC prueba que la fibra pasó por manos certificadas; no aporta las coordenadas geográficas que pide el EUDR, y las orientaciones de la Comisión sitúan la certificación voluntaria como apoyo a la evaluación de riesgo, no como sustituto de la diligencia debida. Un número de certificado se verifica en minutos en info.fsc.org y merece la pena: los certificados caducados o fuera de alcance abundan en las cotizaciones. Pida la página de alcance de productos, no la portada. Además, FSC Mix distingue porcentaje de sistema de créditos, así que dos etiquetas idénticas pueden esconder insumos físicos distintos.",
        "FSC の監管連鎖（CoC）は繊維が認証された手を経たことを示しますが、EUDR が求める地理座標は持ちません。欧州委員会の指針は任意認証をリスク評価の補助証拠と位置づけ、デューデリジェンスの代替にはしないとしています。証明書番号は info.fsc.org で数分で確認でき、この一手間は価値があります。見積に期限切れや範囲外の番号が混じるのは珍しくありません。見るのは表紙ではなく製品範囲のページです。FSC Mix にはパーセント方式とクレジット方式の区別があり、同じ表示でも実投入が異なる点にも注意してください。",
        "FSC 관리체인(CoC)은 섬유가 인증된 손을 거쳤음을 증명하지만 EUDR이 요구하는 지리 좌표는 담고 있지 않습니다. 유럽위원회 지침은 자발적 인증을 리스크 평가의 보조 증거로 위치시키고 실사의 대체물로 보지 않습니다. 인증서 번호는 info.fsc.org에서 몇 분이면 확인되며 이 단계는 값을 합니다. 견적서에 만료되거나 범위를 벗어난 번호가 섞이는 일은 흔합니다. 표지가 아니라 제품 범위 페이지를 보십시오. FSC Mix는 비율 방식과 크레딧 방식이 달라 동일한 라벨이 다른 실제 투입을 감출 수 있습니다.")),

    ("h2", T("五、材料對照：哪些要座標，哪些只要聲明",
             "5. Material Map: Which Need Coordinates and Which Need Only a Statement",
             "5. Carte des matières : coordonnées ou simple déclaration",
             "5. Mapa de materiales: coordenadas o simple declaración",
             "5. 素材別の整理：座標が要るもの、声明で足りるもの",
             "5. 소재별 정리: 좌표가 필요한 것과 선언으로 충분한 것")),

    ("table", (
        [
            T("吊牌／紙袋材料", "Tag or bag material", "Matière", "Material", "素材", "소재"),
            T("EUDR 狀態", "EUDR status", "Statut EUDR", "Estado EUDR", "EUDR の扱い", "EUDR 상태"),
            T("要向供應商要什麼", "What to request", "À demander", "Qué pedir", "求める書類", "요구할 서류"),
        ],
        [
            [T("100% 再生紙板（PCR）", "100 percent recycled board", "Carton 100 % recyclé", "Cartón 100 % reciclado", "100%再生板紙", "100% 재생 판지"),
             T("一般不在範圍", "Generally out of scope", "Généralement hors champ", "Generalmente fuera", "原則対象外", "대체로 제외"),
             T("再生含量聲明 + 纖維分析（ISO 9184）", "Recycled content declaration plus fibre analysis to ISO 9184", "Déclaration de contenu recyclé et analyse ISO 9184", "Declaración de contenido reciclado y análisis ISO 9184", "再生含有率の宣言と ISO 9184 の繊維分析", "재생 함량 선언과 ISO 9184 섬유 분석")],
            [T("FSC Mix 紙板（含原生漿）", "FSC Mix board with virgin fibre", "Carton FSC Mix avec fibre vierge", "Cartón FSC Mix con fibra virgen", "バージン材を含む FSC Mix 板紙", "신규 섬유가 든 FSC Mix 판지"),
             T("在範圍，需地塊資料", "In scope, plot data required", "Dans le champ, données de parcelle", "En ámbito, datos de parcela", "対象、区画データが必要", "대상, 필지 자료 필요"),
             T("座標、樹種、產地、DD 編號", "Coordinates, species, origin, DD reference", "Coordonnées, essence, origine, référence DD", "Coordenadas, especie, origen, referencia DD", "座標・樹種・産地・DD 番号", "좌표·수종·산지·DD 번호")],
            [T("FSC Recycled 紙板", "FSC Recycled board", "Carton FSC Recycled", "Cartón FSC Recycled", "FSC Recycled 板紙", "FSC Recycled 판지"),
             T("一般不在範圍", "Generally out of scope", "Généralement hors champ", "Generalmente fuera", "原則対象外", "대체로 제외"),
             T("證書範圍頁 + 再生比例", "Certificate scope page plus recycled share", "Page de périmètre et part recyclée", "Página de alcance y porcentaje reciclado", "証明書の範囲ページと再生比率", "인증서 범위 페이지와 재생 비율")],
            [T("竹漿、農業殘餘纖維", "Bamboo or agricultural residue fibre", "Bambou ou résidus agricoles", "Bambú o residuos agrícolas", "竹パルプ・農業残渣", "대나무·농업 잔재 섬유"),
             T("不在附件一商品清單（仍以報關歸類為準）", "Not listed in Annex I, subject to customs classification", "Non listé à l'annexe I, sous réserve du classement douanier", "No figura en el anexo I, sujeto a clasificación aduanera", "附属書 I の品目に無い（通関判定による）", "부속서 I 품목에 없음(통관 판정 기준)"),
             T("材質聲明與製程說明", "Material declaration and process note", "Déclaration de matière et note de procédé", "Declaración de material y nota de proceso", "材質宣言と工程説明", "재질 선언과 공정 설명")],
            [T("覆膜／貼合紙袋", "Laminated or coated paper bag", "Sac pelliculé ou contrecollé", "Bolsa laminada o estucada", "ラミ・コート紙袋", "라미네이트·코팅 종이봉투"),
             T("紙層在範圍，塑料層另受 PPWR 管", "Paper layer in scope; the plastic layer falls under PPWR", "Couche papier dans le champ ; la couche plastique relève du PPWR", "Capa de papel en ámbito; la capa plástica entra en el PPWR", "紙層は対象、樹脂層は PPWR の対象", "종이층은 대상, 수지층은 PPWR 적용"),
             T("DD 編號 + 可回收性說明", "DD reference plus recyclability note", "Référence DD et note de recyclabilité", "Referencia DD y nota de reciclabilidad", "DD 番号とリサイクル性の説明", "DD 번호와 재활용성 설명")],
        ],
    )),

    ("h2", T("六、怎麼寫進採購單",
             "6. How to Write It Into the Purchase Order",
             "6. Comment l'inscrire dans la commande",
             "6. Cómo incluirlo en el pedido",
             "6. 発注書への書き込み方",
             "6. 발주서에 반영하는 방법")),

    ("p", T(
        "四條條款夠用：一、每批纖維來源（樹種＋產地＋紙廠）；二、每次出貨附上 DD 聲明編號；三、FSC 證書號與產品範圍頁；四、替換通知義務——紙廠換漿源時供應商必須重新告知。成本只談驅動因素：帶地塊可追溯的 FSC 原生紙板有文件成本、交期也更長，因為紙廠要確認漿批；把同一紙廠、同一克重維持兩季，通常比為了一點價差換廠更省。克重上，吊牌常用 300 到 350 g/m²，紙袋用 100 到 150 g/m² 牛皮紙，改規格等於改纖維用量，也等於改申報量。",
        "Four clauses are enough: (1) fibre source per batch, with species, origin and mill; (2) the DD statement reference attached to every shipment; (3) the FSC certificate number plus its product scope page; (4) a substitution notice — if the mill changes pulp source, the supplier must re-notify. Talk in cost drivers, not prices: FSC virgin board with plot traceability carries a documentation cost and a longer lead time, because the mill has to confirm the pulp lot. Holding one mill and one basis weight across two seasons usually costs less than switching mills for a small price gap. On weight, hang tags commonly sit at 300 to 350 g/m² and paper bags at 100 to 150 g/m² kraft; changing the spec changes fibre volume, and therefore the quantity you declare.",
        "Quatre clauses suffisent : (1) l'origine de la fibre par lot, avec essence, provenance et papeterie ; (2) la référence de la déclaration DD jointe à chaque expédition ; (3) le numéro de certificat FSC et sa page de périmètre ; (4) une clause de substitution — si la papeterie change de source de pâte, le fournisseur doit le renotifier. Parlez en facteurs de coût, pas en prix : un carton vierge FSC traçable à la parcelle supporte un coût documentaire et un délai plus long, car la papeterie doit confirmer le lot de pâte. Conserver une même papeterie et un même grammage sur deux saisons coûte généralement moins que changer pour un petit écart de prix. Côté poids, les étiquettes se situent souvent entre 300 et 350 g/m² et les sacs en kraft entre 100 et 150 g/m² : changer la spécification change le volume de fibre, donc la quantité déclarée.",
        "Cuatro cláusulas bastan: (1) origen de la fibra por lote, con especie, procedencia y fábrica; (2) la referencia de la declaración DD adjunta a cada envío; (3) el número de certificado FSC y su página de alcance; (4) una cláusula de sustitución: si la fábrica cambia de fuente de pasta, el proveedor debe volver a notificarlo. Hable de factores de coste, no de precios: el cartón virgen FSC con trazabilidad de parcela soporta un coste documental y un plazo mayor, porque la fábrica debe confirmar el lote de pasta. Mantener una misma fábrica y una misma gramatura durante dos temporadas suele costar menos que cambiar por una pequeña diferencia de precio. En gramaturas, las etiquetas suelen ir de 300 a 350 g/m² y las bolsas de kraft de 100 a 150 g/m²: cambiar la especificación cambia el volumen de fibra y, con él, la cantidad declarada.",
        "条項は四つで足ります。(1) ロットごとの繊維来源（樹種・産地・製紙工場）、(2) 出荷ごとに DD 声明の参照番号を添付、(3) FSC 証明書番号と製品範囲ページ、(4) 代替の通知義務——工場がパルプ来源を変えたら再通知する。コストは価格ではなく要因で語ります。区画まで追える FSC バージン板紙は書類コストと長いリードタイムを伴い、工場がパルプのロットを確認する必要があります。同じ工場と同じ坪量を二季維持するほうが、わずかな価格差で切り替えるより通常は安く済みます。坪量は吊り札 300〜350 g/m²、紙袋はクラフト 100〜150 g/m² が目安で、仕様変更は繊維量、すなわち申告量の変更でもあります。",
        "조항 네 개면 충분합니다. (1) 로트별 섬유 출처(수종·산지·제지 공장), (2) 출하마다 DD 선언 참조번호 첨부, (3) FSC 인증서 번호와 제품 범위 페이지, (4) 대체 통지 의무 — 공장이 펄프 출처를 바꾸면 공급자가 다시 통지해야 합니다. 비용은 가격이 아니라 요인으로 말하십시오. 필지까지 추적되는 FSC 신규 판지는 서류 비용과 긴 리드타임을 동반하며 공장이 펄프 로트를 확인해야 합니다. 같은 공장과 같은 평량을 두 시즌 유지하는 편이 작은 가격차로 공장을 바꾸는 것보다 대개 저렴합니다. 평량은 행택 300~350 g/m², 종이봉투 크라프트 100~150 g/m²가 일반적이며 규격 변경은 섬유량, 즉 신고 수량의 변경입니다.")),

    ("h2", T("七、同一批貨還要過的標示義務",
             "7. The Same Shipment Still Owes Labelling Duties",
             "7. La même expédition doit aussi respecter l'étiquetage",
             "7. El mismo envío también debe cumplir el etiquetado",
             "7. 同じ出荷に残る表示義務",
             "7. 같은 선적에 남는 표시 의무")),

    ("p", T(
        "法國：AGEC 法（loi n° 2020-105）要求在包裝上標示 Triman 分選標誌與材質資訊，《消費法典》另有強制標示與護理標識義務。西班牙：Ley 7/2022 與 Real Decreto 1055/2022 規定生產者責任與標示，袋類要進統一分選體系。日本：《家庭用品品質表示法》要求附著標籤上有組成與取扱表示，另依《合法伐採木材等の流通及び利用の促進に関する法律》確認木材合法性。韓國：依《電器用品及生活用品安全管理法》下的家庭用纖維安全標準在品質標示上寫明混用率與取扱指示，《木材의 지속가능한 이용에 관한 법률》要求合法性確認。中國：《森林法》與中國森林認證（CFCC）管合法性聲稱，GB 5296.4 與 GB/T 8685 管標籤本身要寫什麼。尺寸用 mm、克重用 g/m²，這些會跟文件一起被查。",
        "France: the AGEC law (loi n° 2020-105) requires the Triman sorting mark and material information on packaging, and the Code de la consommation sets mandatory mentions and care marking. Spain: Ley 7/2022 and Real Decreto 1055/2022 set producer responsibility and marking, and bags must feed the unified sorting stream. Japan: the Household Goods Quality Labelling Act requires composition and handling information on an attached label, and the Clean Wood Act asks wood-handling businesses to confirm legality. Korea: the household textile safety standards under the Electrical Appliances and Consumer Products Safety Control Act require fibre content and care instructions on the quality label, and the Act on the Sustainable Use of Timbers requires legality confirmation. China: the Forest Law and the CFCC scheme govern legality claims, while GB 5296.4 and GB/T 8685 fix what the label itself must say. Dimensions are quoted in mm and basis weight in g/m², and both are checked alongside the paperwork.",
        "France : la loi AGEC (loi n° 2020-105) impose la marque Triman et l'information matière sur les emballages, le Code de la consommation fixant les mentions obligatoires et le marquage d'entretien. Espagne : la Ley 7/2022 et le Real Decreto 1055/2022 établissent la responsabilité du producteur et le marquage, les sacs devant rejoindre la filière de tri unifiée. Japon : la loi sur l'étiquetage de qualité des articles à usage domestique exige composition et indications d'entretien sur une étiquette fixée, et la loi sur le bois légal demande aux opérateurs de confirmer la légalité. Corée : les normes de sécurité des textiles domestiques prises sous la loi sur la sécurité des appareils électriques et produits de consommation exigent taux de mélange et instructions d'entretien sur l'étiquette de qualité, la loi sur l'usage durable du bois imposant une confirmation de légalité. Chine : la loi forestière et le référentiel CFCC encadrent les allégations de légalité, GB 5296.4 et GB/T 8685 fixant le contenu de l'étiquette. Les dimensions s'expriment en mm et le grammage en g/m² : les deux sont contrôlés avec le dossier.",
        "Francia: la ley AGEC (loi n° 2020-105) exige la marca Triman y la información de materiales en los envases, y el Code de la consommation fija las menciones obligatorias y el marcado de conservación. España: la Ley 7/2022 y el Real Decreto 1055/2022 establecen la responsabilidad del productor y el etiquetado, y las bolsas deben entrar en el sistema de triaje unificado. Japón: la ley de etiquetado de calidad de artículos de uso doméstico exige composición e indicaciones de manejo en una etiqueta fijada, y la ley de madera legal pide a los operadores confirmar la legalidad. Corea: las normas de seguridad de textiles domésticos dictadas al amparo de la ley de seguridad de aparatos eléctricos y productos de consumo exigen contenido de fibras e instrucciones de cuidado en la etiqueta de calidad, y la ley de uso sostenible de la madera exige confirmación de legalidad. China: la Ley Forestal y el esquema CFCC rigen las alegaciones de legalidad, mientras GB 5296.4 y GB/T 8685 fijan el contenido de la etiqueta. Las medidas van en mm y la gramatura en g/m², y ambas se revisan junto al expediente.",
        "フランス：AGEC 法（loi n° 2020-105）が包装への Triman 分別表示と材質情報を義務づけ、消費法典が強制表示と手入れ表示を定めます。スペイン：Ley 7/2022 と Real Decreto 1055/2022 が生産者責任と表示を規定し、袋は統一分別回収に載せます。日本：家庭用品品質表示法が添付ラベルへの組成と取扱表示を求め、合法伐採木材等の流通及び利用の促進に関する法律が木材合法性の確認を事業者に求めます。韓国：電器用品及び生活用品安全管理法に基づく家庭用繊維安全基準が品質表示への混用率と取扱指示を要求し、木材の持続可能な利用に関する法律が合法性確認を求めます。中国：森林法と CFCC が合法性表示を律し、GB 5296.4 と GB/T 8685 がラベルの記載内容を定めます。寸法は mm、坪量は g/m² で示し、書類と同時に確認されます。",
        "프랑스: AGEC법(loi n° 2020-105)이 포장에 Triman 분리배출 표시와 재질 정보를 요구하고, 소비자법전이 강제 표시와 취급 표시를 정합니다. 스페인: Ley 7/2022와 Real Decreto 1055/2022가 생산자 책임과 표시를 규정하며 봉투는 통합 분리배출 체계로 가야 합니다. 일본: 가정용품품질표시법이 부착 라벨에 조성과 취급 표시를 요구하고, 합법벌채목재 유통법이 사업자에게 목재 합법성 확인을 요구합니다. 한국: 전기용품 및 생활용품 안전관리법에 따른 가정용 섬유 안전기준이 품질 표시에 혼용률과 취급 지시를 요구하고, 목재의 지속가능한 이용에 관한 법률이 합법성 확인을 요구합니다. 중국: 삼림법과 CFCC가 합법성 표시를 규율하고 GB 5296.4와 GB/T 8685가 라벨 기재 내용을 정합니다. 치수는 mm, 평량은 g/m²로 표기하며 서류와 함께 확인됩니다.")),

    ("callout", T(
        "罰則最高可達歐盟年營業額 4%，貨物還可能被邊境扣下。缺一個 DD 編號不是「文件後補」的問題，而是整批貨不能清關的問題——這一點寫進報價單，可以省掉後面幾十封郵件。",
        "Penalties reach up to 4 percent of annual EU turnover, and goods can be stopped at the border. A missing DD reference is not a document to send later; it is a shipment that cannot clear, and writing that sentence into the quotation saves dozens of emails.",
        "Les sanctions atteignent 4 % du chiffre d'affaires annuel dans l'UE et la marchandise peut être bloquée en frontière. Une référence DD manquante n'est pas un document à envoyer plus tard, c'est une expédition qui ne passe pas : l'écrire dans le devis évite des dizaines d'e-mails.",
        "Las sanciones llegan al 4 % de la cifra anual de negocio en la UE y la mercancía puede retenerse en frontera. Una referencia DD ausente no es un documento para enviar después: es un envío que no despacha, y escribirlo en la cotización ahorra decenas de correos.",
        "罰則は EU 年間売上高の最大 4% に達し、貨物が国境で止められることもあります。DD 番号の欠落は「後で送る書類」ではなく、通関できない出荷そのものです。見積に一行書いておけば、その後のメール数十通が消えます。",
        "제재는 EU 연 매출의 최대 4%에 이르고 화물이 국경에서 억류될 수 있습니다. DD 참조번호 누락은 나중에 보낼 서류가 아니라 통관이 안 되는 선적 자체이며, 견적서에 한 줄 적어 두면 이후 수십 통의 메일이 사라집니다.")),

    ("h2", T("相關文章", "Related reading", "Articles liés", "Artículos relacionados", "関連記事", "관련 글")),
    ("ul", [
        T("<a href='fsc-certified-hang-tags.html'>FSC 認證吊牌：CoC 證書怎麼看、怎麼驗</a>",
          "<a href='fsc-certified-hang-tags.html'>FSC certified hang tags: how to read and verify a CoC certificate</a>",
          "<a href='fsc-certified-hang-tags.html'>Étiquettes FSC : lire et vérifier un certificat CoC</a>",
          "<a href='fsc-certified-hang-tags.html'>Etiquetas FSC: leer y verificar un certificado CoC</a>",
          "<a href='fsc-certified-hang-tags.html'>FSC 認証吊り札：CoC 証明書の読み方と確認方法</a>",
          "<a href='fsc-certified-hang-tags.html'>FSC 인증 행택: CoC 인증서 읽기와 검증</a>"),
        T("<a href='recycled-paper-packaging.html'>再生紙包裝：PCR 含量、克重與印刷的取捨</a>",
          "<a href='recycled-paper-packaging.html'>Recycled paper packaging: PCR content, basis weight and print trade-offs</a>",
          "<a href='recycled-paper-packaging.html'>Emballage en papier recyclé : PCR, grammage et impression</a>",
          "<a href='recycled-paper-packaging.html'>Envase de papel reciclado: PCR, gramatura e impresión</a>",
          "<a href='recycled-paper-packaging.html'>再生紙包装：PCR 含有率・坪量・印刷の取捨</a>",
          "<a href='recycled-paper-packaging.html'>재생 종이 포장: PCR 함량·평량·인쇄의 절충</a>"),
        T("<a href='eu-ppwr-packaging-compliance.html'>PPWR 包裝合規：吊牌與包裝袋要改什麼</a>",
          "<a href='eu-ppwr-packaging-compliance.html'>PPWR compliance: what changes for hang tags and bags</a>",
          "<a href='eu-ppwr-packaging-compliance.html'>Conformité PPWR : ce qui change pour étiquettes et sacs</a>",
          "<a href='eu-ppwr-packaging-compliance.html'>Cumplimiento del PPWR: qué cambia en etiquetas y bolsas</a>",
          "<a href='eu-ppwr-packaging-compliance.html'>PPWR 対応：吊り札と袋は何を変えるか</a>",
          "<a href='eu-ppwr-packaging-compliance.html'>PPWR 대응: 행택과 봉투의 변경 사항</a>"),
        T("<a href='recyclable-hang-tags-deinking-guide.html'>可回收吊牌：脫墨測試與回漿表現</a>",
          "<a href='recyclable-hang-tags-deinking-guide.html'>Recyclable hang tags: deinking tests and repulp performance</a>",
          "<a href='recyclable-hang-tags-deinking-guide.html'>Étiquettes recyclables : désencrage et mise en pâte</a>",
          "<a href='recyclable-hang-tags-deinking-guide.html'>Etiquetas reciclables: desentintado y repulpado</a>",
          "<a href='recyclable-hang-tags-deinking-guide.html'>リサイクル可能な吊り札：脱墨試験と離解性</a>",
          "<a href='recyclable-hang-tags-deinking-guide.html'>재활용 가능 행택: 탈묵 시험과 해리성</a>"),
    ]),
    ("cta", {
        "p": T("把吊牌與紙袋的克重、紙種與出口市場發給我們，我們回一份纖維路徑建議：哪些規格要地塊座標、哪些只要再生含量聲明，以及每一項該向紙廠索取哪份文件。",
               "Send your tag and bag basis weights, paper grades and destination market, and we return a fibre-path recommendation: which specs need plot coordinates, which need only a recycled content declaration, and which document to request from the mill for each.",
               "Envoyez les grammages, les papiers et le marché de destination : nous renvoyons une recommandation par filière — quelles spécifications exigent des coordonnées, lesquelles une simple déclaration de contenu recyclé, et quel document demander à la papeterie.",
               "Envíe las gramaturas, los papeles y el mercado destino: devolvemos una recomendación por vía de fibra, qué especificaciones requieren coordenadas, cuáles solo una declaración de contenido reciclado y qué documento pedir a la fábrica.",
               "吊り札と紙袋の坪量・紙種・仕向市場をお送りください。繊維経路の提案として、区画座標が必要な仕様、再生含有率の宣言で足りる仕様、そして各項目で製紙工場に求める書類を整理して返します。",
               "행택과 종이봉투의 평량·지종·수출 시장을 보내주시면 섬유 경로 제안을 회신합니다. 필지 좌표가 필요한 규격, 재생 함량 선언으로 충분한 규격, 각 항목에서 제지 공장에 요구할 서류를 정리합니다."),
        "btn": T("索取纖維路徑建議", "Request a fibre-path recommendation", "Demander une recommandation fibre",
                "Pedir una recomendación de fibra", "繊維経路の提案を依頼", "섬유 경로 제안 요청"),
    }),
]

# =====================================================================
# ② 環保拉鏈選型
# =====================================================================
T2 = T("環保拉鏈怎麼選：鏈帶、齒與拉頭要分開談",
       "Recycled Zippers for Custom Apparel: Tape, Teeth and Slider Specs | TAGE",
       "Fermetures recyclées : ruban, dents et curseur à spécifier séparément | TAGE",
       "Cremalleras recicladas: cinta, dientes y cursor por separado | TAGE",
       "環境配慮ファスナー：テープ・務歯・スライダーを分けて選ぶ｜TAGE",
       "친환경 지퍼 선택: 테이프·치·슬라이더를 나누어 규정하기 | TAGE")

D2 = T("鏈帶用 rPET、齒是尼龍或 POM、拉頭是壓鑄件，三種聚合物寫在一個「環保拉鏈」標籤上等於沒寫。EN 16732 的性能測試、GRS 交易憑證與可替換拉頭的設計順序。",
       "rPET tape, nylon or POM teeth and a die-cast slider: three polymers behind one eco label. EN 16732 tests, GRS certificates and a replaceable slider.",
       "Ruban rPET, dents nylon ou POM et curseur moulé : trois polymères derrière une seule mention d'éco-fermeture. Tests EN 16732, certificats de transaction GRS et curseur remplaçable.",
       "Cinta rPET, dientes de nailon o POM y cursor fundido: tres polímeros bajo una sola etiqueta de cremallera ecológica. Ensayos EN 16732, certificados de transacción GRS y cursor reemplazable.",
       "rPET テープ、ナイロンや POM の務歯、ダイカストのスライダーは三つのポリマーです。EN 16732 の試験、GRS 取引証明書、交換できるスライダーの設計順序を整理します。",
       "rPET 테이프, 나일론 또는 POM 치, 다이캐스트 슬라이더는 세 가지 폴리머입니다. EN 16732 성능 시험, GRS 거래 인증서, 교체 가능한 슬라이더 설계 순서를 정리합니다.")

CAT2 = T("環保材料與工藝", "Sustainable Materials", "Matériaux durables",
         "Materiales sostenibles", "環境配慮素材と加工", "친환경 소재와 공정")

H1_2 = T("一條拉鏈的環保性，藏在四個零件裡",
         "A Zipper's Environmental Case Lives in Four Parts",
         "L'argument écologique d'une fermeture tient à quatre pièces",
         "El argumento ecológico de una cremallera está en cuatro piezas",
         "ファスナーの環境性能は四つの部品に宿る",
         "지퍼의 친환경성은 네 부품에 있습니다")

BODY2 = [
    ("p", T(
        "拉鏈是少數能決定整件外套能不能一起回收的輔料。買家現在會在同一張規格表上同時要求 rPET 鏈帶、GRS 交易憑證與可維修的拉頭，而這張表上原本只有平拉強度。難處在於：鏈帶、齒與拉頭通常是三種不同聚合物，只有分開指定，環保聲稱才能通過實驗室報告——一條拉鏈的總體評分，實際上由最弱那個零件決定。",
        "A zipper is one of the few trims that decides whether a jacket can be recycled in one piece. Buyers now put rPET tape, GRS transaction certificates and a repairable slider on the same specification sheet that already carries pull strength. The difficulty is that tape, teeth and slider are usually three different polymers, so only part-by-part specification produces an eco claim that survives a lab report. A zipper is scored by its weakest part.",
        "La fermeture est l'un des rares accessoires qui décide si une veste part en recyclage d'un seul tenant. Les acheteurs exigent désormais ruban rPET, certificat de transaction GRS et curseur réparable sur la même fiche où figure déjà la résistance à la traction. La difficulté : ruban, dents et curseur sont généralement trois polymères différents ; seule une spécification pièce par pièce produit une allégation qui résiste à un rapport de laboratoire. Une fermeture est jugée sur sa pièce la plus faible.",
        "La cremallera es uno de los pocos complementos que decide si una chaqueta se recicla de una pieza. Los compradores ya piden cinta rPET, certificados de transacción GRS y un cursor reparable en la misma ficha que ya llevaba resistencia a la tracción. La dificultad es que cinta, dientes y cursor suelen ser tres polímeros distintos, y solo una especificación pieza por pieza produce una alegación que sobrevive a un informe de laboratorio. Una cremallera se juzga por su pieza más débil.",
        "ファスナーは、ジャケットを一体でリサイクルできるかを決める数少ない副資材です。買い手は引張強度が載っているのと同じ仕様表に、rPET テープ、GRS 取引証明書、修理できるスライダーを並べるようになりました。難しいのは、テープ・務歯・スライダーが通常三種の異なるポリマーで、部品ごとに指定しなければ試験報告書に耐える表示にならない点です。ファスナーの評価は最も弱い部品で決まります。",
        "지퍼는 재킷을 한 조각으로 재활용할 수 있는지를 결정하는 몇 안 되는 부자재입니다. 바이어는 인장강도가 적힌 같은 사양서에 rPET 테이프, GRS 거래 인증서, 수리 가능한 슬라이더를 함께 요구합니다. 어려운 점은 테이프·치·슬라이더가 보통 세 가지 다른 폴리머여서 부품별로 규정해야 시험 성적서를 통과하는 표시가 된다는 것입니다. 지퍼는 가장 약한 부품으로 평가됩니다.")),

    ("h2", T("一、四個零件，四種不同的問題",
             "1. Four Parts, Four Different Questions",
             "1. Quatre pièces, quatre questions",
             "1. Cuatro piezas, cuatro preguntas",
             "1. 四つの部品、四つの問い",
             "1. 네 부품, 네 가지 질문")),

    ("p", T(
        "鏈帶是織物，決定纖維來源與染色；齒是螺旋線材或射出成形件，決定聚合物種類；拉頭與拉片是壓鑄件或工程塑料，決定金屬回收與鎳釋放；上下止與插銷是第四個變數，最容易被忽略卻最容易刮傷皮膚。「整條拉鏈是環保的」這句話沒有技術含義——供應商能認證的單位是零件，不是成品。所以規格表要拆成四行，每行寫材質、克重或寬度、以及可提供的文件。",
        "The tape is a textile and decides fibre origin and dyeing. The teeth are a coiled filament or a moulded part and decide the polymer family. The slider and puller are die-cast or engineering plastic and decide metal recovery and nickel release. The top and bottom stops and the pins are the fourth variable — the most overlooked and the most likely to scratch skin. The phrase the whole zip is eco has no technical meaning: a supplier can certify parts, not an assembled object. Split the specification into four lines, each with material, width or weight, and the document that can be issued.",
        "Le ruban est un textile et décide de l'origine de la fibre et de la teinture. Les dents, fil en spirale ou pièce moulée, décident de la famille de polymère. Le curseur et la tirette, en zamak ou plastique technique, décident de la récupération du métal et de la libération de nickel. Les butées et picots sont la quatrième variable, la plus négligée et la plus susceptible d'irriter la peau. « Fermeture écologique » n'a pas de sens technique : un fournisseur certifie des pièces, pas un assemblage. Découpez la fiche en quatre lignes : matière, largeur ou masse, document disponible.",
        "La cinta es un textil y decide el origen de la fibra y la tintura. Los dientes, filamento en espiral o pieza moldeada, deciden la familia de polímero. El cursor y el tirador, de zamak o plástico técnico, deciden la recuperación del metal y la liberación de níquel. Los topes y pasadores son la cuarta variable, la más olvidada y la que más roza la piel. La frase cremallera ecológica no tiene significado técnico: el proveedor certifica piezas, no un conjunto. Divida la ficha en cuatro líneas con material, ancho o gramaje y documento disponible.",
        "テープは織物で、繊維の由来と染色を決めます。務歯はコイル状フィラメントか成形品で、ポリマー種を決めます。スライダーと引手はダイカストかエンジニアリングプラスチックで、金属回収とニッケル溶出を決めます。上下止とピンは第四の変数で、最も見落とされ、最も肌を傷つけやすい部分です。「ファスナー全体が環境配慮」という表現に技術的な意味はなく、供給者が証明できる単位は部品です。仕様表は四行に分け、各行に材質・幅または坪量・出せる書類を書きます。",
        "테이프는 직물로 섬유 출처와 염색을 결정합니다. 치는 코일 필라멘트나 사출 성형품으로 폴리머 계열을 결정합니다. 슬라이더와 당김쇠는 다이캐스트나 엔지니어링 플라스틱으로 금속 회수와 니켈 용출을 결정합니다. 상하 스톱과 핀은 네 번째 변수이며 가장 간과되고 피부를 긁기 쉽습니다. '지퍼 전체가 친환경'이라는 말은 기술적 의미가 없고, 공급자가 인증할 수 있는 단위는 부품입니다. 사양서를 네 줄로 나누어 각 줄에 재질·폭 또는 평량·발급 가능 서류를 적으십시오.")),

    ("h2", T("二、鏈帶：rPET 加上交易憑證",
             "2. Tape: rPET Plus a Transaction Certificate",
             "2. Ruban : rPET et certificat de transaction",
             "2. Cinta: rPET más certificado de transacción",
             "2. テープ：rPET と取引証明書",
             "2. 테이프: rPET와 거래 인증서")),

    ("p", T(
        "再生聚酯鏈帶是成熟選項。要兩個東西：工廠端的 GRS 4.0 認證，以及覆蓋這一票貨的交易憑證（TC）。GRS 走質量平衡，TC 證明的是數量，不代表你手上這一卷就是 100% 再生——所以品牌若要求逐批證明，要改用 EN 15343 的可追溯要求，並在發票上寫明批次。鏈帶規格以寬度 mm 與克重 g/m 表示（3 號、5 號、8 號指的是鏈齒閉合後的寬度），改一個號數，整批的再生料用量也跟著改。",
        "Recycled polyester tape is the mature option, and it comes with two documents: GRS 4.0 certification at the mill, and the transaction certificate covering that shipment. GRS runs on mass balance, so the TC proves a volume, not that the roll in your hand is 100 percent recycled. If a brand wants per-batch proof, move to the traceability requirements of EN 15343 and state the batch on the invoice. Tape is specified by width in mm and weight in g/m, and the gauge numbers 3, 5 and 8 refer to the closed chain width — change the gauge and the recycled volume in the order changes with it.",
        "Le ruban en polyester recyclé est l'option mature, avec deux documents : la certification GRS 4.0 de la filature et le certificat de transaction couvrant l'expédition. Le GRS fonctionne en bilan massique : le TC prouve un volume, pas que le rouleau tenu en main est 100 % recyclé. Si la marque veut une preuve par lot, passez aux exigences de traçabilité d'EN 15343 et indiquez le lot sur la facture. Le ruban se spécifie en largeur (mm) et en masse (g/m) ; les numéros 3, 5 et 8 désignent la largeur de chaîne fermée — changer de numéro change le volume de recyclé de la commande.",
        "La cinta de poliéster reciclado es la opción madura y trae dos documentos: certificación GRS 4.0 en la fábrica y el certificado de transacción que cubre el envío. El GRS funciona por balance de masas: el TC prueba un volumen, no que el rollo en su mano sea 100 % reciclado. Si la marca exige prueba por lote, pase a los requisitos de trazabilidad de EN 15343 e indique el lote en la factura. La cinta se especifica por ancho en mm y masa en g/m, y los números 3, 5 y 8 se refieren al ancho de cadena cerrada: cambiar de número cambia el volumen reciclado del pedido.",
        "再生ポリエステルのテープは成熟した選択肢で、書類は二つです。工場の GRS 4.0 認証と、その出荷を覆う取引証明書（TC）。GRS はマスバランス方式のため、TC が証明するのは数量であり、手元の一卷が 100% 再生という意味ではありません。ロット単位の証明が必要なら EN 15343 のトレーサビリティ要件に切り替え、請求書にロットを明記します。テープは幅 mm と質量 g/m で指定し、3 号・5 号・8 号は閉鎖時のチェーン幅を指します。号数が変われば発注の再生材量も変わります。",
        "재생 폴리에스터 테이프는 성숙한 선택이며 서류가 두 개입니다. 공장의 GRS 4.0 인증과 해당 선적을 포괄하는 거래 인증서(TC)입니다. GRS는 질량수지 방식이므로 TC가 증명하는 것은 물량이며, 손에 든 롤이 100% 재생이라는 뜻은 아닙니다. 로트별 증명이 필요하면 EN 15343 추적 요건으로 전환하고 인보이스에 로트를 명시하십시오. 테이프는 폭 mm와 질량 g/m로 규정하며 3호·5호·8호는 닫힌 체인 폭을 뜻합니다. 호수가 바뀌면 발주의 재생 소재량도 바뀝니다.")),

    ("h2", T("三、齒與拉頭：混聚合物的難題",
             "3. Teeth and Slider: The Mixed-Polymer Problem",
             "3. Dents et curseur : le problème des polymères mélangés",
             "3. Dientes y cursor: el problema de los polímeros mezclados",
             "3. 務歯とスライダー：混合ポリマーの難題",
             "3. 치와 슬라이더: 혼합 폴리머의 난제")),

    ("p", T(
        "尼龍螺旋齒是聚醯胺（PA6 或 PA66），射出齒多為 POM，鏈帶是聚酯，金屬齒是黃銅或鋁。分選設備按聚合物判斷，看到的是一個帶三種信號的物件，結果通常是進殘渣或降級。真正有幫助的做法：能供應全聚酯結構就用；金屬齒適合有磁選與渦電流分離的工廠；拉頭設計成消費者能換。永遠沒幫助的做法：PVC 鏈帶，它同時污染機械回收與化學回收兩條路。",
        "Nylon coil is polyamide, PA6 or PA66; moulded teeth are usually POM; the tape is polyester; metal teeth are brass or aluminium. A sorting line reads polymer signals, sees one item carrying three of them, and sends it to residue or downgrade. What genuinely helps: an all-polyester construction where a mill can supply it, metal teeth where the plant runs magnetic and eddy-current separation, and a slider a consumer can replace. What never helps: PVC tape, which contaminates both mechanical and chemical recycling routes.",
        "La spirale nylon est en polyamide (PA6 ou PA66), les dents moulées souvent en POM, le ruban en polyester, les dents métalliques en laiton ou aluminium. Un centre de tri lit des signaux de polymère, en voit trois sur un même article et l'envoie en refus ou en déclassement. Ce qui aide vraiment : une construction tout polyester lorsqu'elle est disponible, des dents métalliques là où existent séparation magnétique et à courants de Foucault, un curseur remplaçable par le consommateur. Ce qui n'aide jamais : un ruban PVC, qui contamine les filières mécanique et chimique.",
        "La espiral de nailon es poliamida (PA6 o PA66), los dientes moldeados suelen ser POM, la cinta es poliéster y los dientes metálicos son latón o aluminio. Una línea de triaje lee señales de polímero, ve tres en una misma pieza y la manda a rechazo o a degradación. Lo que ayuda de verdad: una construcción totalmente poliéster cuando se consigue, dientes metálicos donde haya separación magnética y por corrientes de Foucault, y un cursor que el consumidor pueda cambiar. Lo que nunca ayuda: cinta de PVC, que contamina las vías mecánica y química.",
        "ナイロンのコイルはポリアミド（PA6 または PA66）、成形務歯は多くが POM、テープはポリエステル、金属務歯は黄銅かアルミです。選別ラインはポリマーの信号を読み、一つの品に三つ見えると残渣か低級品に振り分けます。本当に効くのは、供給可能なら全ポリエステル構成、磁選・渦電流分離のある工場では金属務歯、消費者が交換できるスライダーです。決して効かないのは PVC テープで、機械リサイクルとケミカルリサイクルの両方を汚染します。",
        "나일론 코일은 폴리아미드(PA6 또는 PA66), 사출 치는 대개 POM, 테이프는 폴리에스터, 금속 치는 황동이나 알루미늄입니다. 선별 라인은 폴리머 신호를 읽고 한 제품에서 세 가지가 보이면 잔재나 저급으로 보냅니다. 실제로 도움이 되는 것은 공급 가능하다면 전 폴리에스터 구조, 자력·와전류 분리가 있는 공장에서는 금속 치, 소비자가 교체할 수 있는 슬라이더입니다. 결코 도움이 되지 않는 것은 PVC 테이프로, 기계적 재활용과 화학적 재활용 모두를 오염시킵니다.")),

    ("table", (
        [
            T("拉鏈類型", "Zipper type", "Type", "Tipo", "種類", "유형"),
            T("聚合物", "Polymers", "Polymères", "Polímeros", "ポリマー", "폴리머"),
            T("回收要點", "Recycling point", "Point de recyclage", "Punto de reciclaje", "回収の要点", "회수 요점"),
            T("能寫的聲稱", "Claim that holds", "Allégation défendable", "Alegación defendible", "成立する表示", "성립하는 표시"),
        ],
        [
            [T("尼龍螺旋齒 + PET 鏈帶", "Nylon coil with PET tape", "Spirale nylon et ruban PET", "Espiral de nailon con cinta PET", "ナイロンコイル＋PET テープ", "나일론 코일+PET 테이프"),
             T("PA6/PA66 + PET", "PA6/PA66 plus PET", "PA6/PA66 et PET", "PA6/PA66 y PET", "PA6/PA66＋PET", "PA6/PA66+PET"),
             T("兩種聚合物，必須在規格上寫明", "Two polymers; state both on the spec", "Deux polymères, à déclarer", "Dos polímeros, declarar ambos", "二種なので明記が必要", "두 종이므로 명시 필요"),
             T("可說 rPET 鏈帶，不能說整條可回收", "rPET tape yes, whole zip recyclable no", "Ruban rPET oui, fermeture recyclable non", "Cinta rPET sí, cremallera reciclable no", "rPET テープは可、全体は不可", "rPET 테이프 가능, 전체 재활용 불가")],
            [T("塑鋼齒（POM）+ PET 鏈帶", "Moulded POM teeth with PET tape", "Dents POM moulées et ruban PET", "Dientes POM moldeados con cinta PET", "成形 POM 務歯＋PET テープ", "사출 POM 치+PET 테이프"),
             T("POM + PET", "POM plus PET", "POM et PET", "POM y PET", "POM＋PET", "POM+PET"),
             T("拉頭可拆可修，齒難分離", "Slider replaceable; teeth hard to separate", "Curseur remplaçable, dents difficiles à séparer", "Cursor reemplazable, dientes difíciles de separar", "スライダー交換可、務歯分離は困難", "슬라이더 교체 가능, 치 분리는 어려움"),
             T("可說可維修，不能說單一材質", "Repairable yes, mono-material no", "Réparable oui, monomatériau non", "Reparable sí, monomaterial no", "修理可能は可、単一素材は不可", "수리 가능 가능, 단일 소재 불가")],
            [T("金屬齒 + PET 鏈帶", "Metal teeth with PET tape", "Dents métalliques et ruban PET", "Dientes metálicos con cinta PET", "金属務歯＋PET テープ", "금속 치+PET 테이프"),
             T("黃銅／鋁 + PET", "Brass or aluminium plus PET", "Laiton ou aluminium et PET", "Latón o aluminio y PET", "黄銅・アルミ＋PET", "황동·알루미늄+PET"),
             T("金屬可磁選或渦電流分離", "Metal recoverable by magnet or eddy current", "Métal récupérable par aimant ou courants de Foucault", "Metal recuperable por imán o corrientes de Foucault", "磁選・渦電流で回収可能", "자력·와전류로 회수 가능"),
             T("可說金屬件可與織物分離", "Metal can be separated from textile", "Le métal se sépare du textile", "El metal se separa del textil", "金属は織物から分離可能", "금속을 직물에서 분리 가능")],
            [T("全聚酯結構（如有供應）", "All-polyester construction, where available", "Construction tout polyester, si disponible", "Construcción todo poliéster, si existe", "全ポリエステル構成（供給があれば）", "전 폴리에스터 구조(공급 시)"),
             T("PET", "PET", "PET", "PET", "PET", "PET"),
             T("單一材質，最好的分選結果", "Mono-material, best sorting outcome", "Monomatériau, meilleur tri", "Monomaterial, mejor triaje", "単一素材で最良の選別", "단일 소재, 최상의 선별"),
             T("可說 mono-material", "Mono-material claim", "Allégation monomatériau", "Alegación monomaterial", "単一素材の表示が可能", "단일 소재 표시 가능")],
            [T("PVC 鏈帶", "PVC tape", "Ruban PVC", "Cinta de PVC", "PVC テープ", "PVC 테이프"),
             T("PVC", "PVC", "PVC", "PVC", "PVC", "PVC"),
             T("污染兩條回收流", "Contaminates both recycling routes", "Contamine les deux filières", "Contamina ambas vías", "二つの流れを汚染", "두 경로를 오염"),
             T("不建議任何回收聲稱", "No recycling claim", "Aucune allégation", "Ninguna alegación", "いかなる表示も不可", "어떤 표시도 불가")],
        ],
    )),

    ("h2", T("四、化學品還是坐在鏈帶上",
             "4. Chemicals Still Ride on the Tape",
             "4. Les substances restent sur le ruban",
             "4. Las sustancias siguen en la cinta",
             "4. 化学物質はテープに残る",
             "4. 화학물질은 테이프에 남는다")),

    ("p", T(
        "環保拉鏈一樣要過 REACH：附錄 XVII 第 43 條把偶氮著色劑限制在 30 mg/kg，方法為 EN 14362-1（某些纖維用 -3）；第 27 條把長時間接觸皮膚的金屬件鎳釋放限制在 0.5 µg/cm²/週，方法 EN 1811，並以 EN 12472 模擬磨耗與腐蝕。染色鏈帶配便宜鍍鎳拉頭，同一份樣品可能兩項都失守。OEKO-TEX Standard 100 管成品，ECO PASSPORT 管染料與助劑端的化學品——兩張證書不能互相替代。",
        "An eco zipper still has to pass REACH: Annex XVII entry 43 caps azo colourants at 30 mg/kg, tested by EN 14362-1, with -3 for certain fibres. Entry 27 caps nickel release from metal parts in prolonged skin contact at 0.5 µg/cm² per week, tested by EN 1811 with EN 12472 simulating wear and corrosion. A dyed tape with a cheap nickel-plated slider can fail both on the same sample. OEKO-TEX Standard 100 covers the finished article and ECO PASSPORT covers dyes and auxiliaries at the chemical supplier; neither substitutes for the other.",
        "Une fermeture écologique doit aussi passer REACH : l'annexe XVII, entrée 43, limite les colorants azoïques à 30 mg/kg selon EN 14362-1 (-3 pour certaines fibres). L'entrée 27 limite la libération de nickel des pièces métalliques en contact prolongé avec la peau à 0,5 µg/cm² par semaine, selon EN 1811 avec EN 12472 simulant usure et corrosion. Un ruban teint avec un curseur nickelé bon marché peut échouer sur les deux dans le même échantillon. L'OEKO-TEX Standard 100 couvre l'article fini, l'ECO PASSPORT les colorants et auxiliaires chez le chimiste : l'un ne remplace pas l'autre.",
        "Una cremallera ecológica también debe pasar REACH: el anexo XVII, entrada 43, limita los colorantes azoicos a 30 mg/kg según EN 14362-1 (-3 para ciertas fibras). La entrada 27 limita la liberación de níquel de piezas metálicas en contacto prolongado con la piel a 0,5 µg/cm² por semana, según EN 1811 con EN 12472 simulando desgaste y corrosión. Una cinta teñida con un cursor niquelado barato puede fallar en ambas en la misma muestra. OEKO-TEX Standard 100 cubre el artículo acabado y ECO PASSPORT los colorantes y auxiliares en el proveedor químico; ninguno sustituye al otro.",
        "環境配慮ファスナーも REACH を通ります。附属書 XVII 第 43 項は偶氮染料を 30 mg/kg 以下に制限し、試験は EN 14362-1（一部繊維は -3）です。第 27 項は長時間皮膚に接する金属部品のニッケル溶出を 0.5 µg/cm²/週以下とし、EN 1811 と、摩耗・腐食を模擬する EN 12472 で試験します。染色テープに安価なニッケルめっきスライダーを組み合わせると、同じ試料で両方失格し得ます。OEKO-TEX Standard 100 は完成品を、ECO PASSPORT は染料・助剤を化学物質供給者側でカバーし、互いの代替にはなりません。",
        "친환경 지퍼도 REACH를 통과해야 합니다. 부속서 XVII 제43항은 아조 염료를 30 mg/kg 이하로 제한하며 시험은 EN 14362-1(일부 섬유는 -3)입니다. 제27항은 피부에 장시간 접촉하는 금속 부품의 니켈 용출을 0.5 µg/cm²/주 이하로 정하고 EN 1811과 마모·부식을 모사하는 EN 12472로 시험합니다. 염색 테이프에 저가 니켈 도금 슬라이더를 조합하면 같은 시료에서 둘 다 탈락할 수 있습니다. OEKO-TEX Standard 100은 완제품을, ECO PASSPORT는 염료·조제를 화학물질 공급자 단계에서 다루며 서로를 대체하지 않습니다.")),

    ("h2", T("五、性能不能拿來換：EN 16732 的測試清單",
             "5. Performance Cannot Be Traded Away: The EN 16732 List",
             "5. La performance ne se négocie pas : la liste EN 16732",
             "5. El rendimiento no se negocia: la lista EN 16732",
             "5. 性能は交換できない：EN 16732 の試験項目",
             "5. 성능은 맞바꿀 수 없다: EN 16732 시험 목록")),

    ("p", T(
        "EN 16732:2015 是第一個歐盟層級的拉鏈規範，把「環保版還算不算拉鏈」這件事寫成測試：500 次開合往復、平拉與側拉強度、上止與拉頭固定強度、開尾插銷強度、洗滌色牢度（DIN EN ISO 105-C06）、耐水（105-E01）與耐乾洗（105-D01）、洗後尺寸變化（EN ISO 5077）與乾洗後尺寸變化（EN ISO 3175-2）。童裝另加開尾單邊拉頭保持力 70 N 與扭力 0.34 N·m。規範同時管隨拉鏈流通的標示。再生鏈帶洗五次掉 3% 寬度，不是環保改善，而是一個待複核的聲稱。",
        "EN 16732:2015 is the first EU-wide slide fastener specification, and it turns the question of whether the eco version is still a zipper into tests: 500 open-and-close cycles, lateral and pull strength, top stop and puller attachment strength, open-end box strength, colour fastness to washing (DIN EN ISO 105-C06), to water (105-E01) and to dry cleaning (105-D01), dimensional change after washing (EN ISO 5077) and after dry cleaning (EN ISO 3175-2). For children's garments it adds open-end single-stringer slider retention at 70 N and torque strength at 0.34 N·m. It also covers the labelling that travels with the zip. A recycled tape that loses 3 percent of its width after five washes is not an improvement, it is a claim awaiting review.",
        "EN 16732:2015 est la première spécification européenne des fermetures à glissière et transforme la question « la version écologique est-elle encore une fermeture ? » en essais : 500 cycles d'ouverture-fermeture, résistance latérale et à la traction, résistance de la butée supérieure et de la fixation de la tirette, résistance du boîtier à extrémités séparables, solidité des couleurs au lavage (DIN EN ISO 105-C06), à l'eau (105-E01) et au nettoyage à sec (105-D01), variations dimensionnelles après lavage (EN ISO 5077) et après nettoyage à sec (EN ISO 3175-2). Pour l'enfant, elle ajoute la retenue du curseur sur demi-chaîne à 70 N et un couple de 0,34 N·m. Elle couvre aussi l'étiquetage accompagnant la fermeture. Un ruban recyclé qui perd 3 % de largeur en cinq lavages n'est pas un progrès, c'est une allégation à revoir.",
        "EN 16732:2015 es la primera especificación europea de cremalleras y convierte la pregunta de si la versión ecológica sigue siendo una cremallera en ensayos: 500 ciclos de apertura y cierre, resistencia lateral y a la tracción, resistencia del tope superior y de la fijación del tirador, resistencia de la caja de extremos separables, solidez del color al lavado (DIN EN ISO 105-C06), al agua (105-E01) y a la limpieza en seco (105-D01), variación dimensional tras lavado (EN ISO 5077) y tras limpieza en seco (EN ISO 3175-2). Para infantil añade retención del cursor en media cadena a 70 N y par de torsión de 0,34 N·m. También cubre el etiquetado que acompaña a la cremallera. Una cinta reciclada que pierde 3 % de ancho en cinco lavados no es una mejora: es una alegación pendiente de revisión.",
        "EN 16732:2015 は初の欧州域ファスナー仕様で、「環境版はまだファスナーか」という問いを試験に変えます。500 回の開閉往復、平方向と側方向の強度、上止と引手取付強度、開離型ボックス強度、洗濯堅牢度（DIN EN ISO 105-C06）、耐水（105-E01）、ドライクリーニング堅牢度（105-D01）、洗濯後の寸法変化（EN ISO 5077）、ドライ後の寸法変化（EN ISO 3175-2）。子供向けには開離型片側スライダー保持力 70 N、トルク 0.34 N·m を追加します。ファスナーに付随する表示も対象です。再生テープが洗濯五回で幅 3% を失うなら、それは改善ではなく再検討すべき表示です。",
        "EN 16732:2015은 최초의 EU 차원 지퍼 규격이며 '친환경 버전이 아직 지퍼인가'라는 질문을 시험으로 바꿉니다. 500회 개폐 반복, 측면 및 인장 강도, 상부 스톱과 당김쇠 고정 강도, 분리형 박스 강도, 세탁 견뢰도(DIN EN ISO 105-C06), 내수(105-E01), 드라이클리닝 견뢰도(105-D01), 세탁 후 치수 변화(EN ISO 5077), 드라이 후 치수 변화(EN ISO 3175-2)입니다. 아동복에는 분리형 단일 스트링거 슬라이더 유지력 70 N과 토크 0.34 N·m가 추가됩니다. 지퍼와 함께 유통되는 표시도 규정합니다. 재생 테이프가 다섯 번 세탁에 폭 3%를 잃는다면 개선이 아니라 재검토 대상 표시입니다.")),

    ("h2", T("六、維修比回收更便宜",
             "6. Repair Is Cheaper Than Recycling",
             "6. La réparation coûte moins que le recyclage",
             "6. Reparar cuesta menos que reciclar",
             "6. 修理はリサイクルより安い",
             "6. 수리는 재활용보다 저렴하다")),

    ("p", T(
        "最便宜的循環是「拉頭壞了只換拉頭」：訂單裡附備用拉頭，洗水標上加一行文字提醒洗滌前拉上拉鏈（ISO 3758 的符號體系沒有這個符號，只能用文字寫），並給退貨櫃台一份維修包。一個替換拉頭能讓一件外套少進一次廢棄物流；沒有哪一種再生鏈帶能補償第三個月就卡死的拉鏈。採購談判時把這三件事寫成條款，比多要一份環保證書更能降低退貨率。",
        "The cheapest circularity is replacing the slider when the slider fails: ship spare sliders with the order, add one line to the care label telling the wearer to close the zip before washing, and send the returns desk a repair kit. ISO 3758 has no symbol for closing a zip, so it has to be text. One replacement slider keeps a jacket out of the waste stream, and no recycled tape compensates for a zip that jams in month three. Write those three items into the purchase agreement; they lower returns more reliably than one more environmental certificate.",
        "La circularité la moins chère consiste à remplacer le curseur quand il lâche : livrer des curseurs de rechange avec la commande, ajouter une ligne à l'étiquette d'entretien pour rappeler de fermer la fermeture avant lavage, et fournir un kit de réparation au service retours. ISO 3758 n'a pas de symbole pour fermer une fermeture : il faut du texte. Un curseur de rechange évite un départ en déchets ; aucun ruban recyclé ne compense une fermeture qui coince au troisième mois. Inscrivez ces trois points au contrat : ils réduisent les retours plus sûrement qu'un certificat supplémentaire.",
        "La circularidad más barata es cambiar el cursor cuando falla: enviar cursores de repuesto con el pedido, añadir una línea en la etiqueta de cuidado recordando cerrar la cremallera antes del lavado y entregar un kit de reparación al mostrador de devoluciones. ISO 3758 no tiene símbolo para cerrar la cremallera, así que debe ser texto. Un cursor de repuesto evita que una chaqueta entre al flujo de residuos, y ninguna cinta reciclada compensa una cremallera que se atasca al tercer mes. Incluya esos tres puntos en el contrato: reducen las devoluciones con más fiabilidad que otro certificado.",
        "最も安い循環は、スライダーが壊れたらスライダーだけ交換する仕組みです。発注にスペアスライダーを添え、洗濯表示に「洗濯前にファスナーを閉じる」と一行足し（ISO 3758 に該当記号はなく、文章で書くしかありません）、返品窓口に修理キットを渡します。スライダー一個でジャケットが廃棄物流に落ちるのを一回防げます。三か月で噛むファスナーを、再生テープで埋め合わせることはできません。この三点を契約条項にしたほうが、証明書を一枚増やすより返品率に効きます。",
        "가장 저렴한 순환은 슬라이더가 고장 나면 슬라이더만 교체하는 것입니다. 발주에 예비 슬라이더를 넣고, 세탁 표시에 '세탁 전 지퍼를 닫으십시오' 한 줄을 추가하며(ISO 3758에 해당 기호가 없어 문장으로 써야 합니다), 반품 창구에 수리 키트를 전달합니다. 슬라이더 하나로 재킷이 폐기 흐름에 들어가는 일을 한 번 막습니다. 석 달 만에 걸리는 지퍼를 재생 테이프로 보상할 수는 없습니다. 이 세 가지를 계약 조항으로 넣는 편이 인증서 한 장을 더 받는 것보다 반품률에 효과적입니다.")),

    ("h2", T("七、各市場的標示與計量口徑",
             "7. Labelling and Measurement by Market",
             "7. Étiquetage et mesures par marché",
             "7. Etiquetado y medidas por mercado",
             "7. 市場別の表示と計量",
             "7. 시장별 표시와 계량 기준")),

    ("p", T(
        "法國：《消費法典》要求纖維組成與護理標識，包裝另受 AGEC 法管；西班牙：依 Ley 7/2022 承擔生產者責任，標示按 etiquetado 與 composición 的義務寫；日本：《家庭用品品質表示法》要求附著標籤上寫混用率與取扱表示，並標原産国；韓國：依《電器用品及生活用品安全管理法》下的家庭用纖維標準，품질 표시 上寫 혼용률 與 취급 표시；中國：GB 18401 管基本安全，GB/T 8685 管洗護符號。拉鏈長度用 cm、鏈寬用 mm、鏈帶克重用 g/m²，歐洲報價單的小數寫成 1 000,00 這種逗號格式，別混用。",
        "France: the Code de la consommation requires fibre composition and care marking, with packaging covered separately by the AGEC law. Spain: producer responsibility under Ley 7/2022, with marking written to the etiquetado and composición duties. Japan: the Household Goods Quality Labelling Act requires fibre content and handling information plus country of origin on an attached label. Korea: the household textile standards under the Electrical Appliances and Consumer Products Safety Control Act require fibre content and care instructions on the quality label. China: GB 18401 covers basic safety and GB/T 8685 the care symbols. Quote zip length in cm, chain width in mm and tape weight in g/m², and use the comma decimal form such as 1 000,00 on European quotations rather than mixing formats.",
        "France : le Code de la consommation exige composition et marquage d'entretien, l'emballage relevant de la loi AGEC. Espagne : responsabilité du producteur au titre de la Ley 7/2022, marquage conforme aux obligations d'etiquetado et de composición. Japon : la loi sur l'étiquetage de qualité exige taux de mélange, indications d'entretien et pays d'origine sur une étiquette fixée. Corée : les normes de textiles domestiques prises sous la loi sur la sécurité des appareils électriques et produits de consommation exigent composition et entretien sur l'étiquette de qualité. Chine : GB 18401 pour la sécurité de base, GB/T 8685 pour les symboles. Exprimez la longueur en cm, la largeur de chaîne en mm, la masse du ruban en g/m², et écrivez les décimales à la française du type 1 000,00 sans mélanger les formats.",
        "Francia: el Code de la consommation exige composición y marcado de conservación, con el envase bajo la ley AGEC. España: responsabilidad del productor según la Ley 7/2022, con marcado conforme a las obligaciones de etiquetado y composición. Japón: la ley de etiquetado de calidad exige contenido de fibras, indicaciones de manejo y país de origen en una etiqueta fijada. Corea: las normas de textiles domésticos bajo la ley de seguridad de aparatos eléctricos y productos de consumo exigen composición y cuidado en la etiqueta de calidad. China: GB 18401 para seguridad básica y GB/T 8685 para los símbolos. Exprese la longitud en cm, el ancho de cadena en mm y la masa de cinta en g/m², y use el formato decimal con coma, 1 000,00, en cotizaciones europeas.",
        "フランス：消費法典が繊維組成と手入れ表示を求め、包装は AGEC 法の対象です。スペイン：Ley 7/2022 による生産者責任のもと、etiquetado と composición の義務に沿って表示します。日本：家庭用品品質表示法が添付ラベルへの混用率・取扱表示・原産国を求めます。韓国：電器用品及び生活用品安全管理法に基づく家庭用繊維基準が品質表示に混用率と取扱表示を要求します。中国：GB 18401 が基本安全性、GB/T 8685 が洗濯表示記号を定めます。長さは cm、チェーン幅は mm、テープ坪量は g/m² で示し、欧州向け見積では 1 000,00 のようなカンマ小数点表記を混在させないでください。",
        "프랑스: 소비자법전이 섬유 조성과 취급 표시를 요구하고 포장은 AGEC법 대상입니다. 스페인: Ley 7/2022에 따른 생산자 책임 아래 etiquetado와 composición 의무에 맞춰 표시합니다. 일본: 가정용품품질표시법이 부착 라벨에 혼용률·취급 표시·원산국을 요구합니다. 한국: 전기용품 및 생활용품 안전관리법에 따른 가정용 섬유 기준이 품질 표시에 혼용률과 취급 표시를 요구합니다. 중국: GB 18401이 기본 안전성을, GB/T 8685가 세탁 기호를 정합니다. 길이는 cm, 체인 폭은 mm, 테이프 평량은 g/m²로 표기하고 유럽 견적서에는 1 000,00 같은 쉼표 소수 표기를 혼용하지 마십시오.")),

    ("callout", T(
        "規格表上寫「環保拉鏈、再生材質」卻說不出每個零件是什麼聚合物，是失去技術型買家信任最快的方式。反過來，把四行材質、兩份證書（GRS TC、EN 16732 測試報告）與一個可換拉頭的設計寫進去，一份規格就能同時過採購、品管與永續三個部門。",
        "A spec sheet that says eco zipper, recycled material but cannot name the polymer of each part is the fastest way to lose a technical buyer's trust. Put four material lines, two documents (the GRS TC and an EN 16732 test report) and a replaceable slider into one sheet, and a single document passes procurement, quality and sustainability at once.",
        "Une fiche qui annonce « fermeture écologique, matière recyclée » sans nommer le polymère de chaque pièce fait perdre la confiance d'un acheteur technique en un instant. Quatre lignes de matière, deux documents (TC GRS et rapport EN 16732) et un curseur remplaçable sur une seule fiche passent à la fois les achats, la qualité et la RSE.",
        "Una ficha que dice cremallera ecológica, material reciclado sin nombrar el polímero de cada pieza es la vía más rápida para perder la confianza de un comprador técnico. Con cuatro líneas de material, dos documentos (TC GRS e informe EN 16732) y un cursor reemplazable, una sola ficha pasa por compras, calidad y sostenibilidad.",
        "「環境配慮ファスナー、再生材質」とだけ書いて各部件のポリマーを言えない仕様表は、技術系バイヤーの信頼を最も早く失う方法です。四行の材質、二つの書類（GRS TC と EN 16732 試験報告書）、交換できるスライダーを一枚にまとめれば、調達・品質・サステナビリティを同時に通せます。",
        "'친환경 지퍼, 재생 소재'라고만 적고 부품별 폴리머를 말하지 못하는 사양서는 기술 바이어의 신뢰를 가장 빨리 잃는 방법입니다. 네 줄의 재질, 두 개의 서류(GRS TC와 EN 16732 시험 성적서), 교체 가능한 슬라이더를 한 장에 담으면 구매·품질·지속가능성 부서를 동시에 통과합니다.")),

    ("h2", T("相關文章", "Related reading", "Articles liés", "Artículos relacionados", "関連記事", "관련 글")),
    ("ul", [
        T("<a href='zipper-selection-guide.html'>拉鏈選型：號數、材質與用途怎麼配</a>",
          "<a href='zipper-selection-guide.html'>Zipper selection: gauge, material and end use</a>",
          "<a href='zipper-selection-guide.html'>Choisir une fermeture : numéro, matière, usage</a>",
          "<a href='zipper-selection-guide.html'>Elegir cremallera: número, material y uso</a>",
          "<a href='zipper-selection-guide.html'>ファスナー選定：号数・材質・用途</a>",
          "<a href='zipper-selection-guide.html'>지퍼 선택: 호수·재질·용도</a>"),
        T("<a href='recycled-polyester-trims-guide.html'>再生聚酯輔料：織帶、繩與鏈帶的 rPET 選型</a>",
          "<a href='recycled-polyester-trims-guide.html'>Recycled polyester trims: rPET webbing, cord and tape</a>",
          "<a href='recycled-polyester-trims-guide.html'>Accessoires en polyester recyclé : sangle, cordon, ruban</a>",
          "<a href='recycled-polyester-trims-guide.html'>Complementos de poliéster reciclado: cinta, cordón, tape</a>",
          "<a href='recycled-polyester-trims-guide.html'>再生ポリエステル副資材：織帯・紐・テープの rPET</a>",
          "<a href='recycled-polyester-trims-guide.html'>재생 폴리에스터 부자재: 웨빙·코드·테이프</a>"),
        T("<a href='recycled-content-claims-trims-grs-rcs.html'>再生含量聲明：GRS 與 RCS 的差異與交易憑證</a>",
          "<a href='recycled-content-claims-trims-grs-rcs.html'>Recycled content claims: GRS versus RCS and the transaction certificate</a>",
          "<a href='recycled-content-claims-trims-grs-rcs.html'>Allégations de contenu recyclé : GRS, RCS et certificat de transaction</a>",
          "<a href='recycled-content-claims-trims-grs-rcs.html'>Alegaciones de contenido reciclado: GRS, RCS y certificado</a>",
          "<a href='recycled-content-claims-trims-grs-rcs.html'>再生含有率の表示：GRS と RCS、取引証明書</a>",
          "<a href='recycled-content-claims-trims-grs-rcs.html'>재생 함량 표시: GRS와 RCS, 거래 인증서</a>"),
        T("<a href='metal-trims-nickel-release-guide.html'>金屬輔料的鎳釋放：EN 1811 與 EN 12472 怎麼測</a>",
          "<a href='metal-trims-nickel-release-guide.html'>Nickel release on metal trims: how EN 1811 and EN 12472 run</a>",
          "<a href='metal-trims-nickel-release-guide.html'>Libération de nickel : EN 1811 et EN 12472</a>",
          "<a href='metal-trims-nickel-release-guide.html'>Liberación de níquel: EN 1811 y EN 12472</a>",
          "<a href='metal-trims-nickel-release-guide.html'>金属副資材のニッケル溶出：EN 1811 と EN 12472</a>",
          "<a href='metal-trims-nickel-release-guide.html'>금속 부자재 니켈 용출: EN 1811과 EN 12472</a>"),
    ]),
    ("cta", {
        "p": T("把拉鏈類型、鏈帶規格與出口市場發給我們，我們回一份按零件拆開的回收性說明與測試清單：哪些項目必須送 EN 16732、哪些要 GRS 交易憑證、哪些只影響標示。",
               "Send the zip type, tape specification and destination market, and we return a recycling statement broken down by part plus the test list: which items must go to EN 16732, which need a GRS transaction certificate, and which affect only the label.",
               "Envoyez le type de fermeture, la spécification du ruban et le marché : nous renvoyons une fiche de recyclabilité pièce par pièce et la liste d'essais — ce qui doit passer EN 16732, ce qui exige un TC GRS, ce qui ne touche que l'étiquetage.",
               "Envíe el tipo de cremallera, la especificación de cinta y el mercado: devolvemos una ficha de reciclabilidad pieza por pieza y la lista de ensayos, qué debe ir a EN 16732, qué exige un TC GRS y qué solo afecta al etiquetado.",
               "ファスナーの種類、テープ仕様、仕向市場をお送りください。部品ごとのリサイクル性と試験リストを返します。EN 16732 が必要な項目、GRS 取引証明書が要る項目、表示だけに影響する項目を整理します。",
               "지퍼 유형, 테이프 사양, 목적지 시장을 보내주시면 부품별 재활용성 설명과 시험 목록을 회신합니다. EN 16732가 필요한 항목, GRS 거래 인증서가 필요한 항목, 표시에만 영향을 주는 항목을 정리합니다."),
        "btn": T("索取分零件規格建議", "Request a part-by-part spec", "Demander une fiche par pièce",
                "Pedir una ficha por pieza", "部品別仕様の提案を依頼", "부품별 사양 제안 요청"),
    }),
]


def wrap(items):
    return '  <section class="article-body">\n    <div class="container">\n\n' + render(items) + "\n\n    </div>\n  </section>"


slug1 = "eudr-paper-hang-tags-due-diligence"
build_page(slug1, T1, D1, CAT1, H1_1, M, wrap(BODY1), "blog/%s.html" % slug1)

slug2 = "eco-friendly-zipper-material-guide"
build_page(slug2, T2, D2, CAT2, H1_2, M, wrap(BODY2), "blog/%s.html" % slug2)

print("EN title len:", len(T1["en"]), "| EN desc len:", len(D1["en"]))
print("EN title len:", len(T2["en"]), "| EN desc len:", len(D2["en"]))
