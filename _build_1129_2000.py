# -*- coding: utf-8 -*-
"""2026-11-29 20:00 每日 FAQ：两篇「绿色环保 × 服装辅料」文章
1) hang-tag-supplier-carbon-data-scope2.html  认证与碳（Scope 2/绿证/碳数据问卷）
2) sustainable-trims-green-premium-breakdown.html 环保材料与工艺（绿色溢价拆解）
"""
import re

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
 "zh": "泰閣包裝 · 更新於 2026年11月29日", "en": "By TAGE Packaging · Updated November 29, 2026",
 "fr": "Par TAGE Packaging · Mis à jour le 29 novembre 2026",
 "es": "Por TAGE Packaging · Actualizado el 29 de noviembre de 2026",
 "ja": "泰閣包装 · 2026年11月29日更新", "ko": "TAGE 패키징 · 2026년 11월 29일 업데이트",
}

# ==================== 文章一：吊牌供应商碳数据 / Scope 2 ====================
T1 = {
 "zh": "吊牌供應商的碳數據：綠電、Scope 2 與問卷上那三個數字",
 "en": "Carbon Data From a Custom Hang Tag Supplier: Scope 2 and Green Power",
 "fr": "Données carbone d'un fournisseur d'étiquettes : Scope 2 et électricité verte",
 "es": "Datos de carbono de un proveedor de etiquetas: Scope 2 y electricidad verde",
 "ja": "下げ札サプライヤーの炭素データ：Scope 2 と再エネ電力の示し方",
 "ko": "행택 공급사의 탄소 데이터: Scope 2와 재생에너지 전력 표기",
}
D1 = {
 "zh": "一張吊牌訂單產生的是電費單，不是碳數字。印刷廠能量到什麼、Scope 2 兩種算法差在哪、問卷該填哪五份證據，一次講清。",
 "en": "A hang tag order produces an electricity bill, not a carbon number. What a printing plant can measure, the two Scope 2 methods, and the five documents to send.",
 "fr": "Une commande d'étiquettes produit une facture d'électricité, pas un chiffre carbone. Ce que l'usine peut mesurer, les deux méthodes Scope 2 et les cinq pièces à envoyer.",
 "es": "Un pedido de etiquetas produce una factura eléctrica, no una cifra de carbono. Qué puede medir la fábrica, los dos métodos Scope 2 y los cinco documentos que enviar.",
 "ja": "下げ札の注文が生むのは電気料金であり、炭素の数値ではありません。工場が測れる範囲、Scope 2 の二つの算定方式、提出する五つの資料を整理します。",
 "ko": "행택 주문이 만들어 내는 것은 전기요금이지 탄소 수치가 아닙니다. 공장이 측정할 수 있는 범위, 두 가지 Scope 2 산정 방식, 제출할 다섯 가지 자료를 정리합니다.",
}
CAT1 = {
 "zh": "認證與碳足跡", "en": "Certification & Carbon", "fr": "Certification et carbone",
 "es": "Certificación y carbono", "ja": "認証と炭素", "ko": "인증과 탄소",
}
H1_1 = {
 "zh": "吊牌供應商能交出的碳數據，比客戶想像的少，也比多數工廠願意交的多",
 "en": "The Carbon Data a Hang Tag Supplier Can Actually Hand Over",
 "fr": "Les données carbone qu'un fournisseur d'étiquettes peut réellement remettre",
 "es": "Los datos de carbono que un proveedor de etiquetas puede entregar de verdad",
 "ja": "下げ札サプライヤーが実際に提出できる炭素データ",
 "ko": "행택 공급사가 실제로 넘길 수 있는 탄소 데이터",
}

