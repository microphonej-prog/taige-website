# -*- coding: utf-8 -*-
"""2026-11-29 14:00 每日 FAQ：建两篇环保x辅料文章
1) korea-packaging-epr-garment-bags.html  （环保法规与合规）
2) reusable-garment-mailer-spec-guide.html（循环与减量，复用 blog/_body_reusable.html 正文）
"""
import re, sys

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
TEMPLATE = "blog/bio-based-garment-bag-content-verification.html"
OLD_TITLE_ZH = "生物基包裝袋：ASTM D6866 與 EN 16640 到底證明瞭什麼"
OLD_SLUG = "bio-based-garment-bag-content-verification"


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

    # 1) 正文区域
    t, n = re.subn(r'  <section class="article-body">.*?</main>', body_html + "\n</main>", t, count=1, flags=re.S)
    assert n == 1, "body region"

    # 2) title
    title_tag = '<title %s>%s</title>' % (A(title), esc(title["zh"]))
    t, n = re.subn(r'<title[^>]*>.*?</title>', lambda m: title_tag, t, count=1, flags=re.S)
    assert n == 1, "title"

    # 3) description（模板里是单行 meta）
    desc_tag = '<meta name="description" %s content="%s">' % (A(desc), esc(desc["zh"]))
    t, n = re.subn(r'<meta name="description"[^\n]*?>', lambda m: desc_tag, t, count=1)
    assert n == 1, "desc"

    # 4) hero crumb 的分类 span
    span = '<span %s>%s</span>' % (A(crumb_cat), esc(crumb_cat["zh"]))
    t, n = re.subn(r'<span data-zh="[^"]*"[^>]*>[^<]*</span>', lambda m: span, t, count=1)
    assert n == 1, "crumb span"

    # 5) h1
    h1_tag = '<h1 %s>%s</h1>' % (A(h1), esc(h1["zh"]))
    t, n = re.subn(r'<h1[^>]*>.*?</h1>', lambda m: h1_tag, t, count=1, flags=re.S)
    assert n == 1, "h1"

    # 6) hero 的更新日期行
    meta_tag = '<p %s>%s</p>' % (A(meta_line), esc(meta_line["zh"]))
    t, n = re.subn(r'<p data-zh="泰閣包裝 · 更新於[^>]*>[^<]*</p>', lambda m: meta_tag, t, count=1)
    assert n == 1, "meta line"

    # 7) slug / JSON-LD 标题
    t = t.replace(OLD_SLUG + ".html", slug + ".html")
    t, n = re.subn(re.escape(OLD_TITLE_ZH), lambda m: esc(title["zh"]), t)
    assert n == 2, "json-ld headline+breadcrumb: %d" % n

    open(out_path, "w", encoding="utf-8", newline="").write(t)
    print("wrote", out_path, len(t.encode("utf-8")), "bytes")


# ============ 文章一：韩国包装 EPR ============
T1 = {
 "zh": "韓國包裝 EPR：服裝包裝袋與吊牌的標示、等級與申報",
 "en": "Korea Packaging EPR for Custom Garment Bags and Hang Tags: Marks, Grades, Filings",
 "fr": "REP coréenne des emballages : sacs et étiquettes, marquage et déclaration",
 "es": "REP coreana de envases: bolsas y etiquetas, marcado y declaración",
 "ja": "韓国の包装 EPR：衣料用袋と下げ札の表示・等級・申告",
 "ko": "한국 포장 EPR: 의류 포장백과 행택의 표시·등급·신고",
}
D1 = {
 "zh": "韓國按重量對服裝包裝袋收費，並要求袋面印上分類排出標示與可回收等級。這篇整理材質結構自主評估、等級判定與進口商要的申報資料。",
 "en": "Korea charges garment poly bags by weight and requires a sorting mark plus a recyclability grade before sale. What to print, what to file, and who signs it.",
 "fr": "La Corée facture les sacs au poids et impose un marquage de tri et une note de recyclabilité. Ce qu'il faut imprimer et déclarer.",
 "es": "Corea cobra las bolsas por peso y exige marcado de separación y calificación de reciclabilidad. Qué imprimir y qué declarar.",
 "ja": "韓国は衣料用袋を重量で課金し、分別排出表示と再活用等級の表示を求めます。印刷する内容と申告資料を整理します。",
 "ko": "한국은 의류 포장백을 무게로 부과하고 분리배출 표시와 재활용 등급 표시를 요구합니다. 인쇄할 내용과 신고 자료를 정리합니다.",
}
CAT1 = {
 "zh": "環保法規與合規", "en": "Regulations and Compliance", "fr": "Réglementation et conformité",
 "es": "Normativa y cumplimiento", "ja": "環境法規と適合", "ko": "환경 규제와 적합성",
}
H1_1 = {
 "zh": "韓國包裝 EPR：一個服裝包裝袋與一張吊牌上必須出現什麼",
 "en": "Korea Packaging EPR: What a Garment Bag and a Hang Tag Must Show",
 "fr": "REP coréenne : ce qu'un sac de vêtement et une étiquette doivent porter",
 "es": "REP coreana: qué debe llevar una bolsa de prendas y una etiqueta",
 "ja": "韓国の包装 EPR：衣料用袋と下げ札に何を表示するか",
 "ko": "한국 포장 EPR: 의류 포장백과 행택에 무엇을 표시해야 하나",
}
M1 = {
 "zh": "泰閣包裝 · 更新於 2026年11月29日", "en": "By TAGE Packaging · Updated November 29, 2026",
 "fr": "Par TAGE Packaging · Mis à jour le 29 novembre 2026",
 "es": "Por TAGE Packaging · Actualizado el 29 de noviembre de 2026",
 "ja": "泰閣包装 · 2026年11月29日更新", "ko": "TAGE 패키징 · 2026년 11월 29일 업데이트",
}

