# -*- coding: utf-8 -*-
"""2026-12-01 08:00 每日 FAQ：两篇「绿色环保 × 服装辅料」文章
1) epd-paper-hang-tags-iso-14025.html        认证与碳（EPD / ISO 14025 环境产品声明）
2) carbon-neutral-packaging-bag-iso-14068.html 绿色声称（碳中和声明 / ISO 14068-1）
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

# ==================== 文章一：EPD / ISO 14025 ====================
T1 = {
    "zh": "吊牌與紙袋的 EPD：ISO 14025 環境產品聲明怎麼交給客戶",
    "en": "EPD for Custom Paper Hang Tags: ISO 14025 Declarations Explained | TAGE",
    "fr": "EPD des étiquettes en papier : la déclaration ISO 14025 expliquée | TAGE",
    "es": "EPD para etiquetas de papel: qué certifica la declaración ISO 14025 | TAGE",
    "ja": "紙製下げ札の EPD：ISO 14025 環境製品宣言の作り方｜TAGE",
    "ko": "종이 행택 EPD: ISO 14025 환경성 선언 작성과 제출｜TAGE",
}
D1 = {
    "zh": "客戶要 EPD 時，吊牌廠能給的不是一張碳數字，而是按產品類別規則核算、經第三方查驗的環境聲明。資料在造紙廠手上，本文講清邊界、驗證與吊牌上能寫什麼。",
    "en": "An EPD is a verified, PCR-based environmental declaration, not a carbon number. What a custom paper hang tag supplier can document, who verifies it, and what the tag may print.",
    "fr": "Une EPD est une déclaration environnementale vérifiée et calculée selon des PCR, pas un chiffre de carbone. Ce qu'un fournisseur d'étiquettes peut documenter, qui vérifie et ce que l'étiquette peut afficher.",
    "es": "Una EPD es una declaración ambiental verificada y calculada con PCR, no una cifra de carbono. Qué puede documentar un proveedor de etiquetas, quién verifica y qué puede imprimirse.",
    "ja": "EPD は炭素数値ではなく、PCR に沿って算定され第三者検証を受けた環境宣言です。下げ札サプライヤーが出せる資料、検証の主体、下げ札に書ける内容を整理します。",
    "ko": "EPD는 탄소 수치가 아니라 PCR에 따라 산정되고 제3자 검증을 거친 환경선언입니다. 행택 공급사가 제출할 수 있는 자료, 검증 주체, 행택에 표기할 수 있는 내용을 정리합니다.",
}
CAT1 = {
    "zh": "認證與碳足跡", "en": "Certification &amp; Carbon", "fr": "Certification et carbone",
    "es": "Certificación y carbono", "ja": "認証と炭素", "ko": "인증과 탄소",
}
H1_1 = {
    "zh": "一張吊牌能掛上的 EPD，和它掛不上的部分",
    "en": "The EPD a Paper Hang Tag Can Carry — and the Part It Cannot",
    "fr": "L'EPD qu'une étiquette papier peut porter — et ce qu'elle ne peut pas",
    "es": "La EPD que una etiqueta de papel puede llevar — y lo que no",
    "ja": "紙製下げ札が掲げられる EPD と、掲げられない部分",
    "ko": "종이 행택이 달 수 있는 EPD, 달 수 없는 부분",
}

BODY1 = [
    ("p", {
        "zh": "2026 年的採購郵件裡，EPD 出現的頻率已經超過「環保材質」。品牌要交碳揭露，吊牌、紙袋這類小件又是最容易先拿到數據的品類。但 EPD 不是一張碳數字表：它是按產品類別規則（PCR）核算、由第三方查驗、在計畫營運方註冊的環境聲明。這三層分清楚，才知道一張吊牌能不能掛上它。",
        "en": "In 2026 procurement inboxes, EPD appears more often than “eco material”. Brands have carbon disclosures to file, and small items such as hang tags and paper bags are the easiest place to start collecting data. But an EPD is not a table of carbon numbers: it is an environmental declaration calculated against product category rules (PCR), verified by a third party and registered with a programme operator. Separate those three layers and you know whether a hang tag can carry one.",
        "fr": "En 2026, l'EPD apparaît dans les boîtes d'achat plus souvent que la mention « matériau écologique ». Les marques doivent publier des informations carbone, et les petits articles comme les étiquettes et les sacs papier sont le point de départ le plus simple. Mais une EPD n'est pas un tableau de chiffres carbone : c'est une déclaration environnementale calculée selon des règles de catégorie de produit (PCR), vérifiée par un tiers et enregistrée auprès d'un opérateur de programme. Distinguez ces trois couches et vous saurez si une étiquette peut en porter une.",
        "es": "En 2026 la EPD aparece en las bandejas de compras más que la mención «material ecológico». Las marcas deben presentar información de carbono, y los artículos pequeños como etiquetas y bolsas de papel son el punto de partida más sencillo. Pero una EPD no es una tabla de cifras de carbono: es una declaración ambiental calculada con reglas de categoría de producto (PCR), verificada por un tercero y registrada ante un operador de programa. Separe esas tres capas y sabrá si una etiqueta puede llevarla.",
        "ja": "2026 年の購買担当の受信箱では、「環境配慮素材」よりも EPD という語のほうをよく見ます。ブランドには炭素情報の開示があり、下げ札や紙袋のような小物はデータを集め始めるのに最も簡単な品目です。ただし EPD は炭素数値の表ではありません。製品カテゴリールール（PCR）で算定し、第三者検証を受け、プログラム運営者に登録された環境宣言です。この三層を分けて考えれば、下げ札が EPD を掲げられるか判断できます。",
        "ko": "2026년 구매 담당의 메일함에서는 '친환경 소재'보다 EPD라는 단어가 더 자주 보입니다. 브랜드는 탄소 정보를 공개해야 하고, 행택이나 종이백 같은 소품은 데이터를 모으기 가장 쉬운 품목입니다. 다만 EPD는 탄소 수치표가 아닙니다. 제품범주규칙(PCR)으로 산정하고 제3자 검증을 거쳐 프로그램 운영기관에 등록된 환경선언입니다. 이 세 층을 구분하면 행택에 EPD를 붙일 수 있는지 판단할 수 있습니다.",
    }),
    ("h2", {
        "zh": "一、EPD 的三層：PCR、LCA、查驗",
        "en": "1. Three layers: PCR, LCA, verification",
        "fr": "1. Trois couches : PCR, ACV, vérification",
        "es": "1. Tres capas: PCR, ACV, verificación",
        "ja": "1. 三つの層：PCR・LCA・検証",
        "ko": "1. 세 개의 층: PCR, LCA, 검증",
    }),
    ("p", {
        "zh": "第一層是 PCR——產品類別規則，規定功能單位、系統邊界、資料品質與分配方法；第二層是依 ISO 14040／14044 做的生命週期評估（LCA）；第三層是獨立查驗與計畫營運方註冊。EPD 依 ISO 14025 出具，屬第三類環境聲明。它同時給出全球暖化潛勢、酸化、富營養化與水資源等多項指標，所以不能拿它當碳足跡用——碳足跡是 ISO 14067 的單一指標產物。",
        "en": "Layer one is the PCR, the product category rules that fix the functional unit, system boundary, data quality and allocation. Layer two is the life cycle assessment itself, run to ISO 14040 and 14044. Layer three is independent verification and registration with a programme operator. The EPD is issued under ISO 14025, a Type III environmental declaration. It reports several indicators at once — global warming potential, acidification, eutrophication, water — so it cannot be used as a carbon footprint; a carbon footprint is the single-indicator output of ISO 14067.",
        "fr": "La première couche est la PCR, la règle de catégorie de produit qui fixe l'unité fonctionnelle, le périmètre du système, la qualité des données et l'allocation. La deuxième est l'analyse du cycle de vie elle-même, menée selon ISO 14040 et 14044. La troisième est la vérification indépendante et l'enregistrement auprès d'un opérateur de programme. L'EPD est délivrée selon ISO 14025, une déclaration environnementale de type III. Elle présente plusieurs indicateurs à la fois — réchauffement global, acidification, eutrophisation, eau — et ne peut donc pas servir de bilan carbone : celui-ci est le résultat à indicateur unique de l'ISO 14067.",
        "es": "La primera capa es la PCR, la regla de categoría de producto que fija la unidad funcional, el límite del sistema, la calidad de los datos y la asignación. La segunda es el propio análisis de ciclo de vida, realizado según ISO 14040 e ISO 14044. La tercera es la verificación independiente y el registro ante un operador de programa. La EPD se emite según ISO 14025, una declaración ambiental de tipo III. Presenta varios indicadores a la vez —calentamiento global, acidificación, eutrofización, agua—, así que no sirve como huella de carbono: esta es el resultado de un solo indicador de la ISO 14067.",
        "ja": "第一層は PCR（製品カテゴリールール）で、機能単位、システム境界、データ品質、配分方法を定めます。第二層は ISO 14040／14044 に沿ったライフサイクルアセスメント（LCA）です。第三層が独立検証とプログラム運営者への登録です。EPD は ISO 14025 に基づくタイプ III 環境宣言で、地球温暖化係数、酸性化、富栄養化、水など複数の指標を同時に示します。したがって炭素足跡の代わりにはなりません。炭素足跡は ISO 14067 による単一指標の成果物です。",
        "ko": "첫째 층은 PCR(제품범주규칙)로 기능단위, 시스템 경계, 데이터 품질, 배분 방법을 정합니다. 둘째 층은 ISO 14040/14044에 따른 전과정평가(LCA)입니다. 셋째 층은 독립 검증과 프로그램 운영기관 등록입니다. EPD는 ISO 14025에 따른 제3유형 환경선언으로, 지구온난화지수·산성화·부영양화·수자원 등 여러 지표를 함께 제시합니다. 따라서 탄소발자국 대용이 될 수 없습니다. 탄소발자국은 ISO 14067의 단일 지표 산출물입니다.",
    }),
    ("h2", {
        "zh": "二、資料在誰手上：造紙廠先，印刷廠後",
        "en": "2. Who holds the data: the mill first, the printer second",
        "fr": "2. Qui détient les données : d'abord la papeterie, ensuite l'imprimeur",
        "es": "2. Quién tiene los datos: primero la papelera, después el impresor",
        "ja": "2. データの持ち主：まず製紙メーカー、次に印刷工場",
        "ko": "2. 데이터 소유자: 먼저 제지사, 다음 인쇄 공장",
    }),
    ("p", {
        "zh": "吊牌的環境負荷，七成以上在紙。造紙廠通常已有廠級 LCA 或既有 EPD，這是最省時的路徑；印刷與後道（上光、燙金、模切、穿繩）的電耗則要輔料廠自己量。一張 350 g/m²、5 cm × 9 cm 的吊牌，單張紙重約 1.6 公克，一百萬張就是 1.6 公噸紙——先算這個量級，再談油墨與運輸。克重按 EN ISO 536 測定，別用口頭報的數字。",
        "en": "More than 70% of a hang tag's environmental load sits in the paper. Paper mills usually hold a mill-level LCA or an existing EPD, which is the shortest route; the electricity used in printing and finishing — coating, foiling, die-cutting, stringing — has to be measured by the trim supplier. A 350 g/m² tag at 5 cm × 9 cm carries about 1.6 g of paper, so a million tags is roughly 1.6 tonnes. Get that order of magnitude first, then discuss ink and freight. Grammage is measured to EN ISO 536, not taken from a verbal figure.",
        "fr": "Plus de 70 % de la charge environnementale d'une étiquette se trouve dans le papier. Les papeteries disposent en général d'une ACV de site ou d'une EPD existante, ce qui est la voie la plus courte ; l'électricité de l'impression et des finitions — vernis, dorure, découpe, montage du fil — doit être mesurée par le façonnier. Une étiquette de 350 g/m² au format 5 cm × 9 cm pèse environ 1,6 g de papier : un million d'étiquettes représente donc à peu près 1,6 tonne. Commencez par cet ordre de grandeur, puis discutez encre et transport. Le grammage se mesure selon EN ISO 536, pas sur une déclaration verbale.",
        "es": "Más del 70 % de la carga ambiental de una etiqueta está en el papel. Las papeleras suelen tener un ACV de planta o una EPD existente, que es la vía más corta; la electricidad de impresión y acabado —barniz, estampado, troquelado, enhebrado— la debe medir el proveedor de complementos. Una etiqueta de 350 g/m² de 5 cm × 9 cm lleva unos 1,6 g de papel, así que un millón de etiquetas son aproximadamente 1,6 toneladas. Fije primero ese orden de magnitud y luego discuta tinta y transporte. El gramaje se mide según EN ISO 536, no se toma de una cifra verbal.",
        "ja": "下げ札の環境負荷の七割以上は紙にあります。製紙メーカーは通常、工場単位の LCA や既存の EPD を持っており、これが最短ルートです。印刷と後加工（ニス、箔押し、型抜き、紐通し）の電力は副資材工場が自ら測る必要があります。350 g/m²、5 cm × 9 cm の下げ札は 1 枚あたり約 1.6 g の紙を使うため、100 万枚で約 1.6 トンになります。まずこの桁を押さえ、その後にインクと輸送を論じます。坪量は EN ISO 536 で測定し、口頭の数値を当てにしないことです。",
        "ko": "행택의 환경 부하는 70% 이상이 종이에서 나옵니다. 제지사는 보통 공장 단위 LCA나 기존 EPD를 보유하고 있어 가장 빠른 경로입니다. 인쇄와 후가공(바니시, 박, 타발, 끈 통과)의 전력은 부자재 공장이 직접 측정해야 합니다. 350 g/m², 5 cm × 9 cm 행택 한 장은 종이 약 1.6 g을 쓰므로 100만 장이면 약 1.6톤입니다. 먼저 이 규모를 잡고 그다음 잉크와 운송을 논해야 합니다. 평량은 EN ISO 536으로 측정하며 구두 수치를 받아들이지 마십시오.",
    }),
    ("h2", {
        "zh": "三、查驗與註冊：一份 EPD 長什麼樣",
        "en": "3. Verification and registration: what one EPD document contains",
        "fr": "3. Vérification et enregistrement : ce que contient une EPD",
        "es": "3. Verificación y registro: qué contiene una EPD",
        "ja": "3. 検証と登録：EPD 文書の中身",
        "ko": "3. 검증과 등록: EPD 문서의 구성",
    }),
    ("p", {
        "zh": "一份已註冊的 EPD 一定有這幾欄：計畫營運方與註冊編號、引用的 PCR 名稱與版本、查驗機構與其認可範圍、宣告單位（例如「1,000 張吊牌」或「1 平方公尺印刷紙板」）、系統邊界（搖籃到大門 A1–A3 最常見）、各項指標數值、有效期。多數計畫的有效期是五年，以該計畫規則為準。最常被忽略的是宣告範圍：一份 300 g/m² 無塗布的 EPD，不覆蓋 400 g/m² 覆膜產品。",
        "en": "A registered EPD always carries these fields: the programme operator and registration number, the PCR name and version it follows, the verifier and the scope of its accreditation, the declared unit (for instance 1,000 hang tags or 1 m² of printed board), the system boundary (cradle-to-gate, A1–A3, is the most common), the indicator values and the validity date. Most programmes run five years; the programme rules decide. The field most often ignored is the declared scope: an EPD for 300 g/m² uncoated stock does not cover a 400 g/m² laminated product.",
        "fr": "Une EPD enregistrée comporte toujours ces champs : l'opérateur de programme et le numéro d'enregistrement, le nom et la version de la PCR suivie, le vérificateur et l'étendue de son accréditation, l'unité déclarée (par exemple 1 000 étiquettes ou 1 m² de carton imprimé), le périmètre du système (berceau à la porte, A1–A3, le plus courant), les valeurs des indicateurs et la date de validité. La plupart des programmes courent sur cinq ans ; les règles du programme décident. Le champ le plus souvent négligé est le périmètre déclaré : une EPD pour un 300 g/m² non couché ne couvre pas un 400 g/m² contrecollé.",
        "es": "Una EPD registrada siempre lleva estos campos: el operador de programa y el número de registro, el nombre y la versión de la PCR aplicada, el verificador y el alcance de su acreditación, la unidad declarada (por ejemplo 1.000 etiquetas o 1 m² de cartón impreso), el límite del sistema (de la cuna a la puerta, A1–A3, es lo más común), los valores de los indicadores y la fecha de validez. La mayoría de los programas duran cinco años; deciden las reglas del programa. El campo que más se ignora es el alcance declarado: una EPD de 300 g/m² sin estucar no cubre un 400 g/m² laminado.",
        "ja": "登録済みの EPD には必ず次の欄があります。プログラム運営者と登録番号、準拠した PCR の名称と版、検証機関とその認定範囲、宣言単位（例：下げ札 1,000 枚、印刷板紙 1 m²）、システム境界（最も多いのはゆりかごからゲートまで、A1–A3）、各指標の値、有効期限です。多くのプログラムは 5 年ですが、プログラムの規則によります。見落とされやすいのが宣言範囲です。300 g/m² の未塗工紙の EPD は、400 g/m² のラミネート品を覆いません。",
        "ko": "등록된 EPD에는 항상 다음 항목이 있습니다. 프로그램 운영기관과 등록번호, 준수한 PCR 명칭과 판본, 검증기관과 인정 범위, 선언 단위(예: 행택 1,000장, 인쇄 판지 1 m²), 시스템 경계(가장 흔한 것은 요람에서 공장까지, A1–A3), 지표 값, 유효기간입니다. 대부분 프로그램은 5년이며 프로그램 규칙이 정합니다. 가장 자주 무시되는 항목은 선언 범위입니다. 300 g/m² 무도공지 EPD는 400 g/m² 라미네이트 제품을 포괄하지 않습니다.",
    }),
    ("h2", {
        "zh": "四、吊牌上能寫什麼：標籤義務與聲明紅線",
        "en": "4. What the tag may print: labelling duties and claim limits",
        "fr": "4. Ce que l'étiquette peut afficher : obligations d'étiquetage et limites des allégations",
        "es": "4. Qué puede imprimirse: obligaciones de etiquetado y límites de las afirmaciones",
        "ja": "4. 下げ札に書けること：表示義務と主張の限界",
        "ko": "4. 행택에 표기할 수 있는 것: 표시 의무와 주장의 한계",
    }),
    ("p", {
        "zh": "EPD 本身可以引用：「EPD on request」或註冊編號都能寫，前提是你的規格落在宣告範圍內。不能寫的是「碳中和」——那要依 ISO 14068-1 另做一套，EPD 不提供這個結論。歐盟 (EU) 2024/825 自 2026 年 9 月 27 日起適用，禁止沒有公認績效依據的泛稱，也要求可持續性標籤必須來自驗證體系。同一張吊牌還要滿足當地標籤義務：法國《消費法典》要求強制標示與洗護標識；西班牙依其消費者法規；日本《家庭用品品質表示法》要求纖維組成與取扱表示印在商品本體；韓國依《電器用品及生活用品安全管理法》下的纖維品質標示要求寫明混用率；中國 GB 5296.4 與 GB/T 8685 覆蓋同一塊內容。",
        "en": "The EPD itself can be referenced — “EPD available on request” or the registration number — provided your specification falls inside the declared scope. What cannot be printed is “carbon neutral”: that needs a separate route under ISO 14068-1, and an EPD does not deliver that conclusion. Directive (EU) 2024/825 applies from 27 September 2026, banning generic claims without recognised performance and requiring sustainability labels to come from a certification scheme. The same tag also owes local labelling: France's Code de la consommation requires mandatory mentions and care marking; Spain its consumer rules; Japan's Household Goods Quality Labelling Act puts fibre composition and care instructions on the product itself; Korea's fibre quality labelling under the Electrical Appliances and Consumer Products Safety Control Act requires the blend ratio; China's GB 5296.4 and GB/T 8685 cover the same ground.",
        "fr": "L'EPD elle-même peut être citée — « EPD sur demande » ou le numéro d'enregistrement — à condition que votre spécification entre dans le périmètre déclaré. Ce qui ne peut pas être imprimé, c'est « neutre en carbone » : cela exige une autre démarche selon ISO 14068-1, et une EPD ne fournit pas cette conclusion. La directive (UE) 2024/825 s'applique à partir du 27 septembre 2026 : elle interdit les allégations génériques sans performance reconnue et impose que les labels de durabilité proviennent d'un système de certification. La même étiquette doit aussi respecter l'étiquetage local : le Code de la consommation français exige des mentions obligatoires et le marquage de l'entretien ; l'Espagne ses règles de consommation ; le Japon la composition des fibres et les instructions d'entretien sur le produit ; la Corée le taux de mélange ; la Chine GB 5296.4 et GB/T 8685.",
        "es": "La propia EPD puede citarse —«EPD disponible bajo petición» o el número de registro— siempre que su especificación caiga dentro del alcance declarado. Lo que no puede imprimirse es «neutro en carbono»: eso exige otra vía según ISO 14068-1, y una EPD no da esa conclusión. El Reglamento (UE) 2024/825 se aplica desde el 27 de septiembre de 2026: prohíbe afirmaciones genéricas sin resultados reconocidos y exige que las etiquetas de sostenibilidad provengan de un sistema de certificación. La misma etiqueta debe cumplir el etiquetado local: el Code de la consommation francés exige menciones obligatorias y marcado de conservación; España sus normas de consumo; Japón la composición de fibras e instrucciones de cuidado en el producto; Corea la proporción de mezcla; China GB 5296.4 y GB/T 8685.",
        "ja": "EPD 自体は引用できます。「EPD は要請により提供」または登録番号を記載できますが、仕様が宣言範囲に入っていることが条件です。書けないのは「カーボンニュートラル」です。これは ISO 14068-1 に基づく別の手続きが必要で、EPD はその結論を与えません。(EU) 2024/825 は 2026 年 9 月 27 日から適用され、公認の実績根拠のない一般的な主張を禁じ、持続可能性ラベルを認証制度に由来するものに限ります。同じ下げ札は現地の表示義務も満たす必要があります。日本の家庭用品品質表示法は繊維の組成と取扱表示を商品本体に求め、景品表示法は EPD の引用でも優良誤認を問うため数値の出所を示す必要があります。中国は GB 5296.4 と GB/T 8685 が同じ内容を定めています。",
        "ko": "EPD 자체는 인용할 수 있습니다. '요청 시 EPD 제공' 또는 등록번호를 적을 수 있지만, 사양이 선언 범위 안에 있어야 합니다. 쓸 수 없는 것은 '탄소중립'입니다. 이는 ISO 14068-1에 따른 별도 절차가 필요하고 EPD는 그 결론을 주지 않습니다. (EU) 2024/825는 2026년 9월 27일부터 적용되어 공인된 성과 근거가 없는 일반적 주장을 금지하고, 지속가능성 라벨은 인증 체계에서 나온 것이어야 합니다. 같은 행택은 현지 표시 의무도 충족해야 합니다. 한국은 전기용품 및 생활용품 안전관리법에 따른 품질 표시에서 혼용률과 취급 표시를 요구하고, 표시광고법은 EPD 인용에서도 근거 없는 우월 표시를 문제 삼습니다. 중국은 GB 5296.4와 GB/T 8685가 같은 내용을 다룹니다.",
    }),
    ("table", (
        [
            {"zh": "文件", "en": "Document", "fr": "Document", "es": "Documento", "ja": "文書", "ko": "문서"},
            {"zh": "證明什麼", "en": "What it proves", "fr": "Ce qu'il prouve", "es": "Qué demuestra", "ja": "何を証明するか", "ko": "무엇을 증명하는가"},
            {"zh": "不證明什麼", "en": "What it does not prove", "fr": "Ce qu'il ne prouve pas", "es": "Qué no demuestra", "ja": "証明しないこと", "ko": "증명하지 않는 것"},
        ],
        [
            [
                {"zh": "EPD（ISO 14025）", "en": "EPD (ISO 14025)", "fr": "EPD (ISO 14025)", "es": "EPD (ISO 14025)", "ja": "EPD（ISO 14025）", "ko": "EPD(ISO 14025)"},
                {"zh": "按 PCR 核算、經查驗的多項環境指標與其邊界", "en": "several verified environmental indicators and their boundary, calculated per PCR", "fr": "plusieurs indicateurs environnementaux vérifiés et leur périmètre, calculés selon la PCR", "es": "varios indicadores ambientales verificados y su límite, calculados según la PCR", "ja": "PCR で算定され検証された複数の環境指標と境界", "ko": "PCR로 산정·검증된 여러 환경 지표와 경계"},
                {"zh": "碳已抵消、或產品已獲某種認證標誌", "en": "that carbon is offset, or that the product holds a certification mark", "fr": "que le carbone est compensé, ni qu'un label de certification est détenu", "es": "que el carbono esté compensado ni que exista un sello de certificación", "ja": "炭素が相殺済みであること、認証マークを取得したこと", "ko": "탄소가 상쇄되었다거나 인증 마크를 취득했다는 점"},
            ],
            [
                {"zh": "碳足跡（ISO 14067）", "en": "Carbon footprint (ISO 14067)", "fr": "Bilan carbone (ISO 14067)", "es": "Huella de carbono (ISO 14067)", "ja": "炭素足跡（ISO 14067）", "ko": "탄소발자국(ISO 14067)"},
                {"zh": "單一產品的氣候變遷指標與生命周期邊界", "en": "one climate indicator for one product with a stated life cycle boundary", "fr": "un indicateur climatique pour un produit, avec un périmètre de cycle de vie", "es": "un indicador climático para un producto con un límite de ciclo de vida", "ja": "製品 1 点の気候指標とライフサイクル境界", "ko": "제품 한 가지의 기후 지표와 전과정 경계"},
                {"zh": "水、酸化、生物多樣性等其他指標", "en": "water, acidification, biodiversity or other indicators", "fr": "l'eau, l'acidification, la biodiversité ou d'autres indicateurs", "es": "agua, acidificación, biodiversidad u otros indicadores", "ja": "水、酸性化、生物多様性などの他の指標", "ko": "물, 산성화, 생물다양성 등 다른 지표"},
            ],
            [
                {"zh": "FSC 監管鏈（CoC）", "en": "FSC chain of custody (CoC)", "fr": "Chaîne de contrôle FSC (CoC)", "es": "Cadena de custodia FSC (CoC)", "ja": "FSC 加工流通認証（CoC）", "ko": "FSC 관리체계(CoC)"},
                {"zh": "紙張來源與加工流通的追溯", "en": "where the paper comes from and how it moves through the chain", "fr": "l'origine du papier et son parcours dans la chaîne", "es": "el origen del papel y su recorrido en la cadena", "ja": "紙の出所と流通の追跡", "ko": "종이 출처와 유통 추적"},
                {"zh": "環境績效數據（碳、水、能耗）", "en": "environmental performance figures such as carbon, water or energy", "fr": "des chiffres de performance environnementale : carbone, eau, énergie", "es": "cifras de desempeño ambiental: carbono, agua o energía", "ja": "炭素・水・エネルギーの環境性能値", "ko": "탄소·물·에너지 같은 환경 성과 수치"},
            ],
        ],
    )),
    ("h2", {
        "zh": "五、怎麼寫進採購單",
        "en": "5. How to write it into the purchase order",
        "fr": "5. Comment l'inscrire dans la commande",
        "es": "5. Cómo incluirlo en el pedido",
        "ja": "5. 発注書への書き込み方",
        "ko": "5. 발주서에 반영하는 방법",
    }),
    ("p", {
        "zh": "採購單上寫五件事就夠：① 要求引用 PCR 名稱與版本；② 索取註冊編號與有效期；③ 確認宣告範圍覆蓋你的克重、塗布與尺寸；④ 指明系統邊界與是否含運；⑤ 約定資料更新頻率。成本只講影響因素：LCA 按產品族攤提，查驗按聲明計費，計畫年費固定，所以同克重、同塗布合併成一個產品族最省。從啟動到出證，常見區間是六到十二週。",
        "en": "Five lines in the PO are enough: (1) require the PCR name and version; (2) request the registration number and validity date; (3) confirm the declared scope covers your grammage, coating and size; (4) state the system boundary and whether freight is included; (5) agree how often the data is refreshed. Cost is described by drivers: the LCA is amortised across a product family, verification is charged per declaration and the programme fee is annual — so grouping same-grammage, same-coating items into one family is the cheapest route. From kick-off to issued declaration, six to twelve weeks is common.",
        "fr": "Cinq lignes dans la commande suffisent : (1) exiger le nom et la version de la PCR ; (2) demander le numéro d'enregistrement et la date de validité ; (3) confirmer que le périmètre déclaré couvre grammage, couchage et format ; (4) préciser le périmètre du système et l'inclusion ou non du transport ; (5) convenir de la fréquence de mise à jour. Le coût s'exprime en facteurs : l'ACV s'amortit sur une famille de produits, la vérification se facture par déclaration, la redevance de programme est annuelle — regrouper des articles de même grammage et même couchage est donc le moins coûteux. De lancement à délivrance, comptez souvent six à douze semaines.",
        "es": "Cinco líneas en el pedido bastan: (1) exigir el nombre y la versión de la PCR; (2) pedir el número de registro y la fecha de validez; (3) confirmar que el alcance declarado cubre gramaje, estucado y formato; (4) indicar el límite del sistema y si incluye transporte; (5) acordar la frecuencia de actualización. El coste se describe por factores: el ACV se amortiza en una familia de productos, la verificación se factura por declaración y la cuota del programa es anual; agrupar artículos de igual gramaje y estucado es lo más económico. Del inicio a la emisión suelen pasar de seis a doce semanas.",
        "ja": "発注書には五点を書けば足ります。(1) PCR の名称と版を明示する、(2) 登録番号と有効期限を求める、(3) 宣言範囲が坪量・塗工・寸法を覆うか確認する、(4) システム境界と輸送の包含を指定する、(5) データ更新の頻度を決める。コストは単価ではなく要因で語ります。LCA は製品ファミリーで按分し、検証は宣言ごと、プログラム料は年額です。同じ坪量・同じ塗工を一つのファミリーにまとめるのが最も安く済みます。着手から発行まで六〜十二週間が目安です。",
        "ko": "발주서에는 다섯 줄이면 충분합니다. (1) PCR 명칭과 판본을 요구하고, (2) 등록번호와 유효기간을 받고, (3) 선언 범위가 평량·도공·치수를 포괄하는지 확인하고, (4) 시스템 경계와 운송 포함 여부를 명시하고, (5) 데이터 갱신 주기를 합의합니다. 비용은 단가가 아니라 요인으로 설명합니다. LCA는 제품군에 분산되고 검증은 선언별로, 프로그램료는 연 단위입니다. 같은 평량과 같은 도공을 하나의 제품군으로 묶는 것이 가장 저렴합니다. 착수부터 발급까지 6~12주가 흔합니다.",
    }),
    ("callout", {
        "zh": "供應商說「我們有 EPD」時，先要註冊編號與 PCR 版本，再核對宣告範圍是否覆蓋你的克重與塗布。這兩步能篩掉大部分拿別家 EPD 借用、或拿舊版聲明充數的情況。",
        "en": "When a supplier says it has an EPD, ask for the registration number and the PCR version first, then check whether the declared scope covers your grammage and coating. Those two steps filter out most cases of a borrowed EPD or an expired declaration.",
        "fr": "Quand un fournisseur affirme avoir une EPD, demandez d'abord le numéro d'enregistrement et la version de la PCR, puis vérifiez que le périmètre déclaré couvre votre grammage et votre couchage. Ces deux étapes écartent la plupart des EPD empruntées ou des déclarations périmées.",
        "es": "Cuando un proveedor dice tener una EPD, pida primero el número de registro y la versión de la PCR, y compruebe si el alcance declarado cubre su gramaje y estucado. Esos dos pasos descartan la mayoría de las EPD prestadas o de las declaraciones caducadas.",
        "ja": "「EPD を持っています」と言われたら、まず登録番号と PCR の版を求め、宣言範囲が坪量と塗工を覆うか確認します。この二段階で、他社の EPD を流用した例や期限切れの宣言の大半を除けます。",
        "ko": "공급사가 'EPD가 있다'고 하면 먼저 등록번호와 PCR 판본을 요구하고, 선언 범위가 평량과 도공을 포괄하는지 확인하십시오. 이 두 단계로 다른 회사 EPD를 빌려 쓰거나 기한이 지난 선언을 내미는 사례 대부분을 걸러낼 수 있습니다.",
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
        {"zh": "<a href='fsc-certified-hang-tags.html'>FSC 認證吊牌：證書、標籤與採購單怎麼對</a>", "en": "<a href='fsc-certified-hang-tags.html'>FSC certified hang tags: matching certificate, logo and purchase order</a>", "fr": "<a href='fsc-certified-hang-tags.html'>Étiquettes FSC : accorder certificat, logo et commande</a>", "es": "<a href='fsc-certified-hang-tags.html'>Etiquetas FSC: cuadrar certificado, logo y pedido</a>", "ja": "<a href='fsc-certified-hang-tags.html'>FSC 認証下げ札：証書・ロゴ・発注書の突合</a>", "ko": "<a href='fsc-certified-hang-tags.html'>FSC 인증 행택: 인증서·로고·발주서 맞추기</a>"},
        {"zh": "<a href='carbon-footprint-hang-tag-label.html'>吊牌上的碳標籤：能印什麼、不能印什麼</a>", "en": "<a href='carbon-footprint-hang-tag-label.html'>Carbon labels on hang tags: what can and cannot be printed</a>", "fr": "<a href='carbon-footprint-hang-tag-label.html'>Étiquette carbone sur les étiquettes : ce qui peut être imprimé</a>", "es": "<a href='carbon-footprint-hang-tag-label.html'>Etiqueta de carbono en el hang tag: qué puede imprimirse</a>", "ja": "<a href='carbon-footprint-hang-tag-label.html'>下げ札のカーボン表示：書けること・書けないこと</a>", "ko": "<a href='carbon-footprint-hang-tag-label.html'>행택 탄소 라벨: 표기할 수 있는 것과 없는 것</a>"},
        {"zh": "<a href='trims-carbon-footprint-guide.html'>輔料的碳足跡怎麼算：邊界、分配與分配給誰</a>", "en": "<a href='trims-carbon-footprint-guide.html'>Carbon footprint of trims: boundaries, allocation and who owns the number</a>", "fr": "<a href='trims-carbon-footprint-guide.html'>Empreinte carbone des accessoires : périmètre et allocation</a>", "es": "<a href='trims-carbon-footprint-guide.html'>Huella de carbono de complementos: límites y asignación</a>", "ja": "<a href='trims-carbon-footprint-guide.html'>副資材の炭素足跡：境界・配分・責任</a>", "ko": "<a href='trims-carbon-footprint-guide.html'>부자재 탄소발자국: 경계·배분·책임</a>"},
        {"zh": "<a href='eu-green-claims-apparel-labels.html'>歐盟綠色聲明新規與服裝標籤：哪些說法不能印</a>", "en": "<a href='eu-green-claims-apparel-labels.html'>EU green claims rules and apparel labels: what cannot be printed</a>", "fr": "<a href='eu-green-claims-apparel-labels.html'>Allégations vertes UE et étiquettes : ce qui ne peut plus être imprimé</a>", "es": "<a href='eu-green-claims-apparel-labels.html'>Normas de alegaciones verdes UE y etiquetas: qué no puede imprimirse</a>", "ja": "<a href='eu-green-claims-apparel-labels.html'>EU のグリーン主張規制と衣料ラベル：書けない表現</a>", "ko": "<a href='eu-green-claims-apparel-labels.html'>EU 그린워싱 규제와 의류 라벨: 쓸 수 없는 표현</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把下一張吊牌的規格（克重、尺寸、塗布、油墨）發給我們，我們回一份清單：哪些聲明可直接引用、哪些要向造紙廠索取、哪些寫了會違規。",
            "en": "Send the specification of your next hang tag — grammage, size, coating, ink — and we return a list: which declarations can be cited directly, which must come from the paper mill, and which would breach the rules.",
            "fr": "Envoyez la spécification de votre prochaine étiquette — grammage, format, couchage, encre — et nous renvoyons une liste : quelles déclarations citer directement, lesquelles obtenir de la papeterie, lesquelles seraient irrégulières.",
            "es": "Envíe la especificación de su próxima etiqueta —gramaje, formato, estucado, tinta— y devolvemos una lista: qué declaraciones pueden citarse directamente, cuáles deben venir de la papelera y cuáles infringirían la norma.",
            "ja": "次回の下げ札の仕様（坪量、寸法、塗工、インク）をお送りください。そのまま引用できる宣言、製紙メーカーから取り付ける資料、記載すると違反になる項目を一覧で返します。",
            "ko": "다음 행택 사양(평량, 치수, 도공, 잉크)을 보내주시면 바로 인용할 수 있는 선언, 제지사에서 받아야 하는 자료, 표기하면 위반이 되는 항목을 목록으로 회신합니다.",
        },
        "btn": {"zh": "索取聲明清單", "en": "Request the declaration checklist", "fr": "Demander la liste des déclarations",
                "es": "Pedir la lista de declaraciones", "ja": "宣言チェックリストを依頼", "ko": "선언 체크리스트 요청"},
    }),
]

body1 = render(BODY1)
body1 = '  <section class="article-body">\n    <div class="container">\n\n' + body1 + "\n\n    </div>\n  </section>"

build_page("epd-paper-hang-tags-iso-14025", T1, D1, CAT1, H1_1, M, body1,
           "blog/epd-paper-hang-tags-iso-14025.html")

print("EN desc1:", len(D1["en"]))

# ==================== 文章二：碳中和声明 / ISO 14068-1 ====================
T2 = {
    "zh": "包裝袋能不能印「碳中和」：ISO 14068-1 與碳抵銷的邊界",
    "en": "Carbon-Neutral Packaging Bags: What ISO 14068-1 Allows You to Claim | TAGE",
    "fr": "Sacs d'emballage « neutres en carbone » : ce que permet l'ISO 14068-1 | TAGE",
    "es": "Bolsas de embalaje «neutras en carbono»: qué permite la ISO 14068-1 | TAGE",
    "ja": "包装袋の「カーボンニュートラル」表記：ISO 14068-1 が許す範囲｜TAGE",
    "ko": "포장 봉지 '탄소중립' 표기: ISO 14068-1이 허용하는 범위｜TAGE",
}
D2 = {
    "zh": "碳中和不是一句話，而是一條有順序的路徑。ISO 14068-1 要求先減排、再移除、最後才用抵消處理殘餘排放；歐盟自 2026 年 9 月起禁止以抵消為基礎的碳中和聲明。袋子該怎麼寫，本文給三種站得住的替代。",
    "en": "ISO 14068-1 allows a carbon-neutral claim only after reductions and removals, and the EU bans offset-based claims from 27 September 2026. What a packaging bag can print instead.",
    "fr": "L'ISO 14068-1 n'autorise une allégation de neutralité carbone qu'après réductions et absorptions, et l'UE interdit les allégations fondées sur la compensation dès le 27 septembre 2026. Trois formulations défendables.",
    "es": "La ISO 14068-1 solo permite afirmar neutralidad de carbono tras reducciones y absorciones, y la UE prohíbe las afirmaciones basadas en compensación desde el 27 de septiembre de 2026. Tres formulaciones defendibles.",
    "ja": "ISO 14068-1 がカーボンニュートラルを認めるのは、削減と吸収の後だけです。EU は 2026 年 9 月 27 日から相殺に基づく主張を禁止します。袋に書ける代替表現を三つ示します。",
    "ko": "ISO 14068-1은 감축과 흡수 이후에만 탄소중립 주장을 허용하며, EU는 2026년 9월 27일부터 상쇄 기반 주장을 금지합니다. 봉지에 쓸 수 있는 대안 세 가지를 정리합니다.",
}
CAT2 = {
    "zh": "綠色聲明與綠色洗白", "en": "Green Claims &amp; Greenwashing", "fr": "Allégations et écoblanchiment",
    "es": "Afirmaciones y lavado verde", "ja": "グリーン主張と洗浄", "ko": "그린워싱과 표시",
}
H1_2 = {
    "zh": "客戶要印「碳中和」，先分清減排、抵消與聲明",
    "en": "A Buyer Wants Carbon Neutral Printed: Separate Reduction, Offsets and the Claim",
    "fr": "Un client veut imprimer « neutre en carbone » : distinguer réduction, compensation et allégation",
    "es": "El cliente quiere imprimir «neutro en carbono»: separar reducción, compensación y afirmación",
    "ja": "「カーボンニュートラル」を印刷したい：削減・相殺・主張を分ける",
    "ko": "'탄소중립' 인쇄 요청: 감축·상쇄·주장을 구분하기",
}

BODY2 = [
    ("p", {
        "zh": "「袋子能不能印碳中和？」這個問題每年都會出現幾次。答案取決於客戶真正想要的是什麼：一個採購理由，還是一個能被稽核的聲明。ISO 14068-1:2023 把碳中和定義成一條有順序的路徑——先減排、再做移除、最後才允許用抵消處理無法再減的殘餘排放；而從 2026 年 9 月 27 日起，歐盟 (EU) 2024/825 禁止以抵消為基礎宣稱產品氣候中性。",
        "en": "Every year the question comes back: can we print carbon neutral on the bag? The answer depends on what the buyer actually wants — a procurement argument or an auditable claim. ISO 14068-1:2023 defines carbon neutrality as a sequence: reduce first, then remove, and only then offset the residual emissions that cannot be reduced further. And from 27 September 2026, Directive (EU) 2024/825 bans claiming that a product is climate neutral on the basis of offsetting.",
        "fr": "La question revient chaque année : peut-on imprimer « neutre en carbone » sur le sac ? La réponse dépend de ce que l'acheteur veut vraiment — un argument d'achat ou une allégation auditable. L'ISO 14068-1:2023 définit la neutralité carbone comme une séquence : réduire d'abord, puis absorber, et seulement ensuite compenser les émissions résiduelles qui ne peuvent plus être réduites. Et depuis le 27 septembre 2026, la directive (UE) 2024/825 interdit de qualifier un produit de neutre sur la base d'une compensation.",
        "es": "La pregunta vuelve cada año: ¿podemos imprimir «neutro en carbono» en la bolsa? La respuesta depende de lo que el comprador quiera de verdad: un argumento de compra o una afirmación auditable. La ISO 14068-1:2023 define la neutralidad de carbono como una secuencia: reducir primero, luego absorber, y solo después compensar las emisiones residuales que ya no pueden reducirse. Y desde el 27 de septiembre de 2026, el Reglamento (UE) 2024/825 prohíbe calificar un producto de neutro sobre la base de una compensación.",
        "ja": "「袋にカーボンニュートラルと印刷できるか」という問いは毎年戻ってきます。答えは、買い手が本当に求めているもの次第です。購買の理由づけか、監査に耐える主張か。ISO 14068-1:2023 はカーボンニュートラルを順序として定義します。まず削減し、次に吸収・除去し、最後に、これ以上減らせない残余排出だけを相殺する。そして 2026 年 9 月 27 日から、(EU) 2024/825 は相殺を根拠に製品を気候中立と称することを禁じます。",
        "ko": "‘봉지에 탄소중립을 인쇄할 수 있나’라는 질문은 해마다 돌아옵니다. 답은 바이어가 진짜 원하는 것에 달려 있습니다. 구매 명분인지, 감사에 견디는 주장인지입니다. ISO 14068-1:2023은 탄소중립을 순서로 정의합니다. 먼저 감축하고, 다음 흡수·제거하고, 마지막에 더 줄일 수 없는 잔여 배출만 상쇄합니다. 그리고 2026년 9월 27일부터 (EU) 2024/825는 상쇄를 근거로 제품을 기후중립이라고 부르는 것을 금지합니다.",
    }),
    ("h2", {
        "zh": "一、三件事被混在一起：減排、抵消、聲明",
        "en": "1. Three things get mixed up: reduction, offset, claim",
        "fr": "1. Trois choses se confondent : réduction, compensation, allégation",
        "es": "1. Tres cosas se confunden: reducción, compensación, afirmación",
        "ja": "1. 混同される三つ：削減・相殺・主張",
        "ko": "1. 뒤섞이는 세 가지: 감축·상쇄·주장",
    }),
    ("p", {
        "zh": "減排聲明說的是「同一功能單位，比基準年少排 x%」，要有基準年、邊界與計算方法；抵消是買憑證，處理的是別人項目減掉的碳；碳中和聲明則是「排放已被移除或抵消抵平」的結論。三者需要的證據完全不同，能印的字也不同。把抵消當成減排賣給客戶，是最常見、也最容易被廣告法與綠色聲明規則抓住的寫法。",
        "en": "A reduction claim says that one functional unit emits x% less than in a baseline year, and it needs a baseline, a boundary and a method. An offset is a purchased certificate for carbon reduced in someone else's project. A carbon-neutral claim is the conclusion that emissions are balanced by removals or offsets. The three need completely different evidence, and they license different words on the bag. Selling an offset as a reduction is the most common wording, and the one that advertising law and green claims rules catch first.",
        "fr": "Une allégation de réduction dit qu'une unité fonctionnelle émet x % de moins qu'une année de référence, et exige une référence, un périmètre et une méthode. Une compensation est un certificat acheté pour du carbone réduit dans le projet d'un autre. Une allégation de neutralité est la conclusion que les émissions sont équilibrées par des absorptions ou des compensations. Les trois exigent des preuves totalement différentes et autorisent des mots différents sur le sac. Vendre une compensation comme une réduction est la formulation la plus fréquente, et celle que le droit de la publicité et les règles sur les allégations vertes attrapent en premier.",
        "es": "Una afirmación de reducción dice que una unidad funcional emite un x % menos que en un año base, y exige base, límite y método. Una compensación es un certificado comprado por carbono reducido en el proyecto de otro. Una afirmación de neutralidad es la conclusión de que las emisiones se equilibran con absorciones o compensaciones. Las tres exigen pruebas totalmente distintas y habilitan palabras distintas en la bolsa. Vender una compensación como reducción es la redacción más frecuente y la primera que atrapan la ley de publicidad y las normas de alegaciones verdes.",
        "ja": "削減の主張は「同じ機能単位で基準年より x% 少ない」という内容で、基準年、境界、算定方法が必要です。相殺は他者のプロジェクトで削減された炭素を買う証書です。カーボンニュートラルの主張は、排出が吸収や相殺で均衡しているという結論です。三者は必要な証拠がまったく違い、袋に書ける語も変わります。相殺を削減として売るのは最も多い書き方で、広告法やグリーン主張規制が最初に捉える表現です。",
        "ko": "감축 주장은 '같은 기능단위에서 기준연도보다 x% 적게 배출'이라는 내용이며 기준연도, 경계, 산정 방법이 필요합니다. 상쇄는 다른 사업자가 줄인 탄소를 사는 인증서입니다. 탄소중립 주장은 배출이 흡수나 상쇄로 균형을 이룬다는 결론입니다. 셋은 필요한 증거가 전혀 다르고 봉지에 쓸 수 있는 단어도 다릅니다. 상쇄를 감축으로 파는 것이 가장 흔한 문구이며, 광고법과 그린워싱 규제가 가장 먼저 잡는 표현입니다.",
    }),
    ("h2", {
        "zh": "二、ISO 14068-1 的順序不能跳",
        "en": "2. The ISO 14068-1 sequence cannot be skipped",
        "fr": "2. La séquence de l'ISO 14068-1 ne se saute pas",
        "es": "2. La secuencia de la ISO 14068-1 no se puede saltar",
        "ja": "2. ISO 14068-1 の順序は飛ばせない",
        "ko": "2. ISO 14068-1의 순서는 건너뛸 수 없다",
    }),
    ("p", {
        "zh": "ISO 14068-1:2023 適用於組織與產品，核心是優先順序：① 直接與間接減排；② 提升移除（森林、土壤、碳捕集等）；③ 只對無法再減的殘餘排放使用抵消，而且必須分開揭露，不能把三者合成一個零。標準還要求公開基準年、量化方法、邊界變更與不確定性。換句話說，「買了抵消」永遠不足以推出「碳中和」，除非前面的減排與移除都已做完並可查。",
        "en": "ISO 14068-1:2023 applies to organisations and to products, and its core is the hierarchy: (1) direct and indirect emission reductions; (2) enhanced removals such as forests, soils or carbon capture; (3) offsets only for residual emissions that cannot be reduced further, and they must be disclosed separately — the three cannot be merged into one zero. The standard also requires a baseline year, the quantification method, boundary changes and uncertainty to be public. In other words, buying credits is never sufficient for a carbon-neutral conclusion unless the reductions and removals come first and can be checked.",
        "fr": "L'ISO 14068-1:2023 s'applique aux organisations et aux produits, et son cœur est la hiérarchie : (1) réduire les émissions directes et indirectes ; (2) renforcer les absorptions (forêts, sols, captage) ; (3) compenser uniquement les émissions résiduelles impossibles à réduire, en le divulguant séparément — les trois ne se fondent pas en un seul zéro. La norme exige aussi l'année de référence, la méthode de quantification, les changements de périmètre et l'incertitude. Autrement dit, acheter des crédits ne suffit jamais à conclure à la neutralité si les réductions et absorptions ne viennent pas d'abord et ne sont pas vérifiables.",
        "es": "La ISO 14068-1:2023 se aplica a organizaciones y productos, y su núcleo es la jerarquía: (1) reducir emisiones directas e indirectas; (2) reforzar las absorciones (bosques, suelos, captura); (3) compensar solo las emisiones residuales que no pueden reducirse más, divulgándolo por separado: las tres no se funden en un único cero. La norma exige también año base, método de cuantificación, cambios de límite e incertidumbre. En otras palabras, comprar créditos nunca basta para concluir neutralidad si las reducciones y absorciones no van primero y no son verificables.",
        "ja": "ISO 14068-1:2023 は組織と製品の双方に適用され、中核は優先順位です。(1) 直接・間接の排出削減、(2) 森林・土壌・回収などによる除去の強化、(3) これ以上減らせない残余排出に限った相殺。しかも三者は分けて開示し、一つのゼロにまとめてはいけません。基準年、算定量の方法、境界の変更、不確実性の公開も求められます。つまり、削減と除去が先にあり検証できなければ、証書の購入だけではカーボンニュートラルとは言えません。",
        "ko": "ISO 14068-1:2023은 조직과 제품에 모두 적용되며 핵심은 우선순위입니다. (1) 직접·간접 배출 감축, (2) 산림·토양·포집 등 흡수·제거 확대, (3) 더 줄일 수 없는 잔여 배출에만 상쇄. 그리고 셋은 별도로 공개해야 하며 하나의 0으로 합칠 수 없습니다. 기준연도, 산정 방법, 경계 변경, 불확실성 공개도 요구합니다. 즉 감축과 제거가 먼저 있고 검증 가능하지 않다면 인증서 구매만으로 탄소중립이라고 할 수 없습니다.",
    }),
    ("h2", {
        "zh": "三、一隻袋子的邊界與量級",
        "en": "3. One bag's boundary and order of magnitude",
        "fr": "3. Le périmètre et l'ordre de grandeur d'un sac",
        "es": "3. El límite y el orden de magnitud de una bolsa",
        "ja": "3. 袋 1 枚の境界と桁",
        "ko": "3. 봉지 한 장의 경계와 규모",
    }),
    ("p", {
        "zh": "以 30 cm × 40 cm、40 µm 的 LDPE 平袋為例，兩個面合計約 8.8 公克，加 8 cm 側褶約 11 公克；十萬只就是 0.9 到 1.1 公噸塑膠。同尺寸的 250 g/m² 紙袋約 60 公克，質量是六倍以上，但材料與製程不同，質量大不等於碳排大——這正是為什麼必須用 ISO 14067 算，而不是用秤重比環保。厚度按 ISO 4593 測定，克重按 g/m²，兩者不能互換。",
        "en": "Take a 30 cm × 40 cm LDPE flat bag at 40 µm: both faces come to about 8.8 g, and roughly 11 g with an 8 cm gusset; a hundred thousand bags is 0.9 to 1.1 tonnes of plastic. A 250 g/m² paper bag in the same format weighs about 60 g — more than six times the mass, but a different material and process, and mass is not carbon. That is exactly why ISO 14067 is used instead of weighing bags on a scale. Thickness is measured to ISO 4593, grammage in g/m², and the two are not interchangeable.",
        "fr": "Prenons un sac plat LDPE de 30 cm × 40 cm en 40 µm : les deux faces totalisent environ 8,8 g, et près de 11 g avec un soufflet de 8 cm ; cent mille sacs représentent 0,9 à 1,1 tonne de plastique. Un sac papier de 250 g/m² au même format pèse environ 60 g : plus de six fois la masse, mais une autre matière et un autre procédé, et la masse n'est pas le carbone. C'est précisément pourquoi on utilise l'ISO 14067 plutôt qu'une balance. L'épaisseur se mesure selon ISO 4593, le grammage en g/m², et les deux ne se convertissent pas.",
        "es": "Tomemos una bolsa plana de LDPE de 30 cm × 40 cm y 40 µm: ambas caras suman unos 8,8 g, y cerca de 11 g con fuelle de 8 cm; cien mil bolsas son de 0,9 a 1,1 toneladas de plástico. Una bolsa de papel de 250 g/m² del mismo formato pesa unos 60 g: más de seis veces la masa, pero otro material y otro proceso, y la masa no es carbono. Por eso se usa la ISO 14067 y no una báscula. El espesor se mide según ISO 4593, el gramaje en g/m², y no son intercambiables.",
        "ja": "30 cm × 40 cm、40 µm の LDPE 平袋なら両面で約 8.8 g、8 cm のマチを付けると約 11 g です。10 万枚で 0.9〜1.1 トンのプラスチックになります。同寸法の 250 g/m² 紙袋は約 60 g で、質量は六倍以上ですが、素材も工程も違い、質量が大きいことが炭素排出の大きさではありません。だからこそ秤ではなく ISO 14067 で算定します。厚さは ISO 4593、坪量は g/m² で測り、両者は換算できません。",
        "ko": "30 cm × 40 cm, 40 µm LDPE 평면 봉지라면 양면 합계 약 8.8 g, 8 cm 측폭을 넣으면 약 11 g입니다. 10만 장이면 플라스틱 0.9~1.1톤입니다. 같은 치수의 250 g/m² 종이백은 약 60 g으로 질량은 여섯 배 이상이지만 재질과 공정이 다르고, 질량이 크다고 탄소 배출이 큰 것은 아닙니다. 그래서 저울이 아니라 ISO 14067로 산정합니다. 두께는 ISO 4593, 평량은 g/m²로 측정하며 서로 환산되지 않습니다.",
    }),
    ("h2", {
        "zh": "四、抵消憑證的四個坑",
        "en": "4. Four traps in the offset certificate",
        "fr": "4. Quatre pièges du certificat de compensation",
        "es": "4. Cuatro trampas del certificado de compensación",
        "ja": "4. 相殺証書の四つの落とし穴",
        "ko": "4. 상쇄 인증서의 네 가지 함정",
    }),
    ("ul", [
        {"zh": "重複計算：同一單位碳被賣給兩個買方。查登記簿的註銷記錄，不要只看項目名稱。", "en": "Double counting: the same unit of carbon sold to two buyers. Check the registry cancellation record, not the project name.", "fr": "Double comptage : la même unité de carbone vendue à deux acheteurs. Vérifiez l'annulation au registre, pas le nom du projet.", "es": "Doble conteo: la misma unidad de carbono vendida a dos compradores. Revise la cancelación en el registro, no el nombre del proyecto.", "ja": "二重計上：同じ炭素単位が二人の買い手に売られる。プロジェクト名ではなく登録簿の無効化記録を確認する。", "ko": "이중 계산: 같은 탄소 단위가 두 구매자에게 판매됩니다. 사업명이 아니라 등록부의 소각 기록을 확인하십시오."},
        {"zh": "年份：五年前的減量憑證無法支撐今年的聲明。要看 vintage 與註銷日期。", "en": "Vintage: a credit from five years ago cannot support a claim made this year. Check the vintage and the cancellation date.", "fr": "Millésime : un crédit d'il y a cinq ans ne soutient pas une allégation de cette année. Vérifiez le millésime et la date d'annulation.", "es": "Vintage: un crédito de hace cinco años no sostiene una afirmación de este año. Compruebe el vintage y la fecha de cancelación.", "ja": "ヴィンテージ：5 年前の削減証書は今年の主張を支えません。ヴィンテージと無効化日を見ます。", "ko": "빈티지: 5년 전 감축 인증서는 올해 주장을 뒷받침하지 못합니다. 빈티지와 소각일을 확인하십시오."},
        {"zh": "註銷主體：憑證要註銷在品牌或產品名下，而不是留在供應商或仲介的帳戶裡。", "en": "Cancellation owner: credits must be retired in the brand's or the product's name, not left in a supplier's or broker's account.", "fr": "Titulaire de l'annulation : les crédits doivent être annulés au nom de la marque ou du produit, pas laissés chez le fournisseur ou le courtier.", "es": "Titular de la cancelación: los créditos deben retirarse a nombre de la marca o del producto, no quedar en la cuenta del proveedor o del bróker.", "ja": "無効化の名義：証書はブランドまたは製品名義で無効化する必要があり、供給者や仲介の口座に残してはいけません。", "ko": "소각 명의: 인증서는 브랜드나 제품 명의로 소각해야 하며 공급사나 중개 계좌에 남겨두면 안 됩니다."},
        {"zh": "對應調整：依《巴黎協定》第六條，東道國若不對該減量做相應調整，這張憑證不能算進買方的國家清單，也不宜支撐產品聲明。要問賣方能不能出示對應調整或授權說明。", "en": "Corresponding adjustment: under Article 6 of the Paris Agreement, if the host country does not adjust for the reduction, the credit cannot count in the buyer's national inventory and should not support a product claim. Ask whether the seller can show an authorisation or adjustment statement.", "fr": "Ajustement correspondant : selon l'article 6 de l'Accord de Paris, si le pays hôte n'effectue pas l'ajustement, le crédit ne compte pas dans l'inventaire national de l'acheteur et ne devrait pas soutenir une allégation produit. Demandez l'autorisation ou la déclaration d'ajustement.", "es": "Ajuste correspondiente: según el artículo 6 del Acuerdo de París, si el país anfitrión no ajusta la reducción, el crédito no cuenta en el inventario nacional del comprador y no debería sostener una afirmación de producto. Pregunte por la autorización o la declaración de ajuste.", "ja": "対応調整：パリ協定第 6 条により、ホスト国が削減分を調整しなければ、その証書は買い手の国別インベントリに算入できず、製品の主張を支えるべきでもありません。授権や調整の説明を求めます。", "ko": "대응 조정: 파리협정 제6조에 따라 호스트국이 감축분을 조정하지 않으면 해당 인증서는 구매자의 국가 인벤토리에 산입할 수 없고 제품 주장을 뒷받침해서도 안 됩니다. 승인 또는 조정 설명을 요구하십시오."},
    ]),
    ("h2", {
        "zh": "五、法規紅線：2026 年 9 月 27 日之後",
        "en": "5. The legal line: after 27 September 2026",
        "fr": "5. La ligne juridique : après le 27 septembre 2026",
        "es": "5. La línea legal: después del 27 de septiembre de 2026",
        "ja": "5. 規制の線引き：2026 年 9 月 27 日以降",
        "ko": "5. 규제선: 2026년 9월 27일 이후",
    }),
    ("p", {
        "zh": "歐盟 (EU) 2024/825 明列：以抵消為基礎宣稱產品具有中性、減少或正面環境影響，屬不正當商業行為；沒有公認績效依據的泛稱也在禁止之列。法國《消費法典》把這類寫法歸入誤導性商業行為，包裝上還要求 Triman 與分類標識；西班牙依《反不正當競爭法》(Ley 3/1991) 處理誤導性環保宣稱；日本《景品表示法》以優良誤認規範，塑膠袋另有《容器包裝回收法》的プラ標識；韓國依《表示廣告法》與《資源節約與再生利用促進法》要求分離排放標識；中國《廣告法》禁止虛假廣告，產品碳足跡可依 GB/T 24067-2024 核算。",
        "en": "Directive (EU) 2024/825 lists it explicitly: claiming that a product has a neutral, reduced or positive environmental impact on the basis of offsetting is an unfair commercial practice, and generic claims without recognised performance are banned too. France's Code de la consommation treats such wording as a misleading commercial practice, and packaging also needs the Triman sorting mark. Spain applies its Unfair Competition Act (Ley 3/1991) to misleading environmental claims. Japan's Act against Unjustifiable Premiums and Misleading Representations covers it, and plastic bags also carry the プラ mark under the Containers and Packaging Recycling Act. Korea's Act on Fair Labelling and Advertising and its resource recycling act require the separate-discharge mark. China's Advertising Law bans false advertising, and a product carbon footprint can be quantified under GB/T 24067-2024.",
        "fr": "La directive (UE) 2024/825 le dit explicitement : affirmer qu'un produit a un impact neutre, réduit ou positif sur la base d'une compensation constitue une pratique commerciale déloyale, et les allégations génériques sans performance reconnue sont également interdites. Le Code de la consommation français qualifie ces formulations de pratique commerciale trompeuse, et l'emballage doit aussi porter le Triman. L'Espagne applique sa loi sur la concurrence déloyale (Ley 3/1991) aux allégations environnementales trompeuses. Le Japon applique sa loi contre les représentations trompeuses, et les sacs plastique portent le marquage プラ au titre de la loi sur le recyclage des emballages. La Corée exige la marque de tri sélectif via sa loi sur la publicité et sa loi sur le recyclage. La Chine interdit la publicité mensongère et permet de quantifier l'empreinte produit selon GB/T 24067-2024.",
        "es": "El Reglamento (UE) 2024/825 lo enumera: afirmar que un producto tiene un impacto neutro, reducido o positivo sobre la base de una compensación es una práctica comercial desleal, y las afirmaciones genéricas sin resultados reconocidos también se prohíben. El Code de la consommation francés lo trata como práctica comercial engañosa, y el envase lleva además el Triman. España aplica la Ley 3/1991 de Competencia Desleal a las afirmaciones ambientales engañosas. Japón aplica su ley contra representaciones engañosas, y las bolsas de plástico llevan la marca プラ conforme a la ley de reciclaje de envases. Corea exige la marca de separación de residuos mediante su ley de publicidad y su ley de reciclaje. China prohíbe la publicidad falsa y permite cuantificar la huella de producto con GB/T 24067-2024.",
        "ja": "(EU) 2024/825 は明記しています。相殺を根拠に製品が中立的・削減的・正の環境影響を持つと称することは不当な商行為であり、公認の実績根拠のない一般的な主張も禁じられます。フランスの消費法典はこれを誤認的商行為として扱い、包装には Triman の表示も求めます。スペインは不正競争防止法（Ley 3/1991）で誤認的環境主張を処理します。日本は景品表示法の優良誤認で捉え、プラスチック袋には容器包装リサイクル法のプラ識別表示が必要です。韓国は表示広告法と資源節約・再活用促進法で分別排出表示を求めます。中国の広告法は虚偽広告を禁じ、製品炭素足跡は GB/T 24067-2024 で算定できます。",
        "ko": "(EU) 2024/825는 분명히 적시합니다. 상쇄를 근거로 제품이 중립적·감축적·긍정적 환경영향을 가진다고 주장하는 것은 불공정 상행위이며, 공인된 성과 근거가 없는 일반적 주장도 금지됩니다. 프랑스 소비법전은 이를 기만적 상행위로 다루고, 포장에는 Triman 표시도 요구합니다. 스페인은 불공정경쟁법(Ley 3/1991)으로 기만적 환경 주장을 처리합니다. 일본은 경품표시법의 우량오인 규정으로 잡고, 비닐봉지에는 용기포장재활용법의 플라스틱 식별 표시가 필요합니다. 한국은 표시광고법으로 환경 문구의 입증 책임을 요구하고, 자원의 절약과 재활용촉진에 관한 법률에 따라 봉지에 분리배출 표시 의무가 있습니다. 같은 화물의 의류에는 품질 표시와 혼용률, 취급 표시가 별도로 붙습니다. 중국 광고법은 허위 광고를 금지하며 제품 탄소발자국은 GB/T 24067-2024로 산정할 수 있습니다.",
    }),
    ("h2", {
        "zh": "六、三種站得住的替代寫法",
        "en": "6. Three alternatives that hold up",
        "fr": "6. Trois formulations qui tiennent",
        "es": "6. Tres formulaciones que resisten",
        "ja": "6. 耐える三つの代替表現",
        "ko": "6. 견디는 세 가지 대안 문구",
    }),
    ("table", (
        [
            {"zh": "寫法", "en": "Wording", "fr": "Formulation", "es": "Redacción", "ja": "表現", "ko": "문구"},
            {"zh": "需要的證據", "en": "Evidence needed", "fr": "Preuves nécessaires", "es": "Pruebas necesarias", "ja": "必要な証拠", "ko": "필요한 증거"},
            {"zh": "風險", "en": "Risk", "fr": "Risque", "es": "Riesgo", "ja": "リスク", "ko": "위험"},
        ],
        [
            [
                {"zh": "碳足跡已核算：每千只 x kg CO₂e（基準年、邊界、方法）", "en": "Carbon footprint quantified: x kg CO₂e per 1,000 bags, with baseline, boundary and method", "fr": "Empreinte quantifiée : x kg CO₂e pour 1 000 sacs, avec référence, périmètre et méthode", "es": "Huella cuantificada: x kg CO₂e por 1.000 bolsas, con base, límite y método", "ja": "炭素足跡を算定：1,000 枚あたり x kg CO₂e（基準年・境界・方法）", "ko": "탄소발자국 산정: 1,000장당 x kg CO₂e(기준연도·경계·방법)"},
                {"zh": "ISO 14067 報告、功能單位與不確定性說明", "en": "an ISO 14067 report with functional unit and uncertainty", "fr": "un rapport ISO 14067 avec unité fonctionnelle et incertitude", "es": "un informe ISO 14067 con unidad funcional e incertidumbre", "ja": "ISO 14067 報告書、機能単位、不確実性の説明", "ko": "ISO 14067 보고서, 기능단위, 불확실성 설명"},
                {"zh": "低——只要數字與報告一致", "en": "low, provided the figure matches the report", "fr": "faible, si le chiffre correspond au rapport", "es": "bajo, si la cifra coincide con el informe", "ja": "低い（数値が報告書と一致すれば）", "ko": "낮음(수치가 보고서와 일치하면)"},
            ],
            [
                {"zh": "單只減重 x%：40 µm 降至 30 µm，同尺寸同材質", "en": "x% lighter per bag: 40 µm to 30 µm, same size and resin", "fr": "x % plus léger : 40 µm à 30 µm, même format et même résine", "es": "x % más ligera: de 40 µm a 30 µm, mismo formato y resina", "ja": "1 枚あたり x% 減量：40 µm から 30 µm、同寸法・同樹脂", "ko": "장당 x% 경량화: 40 µm에서 30 µm, 같은 치수·같은 수지"},
                {"zh": "ISO 4593 測厚記錄、前後兩版樣品與克重對照", "en": "ISO 4593 thickness records plus before-and-after samples and grammage", "fr": "relevés d'épaisseur ISO 4593 et échantillons avant/après", "es": "registros de espesor ISO 4593 y muestras de antes y después", "ja": "ISO 4593 の厚さ記録、前後のサンプルと坪量の対照", "ko": "ISO 4593 두께 기록, 이전·이후 샘플과 평량 대조"},
                {"zh": "低——可量測、可重複", "en": "low: measurable and repeatable", "fr": "faible : mesurable et reproductible", "es": "bajo: medible y repetible", "ja": "低い（測定可能で再現できる）", "ko": "낮음(측정 가능하고 재현 가능)"},
            ],
            [
                {"zh": "再生含量 x%（GRS／RCS，交易憑證可查）", "en": "x% recycled content, GRS or RCS, with a traceable transaction certificate", "fr": "x % de contenu recyclé, GRS ou RCS, avec certificat de transaction vérifiable", "es": "x % de contenido reciclado, GRS o RCS, con certificado de transacción verificable", "ja": "再生含有率 x%（GRS／RCS、取引証明書で確認可能）", "ko": "재생 함량 x%(GRS/RCS, 거래 인증서 확인 가능)"},
                {"zh": "交易憑證（TC）、認證範圍與批次對應", "en": "the transaction certificate, the certification scope and batch mapping", "fr": "le certificat de transaction, le périmètre de certification et les lots", "es": "el certificado de transacción, el alcance de certificación y los lotes", "ja": "取引証明書、認証範囲、ロットの対応", "ko": "거래 인증서, 인증 범위, 배치 대응"},
                {"zh": "低——但比例與批次要對得上", "en": "low, provided the percentage matches the batch", "fr": "faible, si le pourcentage correspond au lot", "es": "bajo, si el porcentaje coincide con el lote", "ja": "低い（比率とロットが対応すれば）", "ko": "낮음(비율과 배치가 맞으면)"},
            ],
        ],
    )),
    ("callout", {
        "zh": "客戶堅持要那三個字時，把句子拆開：「碳足跡已按 ISO 14067 核算，並於 2025 年減排 x%；殘餘排放以憑證抵消，註銷編號 xxx」。同樣的資訊量，稽核拿得出來，法規不會咬。",
        "en": "When the buyer insists on those two words, split the sentence: “Carbon footprint quantified under ISO 14067, reduced x% in 2025; residual emissions offset, cancellation number xxx.” Same information, auditable, and the regulator has nothing to bite.",
        "fr": "Si le client tient aux deux mots, découpez la phrase : « Empreinte carbone quantifiée selon ISO 14067, réduite de x % en 2025 ; émissions résiduelles compensées, numéro d'annulation xxx. » Même information, auditable, et rien à reprocher.",
        "es": "Si el comprador insiste en esas dos palabras, separe la frase: «Huella de carbono cuantificada según ISO 14067, reducida un x % en 2025; emisiones residuales compensadas, número de cancelación xxx». La misma información, auditable y sin flancos.",
        "ja": "買い手が二語に固執するなら、文を分けます。「炭素足跡は ISO 14067 で算定、2025 年に x% 削減。残余排出は証書で相殺、無効化番号 xxx」。情報量は同じで、監査に耐え、規制の隙もありません。",
        "ko": "바이어가 그 두 단어를 고집하면 문장을 나누십시오. '탄소발자국은 ISO 14067로 산정, 2025년 x% 감축. 잔여 배출은 인증서로 상쇄, 소각 번호 xxx'. 정보량은 같고 감사에 견디며 규제가 물고 늘어질 곳이 없습니다.",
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
        {"zh": "<a href='eu-green-claims-apparel-labels.html'>歐盟綠色聲明新規：2026 年 9 月起哪些說法不能印</a>", "en": "<a href='eu-green-claims-apparel-labels.html'>EU green claims rules: what cannot be printed from September 2026</a>", "fr": "<a href='eu-green-claims-apparel-labels.html'>Allégations vertes UE : ce qui ne peut plus être imprimé dès septembre 2026</a>", "es": "<a href='eu-green-claims-apparel-labels.html'>Normas de alegaciones verdes UE: qué no puede imprimirse desde septiembre de 2026</a>", "ja": "<a href='eu-green-claims-apparel-labels.html'>EU のグリーン主張規制：2026 年 9 月から書けない表現</a>", "ko": "<a href='eu-green-claims-apparel-labels.html'>EU 그린워싱 규제: 2026년 9월부터 쓸 수 없는 표현</a>"},
        {"zh": "<a href='recycled-content-claims-trims-grs-rcs.html'>再生含量聲稱：GRS、RCS 與 ISO 14021 的差別</a>", "en": "<a href='recycled-content-claims-trims-grs-rcs.html'>Recycled content claims: GRS, RCS and ISO 14021 compared</a>", "fr": "<a href='recycled-content-claims-trims-grs-rcs.html'>Contenu recyclé : GRS, RCS et ISO 14021</a>", "es": "<a href='recycled-content-claims-trims-grs-rcs.html'>Contenido reciclado: GRS, RCS e ISO 14021</a>", "ja": "<a href='recycled-content-claims-trims-grs-rcs.html'>再生素材の主張：GRS・RCS・ISO 14021</a>", "ko": "<a href='recycled-content-claims-trims-grs-rcs.html'>재생 함량 주장: GRS·RCS·ISO 14021</a>"},
        {"zh": "<a href='carbon-footprint-hang-tag-label.html'>吊牌上的碳標籤：能印什麼、不能印什麼</a>", "en": "<a href='carbon-footprint-hang-tag-label.html'>Carbon labels on hang tags: what can and cannot be printed</a>", "fr": "<a href='carbon-footprint-hang-tag-label.html'>Étiquette carbone : ce qui peut être imprimé</a>", "es": "<a href='carbon-footprint-hang-tag-label.html'>Etiqueta de carbono: qué puede imprimirse</a>", "ja": "<a href='carbon-footprint-hang-tag-label.html'>下げ札のカーボン表示：書けること・書けないこと</a>", "ko": "<a href='carbon-footprint-hang-tag-label.html'>행택 탄소 라벨: 표기 가능 범위</a>"},
        {"zh": "<a href='poly-bag-eco-options.html'>環保服裝包裝袋選項：可降解袋、再生 PE 袋與 PLA 袋怎麼選</a>", "en": "<a href='poly-bag-eco-options.html'>Eco garment bag options: degradable, recycled PE and PLA compared</a>", "fr": "<a href='poly-bag-eco-options.html'>Sacs écologiques : dégradables, PE recyclé et PLA comparés</a>", "es": "<a href='poly-bag-eco-options.html'>Bolsas ecológicas: degradables, PE reciclado y PLA</a>", "ja": "<a href='poly-bag-eco-options.html'>環境配慮の衣料袋：分解性・再生 PE・PLA の比較</a>", "ko": "<a href='poly-bag-eco-options.html'>친환경 의류 봉지: 분해성·재생 PE·PLA 비교</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把袋型尺寸、厚度、材質與目標市場發給我們，我們回一份對照表：哪些字可以印、要備哪些證據、哪些寫法在該市場會被判定誤導。",
            "en": "Send the bag format, thickness, material and target market, and we return a table: which words can be printed, which evidence is needed, and which wording would be judged misleading in that market.",
            "fr": "Envoyez le format, l'épaisseur, la matière et le marché visé : nous renvoyons un tableau — quels mots imprimer, quelles preuves réunir, quelles formulations seraient jugées trompeuses sur ce marché.",
            "es": "Envíe formato, espesor, material y mercado destino, y devolvemos una tabla: qué palabras pueden imprimirse, qué pruebas hacen falta y qué redacción se consideraría engañosa en ese mercado.",
            "ja": "袋の寸法、厚さ、素材、対象市場をお送りください。印刷できる語、必要な証拠、その市場で誤認と判断される表現を一覧で返します。",
            "ko": "봉지 치수, 두께, 재질, 목표 시장을 보내주시면 인쇄할 수 있는 문구, 필요한 증거, 해당 시장에서 오인으로 판정될 표현을 표로 회신합니다.",
        },
        "btn": {"zh": "索取聲明對照表", "en": "Request the claims matrix", "fr": "Demander le tableau des allégations",
                "es": "Pedir la tabla de afirmaciones", "ja": "主張対照表を依頼", "ko": "주장 대조표 요청"},
    }),
]

body2 = render(BODY2)
body2 = '  <section class="article-body">\n    <div class="container">\n\n' + body2 + "\n\n    </div>\n  </section>"

build_page("carbon-neutral-packaging-bag-iso-14068", T2, D2, CAT2, H1_2, M, body2,
           "blog/carbon-neutral-packaging-bag-iso-14068.html")

print("EN desc2:", len(D2["en"]))

# ==================== 卡片插入 blog/index.html ====================
CARDS = [
    dict(slug="epd-paper-hang-tags-iso-14025.html",
         cat={"zh": "認證與碳足跡", "en": "Certification &amp; Carbon", "fr": "Certification et carbone",
              "es": "Certificación y carbono", "ja": "認証と炭素", "ko": "인증과 탄소"},
         h3={"zh": "吊牌與紙袋的 EPD：ISO 14025 聲明怎麼交給客戶",
             "en": "EPD for Paper Hang Tags: What ISO 14025 Actually Certifies",
             "fr": "EPD des étiquettes papier : ce que certifie l'ISO 14025",
             "es": "EPD para etiquetas de papel: qué certifica la ISO 14025",
             "ja": "紙製下げ札の EPD：ISO 14025 が証明する範囲",
             "ko": "종이 행택 EPD: ISO 14025가 증명하는 범위"},
         p={"zh": "不是碳數字。PCR、LCA、查驗三層怎麼搭，資料在造紙廠手上，吊牌上哪些字能印、哪些不能。",
            "en": "Not a carbon number. How PCR, LCA and verification stack up, whose data it is, and what the tag may print.",
            "fr": "Pas un chiffre carbone. Comment s'articulent PCR, ACV et vérification, à qui sont les données, et ce que l'étiquette peut afficher.",
            "es": "No es una cifra de carbono. Cómo se articulan PCR, ACV y verificación, de quién son los datos y qué puede imprimirse.",
            "ja": "炭素数値ではありません。PCR・LCA・検証の重なり、データの持ち主、下げ札に書ける語を整理します。",
            "ko": "탄소 수치가 아닙니다. PCR·LCA·검증의 구조, 데이터 소유자, 행택에 쓸 수 있는 문구를 정리합니다."}),
    dict(slug="carbon-neutral-packaging-bag-iso-14068.html",
         cat={"zh": "綠色聲明與綠色洗白", "en": "Green Claims", "fr": "Allégations environnementales",
              "es": "Afirmaciones ambientales", "ja": "グリーン主張と表示", "ko": "그린워싱과 표시"},
         h3={"zh": "包裝袋能不能印「碳中和」：ISO 14068-1 的邊界",
             "en": "Can a Bag Say Carbon Neutral? What ISO 14068-1 Allows",
             "fr": "Un sac peut-il dire « neutre en carbone » ? Ce que permet l'ISO 14068-1",
             "es": "¿Puede una bolsa decir «neutra en carbono»? Qué permite la ISO 14068-1",
             "ja": "袋に「カーボンニュートラル」と書けるか：ISO 14068-1 の範囲",
             "ko": "봉지에 '탄소중립'을 쓸 수 있나: ISO 14068-1의 범위"},
         p={"zh": "先減、再移除、最後才抵消；2026 年 9 月 27 日起歐盟禁止以抵消為基礎的中和聲明。三種站得住的替代寫法。",
            "en": "Reduce, remove, then offset — and from 27 September 2026 the EU bans offset-based neutrality claims. Three defensible alternatives.",
            "fr": "Réduire, absorber, puis compenser — et dès le 27 septembre 2026 l'UE interdit les allégations de neutralité fondées sur la compensation. Trois alternatives.",
            "es": "Reducir, absorber y luego compensar; desde el 27 de septiembre de 2026 la UE prohíbe afirmar neutralidad con compensaciones. Tres alternativas sólidas.",
            "ja": "削減、除去、最後に相殺。2026 年 9 月 27 日から EU は相殺に基づく中立主張を禁止します。耐える代替表現を三つ。",
            "ko": "감축, 제거, 마지막에 상쇄. 2026년 9월 27일부터 EU는 상쇄 기반 중립 주장을 금지합니다. 견디는 대안 세 가지."}),
]
READ = {"zh": "閱讀全文 →", "en": "Read more →", "fr": "Lire la suite →", "es": "Leer más →",
        "ja": "続きを読む →", "ko": "자세히 보기 →"}

blocks = []
for c in CARDS:
    blocks.append('      <article class="post-card">')
    blocks.append('        <span class="tag" %s>%s</span>' % (A(c["cat"]), esc(c["cat"]["zh"])))
    blocks.append('        <h3 %s>%s</h3>' % (A(c["h3"]), esc(c["h3"]["zh"])))
    blocks.append('        <p %s>%s</p>' % (A(c["p"]), esc(c["p"]["zh"])))
    blocks.append('        <a class="more" href="%s" %s>%s</a>' % (c["slug"], A(READ), esc(READ["zh"])))
    blocks.append('      </article>')

new = "\n".join(blocks) + "\n"
path = "blog/index.html"
s = open(path, encoding="utf-8").read()
anchor = '      <div class="post-grid">\n'
assert s.count(anchor) == 1, s.count(anchor)
for c in CARDS:
    assert c["slug"] not in s, c["slug"]
s = s.replace(anchor, anchor + new, 1)
open(path, "w", encoding="utf-8", newline="").write(s)
print("inserted 2 cards into blog/index.html; file now %d bytes" % len(s.encode("utf-8")))