BODY1 = [
 ("p", {
  "zh": "客戶寄來的 ESG 問卷上，吊牌那一欄通常只問三件事：工廠一年用多少電、電從哪裡來、有沒有再生能源憑證。回「我們用環保紙」不算回答。客製吊牌與紙袋的碳排大頭不在紙，而在印刷與後道用掉的電——一張 5 cm × 9 cm 的吊牌要過印刷、上光、燙金、模切、穿繩，每一道都在耗電。能填進問卷的不是形容詞，是電錶讀數除以產量。",
  "en": "An ESG questionnaire usually asks three things about the hang tag line: how much electricity the plant runs on in a year, where that electricity comes from, and whether renewable certificates sit behind it. Answering that you use eco paper is not an answer. For custom hang tags and paper bags the carbon sits less in the paper than in the electricity spent printing and finishing: a 5 cm × 9 cm tag passes through printing, varnishing, foiling, die-cutting and stringing, and every step draws power. What fills the form is a meter reading divided by output, not an adjective.",
  "fr": "Un questionnaire ESG pose en général trois questions sur la ligne des étiquettes : quelle électricité l'usine consomme sur l'année, d'où elle vient, et si des certificats d'énergie renouvelable la couvrent. Répondre que l'on utilise du papier écologique n'est pas une réponse. Pour des étiquettes personnalisées et des sacs en papier, le carbone se trouve moins dans le papier que dans l'électricité dépensée à imprimer et à finir : une étiquette de 5 cm × 9 cm passe par l'impression, le vernissage, la dorure, la découpe et le montage du fil, et chaque étape consomme du courant. Ce qui remplit le formulaire, c'est un relevé de compteur divisé par la production.",
  "es": "Un cuestionario ESG suele hacer tres preguntas sobre la línea de etiquetas: cuánta electricidad consume la planta al año, de dónde viene y si hay certificados de energía renovable detrás. Responder que se usa papel ecológico no es una respuesta. En etiquetas personalizadas y bolsas de papel el carbono está menos en el papel que en la electricidad gastada en imprimir y acabar: una etiqueta de 5 cm × 9 cm pasa por impresión, barnizado, estampado, troquelado y enhebrado, y cada paso consume corriente. Lo que rellena el formulario es una lectura de contador dividida por la producción.",
  "ja": "ESG 質問票が下げ札について聞くのは、たいてい三つです。工場が年間どれだけ電力を使用するか、その電気がどこから来るか、再エネ証書が付いているか。「環境配慮紙を使っています」と答えても回答にはなりません。オーダーメイドの下げ札や紙袋では、炭素の大半は紙ではなく、印刷と後加工で使う電力から出ます。5 cm × 9 cm の下げ札は印刷、ニス、箔押し、型抜き、紐通しを通り、どの工程も電力を消費します。質問票を埋めるのは形容詞ではなく、電力量計の読みを生産量で割った数値です。",
  "ko": "ESG 설문지는 행택 항목에서 보통 세 가지를 묻습니다. 공장이 1년에 전력을 얼마나 쓰는지, 그 전력이 어디서 오는지, 재생에너지 인증서가 붙어 있는지입니다. 친환경 종이를 쓴다는 답은 답이 되지 않습니다. 맞춤 행택과 종이백은 탄소의 대부분이 종이가 아니라 인쇄와 후가공에 쓰는 전력에서 나옵니다. 5 cm × 9 cm 행택 하나가 인쇄, 바니시, 박, 타발, 끈 통과를 거치고 모든 공정이 전력을 씁니다. 설문지를 채우는 것은 형용사가 아니라 계량기 눈금을 생산량으로 나눈 값입니다.",
 }),
 ("h2", {
  "zh": "一、問卷真正在問的是 Scope 的分界",
  "en": "1. What the questionnaire is really asking: the Scope boundary",
  "fr": "1. Ce que le questionnaire demande vraiment : la frontière des Scope",
  "es": "1. Lo que el cuestionario pregunta de verdad: el límite de los Scope",
  "ja": "1. 質問票が本当に聞いているのは Scope の境界",
  "ko": "1. 설문지가 실제로 묻는 것은 Scope 경계",
 }),
 ("p", {
  "zh": "Scope 1 是廠內燒掉的燃料——鍋爐、叉車、廠車；Scope 2 是買進來的電與蒸汽；Scope 3 才是上游的紙、油墨、運輸與下游客戶。吊牌廠的 Scope 1 通常很小，Scope 2 是主戰場，因為印刷、上光、模切全靠電。依溫室氣體盤查議定書（GHG Protocol）企業準則與 2015 年的 Scope 2 指引，電力要報兩套：地區基準與市場基準。少報一套，客戶的顧問會退回。",
  "en": "Scope 1 is fuel burned on site — boiler, forklift, plant vehicle. Scope 2 is purchased electricity and steam. Scope 3 covers the paper, the ink, the freight and the customer downstream. In a hang tag plant Scope 1 is usually small and Scope 2 is the main line, because printing, coating and die-cutting all run on electricity. Under the GHG Protocol Corporate Standard and its 2015 Scope 2 Guidance, electricity is reported twice: location-based and market-based. Report only one and the buyer's consultant sends it back.",
  "fr": "Le Scope 1, c'est le combustible brûlé sur site : chaudière, chariot élévateur, véhicule d'usine. Le Scope 2, ce sont l'électricité et la vapeur achetées. Le Scope 3 couvre le papier, l'encre, le transport et le client en aval. Dans une usine d'étiquettes, le Scope 1 est faible et le Scope 2 constitue l'essentiel, car l'impression, le vernissage et la découpe fonctionnent à l'électricité. Selon le GHG Protocol Corporate Standard et sa Scope 2 Guidance de 2015, l'électricité se déclare deux fois : en méthode location-based et en méthode market-based. N'en déclarer qu'une et le consultant de l'acheteur renvoie le dossier.",
  "es": "El Scope 1 es el combustible quemado en planta: caldera, carretilla, vehículo de la fábrica. El Scope 2 es la electricidad y el vapor comprados. El Scope 3 cubre el papel, la tinta, el transporte y el cliente aguas abajo. En una planta de etiquetas el Scope 1 es pequeño y el Scope 2 es la línea principal, porque impresión, barnizado y troquelado funcionan con electricidad. Según el GHG Protocol Corporate Standard y su Scope 2 Guidance de 2015, la electricidad se declara dos veces: con método location-based y con método market-based. Si se declara solo una, el consultor del comprador devuelve el expediente.",
  "ja": "Scope 1 は敷地内で燃やした燃料（ボイラー、フォークリフト、構内車両）です。Scope 2 は購入した電力と蒸気、Scope 3 が上流の紙・インク・輸送と下流の顧客になります。下げ札工場では Scope 1 はたいてい小さく、Scope 2 が本体です。印刷、ニス、型抜きがすべて電力で動くからです。GHG プロトコルの企業基準と 2015 年の Scope 2 ガイダンスでは、電力を二通りで報告します。ロケーション基準とマーケット基準です。片方だけでは、買い手のコンサルタントが差し戻します。",
  "ko": "Scope 1은 사업장에서 태운 연료입니다. 보일러, 지게차, 구내 차량이 여기 들어갑니다. Scope 2는 구매한 전력과 스팀, Scope 3는 상류의 종이·잉크·운송과 하류 고객입니다. 행택 공장은 Scope 1이 대개 작고 Scope 2가 본체입니다. 인쇄, 바니시, 타발이 모두 전력으로 돌아가기 때문입니다. GHG 프로토콜 기업 기준과 2015년 Scope 2 가이던스에 따라 전력은 두 가지로 보고합니다. 지역 기준과 시장 기준입니다. 하나만 내면 구매자의 컨설턴트가 되돌려 보냅니다.",
 }),
 ("h2", {
  "zh": "二、同一個 kWh 的兩種算法",
  "en": "2. Two ways to count the same kilowatt-hour",
  "fr": "2. Deux façons de compter le même kilowattheure",
  "es": "2. Dos formas de contar el mismo kilovatio-hora",
  "ja": "2. 同じ 1 kWh を二通りに数える",
  "ko": "2. 같은 1 kWh를 두 가지로 계산하기",
 }),
 ("p", {
  "zh": "地區基準用電網平均排放係數，中國採用生態環境部公布的全国电网平均排放因子；市場基準用你實際買到的電與憑證。兩者可以差一個數量級：有綠證全覆蓋的那個月，市場基準接近零，地區基準照樣落在每度零點幾公斤二氧化碳當量的量級。ISO 14064-1 對組織層級的量化和報告要求寫明方法、邊界與排放係數來源，這一條比任何形容詞都更能在稽核裡站住。",
  "en": "Location-based uses the grid average emission factor — in China the national grid average published by the Ministry of Ecology and Environment. Market-based uses the electricity and the certificates you actually contracted. The gap can be an order of magnitude: in a month fully covered by certificates the market-based figure approaches zero while the location-based one still sits in the tenths of a kilogram of CO₂e per kWh. ISO 14064-1 asks for the method, the boundary and the source of the emission factors at organisation level, and that is what holds up in an audit.",
  "fr": "La méthode location-based utilise le facteur d'émission moyen du réseau, en Chine la moyenne nationale publiée par le ministère de l'Écologie et de l'Environnement. La méthode market-based utilise l'électricité et les certificats réellement contractés. L'écart peut atteindre un ordre de grandeur : sur un mois intégralement couvert par des certificats, le chiffre market-based tend vers zéro alors que le location-based reste de l'ordre de quelques dixièmes de kilogramme d'équivalent CO₂ par kWh. L'ISO 14064-1 exige la méthode, le périmètre et la source des facteurs d'émission au niveau de l'organisation : c'est ce qui tient devant un auditeur.",
  "es": "El método location-based usa el factor de emisión medio de la red; en China, la media nacional publicada por el Ministerio de Ecología y Medio Ambiente. El método market-based usa la electricidad y los certificados realmente contratados. La diferencia puede ser de un orden de magnitud: en un mes cubierto por certificados, la cifra market-based tiende a cero mientras la location-based sigue en el orden de unas décimas de kilogramo de CO₂ equivalente por kWh. La ISO 14064-1 exige método, límite y origen de los factores de emisión a nivel de organización, y eso es lo que aguanta una auditoría.",
  "ja": "ロケーション基準は系統平均の排出係数を使います。中国では生態環境部が公表する全国電力網の平均排出係数です。マーケット基準は実際に契約した電力と証書を使います。差は一桁になることがあります。証書で全量を賄った月はマーケット基準がゼロに近づく一方、ロケーション基準は 1 kWh あたり 0.数 kg の CO₂ 換算にとどまります。ISO 14064-1 は組織レベルの算定・報告について、算定方式、境界、排出係数の出所の明示を求めます。監査で耐えるのはこの部分です。",
  "ko": "지역 기준은 계통 평균 배출계수를 씁니다. 중국에서는 생태환경부가 공표하는 전국 전력망 평균 배출계수입니다. 시장 기준은 실제로 계약한 전력과 인증서를 씁니다. 차이는 한 자릿수까지 벌어집니다. 인증서로 전량을 덮은 달에는 시장 기준이 0에 가까워지지만 지역 기준은 1 kWh당 0.몇 kg CO₂ 환산에 머뭅니다. ISO 14064-1은 조직 차원의 산정·보고에서 산정 방식, 경계, 배출계수 출처를 밝히도록 요구합니다. 감사에서 버티는 것은 이 부분입니다.",
 }),
 ("h2", {
  "zh": "三、綠電憑證要對得上序號",
  "en": "3. Green certificates have to reconcile by serial number",
  "fr": "3. Les certificats verts doivent se réconcilier par numéro de série",
  "es": "3. Los certificados verdes tienen que cuadrar por número de serie",
  "ja": "3. 再エネ証書はシリアル番号で突き合わせる",
  "ko": "3. 재생에너지 인증서는 일련번호로 맞춰야 한다",
 }),
 ("table", (
  [
   {"zh": "欄位", "en": "Field", "fr": "Champ", "es": "Campo", "ja": "項目", "ko": "항목"},
   {"zh": "市場上常見的做法", "en": "What the market usually does", "fr": "Ce que fait le marché",
    "es": "Lo que suele hacer el mercado", "ja": "市場でよくある対応", "ko": "시장에서 흔한 방식"},
   {"zh": "稽核會看什麼", "en": "What an auditor checks", "fr": "Ce que vérifie l'auditeur",
    "es": "Lo que revisa el auditor", "ja": "監査が見る点", "ko": "감사가 보는 점"},
  ],
  [
   [{"zh": "憑證種類", "en": "Certificate type", "fr": "Type de certificat", "es": "Tipo de certificado",
     "ja": "証書の種類", "ko": "인증서 종류"},
    {"zh": "中國綠證（GEC）、歐洲 GO、美國 REC、I-REC", "en": "China GEC, European GO, US REC, I-REC",
     "fr": "GEC chinois, GO européen, REC américain, I-REC", "es": "GEC chino, GO europeo, REC estadounidense, I-REC",
     "ja": "中国 GEC、欧州 GO、米国 REC、I-REC", "ko": "중국 GEC, 유럽 GO, 미국 REC, I-REC"},
    {"zh": "是否屬於該市場認可的憑證類型", "en": "whether the type is recognised in that market",
     "fr": "si le type est reconnu sur ce marché", "es": "si el tipo está reconocido en ese mercado",
     "ja": "その市場で認められた種類か", "ko": "해당 시장에서 인정되는 종류인지"}],
   [{"zh": "對應電量", "en": "Volume covered", "fr": "Volume couvert", "es": "Volumen cubierto",
     "ja": "対応する電力量", "ko": "대응 전력량"},
    {"zh": "憑證張數乘以 1 MWh", "en": "number of certificates times 1 MWh",
     "fr": "nombre de certificats multiplié par 1 MWh", "es": "número de certificados por 1 MWh",
     "ja": "証書枚数 × 1 MWh", "ko": "인증서 매수 × 1 MWh"},
    {"zh": "是否覆蓋申報期的用電", "en": "whether it covers the reporting period",
     "fr": "s'il couvre la période déclarée", "es": "si cubre el periodo declarado",
     "ja": "報告期間の使用電力を覆うか", "ko": "보고 기간 전력을 덮는지"}],
   [{"zh": "發電年份與類型", "en": "Generation year and source", "fr": "Année et source de production",
     "es": "Año y fuente de generación", "ja": "発電年と電源種別", "ko": "발전 연도와 전원"},
    {"zh": "風、光、水，憑證年份落在哪一年", "en": "wind, solar or hydro, and which vintage",
     "fr": "éolien, solaire ou hydraulique, et quelle année", "es": "eólica, solar o hidráulica, y de qué año",
     "ja": "風力・太陽光・水力の別と発行年", "ko": "풍력·태양광·수력 구분과 발급 연도"},
    {"zh": "年份是否在申報期內", "en": "whether the vintage falls inside the period",
     "fr": "si l'année tombe dans la période", "es": "si el año cae dentro del periodo",
     "ja": "発行年が報告期間内か", "ko": "발급 연도가 보고 기간 안인지"}],
   [{"zh": "註銷證明", "en": "Cancellation proof", "fr": "Preuve d'annulation", "es": "Prueba de cancelación",
     "ja": "失効（償却）の証明", "ko": "상쇄 증명"},
    {"zh": "平台或核發單位的註銷記錄", "en": "a retirement record from the registry",
     "fr": "un enregistrement d'annulation du registre", "es": "un registro de cancelación del registro",
     "ja": "登録簿の失効記録", "ko": "등록부의 상쇄 기록"},
    {"zh": "有沒有被重複使用", "en": "whether it was used twice", "fr": "s'il a servi deux fois",
     "es": "si se usó dos veces", "ja": "二重使用がないか", "ko": "이중 사용이 없는지"}],
   [{"zh": "所有權", "en": "Ownership", "fr": "Propriété", "es": "Propiedad", "ja": "帰属", "ko": "소유권"},
    {"zh": "是否已轉讓給客戶", "en": "whether it has been transferred to the buyer",
     "fr": "s'il a été transféré à l'acheteur", "es": "si se ha transferido al comprador",
     "ja": "買い手へ移転済みか", "ko": "구매자에게 이전되었는지"},
    {"zh": "工廠與客戶不能同時聲稱同一度電", "en": "plant and buyer cannot both claim the same kilowatt-hour",
     "fr": "l'usine et l'acheteur ne peuvent pas revendiquer le même kilowattheure",
     "es": "planta y comprador no pueden reclamar el mismo kilovatio-hora",
     "ja": "工場と買い手が同じ 1 kWh を二重に主張できないこと", "ko": "공장과 구매자가 같은 1 kWh를 함께 주장할 수 없다는 점"}],
  ],
 )),
 ("h2", {
  "zh": "四、工廠真的交得出來的五份東西",
  "en": "4. Five documents a factory can actually hand over",
  "fr": "4. Cinq pièces qu'une usine peut réellement remettre",
  "es": "4. Cinco documentos que una fábrica puede entregar de verdad",
  "ja": "4. 工場が実際に提出できる五つの資料",
  "ko": "4. 공장이 실제로 넘길 수 있는 다섯 가지 자료",
 }),
 ("ul", [
  {"zh": "電錶讀數與電費單，帳期要和產量對得上——不能拿一整年的平均去回答一批貨。",
   "en": "Meter readings and the electricity invoice, with billing periods that match output; an annual average cannot answer for one shipment.",
   "fr": "Relevés de compteur et facture d'électricité, avec des périodes qui correspondent à la production : une moyenne annuelle ne répond pas pour une expédition.",
   "es": "Lecturas de contador y factura eléctrica, con periodos que cuadren con la producción; una media anual no responde por un envío.",
   "ja": "電力量計の読みと電気料金請求書。請求期間と生産量が対応していること。年間平均では一つの出荷に答えられません。",
   "ko": "계량기 눈금과 전기요금 청구서. 청구 기간이 생산량과 맞아야 합니다. 연간 평균으로는 한 선적을 설명할 수 없습니다."},
  {"zh": "每 1,000 張吊牌的用電量，按工序拆開：印刷、上光、模切、穿繩各佔多少。",
   "en": "Kilowatt-hours per 1,000 tags, split by process: printing, coating, die-cutting, stringing.",
   "fr": "Kilowattheures pour 1 000 étiquettes, ventilés par opération : impression, vernissage, découpe, montage du fil.",
   "es": "Kilovatios-hora por 1.000 etiquetas, desglosados por operación: impresión, barnizado, troquelado, enhebrado.",
   "ja": "下げ札 1,000 枚あたりの電力量を工程別に分解した数値（印刷、ニス、型抜き、紐通し）。",
   "ko": "행택 1,000장당 전력량을 공정별로 쪼갠 값. 인쇄, 바니시, 타발, 끈 통과입니다."},
  {"zh": "排放係數的來源與版本，地區基準用的是哪一年、哪一版電網平均。",
   "en": "The emission factor source and version: which year and which edition of the grid average.",
   "fr": "La source et la version du facteur d'émission : quelle année, quelle édition de la moyenne du réseau.",
   "es": "La fuente y versión del factor de emisión: qué año y qué edición de la media de la red.",
   "ja": "排出係数の出所と版。系統平均のいつの版を使ったか。",
   "ko": "배출계수 출처와 판본. 계통 평균의 어느 연도, 어느 판을 썼는지."},
  {"zh": "綠證清單：序號、發電類型、年份、註銷證明，四欄缺一欄就對不上帳。",
   "en": "The certificate list: serial number, generation type, vintage, cancellation proof — drop one column and it stops reconciling.",
   "fr": "La liste des certificats : numéro de série, type de production, année, preuve d'annulation ; une colonne manquante et le compte ne se réconcilie plus.",
   "es": "La lista de certificados: número de serie, tipo de generación, año, prueba de cancelación; si falta una columna, ya no cuadra.",
   "ja": "証書一覧。シリアル番号、電源種別、発電年、失効証明の四列がそろって初めて突合できます。",
   "ko": "인증서 목록. 일련번호, 전원 종류, 발전 연도, 상쇄 증명 네 칸이 모두 있어야 맞아떨어집니다."},
  {"zh": "一份邊界說明：cradle-to-gate 還是 gate-to-gate，有沒有含外發加工與運輸。",
   "en": "A boundary note: cradle-to-gate or gate-to-gate, and whether outsourced processing and freight are inside.",
   "fr": "Une note de périmètre : du berceau à la porte ou de porte à porte, et si la sous-traitance et le transport sont inclus.",
   "es": "Una nota de límite: de la cuna a la puerta o de puerta a puerta, y si incluye subcontratación y transporte.",
   "ja": "境界の説明。cradle-to-gate か gate-to-gate か、外注加工と輸送を含むか。",
   "ko": "경계 설명. cradle-to-gate인지 gate-to-gate인지, 외주 가공과 운송을 포함하는지."},
 ]),
 ("h2", {
  "zh": "五、三個不要寫，以及各地還要求多印什麼",
  "en": "5. Three claims to leave out, and the extra printing each market wants",
  "fr": "5. Trois allégations à écarter, et ce que chaque marché exige en plus",
  "es": "5. Tres afirmaciones que no hay que escribir, y lo que cada mercado exige además",
  "ja": "5. 書いてはいけない三つと、各地域が追加で求める表示",
  "ko": "5. 쓰지 말아야 할 세 가지와 시장별 추가 표시",
 }),
 ("ul", [
  {"zh": "「碳中和吊牌」——除非有依 ISO 14067 算出的產品碳足跡加上可查的抵換憑證，否則不要印。",
   "en": "Carbon neutral hang tag — not unless you hold a product carbon footprint to ISO 14067 plus verifiable offset certificates.",
   "fr": "Étiquette neutre en carbone — pas sans une empreinte carbone produit selon ISO 14067 et des certificats de compensation vérifiables.",
   "es": "Etiqueta neutra en carbono: no sin una huella de carbono de producto según ISO 14067 y certificados de compensación verificables.",
   "ja": "カーボンニュートラルな下げ札。ISO 14067 の製品炭素足跡と検証可能なクレジット証書がなければ表示できません。",
   "ko": "탄소중립 행택. ISO 14067에 따른 제품 탄소발자국과 검증 가능한 상쇄 인증서가 없으면 표시할 수 없습니다."},
  {"zh": "「100% 綠電」——用電佔比不到 100% 就是假的，寫「X% 綠電，附憑證序號」。",
   "en": "100 percent green electricity — false the moment the share is below 100 percent. Write the share and attach the serial numbers.",
   "fr": "100 % d'électricité verte — faux dès que la part est inférieure à 100 %. Écrivez la part et joignez les numéros de série.",
   "es": "100 % electricidad verde: falso en cuanto la cuota baja del 100 %. Escriba la cuota y adjunte los números de serie.",
   "ja": "再エネ 100 % という表現。比率が 100 % 未満なら虚偽になります。比率と証書のシリアル番号を併記します。",
   "ko": "재생에너지 100%. 비율이 100% 미만이면 거짓이 됩니다. 비율과 인증서 일련번호를 함께 적으십시오."},
  {"zh": "「零碳工廠」——要 Scope 1、2、3 全部算進去才有資格談，只算電不算。",
   "en": "Zero carbon factory — that needs Scope 1, 2 and 3 all counted; electricity alone does not get there.",
   "fr": "Usine zéro carbone — il faut compter les Scope 1, 2 et 3 ; l'électricité seule ne suffit pas.",
   "es": "Fábrica cero carbono: hay que contar Scope 1, 2 y 3; solo la electricidad no llega.",
   "ja": "ゼロカーボン工場。Scope 1・2・3 をすべて算入して初めて成立し、電力だけでは足りません。",
   "ko": "제로카본 공장. Scope 1·2·3을 모두 산입해야 성립하며 전력만으로는 부족합니다."},
 ]),
 ("p", {
  "zh": "同一批吊牌要進不同市場，除了碳數據，牌面本身還有各自的標示義務。法國依 Code de la consommation 要求環境聲稱可證實，包裝另受 AGEC 與 décret n° 2022-748 的環境資訊與 Triman 標示約束；西班牙依 Ley 7/2022 與 Real Decreto 1055/2022 管包裝與塑膠稅，碳足跡可登記在 MITECO 的 registro；日本由家庭用品品質表示法管品質表示、景品表示法管環境聲稱；韓國由 표시광고법（표시·광고의 공정화에 관한 법률）與環境部的環境標示·廣告審查指針把關，包裝上另有 분리배출 표시。中國則回到 GB/T 24021（等同採用 ISO 14021）與包裝回收標誌的國標體系。紙張克重一律用 g/m² 標，成品尺寸用 cm 標，六個市場都讀得懂。",
  "en": "A carbon figure does not travel alone. France requires environmental claims to be substantiated under the Code de la consommation, and packaging carries AGEC obligations plus the environmental information of décret n° 2022-748 and the Triman mark. Spain regulates packaging and the plastic tax through Ley 7/2022 and Real Decreto 1055/2022, with a carbon footprint that can be entered in the MITECO registry. Japan separates product labelling under the Household Goods Quality Labelling Act from environmental claims under the Act against Unjustifiable Premiums and Misleading Representations. Korea applies its fair labelling and advertising act together with the environment ministry guidelines, plus the sorting mark on packaging. China falls back on GB/T 24021, which adopts ISO 14021, and on the national packaging recovery mark. Grammage is always stated in g/m² and finished size in cm, which all six markets read the same way.",
  "fr": "Un chiffre carbone ne voyage jamais seul. En France, le Code de la consommation impose que toute allégation environnementale soit étayée, et l'emballage relève de la loi AGEC, du décret n° 2022-748 et du marquage Triman. En Espagne, la Ley 7/2022 et le Real Decreto 1055/2022 encadrent l'emballage et la taxe plastique, avec une empreinte carbone inscriptible au registre du MITECO. Au Japon, la loi sur l'étiquetage qualité des articles ménagers et la loi sur les primes injustifiables et les représentations trompeuses se répartissent le travail. En Corée, la loi sur la publicité et l'étiquetage s'ajoute aux lignes directrices du ministère de l'Environnement, avec le marquage de tri sur l'emballage. La Chine s'appuie sur la GB/T 24021, qui reprend l'ISO 14021. Le grammage s'écrit toujours en g/m² et la dimension finie en cm, ce que les six marchés lisent de la même façon.",
  "es": "Una cifra de carbono no viaja sola. En Francia, el Code de la consommation exige que toda afirmación ambiental esté respaldada, y el envase queda sujeto a la loi AGEC, al décret n° 2022-748 y al marcado Triman. En España, la Ley 7/2022 y el Real Decreto 1055/2022 regulan el envase y el impuesto al plástico, con una huella de carbono inscribible en el registro del MITECO. Japón separa el etiquetado de calidad de los artículos de uso doméstico de las afirmaciones ambientales. Corea aplica su ley de etiquetado y publicidad junto con las directrices del ministerio de Medio Ambiente, más el marcado de separación en el envase. China se apoya en la GB/T 24021, que adopta la ISO 14021. La gramatura se escribe siempre en g/m² y la medida final en cm, y los seis mercados lo leen igual.",
  "ja": "炭素の数値は単独では通用しません。フランスでは Code de la consommation により環境表示に裏付けが求められ、包装は AGEC 法、décret n° 2022-748、Triman 表示の対象になります。スペインは Ley 7/2022 と Real Decreto 1055/2022 が包装とプラスチック税を定め、炭素足跡は MITECO の登録簿に記録できます。日本は家庭用品品質表示法が品質表示を、景品表示法が環境表示を担当します。韓国は表示広告法と環境部の環境表示・広告審査指針に加え、包装に分別排出表示が付きます。中国は GB/T 24021（ISO 14021 の採択規格）に戻ります。坪量は必ず g/m²、仕上がり寸法は cm で書き、六つの市場が同じ意味で読みます。",
  "ko": "탄소 수치는 혼자 통용되지 않습니다. 프랑스는 Code de la consommation에 따라 환경 표시에 근거를 요구하고, 포장은 AGEC법과 décret n° 2022-748, Triman 표시의 적용을 받습니다. 스페인은 Ley 7/2022와 Real Decreto 1055/2022로 포장과 플라스틱세를 규율하며 탄소발자국은 MITECO 등록부에 기재할 수 있습니다. 일본은 「가정용품 품질표시법」이 품질 표시를, 「경품표시법」이 환경 표시를 맡습니다. 한국은 표시광고법과 환경부의 환경표시·광고 심사지침에 더해 포장에 분리배출 표시가 붙습니다. 중국은 GB/T 24021(ISO 14021 채택 규격)로 돌아갑니다. 평량은 항상 g/m², 완성 치수는 cm로 적으며 여섯 시장이 같은 뜻으로 읽습니다.",
 }),
 ("h2", {
  "zh": "相關文章", "en": "Related reading", "fr": "Articles liés", "es": "Artículos relacionados",
  "ja": "関連記事", "ko": "관련 글",
 }),
 ("ul", [
  {"zh": "<a href='trims-carbon-footprint-guide.html'>輔料的碳足跡：一個吊牌怎麼算</a>",
   "en": "<a href='trims-carbon-footprint-guide.html'>Carbon footprint of garment trims: how one hang tag is counted</a>",
   "fr": "<a href='trims-carbon-footprint-guide.html'>Empreinte carbone des accessoires : comment se compte une étiquette</a>",
   "es": "<a href='trims-carbon-footprint-guide.html'>Huella de carbono de accesorios: cómo se cuenta una etiqueta</a>",
   "ja": "<a href='trims-carbon-footprint-guide.html'>副資材の炭素足跡：下げ札一枚をどう数えるか</a>",
   "ko": "<a href='trims-carbon-footprint-guide.html'>부자재 탄소발자국: 행택 한 장을 어떻게 계산하는가</a>"},
  {"zh": "<a href='trim-freight-carbon-iso-14083-guide.html'>輔料走空運還是海運：ISO 14083 的碳帳</a>",
   "en": "<a href='trim-freight-carbon-iso-14083-guide.html'>Air or sea freight: the carbon account under ISO 14083</a>",
   "fr": "<a href='trim-freight-carbon-iso-14083-guide.html'>Fret aérien ou maritime : le compte carbone selon ISO 14083</a>",
   "es": "<a href='trim-freight-carbon-iso-14083-guide.html'>Aéreo o marítimo: la cuenta de carbono según ISO 14083</a>",
   "ja": "<a href='trim-freight-carbon-iso-14083-guide.html'>航空か海上か：ISO 14083 の炭素計算</a>",
   "ko": "<a href='trim-freight-carbon-iso-14083-guide.html'>항공인가 해상인가: ISO 14083 탄소 계산</a>"},
  {"zh": "<a href='trims-supplier-esg-data-request-guide.html'>客戶的 ESG 問卷怎麼填才不會被抓</a>",
   "en": "<a href='trims-supplier-esg-data-request-guide.html'>Filling a buyer ESG questionnaire without over-claiming</a>",
   "fr": "<a href='trims-supplier-esg-data-request-guide.html'>Remplir un questionnaire ESG sans surdéclarer</a>",
   "es": "<a href='trims-supplier-esg-data-request-guide.html'>Rellenar un cuestionario ESG sin exagerar</a>",
   "ja": "<a href='trims-supplier-esg-data-request-guide.html'>ESG 質問票を過大申告せずに埋める</a>",
   "ko": "<a href='trims-supplier-esg-data-request-guide.html'>ESG 설문지를 과장 없이 채우는 법</a>"},
 ]),
 ("cta", {
  "p": {
   "zh": "把客戶寄來的碳問卷與最近三個月的電費單發給我們，我們回一份對得上帳期的用電表：工序拆分、kWh/千張、排放係數來源，以及綠證覆蓋比例。",
   "en": "Send the questionnaire you were given and three months of electricity invoices; we return a usage sheet that reconciles to the billing periods — process split, kWh per 1,000 tags, factor source and certificate coverage.",
   "fr": "Envoyez le questionnaire reçu et trois mois de factures d'électricité : nous renvoyons une fiche de consommation réconciliable — ventilation par opération, kWh pour 1 000 étiquettes, source du facteur et part couverte par certificats.",
   "es": "Envíe el cuestionario recibido y tres meses de facturas eléctricas: devolvemos una ficha que cuadra con los periodos — desglose por operación, kWh por 1.000 etiquetas, fuente del factor y cobertura de certificados.",
   "ja": "届いた質問票と直近三か月の電気料金請求書をお送りください。請求期間に合う使用電力表（工程別内訳、1,000 枚あたり kWh、排出係数の出所、証書のカバー率）を返します。",
   "ko": "받으신 설문지와 최근 세 달 전기요금 청구서를 보내주시면 청구 기간에 맞는 전력표를 회신합니다. 공정별 내역, 1,000장당 kWh, 배출계수 출처, 인증서 커버율입니다.",
  },
  "btn": {"zh": "索取碳數據表", "en": "Request the data sheet", "fr": "Demander la fiche",
           "es": "Pedir la ficha", "ja": "データ表を依頼", "ko": "데이터표 요청"},
 }),
]