BODY1 = [
 ("p", {
  "zh": "一張包裝袋上的印刷，可以讓韓國進口商直接把貨擋下來。自「包裝材質・結構評估」上路後，在韓國銷售的服裝包裝袋要帶兩種標示：一種告訴消費者怎麼分類丟棄，另一種告訴主管機關它有多好回收——只有後者帶等級。對把客製服裝袋與紙吊牌送進韓國的加工廠來說，印刷是最簡單的一段；難的是交出讓進口商填得進申報表的數字。",
  "en": "A print on a poly bag can make a Korean importer stop a shipment. Since the packaging material and structure evaluation became mandatory, a garment bag sold in Korea carries two marks that look similar and answer different questions: one tells the shopper how to sort it, the other tells the regulator how recyclable it is — and only the second one carries a grade. For a converter shipping custom garment bags and paper hang tags into Korea, printing is the easy part. Handing the importer numbers precise enough to file is the work.",
  "fr": "Une impression sur un sac peut faire bloquer une expédition par l'importateur coréen. Depuis que l'évaluation de la matière et de la structure des emballages est obligatoire, un sac de vêtement vendu en Corée porte deux marquages qui se ressemblent et ne répondent pas à la même question : l'un indique au consommateur comment trier, l'autre indique à l'administration à quel point l'emballage est recyclable — et seul le second porte une note. Pour un façonnier qui expédie des sacs personnalisés et des étiquettes en papier vers la Corée, l'impression est la partie facile. Fournir à l'importateur des chiffres assez précis pour déclarer, voilà le travail.",
  "es": "Una impresión en una bolsa puede hacer que el importador coreano detenga un envío. Desde que la evaluación de material y estructura del envase es obligatoria, una bolsa para prendas vendida en Corea lleva dos marcados que se parecen y responden a preguntas distintas: uno dice al consumidor cómo separarla, el otro dice a la autoridad cuán reciclable es, y solo el segundo lleva una calificación. Para un fabricante que envía bolsas personalizadas y etiquetas de papel a Corea, imprimir es lo fácil. Entregar al importador cifras que pueda declarar es el trabajo.",
  "ja": "袋の印刷だけで、韓国の輸入者は出荷を止められます。包装材の素材・構造評価が義務化されて以降、韓国で販売される衣料用袋には二種類の表示が付きます。一つは消費者に分別方法を伝え、もう一つは規制当局に再活用のしやすさを伝えます。等級が付くのは後者だけです。中国の加工会社が衣料用袋や紙製下げ札を韓国へ送る場合、印刷は簡単な部分です。輸入者が申告できる精度の数値を渡すことが仕事になります。",
  "ko": "포장백에 인쇄된 내용 하나로 한국 수입업자가 선적을 세울 수 있습니다. 포장재 재질·구조 평가가 의무화된 뒤로, 한국에서 판매되는 의류 포장백에는 서로 다른 질문에 답하는 두 가지 표시가 붙습니다. 하나는 소비자에게 분리배출 방법을 알리고, 다른 하나는 당국에 재활용이 얼마나 쉬운지를 알립니다. 등급이 붙는 것은 두 번째뿐입니다. 의류 포장백과 종이 행택을 한국으로 보내는 가공업체 입장에서 인쇄는 쉬운 부분입니다. 수입업자가 신고할 수 있을 만큼 정확한 숫자를 넘기는 일이 본업입니다.",
 }),
 ("p", {
  "zh": "韓國是服裝出口商繼歐盟包裝法規與英國制度之後會遇到的第三套包裝制度，也是對稿面最不寬容的一套。它檢查的是包裝本身，不是衣服；30 µm 薄膜上寫錯一個材質名稱，帳單會落在進口商身上。",
  "en": "Korea is the third packaging regime most apparel exporters meet, after the EU packaging regulation and the UK scheme, and it is the least forgiving on artwork. The mark is checked as part of the packaging, not the garment, and a wrong material name on 30 µm film is a defect the importer pays for.",
  "fr": "La Corée est le troisième régime d'emballage que rencontrent les exportateurs de mode, après le règlement européen et le dispositif britannique, et le moins tolérant sur le visuel. Le marquage est contrôlé au titre de l'emballage, pas du vêtement, et un nom de matière erroné sur un film de 30 µm est un défaut que paie l'importateur.",
  "es": "Corea es el tercer régimen de envases que encuentra un exportador de moda, tras el reglamento europeo y el sistema británico, y el menos tolerante con el arte final. El marcado se controla como envase, no como prenda, y un nombre de material equivocado en un film de 30 µm es un defecto que paga el importador.",
  "ja": "韓国は、衣料品の輸出企業が欧州の包装規則、英国の制度に続いて出会う三つ目の包装制度であり、版面に対して最も寛容でない制度でもあります。検査対象は衣類ではなく包装そのもので、30 µm のフィルムに素材名を一つ間違えれば、その費用は輸入者が負担します。",
  "ko": "한국은 의류 수출기업이 EU 포장 규정과 영국 제도에 이어 만나는 세 번째 포장 제도이며, 인쇄 원고에 가장 관대하지 않은 제도입니다. 검사 대상은 의류가 아니라 포장 자체이고, 30 µm 필름에 소재명을 하나 잘못 쓰면 그 비용은 공장이 아니라 수입업자가 냅니다.",
 }),
 ("h2", {
  "zh": "一、真正負義務的是誰", "en": "1. Who is actually obligated",
  "fr": "1. Qui est réellement redevable", "es": "1. Quién está realmente obligado",
  "ja": "1. 義務を負うのは誰か", "ko": "1. 의무를 지는 주체",
 }),
 ("p", {
  "zh": "依《資源節約與再利用促進法》（자원의 절약과 재활용촉진에 관한 법률），「回收義務生產者」（재활용의무생산자）是製造或進口包裝、且出貨量超過施行令門檻的一方。實務上這是你韓國的進口商或品牌，不是中國的加工廠。由此衍生兩項義務：按材質透過韓國環境公團（KECO）的 EPR 系統申報包裝量並繳納回收分擔金；以及讓每一項包裝完成評估與標示。加工廠的角色在上游：材質結構、重量、厚度，還有一份進口商可以直接遞交、不必自己猜的自主評估。",
  "en": "Under the Act on the Promotion of Saving and Recycling of Resources, the obligated producer is whoever manufactures or imports the packaging above the volume thresholds in the Enforcement Decree. In practice that is your Korean importer or the brand, not the Chinese converter. Two duties follow: report packaging volume by material through the EPR system run by KECO and pay the recycling dues, and have each packaging item evaluated and marked. The converter's part is upstream: the structure, the weight, the thickness, and a self-assessment the importer can submit without guessing.",
  "fr": "Selon la loi coréenne sur l'économie des ressources et la promotion du recyclage, le producteur redevable est celui qui fabrique ou importe l'emballage au-delà des seuils fixés par le décret d'application. En pratique, c'est votre importateur ou la marque, pas le façonnier chinois. Deux obligations en découlent : déclarer les volumes par matière via le système REP géré par le KECO et payer la redevance de recyclage ; faire évaluer et marquer chaque emballage. Le rôle du façonnier est en amont : structure, poids, épaisseur et une auto-évaluation que l'importateur peut déposer sans deviner.",
  "es": "Según la Ley de ahorro de recursos y fomento del reciclaje, el productor obligado es quien fabrica o importa el envase por encima de los umbrales del decreto de aplicación. En la práctica es su importador coreano o la marca, no el fabricante chino. De ahí salen dos deberes: declarar los volúmenes por material en el sistema de responsabilidad ampliada del productor que gestiona KECO y pagar la tasa de reciclaje; y hacer evaluar y marcar cada envase. La parte del fabricante está aguas arriba: estructura, peso, espesor y una autoevaluación que el importador pueda presentar sin adivinar.",
  "ja": "「資源の節約と再利用促進に関する法律」では、施行令の数量基準を超えて包装材を製造・輸入する者が再利用義務生産者になります。実務上は韓国の輸入者かブランドであり、中国の加工会社ではありません。義務は二つです。韓国環境公団（KECO）が運営する EPR システムで素材別の包装量を申告し、再活用分担金を納めること。そして各包装について評価を受け、表示すること。加工会社の役割は上流にあります。素材構成、重量、厚み、そして輸入者が推測せずに提出できる自己評価です。",
  "ko": "「자원의 절약과 재활용촉진에 관한 법률」에서 재활용의무생산자는 시행령이 정한 물량 기준을 넘겨 포장재를 제조하거나 수입하는 자입니다. 실제로는 한국 수입업자나 브랜드이며 중국 가공업체가 아닙니다. 의무는 두 가지입니다. 한국환경공단(KECO)이 운영하는 EPR 시스템에 소재별 포장량을 신고하고 재활용 분담금을 내는 일, 그리고 각 포장에 대해 평가를 받고 표시하는 일입니다. 가공업체의 몫은 그 앞단입니다. 소재 구조, 중량, 두께, 그리고 수입업자가 추측 없이 제출할 수 있는 자체평가입니다.",
 }),
 ("table", (
  [
   {"zh": "義務", "en": "Duty", "fr": "Obligation", "es": "Obligación", "ja": "義務", "ko": "의무"},
   {"zh": "申報方", "en": "Who files", "fr": "Qui dépose", "es": "Quién presenta", "ja": "申告する者", "ko": "신고 주체"},
   {"zh": "需要工廠提供什麼", "en": "What it needs from the factory", "fr": "Ce qu'il faut fournir depuis l'usine",
    "es": "Qué necesita de la fábrica", "ja": "工場から必要なもの", "ko": "공장에서 필요한 것"},
  ],
  [
   [{"zh": "包裝量申報與回收分擔金", "en": "Volume report and recycling dues", "fr": "Déclaration des volumes et redevance",
     "es": "Declaración de volúmenes y tasa", "ja": "包装量の申告と分担金", "ko": "포장량 신고와 분담금"},
    {"zh": "韓國進口商（回收義務生產者）", "en": "Korean importer, as obligated producer", "fr": "Importateur coréen, producteur redevable",
     "es": "Importador coreano, productor obligado", "ja": "韓国の輸入者（再利用義務生産者）", "ko": "한국 수입업자(재활용의무생산자)"},
    {"zh": "材質代碼、每件克重、各尺寸年出貨量", "en": "material code, grams per unit, annual volume by size",
     "fr": "code matière, grammes par unité, volumes annuels par taille", "es": "código de material, gramos por unidad, volumen anual por talla",
     "ja": "素材コード、1 個あたりのグラム、サイズ別年間出荷量", "ko": "소재 코드, 개당 그램, 사이즈별 연간 출고량"}],
   [{"zh": "材質・結構評估", "en": "Material and structure evaluation", "fr": "Évaluation matière et structure",
     "es": "Evaluación de material y estructura", "ja": "素材・構造評価", "ko": "재질·구조 평가"},
    {"zh": "回收義務生產者，由 KECO 確認", "en": "Obligated producer, confirmed by KECO", "fr": "Producteur redevable, confirmée par le KECO",
     "es": "Productor obligado, confirmada por KECO", "ja": "再利用義務生産者（KECO が確認）", "ko": "재활용의무생산자, KECO 확인"},
    {"zh": "層結構、厚度 µm、印刷面積比、標籤與膠水規格", "en": "layer structure, thickness in µm, print coverage, label and adhesive",
     "fr": "structure en couches, épaisseur en µm, couverture d'encre, étiquette et adhésif", "es": "estructura por capas, espesor en µm, cobertura de tinta, etiqueta y adhesivo",
     "ja": "層構成、µm 単位の厚み、印刷面積率、ラベルと粘着剤", "ko": "층 구조, µm 두께, 인쇄 면적률, 라벨과 접착제"}],
   [{"zh": "包裝上的等級標示", "en": "Grade mark on the packaging", "fr": "Marquage de la note sur l'emballage",
     "es": "Marcado de la calificación en el envase", "ja": "包装への等級表示", "ko": "포장 등급 표시"},
    {"zh": "回收義務生產者", "en": "Obligated producer", "fr": "Producteur redevable", "es": "Productor obligado",
     "ja": "再利用義務生産者", "ko": "재활용의무생산자"},
    {"zh": "確認後的等級與標示位置", "en": "the confirmed grade and the artwork position", "fr": "la note confirmée et la position du visuel",
     "es": "la calificación confirmada y la posición del arte", "ja": "確認された等級と表示位置", "ko": "확인된 등급과 표시 위치"}],
  ],
 )),
 ("p", {
  "zh": "條號要記兩個：材質・結構評估依該法第 9 條之 3，回收義務與分擔金依第 16 條。薄膜厚度用 ISO 4593 量測、克重用電子秤實測，這兩個數字在進口商申報時一定會被追問。",
  "en": "Two article numbers matter: Article 9-3 for the material and structure evaluation, and Article 16 for the recycling obligation and the dues. Film thickness is measured to ISO 4593 and bag weight on a calibrated balance; both numbers get questioned when the importer files.",
  "fr": "Deux articles comptent : l'article 9-3 pour l'évaluation matière et structure, l'article 16 pour l'obligation de recyclage et la redevance. L'épaisseur du film se mesure selon l'ISO 4593 et le poids du sac sur une balance étalonnée ; ce sont les deux chiffres que l'importateur doit justifier.",
  "es": "Dos artículos importan: el artículo 9-3 para la evaluación de material y estructura, y el artículo 16 para la obligación de reciclaje y la tasa. El espesor del film se mide según ISO 4593 (30 µm equivalen a 0,03 mm) y el peso de la bolsa en balanza calibrada; son las dos cifras que el importador debe justificar.",
  "ja": "条番号は二つ押さえます。素材・構造評価は第9条の3、再活用の義務と分担金は第16条です。フィルム厚は ISO 4593、袋重量は校正済みの計量器で測ります。輸入者が申告時に説明を求められる数字です。",
  "ko": "조문 두 개를 기억하십시오. 재질·구조 평가는 제9조의3, 재활용 의무와 분담금은 제16조입니다. 필름 두께는 ISO 4593, 백 중량은 검교정 저울로 측정하며, 수입업자가 신고할 때 설명을 요구받는 숫자입니다.",
 }),
 ("h2", {
  "zh": "二、兩種標示，各說各話", "en": "2. Two marks that do different jobs",
  "fr": "2. Deux marquages, deux fonctions", "es": "2. Dos marcados, dos funciones",
  "ja": "2. 二つの表示は役割が違う", "ko": "2. 두 표시는 역할이 다르다",
 }),
 ("p", {
  "zh": "分類排出標示（분리배출 표시）是給消費者的指示：材質名稱與丟棄方式，例如 PE 袋標「비닐류 PE」、紙吊牌標「종이류」。等級標示則是設計判定：재활용 최우수、우수、보통、어려움 四級，依主管機關公告的回收容易性評級基準判定。只有最低等級（어려움）強制標示，較好等級屬自願——所以沒印等級的袋子不代表不能回收，印了等級的袋子也不代表做得好。",
  "en": "The sorting mark (분리배출 표시) is a consumer instruction: material name and disposal route, for example 비닐류 PE on a polyethylene bag or 종이류 on a paper tag. The grade mark is a design verdict: 재활용 최우수, 우수, 보통 or 어려움, judged against the recyclability grading criteria in the ministry notice. Only the lowest grade must be displayed; anything better is voluntary. A bag without a grade mark is therefore not automatically unrecyclable, and a bag wearing a grade mark is not automatically good.",
  "fr": "Le marquage de tri (분리배출 표시) est une consigne pour le consommateur : nom de la matière et voie d'élimination, par exemple 비닐류 PE pour un sac polyéthylène ou 종이류 pour une étiquette papier. Le marquage de note est un verdict de conception : 재활용 최우수, 우수, 보통 ou 어려움, selon les critères de l'arrêté ministériel sur la notation de recyclabilité. Seule la note la plus basse doit être affichée ; les meilleures sont facultatives. Un sac sans note n'est donc pas forcément non recyclable, et un sac qui affiche une note n'est pas forcément bon.",
  "es": "El marcado de separación (분리배출 표시) es una instrucción para el consumidor: nombre del material y vía de eliminación, por ejemplo 비닐류 PE en una bolsa de polietileno o 종이류 en una etiqueta de papel. El marcado de calificación es un veredicto de diseño: 재활용 최우수, 우수, 보통 o 어려움, según los criterios del aviso ministerial de calificación de reciclabilidad. Solo la calificación más baja es obligatoria; las mejores son voluntarias. Por eso una bolsa sin calificación no es forzosamente no reciclable, y una bolsa con calificación no es forzosamente buena.",
  "ja": "分別排出表示（분리배출 표시）は消費者への指示です。素材名と捨て方、たとえばポリエチレン袋なら「비닐류 PE」、紙の下げ札なら「종이류」と表示します。等級表示は設計に対する判定で、재활용 최우수・우수・보통・어려움 の四段階を、再活用容易性の等級評価基準に照らして決めます。最低等級（어려움）だけが義務で、それ以上は任意です。だから等級のない袋が再活用できないとは限らず、等級のある袋が優れているとも限りません。",
  "ko": "분리배출 표시는 소비자용 안내입니다. 소재명과 배출 방법, 예를 들어 폴리에틸렌 백에는 비닐류 PE, 종이 행택에는 종이류를 표시합니다. 등급 표시는 설계 판정입니다. 재활용 최우수·우수·보통·어려움 네 단계를 재활용 용이성 등급평가 기준에 따라 정합니다. 가장 낮은 등급(어려움)만 의무이고 그 위 등급은 선택입니다. 그래서 등급이 없는 백이 재활용 불가인 것도 아니고, 등급이 있는 백이 곧 좋은 것도 아닙니다.",
 }),
 ("p", {
  "zh": "位置是規定的，不是設計發揮：等級標示放在分類排出標示的上方或下方，或與材質名稱一起放在正面、側面、條碼四周。它必須在 KECO 確認評估後六個月內印上，而且稿面版本很重要——用確認時收到的那個檔案，不要拿舊型錄上的圖案來用。",
  "en": "Placement is prescribed rather than creative: the grade goes above or below the sorting mark, or beside the material name on the front, the side, or around the barcode. It must be applied within six months of KECO confirming the evaluation, and the artwork version matters. Use the file that came with the confirmation, not a mark lifted from an older catalogue.",
  "fr": "L'emplacement est imposé : la note se place au-dessus ou au-dessous du marquage de tri, ou à côté du nom de matière en face avant, sur le côté ou autour du code-barres. Elle doit être appliquée dans les six mois suivant la confirmation du KECO, et la version du visuel compte. Utilisez le fichier reçu avec la confirmation, pas un logo repris d'un ancien catalogue.",
  "es": "La ubicación está prescrita: la calificación va encima o debajo del marcado de separación, o junto al nombre del material en el frontal, el lateral o alrededor del código de barras. Debe aplicarse en los seis meses siguientes a la confirmación de KECO, y la versión del arte importa. Use el archivo que llegó con la confirmación, no un símbolo copiado de un catálogo antiguo.",
  "ja": "位置は規定されています。等級は分別排出表示の上か下、または素材名の横、正面・側面・バーコードの周囲に置きます。KECO の確認後六か月以内に表示する必要があり、版面の版も重要です。確認時に返ってきたファイルを使ってください。古いカタログから図案を流用してはいけません。",
  "ko": "위치는 정해져 있습니다. 등급은 분리배출 표시 위나 아래, 또는 소재명 옆, 제품 정면·측면·바코드 주변에 둡니다. KECO 확인 후 6개월 안에 표시해야 하며 원고 버전도 중요합니다. 확인과 함께 받은 파일을 쓰고, 오래된 카탈로그의 도안을 가져다 쓰지 마십시오.",
 }),
 ("table", (
  [
   {"zh": "標示", "en": "Mark", "fr": "Marquage", "es": "Marcado", "ja": "表示", "ko": "표시"},
   {"zh": "說明什麼", "en": "What it tells", "fr": "Ce qu'il dit", "es": "Qué informa", "ja": "何を伝えるか", "ko": "무엇을 알리는가"},
   {"zh": "誰在看", "en": "Who reads it", "fr": "Qui le lit", "es": "Quién lo lee", "ja": "誰が見るか", "ko": "누가 보는가"},
   {"zh": "何時強制", "en": "When it is mandatory", "fr": "Quand il est obligatoire", "es": "Cuándo es obligatorio",
    "ja": "義務となる時", "ko": "언제 의무인가"},
  ],
  [
   [{"zh": "分類排出標示（분리배출 표시）", "en": "Sorting mark (분리배출 표시)", "fr": "Marquage de tri (분리배출 표시)",
     "es": "Marcado de separación (분리배출 표시)", "ja": "分別排出表示（분리배출 표시）", "ko": "분리배출 표시"},
    {"zh": "材質名稱與丟棄方式", "en": "material name and how to dispose of it", "fr": "nom de la matière et mode d'élimination",
     "es": "nombre del material y forma de eliminarlo", "ja": "素材名と捨て方", "ko": "소재명과 배출 방법"},
    {"zh": "消費者", "en": "the consumer", "fr": "le consommateur", "es": "el consumidor", "ja": "消費者", "ko": "소비자"},
    {"zh": "屬分類排出規範範圍的包裝", "en": "on packaging that falls under the sorting rules", "fr": "sur les emballages soumis aux règles de tri",
     "es": "en envases sujetos a las reglas de separación", "ja": "分別排出ルールの対象包装", "ko": "분리배출 규정 대상 포장"}],
   [{"zh": "等級標示（재활용 용이성 등급）", "en": "Grade mark (재활용 용이성 등급)", "fr": "Marquage de note (재활용 용이성 등급)",
     "es": "Marcado de calificación (재활용 용이성 등급)", "ja": "等級表示（재활용 용이성 등급）", "ko": "등급 표시"},
    {"zh": "최우수／우수／보통／어려움", "en": "최우수 / 우수 / 보통 / 어려움", "fr": "최우수 / 우수 / 보통 / 어려움",
     "es": "최우수 / 우수 / 보통 / 어려움", "ja": "최우수／우수／보통／어려움", "ko": "최우수·우수·보통·어려움"},
    {"zh": "主管機關與進口商", "en": "the regulator and the importer", "fr": "l'administration et l'importateur",
     "es": "la autoridad y el importador", "ja": "規制当局と輸入者", "ko": "당국과 수입업자"},
    {"zh": "評為 어려움 時", "en": "when the grade is 어려움", "fr": "lorsque la note est 어려움",
     "es": "cuando la calificación es 어려움", "ja": "等級が 어려움 のとき", "ko": "등급이 어려움일 때"}],
  ],
 )),
 ("h2", {
  "zh": "三、什麼把一個袋子拉低等級", "en": "3. What moves a poly bag down a grade",
  "fr": "3. Ce qui fait descendre un sac d'une note", "es": "3. Qué baja la calificación de una bolsa",
  "ja": "3. 袋の等級を下げる要因", "ko": "3. 백의 등급을 떨어뜨리는 것",
 }),
 ("p", {
  "zh": "判定基準寫在公告的附表裡，但各家工廠踩到的原因很一致：材料黏在一起有幾層，以及能不能輕易分開。",
  "en": "The criteria sit in the annex of the grading notice, but the drivers are consistent across converters: how many materials are bonded together, and how easily they come apart.",
  "fr": "Les critères figurent en annexe de l'arrêté, mais les causes sont constantes d'un façonnier à l'autre : combien de matières sont liées entre elles, et avec quelle facilité elles se séparent.",
  "es": "Los criterios están en el anexo del aviso, pero las causas se repiten: cuántos materiales van unidos y con qué facilidad se separan.",
  "ja": "判定基準は告示の別表にありますが、加工会社が踏む原因は共通しています。何種類の素材が貼り合わされているか、そしてどれだけ簡単に分けられるかです。",
  "ko": "판정 기준은 고시 별표에 있지만, 가공업체가 밟는 원인은 비슷합니다. 몇 가지 소재가 붙어 있는지, 그리고 얼마나 쉽게 분리되는지입니다.",
 }),
 ("ul", [
  {"zh": "讓袋子維持單一材質：PE 膜配 PE 標籤與 PE 提手，或 PP 從裡到外都用 PP。",
   "en": "Keep the bag mono-material: PE film with a PE-based label and PE handle, or PP with PP throughout.",
   "fr": "Garder le sac monomatériau : film PE avec étiquette et poignée à base de PE, ou PP de bout en bout.",
   "es": "Mantener la bolsa monomaterial: film PE con etiqueta y asa de base PE, o PP de principio a fin.",
   "ja": "袋は単一素材に保つ。PE フィルムに PE 系ラベルと PE 取っ手、PP なら全体を PP にする。",
   "ko": "백은 단일 소재로 유지합니다. PE 필름에는 PE 계열 라벨과 PE 손잡이, PP는 처음부터 끝까지 PP로 갑니다."},
  {"zh": "不用 PVC 與 PVDC，包括小視窗、貼紙與拉鏈齒。",
   "en": "Leave PVC and PVDC out, including small windows, coated labels and zip profiles.",
   "fr": "Exclure PVC et PVDC, y compris les fenêtres, les étiquettes couchées et les profilés de fermeture.",
   "es": "Dejar fuera PVC y PVDC, incluidas ventanas, etiquetas recubiertas y perfiles de cierre.",
   "ja": "PVC と PVDC を使わない。小さな窓、コート紙ラベル、ファスナーの噛合部も含む。",
   "ko": "PVC와 PVDC를 넣지 않습니다. 작은 창, 코팅 라벨, 지퍼 프로파일도 포함합니다."},
  {"zh": "避開鍍鋁層；品牌要金屬感就印在膜上，不要複合。",
   "en": "Avoid metallised layers; where the brand wants a metallic look, print the effect on the film instead.",
   "fr": "Éviter les couches métallisées ; si la marque veut un effet métal, imprimez-le sur le film.",
   "es": "Evitar capas metalizadas; si la marca quiere efecto metal, imprímalo sobre el film.",
   "ja": "アルミ蒸着層を避ける。金属感が必要ならフィルムに印刷で表現する。",
   "ko": "알루미늄 증착층을 피합니다. 금속 느낌이 필요하면 필름에 인쇄로 냅니다."},
  {"zh": "注意滿版油墨與深色顏料，近紅外分選讀不到。",
   "en": "Watch ink coverage and dark pigments that near-infrared sorting cannot read.",
   "fr": "Surveiller la couverture d'encre et les pigments sombres que le tri en proche infrarouge ne lit pas.",
   "es": "Vigilar la cobertura de tinta y los pigmentos oscuros que la separación por infrarrojo cercano no lee.",
   "ja": "近赤外線選別が読めない濃色顔料とベタ印刷に注意する。",
   "ko": "근적외선 선별이 읽지 못하는 진한 안료와 과도한 인쇄 면적을 주의합니다."},
  {"zh": "第一版印刷前就要自主評估表，不要等稿面定稿才問。",
   "en": "Ask for the self-assessment sheet before the first print run, not after the artwork is approved.",
   "fr": "Demander la fiche d'auto-évaluation avant la première impression, pas après validation du visuel.",
   "es": "Pedir la hoja de autoevaluación antes de la primera tirada, no después de aprobar el arte.",
   "ja": "初回印刷の前に自己評価シートを求める。版面確定後に聞かない。",
   "ko": "첫 인쇄 전에 자체평가서를 요구합니다. 원고 승인 뒤에 묻지 않습니다."},
 ]),
 ("h2", {
  "zh": "四、吊牌要什麼、不要什麼", "en": "4. What a hang tag does and does not need",
  "fr": "4. Ce qu'une étiquette doit porter, et ce qu'elle ne doit pas", "es": "4. Qué necesita una etiqueta y qué no",
  "ja": "4. 下げ札に必要なもの、不要なもの", "ko": "4. 행택에 필요한 것과 필요 없는 것",
 }),
 ("p", {
  "zh": "紙吊牌通常不在塑膠包裝的申報品項裡，但它跟著衣服出貨時仍然是包裝：紙類的分類排出標示要印在吊牌或外袋上，進口商也仍要申報重量。不要把薄膜的回收等級印在吊牌上——等級屬於被評估的那個品項。若使用塑膠吊粒或吊繩，要把它當獨立部件申報材質與重量，並盡量用 PP，免得把袋子的等級一起拖下去。",
  "en": "Paper hang tags usually sit outside the plastic packaging item list, but they are still packaging when they travel with the garment: the paper sorting mark belongs on the tag or on the outer bag, and the importer still reports the volume. Do not print the film's grade on the tag; the grade belongs to the item that was evaluated. If a plastic tag pin or loop is used, declare it as a separate component with its own material and weight, and keep it PP so it does not drag the bag's grade down.",
  "fr": "Les étiquettes en papier sortent généralement de la liste des emballages plastiques, mais elles restent un emballage lorsqu'elles voyagent avec le vêtement : le marquage papier (종이류) va sur l'étiquette ou sur le sac extérieur, et l'importateur déclare toujours le volume. N'imprimez pas la note du film sur l'étiquette : la note appartient à l'article évalué. Si un fil ou une attache plastique est utilisé, déclarez-le comme composant séparé, avec sa matière et son poids, et gardez-le en PP pour ne pas tirer la note du sac vers le bas.",
  "es": "Las etiquetas de papel suelen quedar fuera de la lista de envases plásticos, pero siguen siendo envase cuando viajan con la prenda: el marcado de papel (종이류) va en la etiqueta o en la bolsa exterior, y el importador declara igualmente el volumen. No imprima la calificación del film en la etiqueta: la calificación pertenece al artículo evaluado. Si usa una fijación o lazada plástica, declárela como componente aparte con su material y peso, y manténgala en PP para que no arrastre la calificación de la bolsa hacia abajo.",
  "ja": "紙の下げ札は通常、プラスチック包装の申告品目に入りませんが、衣料と一緒に流通する以上は包装です。紙類の分別排出表示は下げ札か外袋に付け、輸入者は重量を申告します。フィルムの等級を下げ札に印刷しないでください。等級は評価された品目のものです。プラスチックのタグピンやループを使う場合は、独立した部品として素材と重量を申告し、袋の等級を引き下げないよう PP を選びます。",
  "ko": "종이 행택은 보통 플라스틱 포장 신고 품목에 들지 않지만, 의류와 함께 유통되면 포장입니다. 종이류 분리배출 표시는 행택이나 외부 백에 붙고, 수입업자는 중량을 신고합니다. 필름의 등급을 행택에 인쇄하지 마십시오. 등급은 평가받은 품목의 것입니다. 플라스틱 태그핀이나 고리를 쓰면 별도 부품으로 소재와 중량을 신고하고, 백 등급을 끌어내리지 않도록 PP로 맞춥니다.",
 }),
 ("p", {
  "zh": "吊牌本身的決定比較簡單：不上光或用純水性光油、不做滿版燙金，邊緣留出乾淨的空間給標示，別和 logo 打架。",
  "en": "The tag itself is the simpler decision: uncoated stock or a water-based varnish, no full-surface foil, and a clear margin at the edge for the mark so it does not collide with the logo.",
  "fr": "Pour l'étiquette elle-même, la décision est plus simple : papier non couché ou vernis aqueux, pas de dorure sur toute la surface, et une marge nette au bord pour le marquage, afin qu'il n'entre pas en collision avec le logo.",
  "es": "Para la etiqueta, la decisión es más simple: papel sin recubrir o barniz acuoso, sin estampado en toda la superficie y con un margen limpio en el borde para el marcado, de modo que no choque con el logotipo.",
  "ja": "下げ札自体の判断はもっと単純です。未コート紙か水性ニス、全面箔押しを避け、表示用に縁へ余白を取ってロゴと衝突させないことです。",
  "ko": "행택 자체의 판단은 더 단순합니다. 비코팅지나 수성 바니시, 전면 박을 피하고, 표시를 위해 가장자리에 여백을 두어 로고와 부딪히지 않게 합니다.",
 }),
 ("h2", {
  "zh": "五、第一批樣品要附的資料表", "en": "5. The data sheet that goes with the first sample",
  "fr": "5. La fiche technique à joindre au premier échantillon", "es": "5. La ficha de datos que acompaña a la primera muestra",
  "ja": "5. 初回サンプルに添える資料", "ko": "5. 첫 샘플에 붙이는 자료",
 }),
 ("p", {
  "zh": "進口商要申報一個新袋子，需要的不是文案，而是下面這份清單——它把報價單變成一份可以直接遞交的文件。",
  "en": "An importer filing a new bag does not need marketing copy. The list below is what turns a quotation into a document that can be submitted.",
  "fr": "Un importateur qui déclare un nouveau sac n'a pas besoin d'argumentaire. La liste ci-dessous transforme un devis en document déposable.",
  "es": "Un importador que declara una bolsa nueva no necesita folleto. La lista siguiente convierte una cotización en un documento presentable.",
  "ja": "新しい袋を申告する輸入者に必要なのは販売文句ではなく、次の一覧です。見積書が提出可能な文書に変わります。",
  "ko": "새 백을 신고하는 수입업자에게 필요한 것은 홍보 문구가 아니라 아래 목록입니다. 견적서가 제출 가능한 문서로 바뀝니다.",
 }),
 ("ul", [
  {"zh": "依材質與百分比列出層結構，含膠水層。", "en": "Layer structure by material and percentage, including adhesive.",
   "fr": "Structure en couches par matière et pourcentage, adhésif compris.", "es": "Estructura por capas, material y porcentaje, incluido el adhesivo.",
   "ja": "素材別・比率別の層構成。粘着剤も含む。", "ko": "소재별·비율별 층 구조. 접착제 포함."},
  {"zh": "薄膜厚度 µm，以及各尺寸每只袋子的克重。", "en": "Film thickness in µm and bag weight in grams for each size.",
   "fr": "Épaisseur du film en µm et poids du sac en grammes pour chaque taille.", "es": "Espesor del film en µm y peso de la bolsa en gramos para cada talla.",
   "ja": "µm 単位のフィルム厚と、サイズ別の袋重量（グラム）。", "ko": "µm 단위 필름 두께와 사이즈별 백 중량(그램)."},
  {"zh": "印刷面積百分比與油墨種類：水性、溶劑型或 UV。", "en": "Print coverage as a percentage and ink chemistry: water-based, solvent-based or UV.",
   "fr": "Couverture d'encre en pourcentage et chimie de l'encre : aqueuse, solvant ou UV.", "es": "Cobertura de tinta en porcentaje y química de la tinta: acuosa, con disolvente o UV.",
   "ja": "印刷面積率とインクの種類（水性・溶剤・UV）。", "ko": "인쇄 면적률과 잉크 종류: 수성, 용제형, UV."},
  {"zh": "標籤與膠水規格，並註明標籤面積佔袋面比例。", "en": "Label and adhesive specification, with label area as a share of the bag face.",
   "fr": "Spécification de l'étiquette et de l'adhésif, avec la surface d'étiquette en part de la face du sac.", "es": "Especificación de etiqueta y adhesivo, con la superficie de etiqueta como parte de la cara de la bolsa.",
   "ja": "ラベルと粘着剤の仕様。袋面に対するラベル面積の比率も添える。", "ko": "라벨과 접착제 사양. 백 면적 대비 라벨 면적 비율 포함."},
  {"zh": "提手、拉鏈與拉頭的材質。", "en": "Handle, zip and slider materials.", "fr": "Matières de la poignée, de la fermeture et du curseur.",
   "es": "Materiales del asa, la cremallera y el tirador.", "ja": "取っ手、ファスナー、スライダーの素材。", "ko": "손잡이, 지퍼, 슬라이더 소재."},
  {"zh": "自主評估結果，以及核發後的 KECO 確認號。", "en": "Self-assessment result and the KECO confirmation number once it is issued.",
   "fr": "Résultat de l'auto-évaluation et numéro de confirmation du KECO dès sa délivrance.", "es": "Resultado de la autoevaluación y número de confirmación de KECO en cuanto se emita.",
   "ja": "自己評価の結果と、発行後の KECO 確認番号。", "ko": "자체평가 결과와 발급 후 KECO 확인 번호."},
  {"zh": "若聲稱再生含量，附上比例與背後的交易證明（TC）。", "en": "Recycled content share and the transaction certificate behind it, if a claim is made.",
   "fr": "Part de contenu recyclé et certificat de transaction correspondant si une allégation est faite.", "es": "Porcentaje de contenido reciclado y certificado de transacción que lo respalde, si se hace una afirmación.",
   "ja": "再生材料比率を主張する場合は、その根拠となる取引証明書（TC）。", "ko": "재생 소재 비율을 주장하면 그 근거가 되는 거래명세서(TC)."},
  {"zh": "外箱與內包裝的重量，因為進口商是按重量申報，不是按件數。", "en": "Carton and inner-pack weights, because the importer reports packaging by weight, not by piece.",
   "fr": "Poids des cartons et de l'emballage intérieur, car la déclaration se fait au poids, pas à la pièce.", "es": "Peso de cajas y embalaje interior, porque la declaración va por peso, no por pieza.",
   "ja": "外箱と内包装の重量。申告は個数ではなく重量で行うため。", "ko": "외포장과 내포장 중량. 신고는 개수가 아니라 중량으로 하기 때문입니다."},
 ]),
 ("p", {
  "zh": "若同一批貨也發往歐盟，這份資料表要能同時填掉當地的包裝標示：印刷面積用 cm²、袋子重量用 g、薄膜厚度用 µm（30 µm 即 0,03 mm），不要讓進口商回頭再問一次。",
  "en": "Where the same shipment also goes to the EU, the sheet should be enough to fill the local packaging marking as well: printed area in cm², bag weight in g and film thickness in µm (30 µm equals 0,03 mm), so the importer does not have to ask twice.",
  "fr": "Si la même expédition part aussi vers la France, la fiche doit suffire à remplir le marquage local : surface imprimée en cm², poids du sac en g et épaisseur en µm (0,03 mm pour un film de 30 µm). Le règlement (UE) 2025/40 et le Code de la consommation s'ajoutent alors aux obligations coréennes, avec les mentions Triman et l'info-tri sur l'emballage.",
  "es": "Si el mismo envío va también a España, la ficha debe bastar para cumplir el etiquetado local: superficie impresa en cm², peso de la bolsa en g y espesor en µm (0,03 mm para un film de 30 µm). El Real Decreto 1055/2022 y la información obligatoria del envase se suman entonces a las obligaciones coreanas.",
  "ja": "同じ出荷が EU にも向かう場合、この資料だけで現地の包装表示も埋められる状態にします。印刷面積は cm²、袋重量は g、フィルム厚は µm（30 µm は 0,03 mm）で記載し、輸入者に二度聞かせないことです。",
  "ko": "한국으로 보내는 경우, 같은 자료로 분리배출 표시 의무와 함께 행택의 원산지·품질 표시까지 정리할 수 있어야 합니다. 인쇄 면적은 cm², 백 중량은 g, 두께는 µm(30 µm는 0,03 mm)로 적고, 표시 의무가 겹치는 항목은 위치를 나눕니다.",
 }),
 ("h2", {
  "zh": "六、比等級更早失守的是聲稱", "en": "6. Claims that fail before the grade does",
  "fr": "6. Les allégations qui lâchent avant la note", "es": "6. Las afirmaciones que fallan antes que la calificación",
  "ja": "6. 等級より先に崩れる主張", "ko": "6. 등급보다 먼저 무너지는 주장",
 }),
 ("p", {
  "zh": "最常出事的兩句話是 eco-friendly 與 100% 可回收。依韓國《標示・廣告公正化法》（표시·광고의 공정화에 관한 법률），環境相關聲稱在印上去之前就要有依據；而與同一只袋子上的等級自相矛盾的可回收聲稱，是最容易輸的一種。印等級、印材質名稱，形容詞留在稿外。國內銷售端同樣受 GB/T 24021（環境標誌與聲明，等同採用 ISO 14021）約束。",
  "en": "Two sentences cause most of the trouble: eco-friendly and 100 percent recyclable. Under the Act on Fair Labeling and Advertising, an environmental claim has to be substantiated before it is printed, and a recyclability claim that contradicts the grade printed on the same bag is the easiest case to lose. Print the grade, print the material name, and keep the adjectives off the film.",
  "fr": "Deux phrases causent l'essentiel des ennuis : eco-friendly et 100 % recyclable. Au titre du Code de la consommation, une allégation environnementale doit être étayée avant d'être imprimée, et une allégation de recyclabilité qui contredit la note portée sur le même sac est le dossier le plus facile à perdre. Imprimez la note, imprimez le nom de la matière, et laissez les adjectifs hors du film. En France, la loi AGEC ajoute les mentions Triman et l'info-tri sur les emballages mis sur le marché.",
  "es": "Dos frases causan casi todos los problemas: eco-friendly y 100 % reciclable. Conforme al texto refundido de la Ley General para la Defensa de los Consumidores y Usuarios y a la Ley 7/2022 de residuos, una afirmación ambiental debe poder acreditarse antes de imprimirse, y una afirmación de reciclabilidad que contradiga la calificación del mismo envase es el caso más fácil de perder. Imprima la calificación, imprima el nombre del material y deje los adjetivos fuera del film. En España, el Real Decreto 1055/2022 añade el etiquetado de envases y su régimen de tasa.",
  "ja": "問題の多くは二つの言葉から生まれます。eco-friendly と 100 % リサイクル可能。景品表示法では、環境に関する表示は印刷前に裏付けが必要で、同じ袋に印刷した等級と矛盾する再活用表示は最も負けやすい案件です。等級を印刷し、素材名を印刷し、形容詞はフィルムの外に置いてください。日本国内では、容器包装リサイクル法とプラスチック資源循環法の枠組みも踏まえ、表示の根拠を整理しておく必要があります。",
  "ko": "문제의 대부분은 두 문장에서 나옵니다. eco-friendly와 100% 재활용 가능. 「표시·광고의 공정화에 관한 법률」(표시광고법)에 따라 환경 관련 표시·광고는 인쇄 전에 실증 자료가 있어야 하고, 같은 백에 인쇄한 등급과 모순되는 재활용 주장은 가장 지기 쉬운 사건입니다. 등급을 인쇄하고 소재명을 인쇄하고, 형용사는 필름 밖에 두십시오.",
 }),
 ("h2", {
  "zh": "常見問題", "en": "FAQ", "fr": "Questions fréquentes", "es": "Preguntas frecuentes",
  "ja": "よくある質問", "ko": "자주 묻는 질문",
 }),
 ("p", {
  "zh": "<strong>中國加工廠需要在韓國註冊嗎？</strong>不需要。負義務的是韓國進口商。工廠的義務是合約性的：提供進口商報得了的資料，並照確認後回傳的稿面印刷。",
  "en": "<strong>Does the Chinese converter have to register in Korea?</strong> No. The Korean importer is the obligated producer. The factory's obligation is contractual: supply data the importer can file and print the artwork that comes back with the confirmation.",
  "fr": "<strong>Le façonnier chinois doit-il s'enregistrer en Corée ?</strong> Non. L'importateur coréen est le producteur redevable. L'obligation de l'usine est contractuelle : fournir les données déclarables et imprimer le visuel renvoyé avec la confirmation.",
  "es": "<strong>¿Debe registrarse el fabricante chino en Corea?</strong> No. El importador coreano es el productor obligado. La obligación de la fábrica es contractual: entregar datos declarables e imprimir el arte que vuelve con la confirmación.",
  "ja": "<strong>中国の加工会社は韓国で登録が必要ですか。</strong>いいえ。義務を負うのは韓国の輸入者です。工場の義務は契約上のもので、申告できるデータを渡し、確認後に戻ってきた版面で印刷することです。",
  "ko": "<strong>중국 가공업체가 한국에 등록해야 하나요?</strong> 아닙니다. 의무는 한국 수입업자에게 있습니다. 공장의 의무는 계약상의 것으로, 신고 가능한 자료를 주고 확인 후 돌아온 원고대로 인쇄하는 것입니다.",
 }),
 ("p", {
  "zh": "<strong>工廠可以自己印分類排出標示嗎？</strong>可以，前提是進口商提供現行稿面，並對照結構確認材質名稱。不要沿用舊型錄的圖案，圖案與材質代碼都改過。",
  "en": "<strong>Can the factory print the sorting mark itself?</strong> Yes, if the importer supplies the current artwork and confirms the material name against the structure. Never reuse a mark from an old catalogue, because both the design and the material codes have changed.",
  "fr": "<strong>L'usine peut-elle imprimer elle-même le marquage de tri ?</strong> Oui, si l'importateur fournit le visuel en vigueur et confirme le nom de matière au regard de la structure. Ne réutilisez pas un logo d'ancien catalogue : le dessin et les codes matière ont changé.",
  "es": "<strong>¿Puede la fábrica imprimir el marcado de separación?</strong> Sí, si el importador entrega el arte vigente y confirma el nombre del material contra la estructura. No reutilice un símbolo de un catálogo antiguo: el diseño y los códigos de material han cambiado.",
  "ja": "<strong>工場が自分で分別排出表示を印刷できますか。</strong>輸入者が現行の版面を提供し、構造に対して素材名を確認すれば可能です。古いカタログの図案を流用しないでください。図案も素材コードも変わっています。",
  "ko": "<strong>공장이 분리배출 표시를 직접 인쇄할 수 있나요?</strong> 수입업자가 현행 원고를 주고 구조에 맞춰 소재명을 확인하면 가능합니다. 오래된 카탈로그 도안을 재사용하지 마십시오. 도안과 소재 코드가 모두 바뀌었습니다.",
 }),
 ("p", {
  "zh": "<strong>再生含量能降低分擔金嗎？</strong>再生含量可以支撐聲稱，但等級與分擔金跟著結構與重量走。問進口商他們的制度有沒有折抵，不要自己假設。",
  "en": "<strong>Does recycled content lower the dues?</strong> Recycled content supports a claim, but the grade and the dues follow the structure and the weight. Ask the importer whether their scheme gives a credit; do not assume it.",
  "fr": "<strong>Le contenu recyclé réduit-il la redevance ?</strong> Le contenu recyclé étaye une allégation, mais la note et la redevance suivent la structure et le poids. Demandez à l'importateur si son dispositif accorde un bonus ; ne le supposez pas.",
  "es": "<strong>¿El contenido reciclado reduce la tasa?</strong> El contenido reciclado sostiene una afirmación, pero la calificación y la tasa siguen a la estructura y al peso. Pregunte al importador si su sistema da bonificación; no lo dé por hecho.",
  "ja": "<strong>再生材料は分担金を下げますか。</strong>再生材料は主張の根拠になりますが、等級と分担金は構造と重量に従います。制度に減免があるかは輸入者に確認し、前提にしないでください。",
  "ko": "<strong>재생 소재가 분담금을 낮추나요?</strong> 재생 소재는 주장의 근거가 되지만 등급과 분담금은 구조와 중량을 따릅니다. 제도에 감면이 있는지는 수입업자에게 확인하고, 가정하지 마십시오.",
 }),
 ("h2", {
  "zh": "相關文章", "en": "Related reading", "fr": "Articles liés", "es": "Artículos relacionados",
  "ja": "関連記事", "ko": "관련 글",
 }),
 ("ul", [
  {"zh": "<a href='eu-ppwr-packaging-compliance.html'>歐盟 PPWR 包裝法規：服裝包裝要準備什麼</a>",
   "en": "<a href='eu-ppwr-packaging-compliance.html'>EU PPWR for clothing packaging: what it requires</a>",
   "fr": "<a href='eu-ppwr-packaging-compliance.html'>REP européenne des emballages (PPWR) : ce qu'elle exige</a>",
   "es": "<a href='eu-ppwr-packaging-compliance.html'>Reglamento europeo de envases (PPWR): qué exige</a>",
   "ja": "<a href='eu-ppwr-packaging-compliance.html'>EU 包装規則（PPWR）：衣料用包装に求められること</a>",
   "ko": "<a href='eu-ppwr-packaging-compliance.html'>EU 포장 규정(PPWR): 의류 포장에 요구되는 것</a>"},
  {"zh": "<a href='japan-plastic-recycling-law-garment-packaging-bags.html'>日本《塑膠資源循環法》：服裝包裝袋與吊牌</a>",
   "en": "<a href='japan-plastic-recycling-law-garment-packaging-bags.html'>Japan's plastic recycling law: garment bags and hang tags</a>",
   "fr": "<a href='japan-plastic-recycling-law-garment-packaging-bags.html'>Loi japonaise sur le recyclage du plastique : sacs et étiquettes</a>",
   "es": "<a href='japan-plastic-recycling-law-garment-packaging-bags.html'>Ley japonesa de reciclaje de plásticos: bolsas y etiquetas</a>",
   "ja": "<a href='japan-plastic-recycling-law-garment-packaging-bags.html'>日本のプラスチック資源循環法：衣類用袋と下げ札</a>",
   "ko": "<a href='japan-plastic-recycling-law-garment-packaging-bags.html'>일본 플라스틱 자원순환법: 의류 포장백과 행택</a>"},
  {"zh": "<a href='poly-bag-marking-guide.html'>包裝袋標示指南：回收標誌、警語與條碼</a>",
   "en": "<a href='poly-bag-marking-guide.html'>Poly bag marking guide: recycling marks, warning text and barcode</a>",
   "fr": "<a href='poly-bag-marking-guide.html'>Guide de marquage des sacs : logos, mentions et code-barres</a>",
   "es": "<a href='poly-bag-marking-guide.html'>Guía de marcado de bolsas: símbolos, avisos y código de barras</a>",
   "ja": "<a href='poly-bag-marking-guide.html'>包装袋の表示ガイド：リサイクル表示・注意文・バーコード</a>",
   "ko": "<a href='poly-bag-marking-guide.html'>포장백 표시 가이드: 재활용 표시·주의 문구·바코드</a>"},
 ]),
 ("cta", {
  "p": {
   "zh": "把袋子的結構與韓國稿面檔案發給我們，我們回一份結構表：層比例、µm、各尺寸克重，以及哪幾個部件會改變等級。",
   "en": "Send the bag structure and the Korean artwork file; we return a structure sheet with layer percentages, µm, gram weights per size, and the components that would change the grade.",
   "fr": "Envoyez la structure du sac et le visuel coréen : nous renvoyons une fiche structure avec les pourcentages de couches, les µm, les grammes par taille et les composants qui changeraient la note.",
   "es": "Envíe la estructura de la bolsa y el arte coreano: devolvemos una ficha con porcentajes de capa, µm, gramos por talla y los componentes que cambiarían la calificación.",
   "ja": "袋の構造と韓国の版面データをお送りください。層比率、µm、サイズ別グラム、等級を変える部品をまとめた構造表を返信します。",
   "ko": "백 구조와 한국 원고 파일을 보내주시면 층 비율, µm, 사이즈별 그램, 등급을 바꿀 부품을 담은 구조표를 회신합니다.",
  },
  "btn": {
   "zh": "取得結構表", "en": "Request the structure sheet", "fr": "Demander la fiche structure",
   "es": "Pedir la ficha de estructura", "ja": "素材構成表を依頼", "ko": "소재 구조표 요청",
  },
 }),
]