body1 = render(BODY1)
body1 = '  <section class="article-body">\n    <div class="container">\n\n' + body1 + "\n\n    </div>\n  </section>"

build_page("hang-tag-supplier-carbon-data-scope2", T1, D1, CAT1, H1_1, M, body1,
           "blog/hang-tag-supplier-carbon-data-scope2.html")

# ==================== 文章二：绿色溢价拆解 ====================
T2 = {
 "zh": "客製環保吊牌：綠色溢價到底買了什麼，哪一部分可以不買",
 "en": "Sustainable Custom Hang Tags: What the Green Premium Actually Pays For",
 "fr": "Étiquettes personnalisées durables : ce que la prime verte paie vraiment",
 "es": "Etiquetas personalizadas sostenibles: qué paga realmente la prima verde",
 "ja": "環境配慮のオーダーメイド下げ札：グリーンプレミアムの中身",
 "ko": "친환경 맞춤 행택: 그린 프리미엄은 무엇을 사는가",
}
D2 = {
 "zh": "環保吊牌與紙袋的溢價不是一筆，是五筆：紙、油墨、認證、檢測、起訂量。哪些是法規或客戶技術包強制的，哪些只是看起來比較綠。",
 "en": "A green premium on custom hang tags is five line items: paper, ink, certification, testing and minimum order. Which ones are forced, and which only look green.",
 "fr": "La prime verte sur les étiquettes et sacs personnalisés se décompose en cinq postes : matière, encre, certification, essais, quantité minimale. Lesquels sont imposés.",
 "es": "La prima verde de etiquetas y bolsas personalizadas son cinco partidas: material, tinta, certificación, ensayos y pedido mínimo. Cuáles son obligatorias.",
 "ja": "環境配慮の下げ札と紙袋の割増は一つではなく五つです。紙、インク、認証、試験、最小ロット。義務かどうかの見分け方を整理します。",
 "ko": "친환경 행택과 종이백의 할증은 하나가 아니라 다섯 항목입니다. 종이, 잉크, 인증, 시험, 최소 주문량. 무엇이 강제인지 정리합니다.",
}
CAT2 = {
 "zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux durables",
 "es": "Materiales sostenibles", "ja": "環境配慮素材と加工", "ko": "친환경 소재와 공정",
}
H1_2 = {
 "zh": "綠色溢價的五個抽屜：打開看，有兩個是法規，三個是可以不買的",
 "en": "Five Drawers Inside a Green Premium, and Only Two Are Legal",
 "fr": "Cinq tiroirs dans une prime verte, dont deux seulement sont légaux",
 "es": "Cinco cajones dentro de una prima verde, y solo dos son legales",
 "ja": "グリーンプレミアムの五つの引き出し、義務はそのうち二つ",
 "ko": "그린 프리미엄의 다섯 서랍, 그중 의무는 둘뿐",
}

BODY2 = [
 ("p", {
  "zh": "環保輔料的報價常常只多一句「綠色加價 10%」。客戶看不出那 10% 買到什麼，也看不出哪一部分可以不要。把溢價拆成五筆——紙、油墨與塗布、認證、檢測、起訂量——就會發現其中一部分是法規或客戶技術包逼出來的，另一部分只是看起來比較綠。分不清這兩類，就只能整包接受或整包砍掉，兩邊都虧。",
  "en": "A quote for sustainable trims often adds one line: green surcharge, 10 percent. The buyer cannot see what the 10 percent buys, nor which part could be dropped. Split the premium into five items — paper, ink and coating, certification, testing, minimum order — and part of it turns out to be forced by a regulation or by the buyer's own technical package, while another part only looks green. Miss that distinction and the choice becomes take all or cut all, and both are expensive.",
  "fr": "Un devis d'accessoires durables ajoute souvent une ligne : supplément vert, 10 %. L'acheteur ne voit ni ce que paient ces 10 %, ni ce qui pourrait être retiré. Décomposez la prime en cinq postes — papier, encre et couchage, certification, essais, quantité minimale — et une partie apparaît imposée par un règlement ou par le cahier des charges du client, tandis qu'une autre ne fait que paraître verte. Sans cette distinction, il ne reste que tout accepter ou tout couper, deux mauvaises affaires.",
  "es": "Una cotización de accesorios sostenibles añade a menudo una línea: recargo verde, 10 %. El comprador no ve qué compran esos 10 puntos ni qué parte podría quitarse. Divida la prima en cinco partidas —papel, tinta y recubrimiento, certificación, ensayos, pedido mínimo— y una parte aparecerá impuesta por un reglamento o por el pliego del cliente, mientras otra solo parece verde. Sin esa distinción, la elección se reduce a aceptar todo o recortar todo, y ambas salen caras.",
  "ja": "環境配慮の副資材の見積には、たいてい一行だけ「グリーン割増 10 %」と書かれます。買い手にはその 10 % が何を買うのか、どこを削れるのかが見えません。割増を五つに分解します。紙、インクとコーティング、認証、試験、最小ロットです。すると一部は法規や買い手の技術仕様が強制しているもので、別の一部は緑に見えるだけだと分かります。この区別がないと、全部受け入れるか全部切るかの二択になり、どちらも損になります。",
  "ko": "친환경 부자재 견적에는 대개 한 줄만 붙습니다. 그린 할증 10%. 구매자는 그 10%가 무엇을 사는지, 어디를 뺄 수 있는지 볼 수 없습니다. 할증을 다섯 항목으로 쪼개면 종이, 잉크와 코팅, 인증, 시험, 최소 주문량이 나옵니다. 그러면 일부는 규정이나 구매자 기술서가 강제하는 것이고, 다른 일부는 초록으로 보일 뿐임이 드러납니다. 이 구분이 없으면 전부 수용하거나 전부 잘라내는 두 선택만 남고, 둘 다 손해입니다.",
 }),
 ("h2", {
  "zh": "一、溢價是五筆，不是一筆",
  "en": "1. The premium is five line items, not one",
  "fr": "1. La prime se compose de cinq postes, pas d'un",
  "es": "1. La prima son cinco partidas, no una",
  "ja": "1. 割増は五つの項目であって一つではない",
  "ko": "1. 할증은 하나가 아니라 다섯 항목",
 }),
 ("table", (
  [
   {"zh": "項目", "en": "Item", "fr": "Poste", "es": "Partida", "ja": "項目", "ko": "항목"},
   {"zh": "漲在哪裡", "en": "Where the cost sits", "fr": "Où se situe le coût", "es": "Dónde está el costo",
    "ja": "どこにコストが乗るか", "ko": "비용이 붙는 지점"},
   {"zh": "能不能省", "en": "Can it be dropped", "fr": "Peut-on l'éviter", "es": "Se puede quitar",
    "ja": "削れるか", "ko": "줄일 수 있는가"},
  ],
  [
   [{"zh": "紙張：FSC 紙、PCR 再生紙、竹漿", "en": "Paper: FSC stock, PCR recycled, bamboo",
     "fr": "Papier : FSC, recyclé PCR, bambou", "es": "Papel: FSC, reciclado PCR, bambú",
     "ja": "紙：FSC 紙、PCR 再生紙、竹パルプ", "ko": "종이: FSC, PCR 재생지, 대나무 펄프"},
    {"zh": "有證機台的排產限制、換紙損耗", "en": "scheduling on certified machines, paper change waste",
     "fr": "planification sur machines certifiées, pertes au changement de papier",
     "es": "planificación en máquinas certificadas, merma al cambiar de papel",
     "ja": "認証機での段取り制約、紙替えロス", "ko": "인증 설비 배정 제약, 지종 교체 손실"},
    {"zh": "法規或客戶技術包要求時不能省", "en": "no, when a regulation or the buyer's technical package requires it",
     "fr": "non, si un règlement ou le cahier des charges l'exige",
     "es": "no, si lo exige un reglamento o el pliego del cliente",
     "ja": "法規や買い手の仕様が求める場合は削れない", "ko": "규정이나 구매자 기술서가 요구하면 줄일 수 없음"}],
   [{"zh": "油墨與塗布：水性、大豆、無溶劑複合", "en": "Ink and coating: water-based, soy, solvent-free lamination",
     "fr": "Encre et couchage : aqueuse, soja, complexage sans solvant",
     "es": "Tinta y recubrimiento: acuosa, soja, laminado sin disolvente",
     "ja": "インクとコーティング：水性、大豆、無溶剤ラミネート",
     "ko": "잉크와 코팅: 수성, 대두, 무용제 라미네이트"},
    {"zh": "乾燥能耗與機台降速，不是油墨單價", "en": "drying energy and press slow-down, not the ink price",
     "fr": "énergie de séchage et ralentissement de la presse, pas le prix de l'encre",
     "es": "energía de secado y ralentización de la máquina, no el precio de la tinta",
     "ja": "乾燥エネルギーと機械の速度低下であり、インク単価ではない",
     "ko": "건조 에너지와 설비 감속이지 잉크 단가가 아님"},
    {"zh": "有 VOC 限值或食品接觸要求時不能省", "en": "no, where a VOC limit or food-contact rule applies",
     "fr": "non, en cas de limite de COV ou de contact alimentaire",
     "es": "no, si aplica un límite de COV o contacto alimentario",
     "ja": "VOC 規制や食品接触の要件がある場合は削れない", "ko": "VOC 규제나 식품 접촉 요건이 있으면 줄일 수 없음"}],
   [{"zh": "認證：FSC CoC、GRS 4.0、OEKO-TEX", "en": "Certification: FSC CoC, GRS 4.0, OEKO-TEX",
     "fr": "Certification : FSC CoC, GRS 4.0, OEKO-TEX", "es": "Certificación: FSC CoC, GRS 4.0, OEKO-TEX",
     "ja": "認証：FSC CoC、GRS 4.0、OEKO-TEX", "ko": "인증: FSC CoC, GRS 4.0, OEKO-TEX"},
    {"zh": "年費、稽核人日、覆蓋廠址數", "en": "annual fee, audit days, number of sites covered",
     "fr": "redevance annuelle, jours d'audit, nombre de sites couverts",
     "es": "cuota anual, días de auditoría, número de plantas cubiertas",
     "ja": "年次費用、監査人日、対象拠点数", "ko": "연회비, 심사 인일, 대상 사업장 수"},
    {"zh": "客戶採購清單點名時不能省", "en": "no, when the buyer's sourcing list names it",
     "fr": "non, quand la liste d'achat du client l'exige", "es": "no, cuando la lista de compras del cliente lo exige",
     "ja": "買い手の調達リストが指定する場合は削れない", "ko": "구매자 조달 목록이 지정하면 줄일 수 없음"}],
   [{"zh": "檢測：ISO/IEC 17025 實驗室報告", "en": "Testing: ISO/IEC 17025 laboratory reports",
     "fr": "Essais : rapports de laboratoire ISO/IEC 17025", "es": "Ensayos: informes de laboratorio ISO/IEC 17025",
     "ja": "試験：ISO/IEC 17025 の試験所報告", "ko": "시험: ISO/IEC 17025 시험소 성적서"},
    {"zh": "取樣、測試費與等待時間", "en": "samples, test fees and lead time", "fr": "échantillons, frais d'essai et délai",
     "es": "muestras, costo del ensayo y plazo", "ja": "サンプル、試験費用、所要日数",
     "ko": "시료, 시험비, 소요 기간"},
    {"zh": "客戶要求批次報告時不能省", "en": "no, when the buyer wants a report per batch",
     "fr": "non, quand le client veut un rapport par lot", "es": "no, cuando el cliente pide informe por lote",
     "ja": "ロットごとの報告を求められる場合は削れない", "ko": "로트별 성적서를 요구하면 줄일 수 없음"}],
   [{"zh": "起訂量與排產", "en": "Minimum order and scheduling", "fr": "Quantité minimale et planification",
     "es": "Pedido mínimo y planificación", "ja": "最小ロットと段取り", "ko": "최소 주문량과 생산 배정"},
    {"zh": "小批量換紙、換墨的損耗", "en": "waste from changing paper and ink on small runs",
     "fr": "pertes au changement de papier et d'encre sur petites séries",
     "es": "merma al cambiar papel y tinta en series cortas", "ja": "小ロットでの紙替え・インク替えロス",
     "ko": "소량에서 지종·잉크 교체 손실"},
    {"zh": "可以靠合批省，但要提前排", "en": "yes, by batching orders, if you plan early",
     "fr": "oui, en regroupant les commandes, à condition d'anticiper",
     "es": "sí, agrupando pedidos, si se planifica con tiempo", "ja": "まとめ発注で削れるが、早めの段取りが条件",
     "ko": "주문을 묶으면 줄지만 미리 계획해야 함"}],
  ],
 )),
 ("h2", {
  "zh": "二、判斷方法只有一句話",
  "en": "2. The test is one sentence long",
  "fr": "2. Le critère tient en une phrase",
  "es": "2. El criterio cabe en una frase",
  "ja": "2. 判断基準は一文で足りる",
  "ko": "2. 판단 기준은 한 문장",
 }),
 ("p", {
  "zh": "問一句：這筆錢是為了「能賣進那個市場」，還是「看起來比較綠」？前者一定有條文或客戶技術包當依據，後者通常只有一張示意圖。歐盟市場的例子最清楚：包裝的再生含量與可回收設計在 PPWR (EU) 2025/40 下逐步收緊，客戶會直接問你這一層的數字；而「我們的吊牌很環保」這種話，誰都無法驗證，也就誰都不會為它加價。",
  "en": "Ask one question: is this money spent so the product can be sold into that market, or so it looks greener? The first always has a clause or a buyer's technical package behind it; the second usually has a mock-up. The EU shows it clearly: recycled content and recyclability of packaging tighten under PPWR (EU) 2025/40, and buyers ask for numbers at that level, while a sentence about the tag being eco-friendly cannot be verified by anyone and therefore earns no premium.",
  "fr": "Une seule question : cette dépense sert-elle à vendre sur ce marché, ou à paraître plus vert ? La première a toujours un article de règlement ou un cahier des charges derrière elle ; la seconde a une maquette. L'Union européenne le montre nettement : la teneur en recyclé et l'écoconception des emballages se resserrent avec le règlement (UE) 2025/40, et les acheteurs demandent des chiffres à ce niveau, tandis qu'une phrase sur le caractère écologique de l'étiquette ne se vérifie pas et ne se paie donc pas.",
  "es": "Una sola pregunta: ¿este dinero sirve para vender en ese mercado o para parecer más verde? Lo primero siempre tiene un artículo o un pliego detrás; lo segundo tiene una maqueta. La Unión Europea lo muestra con claridad: el contenido reciclado y el ecodiseño de envases se estrechan con el Reglamento (UE) 2025/40, y los compradores piden cifras a ese nivel, mientras que una frase sobre lo ecológica que es la etiqueta no se puede verificar y por tanto no se paga.",
  "ja": "問いは一つです。その費用は「その市場で売るため」か「緑に見せるため」か。前者には必ず条文か買い手の技術仕様があり、後者にはたいてい絵があります。EU が分かりやすい例です。包装の再生材料比率とリサイクル設計は Règlement (UE) 2025/40 で段階的に厳しくなり、買い手はその水準の数値を求めます。一方、下げ札が環境に良いという一文は誰にも検証できず、割増もつきません。",
  "ko": "질문은 하나입니다. 이 돈이 그 시장에 팔기 위한 것인가, 더 초록으로 보이기 위한 것인가. 전자에는 반드시 조문이나 구매자 기술서가 있고, 후자에는 대개 그림이 있습니다. EU가 분명한 예입니다. 포장의 재생 함량과 재활용 설계는 Règlement (UE) 2025/40에 따라 단계적으로 강화되고, 구매자는 그 수준의 숫자를 요구합니다. 반면 행택이 친환경적이라는 한 문장은 아무도 검증할 수 없고 할증도 붙지 않습니다.",
 }),
 ("h2", {
  "zh": "三、紙：FSC 三種寫法的成本差",
  "en": "3. Paper: three FSC wordings and what each costs",
  "fr": "3. Papier : trois formulations FSC et leur coût",
  "es": "3. Papel: tres formulaciones FSC y su costo",
  "ja": "3. 紙：FSC の三つの表記とコスト差",
  "ko": "3. 종이: FSC 세 가지 표기와 비용 차이",
 }),
 ("p", {
  "zh": "FSC 100%、FSC Mix、FSC Recycled 是三條不同的票據鏈，不是三種形容詞。FSC Mix 可以用信用帳或百分比法結算，FSC Recycled 則要求再生材料占比達到門檻，判定與記錄方式寫在 FSC-STD-40-004 裡。實務上差價通常落在三個百分點到十五個百分點之間，決定因素是當地有沒有帶 CoC 的紙廠、以及這批貨要不要在認證機台上排產——真正的成本不是紙價，是排產彈性。",
  "en": "FSC 100 percent, FSC Mix and FSC Recycled are three different chains of documents, not three adjectives. FSC Mix can be settled through a credit account or the percentage method, while FSC Recycled requires the recycled share to clear a threshold, with the rules for judging and recording it set out in FSC-STD-40-004. In practice the price gap lands somewhere between three and fifteen percentage points, decided by whether a certified paper mill is available locally and whether the run has to be scheduled on a certified machine — the real cost is scheduling flexibility, not the paper price.",
  "fr": "FSC 100 %, FSC Mix et FSC Recycled sont trois chaînes de documents différentes, pas trois adjectifs. FSC Mix se solde par compte de crédits ou par la méthode du pourcentage, tandis que FSC Recycled exige un taux de matière recyclée au-delà d'un seuil, les règles de calcul et d'enregistrement figurant dans la FSC-STD-40-004. En pratique, l'écart de prix se situe entre trois et quinze points, selon qu'une papeterie certifiée existe localement et que le tirage doit être planifié sur une machine certifiée : le vrai coût est la souplesse de planification, pas le prix du papier.",
  "es": "FSC 100 %, FSC Mix y FSC Recycled son tres cadenas documentales distintos, no tres adjetivos. FSC Mix se liquida con cuenta de créditos o con el método de porcentaje, mientras que FSC Recycled exige que la cuota reciclada supere un umbral, con las reglas de cálculo y registro en la FSC-STD-40-004. En la práctica la diferencia de precio cae entre tres y quince puntos, según haya una papelera certificada cerca y según si la tirada debe programarse en máquina certificada: el costo real es la flexibilidad de planificación, no el precio del papel.",
  "ja": "FSC 100 %、FSC Mix、FSC Recycled は三つの異なる書類の連鎖であり、三つの形容詞ではありません。FSC Mix はクレジット方式かパーセント方式で精算し、FSC Recycled は再生材料比率が基準を超えることを求めます。判定と記録の方法は FSC-STD-40-004 に定められています。実際の価格差はおおむね 3 から 15 ポイントで、地域に CoC を持つ製紙工場があるか、認証機で段取りする必要があるかで決まります。本当のコストは紙価ではなく段取りの自由度です。",
  "ko": "FSC 100%, FSC Mix, FSC Recycled는 서로 다른 세 가지 서류 사슬이며 세 가지 형용사가 아닙니다. FSC Mix는 크레딧 계정이나 비율 방식으로 정산하고, FSC Recycled는 재생 소재 비율이 기준을 넘어야 하며 판정과 기록 방법은 FSC-STD-40-004에 정해져 있습니다. 실제 가격 차이는 대개 3~15퍼센트포인트이고, 지역에 CoC 인증 제지 공장이 있는지, 인증 설비에 배정해야 하는지가 결정합니다. 진짜 비용은 종이값이 아니라 배정 유연성입니다.",
 }),
 ("h2", {
  "zh": "四、油墨與塗布：貴的不是油墨，是速度",
  "en": "4. Ink and coating: you pay for speed, not ink",
  "fr": "4. Encre et couchage : on paie la vitesse, pas l'encre",
  "es": "4. Tinta y recubrimiento: se paga la velocidad, no la tinta",
  "ja": "4. インクとコーティング：高いのはインクではなく速度",
  "ko": "4. 잉크와 코팅: 비싼 것은 잉크가 아니라 속도",
 }),
 ("p", {
  "zh": "水性油墨單價比溶劑型高，但真正的成本在乾燥與紙張吸水變形：同一台機，水性要嘛降速、要嘛加乾燥，等於產能下降。無溶劑複合省的是溶劑回收與排放處理，不是膠的單價。所以「換環保油墨要多花多少」這個問題問錯了，正確問法是「換環保油墨要少做多少張」。一張吊牌的雙面上光與否，通常比紙種更影響這一項成本；300 g/m² 的紙配上滿版水性光油，乾燥時間會是決定排產的那個變數。",
  "en": "Water-based inks cost more per kilogram than solvent inks, but the real money is in drying and in the paper cockling as it takes up water: on the same press, water-based means slowing down or adding drying, which is lost capacity. Solvent-free lamination saves solvent recovery and emission treatment, not the price of the adhesive. So the question what an eco ink costs is the wrong one; the right one is how many sheets per hour the eco ink costs you. Full-surface varnish on both sides of a tag usually moves this line more than the paper grade does: a 300 g/m² stock under a flood water-based varnish lives or dies on drying time.",
  "fr": "Les encres aqueuses coûtent plus cher au kilo que les encres solvant, mais la vraie dépense est le séchage et la déformation du papier qui reprend de l'eau : sur la même presse, l'aqueuse impose de ralentir ou d'ajouter du séchage, donc de perdre de la capacité. Le complexage sans solvant économise la récupération de solvant et le traitement des rejets, pas le prix de la colle. Demander combien coûte une encre écologique est donc la mauvaise question ; la bonne est combien de feuilles par heure elle coûte. Un vernis aqueux à pleine surface des deux côtés pèse souvent plus que le choix du papier : un 300 g/m² sous vernis à l'eau se joue sur le temps de séchage.",
  "es": "Las tintas acuosas cuestan más por kilo que las de disolvente, pero el gasto real está en el secado y en el alabeo del papel al absorber agua: en la misma máquina, la acuosa obliga a bajar velocidad o a añadir secado, es decir, a perder capacidad. El laminado sin disolvente ahorra recuperación de disolvente y tratamiento de emisiones, no el precio del adhesivo. Preguntar cuánto cuesta una tinta ecológica es la pregunta equivocada; la correcta es cuántas hojas por hora cuesta. Un barniz acuoso a toda superficie por las dos caras pesa más que el tipo de papel: un 300 g/m² con barniz al agua se decide en el tiempo de secado.",
  "ja": "水性インクは溶剤インクより単価が高いのですが、実際の費用は乾燥と、紙が水を吸って波打つことにあります。同じ機械なら水性は速度を落とすか乾燥を足すかで、能力が落ちます。無溶剤ラミネートが省くのは溶剤回収と排ガス処理であり、接着剤の単価ではありません。環境インクでいくら高くなるかは誤った問いで、正しくは 1 時間あたり何枚失うかです。下げ札の両面ベタ水性ニスは紙種以上に効きます。300 g/m² に水性ベタニスを掛けると、段取りを決めるのは乾燥時間になります。",
  "ko": "수성 잉크는 용제 잉크보다 단가가 높지만 실제 비용은 건조와, 종이가 물을 먹어 파도치는 데 있습니다. 같은 설비에서 수성은 속도를 줄이거나 건조를 더해야 하므로 생산능력이 줄어듭니다. 무용제 라미네이트가 아끼는 것은 용제 회수와 배출 처리이지 접착제 단가가 아닙니다. 친환경 잉크가 얼마 더 비싼가는 잘못된 질문이고, 한 시간에 몇 장을 잃는가가 맞는 질문입니다. 행택 양면 전면 수성 바니시는 지종보다 이 항목을 더 크게 움직입니다. 300 g/m²에 수성 바니시를 전면으로 올리면 배정을 결정하는 변수는 건조 시간입니다.",
 }),
 ("h2", {
  "zh": "五、認證覆蓋範圍，與檢測的互認基礎",
  "en": "5. What a certificate covers, and what makes a test report count",
  "fr": "5. Ce que couvre un certificat, et ce qui fait valoir un rapport",
  "es": "5. Qué cubre un certificado y qué hace válido un informe",
  "ja": "5. 認証が覆う範囲と、試験報告が通用する条件",
  "ko": "5. 인증이 덮는 범위와 시험 성적서가 통용되는 조건",
 }),
 ("p", {
  "zh": "證書是按「產品類別 + 廠址 + 工序」發的，不是按你的品牌發。GRS 4.0 要求範圍證書（Scope Certificate）覆蓋該產品類別，出貨時再開交易證明（TC）；FSC 產銷監管鏈依 FSC-STD-40-004 管理。最常見的浪費是：貿易商買了證、工廠沒有；或一個集團三個廠址只認一個，結果換廠生產時整批貨失去聲稱資格。簽約前要問三句：這張證覆蓋哪個廠、哪類產品、有效期到哪天。",
  "en": "A certificate is issued for a product category, a site and a process — not for your brand. GRS 4.0 requires the scope certificate to cover that product category, with a transaction certificate issued at shipment; the FSC chain of custody is managed under FSC-STD-40-004. The most common waste is a trader holding the certificate while the factory holds none, or a group with three sites certified at only one, so that switching lines loses the claim for the whole batch. Before signing, ask three things: which site, which product category, and until when.",
  "fr": "Un certificat est délivré pour une catégorie de produit, un site et un process, pas pour votre marque. Le GRS 4.0 exige que le certificat de portée couvre cette catégorie, avec un certificat de transaction émis à l'expédition ; la chaîne de contrôle FSC se gère selon la FSC-STD-40-004. Le gaspillage le plus courant : le négociant détient le certificat, l'usine aucun ; ou un groupe de trois sites certifié sur un seul, si bien qu'un changement de ligne fait perdre l'allégation pour tout le lot. Avant de signer, trois questions : quel site, quelle catégorie, jusqu'à quand.",
  "es": "Un certificado se emite para una categoría de producto, una planta y un proceso, no para su marca. GRS 4.0 exige que el certificado de alcance cubra esa categoría, con un certificado de transacción en el embarque; la cadena de custodia FSC se gestiona según la FSC-STD-40-004. El desperdicio más común: el comerciante tiene el certificado y la fábrica ninguno, o un grupo con tres plantas certificadas en una sola, de modo que cambiar de línea pierde la afirmación para todo el lote. Antes de firmar, tres preguntas: qué planta, qué categoría y hasta cuándo.",
  "ja": "認証は製品カテゴリー、拠点、工程に対して発行され、ブランドに対して発行されるものではありません。GRS 4.0 ではスコープ証明書が当該カテゴリーを覆い、出荷時に取引証明書（TC）を発行します。FSC の加工流通管理は FSC-STD-40-004 に従います。よくある無駄は、商社が認証を持ち工場が持っていない、あるいは三つの拠点のうち一つしか認証がなく、生産ラインを変えるとロット全体で主張できなくなることです。契約前に三つを確認します。どの拠点、どのカテゴリー、いつまでか。",
  "ko": "인증서는 제품군, 사업장, 공정에 대해 발급되며 브랜드에 발급되지 않습니다. GRS 4.0은 범위 인증서가 해당 제품군을 덮고 출하 시 거래명세서(TC)를 발행하도록 요구합니다. FSC 관리체계는 FSC-STD-40-004를 따릅니다. 흔한 낭비는 무역상이 인증서를 갖고 공장은 없는 경우, 또는 세 사업장 중 한 곳만 인증받아 생산 라인을 바꾸면 로트 전체가 주장 자격을 잃는 경우입니다. 계약 전에 세 가지를 물으십시오. 어느 사업장, 어느 제품군, 언제까지인지입니다.",
 }),
 ("p", {
  "zh": "檢測端同理：ISO/IEC 17025 認可實驗室的報告才有互認基礎，報告上的方法要能和採購單上的指標對上——克重用 ISO 536 量，白度用 ISO 2470 量，同一張紙用不同方法量出來的數字不能互相宣稱。包裝在歐洲還要面對各地標示：法國受 AGEC 與 Triman／info-tri 約束，法典 Code de la consommation 要求環境聲稱可證實；西班牙依 Ley 7/2022 與 Real Decreto 1055/2022 管 envase 與塑膠稅，並要求相應的 etiquetado；日本由容器包装リサイクル法管識別表示、家庭用品品質表示法管品質表示；韓國依 표시광고법 與 자원의 절약과 재활용촉진에 관한 법률 管 표시 의무 與 분리배출 표시。這些多半屬於「必需」那一欄。",
  "en": "The testing side works the same way: only ISO/IEC 17025 accredited reports carry mutual recognition, and the method on the report has to match the figure in the purchase order — grammage to ISO 536, brightness to ISO 2470, and numbers obtained by different methods cannot stand in for each other. In Europe packaging also meets local marking duties: France under AGEC with the Triman and info-tri marks and the substantiation rule of the Code de la consommation; Spain under Ley 7/2022 and Real Decreto 1055/2022 for envases with the corresponding etiquetado; Japan under the Container and Packaging Recycling Act for the identification mark and the household goods labelling act for 品質表示; Korea under its fair labelling act and the resource saving and recycling act for the 표시 의무 and the sorting mark. Most of that sits in the mandatory column.",
  "fr": "Côté essais, même logique : seuls les rapports de laboratoires accrédités ISO/IEC 17025 bénéficient de la reconnaissance mutuelle, et la méthode du rapport doit correspondre au chiffre de la commande — grammage selon ISO 536, blancheur selon ISO 2470, les valeurs obtenues par des méthodes différentes ne se substituent pas. En Europe, l'emballage rencontre aussi les obligations locales : en France, la loi AGEC avec les marquages Triman et info-tri et l'exigence de preuve du Code de la consommation ; en Espagne, la Ley 7/2022 et le Real Decreto 1055/2022 applicables aux envases avec l'etiquetado correspondant ; au Japon, la loi sur le recyclage des emballages pour le marquage d'identification et la loi japonaise sur l'étiquetage de qualité ; en Corée, la loi sur l'étiquetage publicitaire et la loi sur l'économie des ressources pour l'obligation de marquage et le marquage de tri. L'essentiel relève de la colonne obligatoire.",
  "es": "En ensayos ocurre igual: solo los informes de laboratorios acreditados ISO/IEC 17025 tienen reconocimiento mutuo, y el método del informe debe corresponder a la cifra del pedido —gramaje según ISO 536, blancura según ISO 2470—; los valores obtenidos por métodos distintos no se sustituyen. En Europa el envase también encuentra obligaciones locales: en Francia, la ley AGEC con el marcado Triman e info-tri y la exigencia de prueba del Code de la consommation; en España, la Ley 7/2022 y el Real Decreto 1055/2022 con el etiquetado correspondiente; en Japón, la ley de reciclaje de envases para la marca de identificación y la ley japonesa de etiquetado de calidad; en Corea, la ley de etiquetado y publicidad y la ley de ahorro de recursos para la 표시 의무 y el marcado de separación. Casi todo eso cae en la columna obligatoria.",
  "ja": "試験も同じです。ISO/IEC 17025 の認定試験所の報告だけが相互承認の基礎を持ち、報告の方法は発注書の指標と対応していなければなりません。坪量は ISO 536、白色度は ISO 2470 で測り、方法が違う数値を互いに流用することはできません。欧州では包装に各地の表示義務も重なります。フランスは AGEC と Triman / info-tri、Code de la consommation の裏付け要件、スペインは Ley 7/2022 と Real Decreto 1055/2022 による envase の etiquetado、日本は容器包装リサイクル法の識別表示と家庭用品品質表示法の品質表示、韓国は表示広告法と資源節約再活用促進法に基づく表示義務と分離排出表示です。多くは「必須」の欄に入ります。",
  "ko": "시험도 같습니다. ISO/IEC 17025 인정 시험소 성적서만 상호 인정의 기초를 가지며, 성적서의 방법이 발주서 지표와 맞아야 합니다. 평량은 ISO 536, 백색도는 ISO 2470으로 측정하고, 방법이 다른 값을 서로 대신할 수 없습니다. 유럽에서는 포장에 각국의 표시 의무도 겹칩니다. 프랑스는 AGEC와 Triman·info-tri, Code de la consommation의 입증 요구, 스페인은 Ley 7/2022와 Real Decreto 1055/2022에 따른 포장 표시, 일본은 「용기포장 재활용법」의 식별 표시와 「가정용품 품질표시법」의 품질 표시, 한국은 표시광고법과 자원의 절약과 재활용촉진에 관한 법률에 따른 표시 의무와 분리배출 표시입니다. 대부분이 의무 항목에 들어갑니다.",
 }),
 ("h2", {
  "zh": "六、怎麼把兩份報價拉平",
  "en": "6. How to level two quotes before comparing",
  "fr": "6. Comment aligner deux devis avant de comparer",
  "es": "6. Cómo igualar dos cotizaciones antes de comparar",
  "ja": "6. 二つの見積を並べる前の揃え方",
  "ko": "6. 두 견적을 비교 가능하게 맞추는 법",
 }),
 ("table", (
  [
   {"zh": "要比的欄位", "en": "Field to align", "fr": "Champ à aligner", "es": "Campo a igualar",
    "ja": "揃える項目", "ko": "맞출 항목"},
   {"zh": "為什麼要拉平", "en": "Why it matters", "fr": "Pourquoi c'est nécessaire", "es": "Por qué importa",
    "ja": "なぜ必要か", "ko": "왜 필요한가"},
  ],
  [
   [{"zh": "單價：每 1,000 張", "en": "Unit price per 1,000 tags",
     "fr": "Prix unitaire pour 1 000 étiquettes", "es": "Precio por 1.000 etiquetas",
     "ja": "1,000 枚あたり単価", "ko": "1,000장당 단가"},
    {"zh": "按張報價和按套報價不能直接比", "en": "a per-tag price and a per-set price are not comparable",
     "fr": "un prix à l'étiquette et un prix au jeu ne se comparent pas",
     "es": "un precio por etiqueta y uno por juego no son comparables",
     "ja": "1 枚単価とセット単価は直接比べられない", "ko": "장당 단가와 세트 단가는 바로 비교할 수 없음"}],
   [{"zh": "紙種與克重 g/m²", "en": "Paper grade and grammage in g/m²",
     "fr": "Type de papier et grammage en g/m²", "es": "Tipo de papel y gramatura en g/m²",
     "ja": "紙種と坪量 g/m²", "ko": "지종과 평량 g/m²"},
    {"zh": "350 g/m² 與 300 g/m² 差的是材料也差手感", "en": "350 g/m² and 300 g/m² differ in material and in hand feel",
     "fr": "350 g/m² et 300 g/m² diffèrent en matière et au toucher",
     "es": "350 g/m² y 300 g/m² difieren en material y en tacto",
     "ja": "350 g/m² と 300 g/m² は材料も手感も違う", "ko": "350 g/m²와 300 g/m²는 소재도 촉감도 다름"}],
   [{"zh": "證書類型與覆蓋範圍", "en": "Certificate type and coverage",
     "fr": "Type de certificat et couverture", "es": "Tipo de certificado y alcance",
     "ja": "認証の種類と範囲", "ko": "인증 종류와 범위"},
    {"zh": "有證與沒證的紙價不能放在同一欄", "en": "certified and uncertified paper cannot share a column",
     "fr": "papier certifié et non certifié ne partagent pas une colonne",
     "es": "papel certificado y no certificado no comparten columna",
     "ja": "認証紙と非認証紙を同じ欄に置けない", "ko": "인증지와 비인증지를 같은 칸에 둘 수 없음"}],
   [{"zh": "檢測頻率與方法", "en": "Test frequency and method",
     "fr": "Fréquence et méthode d'essai", "es": "Frecuencia y método de ensayo",
     "ja": "試験頻度と方法", "ko": "시험 빈도와 방법"},
    {"zh": "每批測與每年測，價格差在保固而不是紙", "en": "per batch versus per year is a warranty difference, not a paper one",
     "fr": "par lot ou par an : la différence est une garantie, pas du papier",
     "es": "por lote o por año: la diferencia es garantía, no papel",
     "ja": "ロットごとか年次かは紙ではなく保証の差", "ko": "로트별인지 연간인지는 종이가 아니라 보증의 차이"}],
   [{"zh": "起訂量與補數", "en": "Minimum order and over/under run",
     "fr": "Quantité minimale et tolérance", "es": "Pedido mínimo y tolerancia",
     "ja": "最小ロットと過不足許容", "ko": "최소 주문량과 과부족"},
    {"zh": "補數損耗要算進單價才算真便宜", "en": "the over-run belongs in the unit price or the saving is imaginary",
     "fr": "la tolérance doit entrer dans le prix unitaire, sinon l'économie est fictive",
     "es": "la tolerancia debe entrar en el precio unitario o el ahorro es ficticio",
     "ja": "過不足分を単価に含めないと安さは幻", "ko": "과부족을 단가에 넣지 않으면 저렴함은 착각"}],
  ],
 )),
 ("h2", {
  "zh": "相關文章", "en": "Related reading", "fr": "Articles liés", "es": "Artículos relacionados",
  "ja": "関連記事", "ko": "관련 글",
 }),
 ("ul", [
  {"zh": "<a href='eco-friendly-hangtag-materials.html'>環保吊牌材料怎麼選：四種主流方案對比</a>",
   "en": "<a href='eco-friendly-hangtag-materials.html'>Eco-friendly hang tag materials: four mainstream options compared</a>",
   "fr": "<a href='eco-friendly-hangtag-materials.html'>Matériaux d'étiquettes écologiques : quatre options comparées</a>",
   "es": "<a href='eco-friendly-hangtag-materials.html'>Materiales ecológicos para etiquetas: cuatro opciones comparadas</a>",
   "ja": "<a href='eco-friendly-hangtag-materials.html'>環境配慮の下げ札素材：四つの方式の比較</a>",
   "ko": "<a href='eco-friendly-hangtag-materials.html'>친환경 행택 소재: 네 가지 방식 비교</a>"},
  {"zh": "<a href='fsc-certified-hang-tags.html'>FSC 認證吊牌：證書、標籤與採購單怎麼對</a>",
   "en": "<a href='fsc-certified-hang-tags.html'>FSC certified hang tags: matching certificate, logo and purchase order</a>",
   "fr": "<a href='fsc-certified-hang-tags.html'>Étiquettes FSC : accorder certificat, logo et commande</a>",
   "es": "<a href='fsc-certified-hang-tags.html'>Etiquetas FSC: cuadrar certificado, logo y pedido</a>",
   "ja": "<a href='fsc-certified-hang-tags.html'>FSC 認証下げ札：証書・ロゴ・発注書の突合</a>",
   "ko": "<a href='fsc-certified-hang-tags.html'>FSC 인증 행택: 인증서·로고·발주서 맞추기</a>"},
  {"zh": "<a href='recycled-content-claims-trims-grs-rcs.html'>再生含量聲稱：GRS、RCS 與 ISO 14021 的差別</a>",
   "en": "<a href='recycled-content-claims-trims-grs-rcs.html'>Recycled content claims: GRS, RCS and ISO 14021 compared</a>",
   "fr": "<a href='recycled-content-claims-trims-grs-rcs.html'>Allégations de contenu recyclé : GRS, RCS et ISO 14021</a>",
   "es": "<a href='recycled-content-claims-trims-grs-rcs.html'>Afirmaciones de contenido reciclado: GRS, RCS e ISO 14021</a>",
   "ja": "<a href='recycled-content-claims-trims-grs-rcs.html'>再生素材の主張：GRS・RCS・ISO 14021 の違い</a>",
   "ko": "<a href='recycled-content-claims-trims-grs-rcs.html'>재생 함량 주장: GRS·RCS·ISO 14021의 차이</a>"},
 ]),
 ("cta", {
  "p": {
   "zh": "把要比較的兩份輔料報價發給我們，我們按同一組欄位拉平：每千張單價、紙種與 g/m²、證書覆蓋範圍、檢測頻率、起訂量，並標出哪幾項是法規必需、哪幾項可以不買。",
   "en": "Send the two quotes you are comparing; we level them on one set of fields — price per 1,000, paper grade and g/m², certificate coverage, test frequency, minimum order — and mark which items a regulation forces and which you can skip.",
   "fr": "Envoyez les deux devis à comparer : nous les alignons sur un même jeu de champs — prix pour 1 000, type de papier et g/m², couverture du certificat, fréquence des essais, quantité minimale — et signalons ce qui est imposé et ce qui peut être écarté.",
   "es": "Envíe las dos cotizaciones que compara: las igualamos con los mismos campos —precio por 1.000, tipo de papel y g/m², alcance del certificado, frecuencia de ensayos, pedido mínimo— y marcamos qué impone la norma y qué puede omitirse.",
   "ja": "比較したい二つの見積をお送りください。1,000 枚単価、紙種と g/m²、認証の範囲、試験頻度、最小ロットという同じ項目で揃え、法規が求めるものと省けるものを分けて返します。",
   "ko": "비교하려는 두 견적을 보내주시면 1,000장 단가, 지종과 g/m², 인증 범위, 시험 빈도, 최소 주문량이라는 같은 항목으로 맞추고, 규정이 요구하는 항목과 생략 가능한 항목을 표시해 회신합니다.",
  },
  "btn": {"zh": "索取比價表", "en": "Request the comparison sheet", "fr": "Demander la grille",
           "es": "Pedir la tabla comparativa", "ja": "比較表を依頼", "ko": "비교표 요청"},
 }),
]

body2 = render(BODY2)
body2 = '  <section class="article-body">\n    <div class="container">\n\n' + body2 + "\n\n    </div>\n  </section>"

build_page("sustainable-trims-green-premium-breakdown", T2, D2, CAT2, H1_2, M, body2,
           "blog/sustainable-trims-green-premium-breakdown.html")

print("EN desc1:", len(D1["en"]), "| EN desc2:", len(D2["en"]))