body1 = render(BODY1)
body1 = '  <section class="article-body">\n    <div class="container">\n\n' + body1 + "\n\n    </div>\n  </section>"

build_page("korea-packaging-epr-garment-bags", T1, D1, CAT1, H1_1, M1, body1,
           "blog/korea-packaging-epr-garment-bags.html")

# ============ 文章二：可重复用寄件袋（复用 fragment） ============
T2 = {
 "zh": "可重複使用服裝寄件袋：一張經得起 20 趟往返的規格表",
 "en": "Custom Reusable Garment Mailers: The Spec a Returnable Bag Must Pass",
 "fr": "Enveloppes réutilisables personnalisées : la spécification à passer",
 "es": "Sobres reutilizables personalizados: la especificación que deben superar",
 "ja": "再利用できる衣料用配送袋：往復に耐える仕様の決め方",
 "ko": "재사용 의류 발송 백: 왕복을 견디는 사양서",
}
D2 = {
 "zh": "可重複使用的寄件袋要寫往返次數、洗滌測試與自己的洗護標籤。品牌承諾可回收包裝之前，採購單上該先談定的五件事。",
 "en": "A returnable garment mailer needs a trip count, ISO 6330 wash data and its own care label. The spec to agree before a brand promises reusable packaging.",
 "fr": "Une enveloppe consignée exige un nombre de rotations, des essais ISO 6330 et sa propre étiquette d'entretien. La spécification à fixer avant la promesse.",
 "es": "Un sobre retornable necesita número de viajes, ensayos ISO 6330 y su propia etiqueta de cuidado. La especificación que hay que acordar antes.",
 "ja": "再使用の配送袋には往復回数、ISO 6330 の洗濯試験、専用の取扱い表示が必要です。約束の前に決める仕様を整理します。",
 "ko": "재사용 발송 백에는 왕복 횟수, ISO 6330 세탁 시험, 자체 취급 라벨이 필요합니다. 약속 전에 정할 사양을 정리합니다.",
}
CAT2 = {
 "zh": "循環與減量", "en": "Circularity and Reduction", "fr": "Circularité et réduction",
 "es": "Circularidad y reducción", "ja": "循環と削減", "ko": "순환과 감축",
}
H1_2 = {
 "zh": "可重複使用寄件袋要的是往返次數，不是口號",
 "en": "A Reusable Garment Mailer Needs a Trip Count, Not a Slogan",
 "fr": "Une enveloppe réutilisable a besoin d'un nombre de rotations, pas d'un slogan",
 "es": "Un sobre reutilizable necesita un número de viajes, no un eslogan",
 "ja": "再利用の配送袋に必要なのは往復回数であり、スローガンではありません",
 "ko": "재사용 발송 백에 필요한 것은 왕복 횟수이지 구호가 아닙니다",
}

frag = open("blog/_body_reusable.html", encoding="utf-8").read()
frag = re.sub(r'\s+data-(?:de|pt)="[^"]*"', "", frag)

NEWP = {
 "zh": "規格可以寫得很細，但驗收要有標準可依：洗滌耐久性按 ISO 6330 的家用洗滌程序做（40 °C、20 次），耐洗色牢度按 ISO 105-C06 評級，重複使用系統本身則對應 ISO 18603 的框架。袋子在歐盟若以紡織品形態販售，還須依 (EU) No 1007/2011 標示纖維成分，並用 EN ISO 3758 洗護符號——這兩項必須落在永久性標籤上，不能只印在袋面。中國銷售則依 GB/T 5296.4 標示纖維含量與洗護方法。",
 "en": "A specification is only as good as the test behind it: wash durability follows the ISO 6330 domestic washing procedure (40 °C, 20 cycles), colour fastness to washing is graded to ISO 105-C06, and the return system itself sits inside the ISO 18603 reuse framework. If the bag is sold in the EU as a textile article, Regulation (EU) No 1007/2011 requires the fibre composition and EN ISO 3758 care symbols on a permanently attached label, not only in the print.",
 "fr": "Une spécification ne vaut que par l'essai qui la soutient : la tenue au lavage suit la procédure domestique ISO 6330 (40 °C, 20 cycles), la solidité des coloris au lavage est notée selon ISO 105-C06, et le système de réemploi relève du cadre ISO 18603. Si le sac est vendu dans l'UE comme article textile, le règlement (UE) n° 1007/2011 impose la composition des fibres et les symboles d'entretien EN ISO 3758 sur une étiquette fixée à demeure, pas seulement dans l'impression.",
 "es": "Una especificación vale por el ensayo que la respalda: la resistencia al lavado sigue el procedimiento doméstico ISO 6330 (40 °C, 20 ciclos), la solidez del color al lavado se califica según ISO 105-C06, y el sistema de reutilización se enmarca en ISO 18603. Si la bolsa se vende en la UE como artículo textil, el Reglamento (UE) n.º 1007/2011 exige la composición de fibras y los símbolos de cuidado EN ISO 3758 en una etiqueta cosida, no solo en la impresión.",
 "ja": "仕様は試験方法とセットで初めて意味を持ちます。洗濯耐久性は ISO 6330 の家庭洗濯法（40 °C、20 回）、洗濯に対する染色堅ろう度は ISO 105-C06 で判定し、再利用の仕組み自体は ISO 18603 の枠組みに対応します。EU で紡織品として販売する場合、(EU) No 1007/2011 により繊維組成と EN ISO 3758 の取扱い記号を恒久的に縫い付けたラベルへ表示する必要があり、袋面の印刷だけでは足りません。日本では家庭用品品質表示法により、組成と取扱いの表示が求められます。",
 "ko": "사양은 시험 방법과 함께여야 의미가 있습니다. 세탁 내구성은 ISO 6330 가정용 세탁법(40 °C, 20회), 세탁 견뢰도는 ISO 105-C06으로 판정하고, 재사용 시스템 자체는 ISO 18603 체계에 해당합니다. EU에서 섬유 제품으로 판매한다면 (EU) No 1007/2011에 따라 섬유 조성과 EN ISO 3758 취급 기호를 영구 부착 라벨에 표시해야 하며, 백 표면 인쇄만으로는 부족합니다. 한국에서는 품질경영 및 공산품 안전관리법에 따른 품질 표시가 적용됩니다.",
}
newp_html = '      <p %s>%s</p>\n\n' % (A(NEWP), esc(NEWP["zh"]))
anchor = '      <h2 data-zh="4. '
idx = frag.find('data-en="4. The label on the bag is not decoration"')
assert idx > 0
line_start = frag.rfind("\n", 0, idx) + 1
frag = frag[:line_start] + newp_html + frag[line_start:]

body2 = frag.rstrip()
assert body2.endswith("</main>")
build_page("reusable-garment-mailer-spec-guide", T2, D2, CAT2, H1_2, M1, body2,
           "blog/reusable-garment-mailer-spec-guide.html")

print("EN desc1 length:", len(D1["en"]), "| EN desc2 length:", len(D2["en"]))
