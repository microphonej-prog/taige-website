# -*- coding: utf-8 -*-
"""文章二：Higg MSI / FEM 与辅料碳数据（认证与碳）。"""
from _b1130_lib import build_page, render, LANGS

M = {
    "zh": "泰閣包裝 · 更新於 2026年11月30日",
    "en": "By TAGE Packaging · Updated November 30, 2026",
    "fr": "Par TAGE Packaging · Mis à jour le 30 novembre 2026",
    "es": "Por TAGE Packaging · Actualizado el 30 de noviembre de 2026",
    "ja": "泰閣包装 · 2026年11月30日更新",
    "ko": "TAGE 패키징 · 2026년 11월 30일 업데이트",
}

TITLE = {
    "zh": "Higg MSI 與 Higg FEM：織嘜吊牌供應商能給的碳數據",
    "en": "Higg MSI vs Higg FEM: Carbon Data a Custom Trim Supplier Can Give",
    "fr": "Higg MSI et Higg FEM : les données carbone d'un fournisseur d'accessoires",
    "es": "Higg MSI y Higg FEM: los datos de carbono de un proveedor de accesorios",
    "ja": "Higg MSI と Higg FEM：織りラベル供給会社が出せる炭素データ",
    "ko": "Higg MSI와 Higg FEM: 직조 라벨 공급사가 줄 수 있는 탄소 데이터",
}

DESC = {
    "zh": "品牌要你填 Higg 時，八成把兩張表搞混了：MSI 是材料層的評分，FEM 是工廠層的問卷。本文說清哪一項我們能給、哪一項必須第三方核算，以及各市場對環境聲稱的舉證要求。",
    "en": "Buyers confuse the two Higg tools: MSI scores materials per kilogram, FEM asks the factory. What a custom label supplier can give, and what needs a third party.",
    "fr": "Les acheteurs confondent les deux Higg : la MSI note les matières au kilo, la FEM interroge l'usine. Ce qu'un fournisseur peut livrer, ce qui exige un tiers.",
    "es": "Compradores confunden dos herramientas Higg: la MSI puntúa materiales por kilo y la FEM pregunta a la fábrica. Qué puede dar un proveedor y qué exige terceros.",
    "ja": "Higg の二つのツールは混同されがちです。MSI は素材をキロ単位で評価し、FEM は工場に問います。供給会社が出せるものと、第三者が必要なものを整理します。",
    "ko": "Higg 두 도구는 자주 혼동됩니다. MSI는 소재를 킬로그램 단위로 평가하고, FEM은 공장에 묻습니다. 공급사가 줄 수 있는 것과 제3자가 필요한 것을 정리합니다.",
}

CAT = {
    "zh": "認證與碳足跡", "en": "Certification & Carbon", "fr": "Certification et carbone",
    "es": "Certificación y carbono", "ja": "認証とカーボン", "ko": "인증과 탄소",
}

H1 = {
    "zh": "Higg MSI 與 Higg FEM：品牌來要數據時，織嘜吊牌供應商到底能給什麼",
    "en": "Higg MSI and Higg FEM: what a woven label or hang tag supplier can actually hand over",
    "fr": "Higg MSI et Higg FEM : ce qu'un fournisseur d'étiquettes peut réellement remettre",
    "es": "Higg MSI y Higg FEM: qué puede entregar realmente un proveedor de etiquetas",
    "ja": "Higg MSI と Higg FEM：ブランドがデータを求めたとき、織りラベル会社が出せるもの",
    "ko": "Higg MSI와 Higg FEM: 브랜드가 데이터를 요청할 때 직조 라벨 공급사가 줄 수 있는 것",
}

BODY = [
    ("h2", {
        "zh": "一、兩張表不是同一件事",
        "en": "1. The two tools measure different things",
        "fr": "1. Deux outils qui ne mesurent pas la même chose",
        "es": "1. Dos herramientas que miden cosas distintas",
        "ja": "1. 二つのツールは別物を測っている",
        "ko": "1. 두 도구는 다른 것을 측정합니다",
    }),
    ("p", {
        "zh": "Higg MSI（Materials Sustainability Index）是材料層的評分：以每公斤材料的搖籃到大門（cradle-to-gate）影響為基礎，資料由 Cascale（原永續服裝聯盟）維護，透過 Worldly 平台使用。Higg FEM（Facility Environmental Module）是工廠層的問卷，現行版本 4.0，問的是能源與溫室氣體、水、廢水、廢氣、廢棄物、化學品管理。兩者由同一個體系發布，但一個回答「這張紙、這捲紗的影響」，另一個回答「你這間廠的運轉效率」。品牌把它們統稱「Higg 資料」時，供應商最常犯的錯，就是拿工廠的電費去回答材料問題。",
        "en": "Higg MSI, the Materials Sustainability Index, scores materials: cradle-to-gate impact per kilogram of a given material, maintained by Cascale (formerly the Sustainable Apparel Coalition) and delivered through the Worldly platform. Higg FEM, the Facility Environmental Module, is a factory questionnaire — version 4.0 today — covering energy and greenhouse gases, water, wastewater, air emissions, waste and chemical management. Same programme, two questions: MSI answers what this sheet of paper or cone of yarn costs the environment, FEM answers how efficiently your plant runs. When a buyer lumps both under the word Higg, the classic supplier mistake is answering a material question with a factory electricity bill.",
        "fr": "La Higg MSI, Materials Sustainability Index, note les matières : impact du berceau à la porte par kilogramme, maintenu par Cascale (ex-Sustainable Apparel Coalition) et diffusé via la plateforme Worldly. La Higg FEM, Facility Environmental Module, est un questionnaire d'usine — version 4.0 aujourd'hui — couvrant énergie et gaz à effet de serre, eau, effluents, émissions atmosphériques, déchets et gestion chimique. Même programme, deux questions : la MSI dit ce que coûte une feuille de papier ou une bobine de fil, la FEM dit à quel point votre usine tourne bien. Quand l'acheteur met tout sous le mot Higg, l'erreur classique du fournisseur est de répondre à une question matière avec une facture d'électricité.",
        "es": "La Higg MSI, Materials Sustainability Index, puntúa materiales: impacto de la cuna a la puerta por kilogramo, mantenida por Cascale (antes Sustainable Apparel Coalition) y difundida en la plataforma Worldly. La Higg FEM, Facility Environmental Module, es un cuestionario de fábrica —versión 4.0 hoy— que cubre energía y gases de efecto invernadero, agua, vertidos, emisiones, residuos y gestión química. Mismo programa, dos preguntas: la MSI dice qué cuesta una hoja de papel o un cono de hilo, la FEM dice con qué eficiencia opera su planta. Cuando el comprador lo mete todo bajo la palabra Higg, el error típico del proveedor es responder a una pregunta de material con una factura eléctrica.",
        "ja": "Higg MSI（Materials Sustainability Index）は素材の評価です。素材 1 キロあたりのゆりかごからゲートまでの影響を、Cascale（旧サステナブル・アパレル連合）が管理し、Worldly プラットフォームで提供します。Higg FEM（Facility Environmental Module）は工場向けの質問票で、現行版は 4.0。エネルギーと温室効果ガス、水、排水、大気排出、廃棄物、化学物質管理を問います。同じ枠組みでも、MSI は「この紙や糸の影響」、FEM は「この工場の運転効率」に答えます。買い手が両方を「Higg」と呼ぶとき、供給側の典型的な誤りは、素材の問いに工場の電気代で答えることです。",
        "ko": "Higg MSI(Materials Sustainability Index)는 소재 평가입니다. 소재 1kg당 요람에서 공장 문까지의 영향을 Cascale(구 Sustainable Apparel Coalition)이 관리하고 Worldly 플랫폼으로 제공합니다. Higg FEM(Facility Environmental Module)은 공장용 질문지로 현행 버전은 4.0이며, 에너지와 온실가스, 물, 폐수, 대기 배출, 폐기물, 화학물질 관리를 묻습니다. 같은 체계지만 MSI는 '이 종이·실의 영향', FEM은 '이 공장의 운영 효율'에 답합니다. 바이어가 둘을 'Higg'로 뭉뚱그릴 때 공급사의 전형적 실수는 소재 질문에 공장 전기요금으로 답하는 것입니다.",
    }),
    ("h2", {
        "zh": "二、客戶來信通常要這四樣",
        "en": "2. The four things the email usually asks for",
        "fr": "2. Les quatre demandes habituelles du courriel",
        "es": "2. Las cuatro cosas que suele pedir el correo",
        "ja": "2. メールで求められる四つの項目",
        "ko": "2. 이메일에서 보통 요구하는 네 가지",
    }),
    ("table", (
        [
            {"zh": "客戶要的", "en": "What the buyer asks", "fr": "Ce que demande l'acheteur", "es": "Lo que pide el comprador", "ja": "買い手の要求", "ko": "바이어 요구"},
            {"zh": "依據／來源", "en": "Basis", "fr": "Base", "es": "Base", "ja": "根拠", "ko": "근거"},
            {"zh": "我們能給什麼", "en": "What we can give", "fr": "Ce que nous donnons", "es": "Lo que damos", "ja": "当社が出せるもの", "ko": "당사가 줄 수 있는 것"},
        ],
        [
            [
                {"zh": "材料清單與每件克重（g／件）", "en": "Bill of materials and grams per piece", "fr": "Nomenclature et grammes par pièce", "es": "Lista de materiales y gramos por pieza", "ja": "材料構成と 1 枚あたりのグラム", "ko": "자재 명세와 개당 그램"},
                {"zh": "自家 BOM 與稱重", "en": "our own BOM and a scale", "fr": "notre nomenclature et une balance", "es": "nuestra lista y una balanza", "ja": "自社 BOM と計量", "ko": "자체 BOM과 계량"},
                {"zh": "直接給，並註明克重公差（例如 ±5%）", "en": "we hand it over, with the weight tolerance stated, say ±5 percent", "fr": "nous la remettons avec la tolérance de poids, par exemple ±5 %", "es": "la entregamos con la tolerancia de peso, por ejemplo ±5 %", "ja": "重量公差（例：±5%）を明記して提出", "ko": "중량 공차(예: ±5%)를 명시해 제출"},
            ],
            [
                {"zh": "MSI 分數", "en": "MSI scores", "fr": "Scores MSI", "es": "Puntuaciones MSI", "ja": "MSI スコア", "ko": "MSI 점수"},
                {"zh": "Worldly 上按材料與重量計算", "en": "computed in Worldly from material and weight", "fr": "calculés dans Worldly à partir de matière et poids", "es": "calculados en Worldly con material y peso", "ja": "Worldly 上で素材と重量から算出", "ko": "Worldly에서 소재와 중량으로 산출"},
                {"zh": "只給材料與重量；分數由品牌自己算，因為那是他們帳戶裡的資料集", "en": "material and weight only; the score is computed in the buyer's own account, on their dataset", "fr": "matière et poids uniquement ; le score se calcule dans le compte de l'acheteur", "es": "solo material y peso; la puntuación se calcula en la cuenta del comprador", "ja": "素材と重量のみ。スコアは買い手のアカウント上で算出されます", "ko": "소재와 중량만 제공. 점수는 바이어 계정에서 산출됩니다"},
            ],
            [
                {"zh": "FEM 模組（工廠層）", "en": "FEM module, factory level", "fr": "Module FEM, niveau usine", "es": "Módulo FEM, nivel fábrica", "ja": "FEM モジュール（工場単位）", "ko": "FEM 모듈(공장 단위)"},
                {"zh": "年度能源、水、廢棄物、化學品紀錄", "en": "annual energy, water, waste and chemical records", "fr": "relevés annuels énergie, eau, déchets, produits chimiques", "es": "registros anuales de energía, agua, residuos y químicos", "ja": "年間のエネルギー・水・廃棄物・化学物質の記録", "ko": "연간 에너지·물·폐기물·화학물질 기록"},
                {"zh": "有驗證就給報告摘要；沒有就明說沒有，不要拿未驗證的自評冒充", "en": "a verified summary if we have one; if not, say so rather than passing self-assessment off as verified", "fr": "un résumé vérifié s'il existe ; sinon le dire, sans faire passer une auto-évaluation pour vérifiée", "es": "un resumen verificado si existe; si no, decirlo y no presentar la autoevaluación como verificada", "ja": "検証済みなら要約を提出。なければ「なし」と明言し、自己評価を検証済みとして出さない", "ko": "검증된 요약이 있으면 제공하고, 없으면 없다고 밝히며 자체평가를 검증된 것처럼 내지 않습니다"},
            ],
            [
                {"zh": "產品碳足跡（每件 kg CO₂e）", "en": "Product carbon footprint in kg CO2e per piece", "fr": "Empreinte carbone produit en kg CO2e par pièce", "es": "Huella de carbono por pieza en kg CO2e", "ja": "製品カーボンフットプリント（1 枚あたり kg CO2e）", "ko": "제품 탄소발자국(개당 kg CO2e)"},
                {"zh": "ISO 14067，方法依 ISO 14040／14044", "en": "ISO 14067, method per ISO 14040 and 14044", "fr": "ISO 14067, méthode selon ISO 14040 et 14044", "es": "ISO 14067, método según ISO 14040 y 14044", "ja": "ISO 14067、手法は ISO 14040／14044 に準拠", "ko": "ISO 14067, 방법론은 ISO 14040/14044"},
                {"zh": "需要第三方核算與邊界聲明；我們可以出數據，但不能替客戶宣布一個數字", "en": "this needs third-party calculation and a declared boundary; we can supply the inputs, not publish the number for the buyer", "fr": "cela exige un calcul tiers et un périmètre déclaré ; nous fournissons les intrants, pas le chiffre final", "es": "requiere cálculo de terceros y un alcance declarado; damos las entradas, no publicamos la cifra por el cliente", "ja": "第三者算定と境界の宣言が必要。当社は入力データを出し、数字の公表は代行しません", "ko": "제3자 산정과 경계 선언이 필요합니다. 당사는 입력 데이터를 주고 숫자를 대신 발표하지 않습니다"},
            ],
        ],
    )),
    ("p", {
        "zh": "這張表能省掉大部分來回：多數爭議不是「你不給」，而是「你給了錯的那一種」。買家要 MSI 分數，你寄去電費單；買家要 FEM，你寄去一張材料規格書。把四欄分清，一封回信就能結案。",
        "en": "This table removes most of the back-and-forth, because the usual problem is not refusal but the wrong document: the buyer wants MSI scores and receives an electricity bill, wants FEM and receives a material spec sheet. Separate the four columns and one reply closes the thread.",
        "fr": "Ce tableau supprime l'essentiel des allers-retours : le problème n'est pas le refus, mais le mauvais document — on demande des scores MSI et l'on reçoit une facture d'électricité, on demande la FEM et l'on reçoit une fiche matière. Séparez les quatre colonnes et une seule réponse suffit.",
        "es": "Esta tabla elimina casi todo el ida y vuelta: el problema no es negarse, sino enviar el documento equivocado —piden puntuaciones MSI y llega una factura eléctrica, piden la FEM y llega una ficha de material—. Separe las cuatro columnas y una respuesta cierra el hilo.",
        "ja": "この表で往復の大半は消えます。問題は「出さない」ことではなく「違う種類を出す」ことです。MSI スコアを求められて電気代を送り、FEM を求められて素材仕様書を送る。四つの列を分ければ、一通で終わります。",
        "ko": "이 표로 대부분의 왕복이 사라집니다. 문제는 '안 준다'가 아니라 '다른 종류를 준다'입니다. MSI 점수를 요청받고 전기요금을 보내고, FEM을 요청받고 소재 사양서를 보냅니다. 네 칸을 구분하면 한 통으로 끝납니다.",
    }),
    ("h2", {
        "zh": "三、為什麼 MSI 分數不能直接當產品碳足跡",
        "en": "3. Why an MSI score is not a product carbon footprint",
        "fr": "3. Pourquoi un score MSI n'est pas une empreinte carbone produit",
        "es": "3. Por qué una puntuación MSI no es una huella de carbono de producto",
        "ja": "3. MSI スコアを製品カーボンフットプリントにしてはいけない理由",
        "ko": "3. MSI 점수를 제품 탄소발자국으로 쓸 수 없는 이유",
    }),
    ("p", {
        "zh": "MSI 給的是某一種材料在某一區域的產業平均值，單位是每公斤。它不含你這一單的印刷方式、油墨種類、廠址電網、運輸距離，也不含打樣與報廢。所以把 MSI 分數乘上克重，可以得到一個很有用的「設計階段估算」，但那不是一個可以對外公告、可以寫進 ESG 報告的產品碳足跡。要公告，就得走 ISO 14067 的核算：邊界、資料品質、分配方法、查證方式全部寫清楚，並由第三方查證。兩者的用途不同——一個用來在設計階段做選擇，一個用來對外承諾。",
        "en": "MSI gives an industry average for a material in a region, per kilogram. It excludes this order's printing method, ink type, the grid at your plant, transport distance, and rejects. Multiplying an MSI score by grams per piece gives a useful design-stage estimate, but it is not a product carbon footprint you can publish or put into an ESG report. Publication requires an ISO 14067 calculation with the boundary, data quality, allocation method and verification route all declared, verified by a third party. The two have different jobs: one guides design choices, the other supports an external commitment.",
        "fr": "La MSI donne une moyenne sectorielle pour une matière dans une région, au kilogramme. Elle exclut la méthode d'impression de cette commande, le type d'encre, le réseau électrique de votre site, la distance de transport et les rebuts. Multiplier un score MSI par les grammes par pièce donne une estimation utile en phase de conception, pas une empreinte carbone produit publiable ni intégrable à un rapport ESG. Publier exige un calcul ISO 14067 avec périmètre, qualité des données, méthode d'allocation et voie de vérification déclarés, puis vérifiés par un tiers. Deux usages distincts : l'un guide la conception, l'autre engage l'entreprise.",
        "es": "La MSI da una media sectorial para un material en una región, por kilogramo. Excluye el método de impresión de este pedido, el tipo de tinta, la red eléctrica de su planta, la distancia de transporte y las mermas. Multiplicar la puntuación MSI por los gramos por pieza da una estimación útil en diseño, no una huella publicable ni incorporable a un informe ESG. Publicar exige un cálculo ISO 14067 con alcance, calidad de datos, método de asignación y vía de verificación declarados y verificados por terceros. Dos usos distintos: uno guía el diseño, el otro compromete a la empresa.",
        "ja": "MSI は、ある地域のある素材の産業平均をキロあたりで示します。この注文の印刷方式、インクの種類、工場の電力網、輸送距離、ロスは含みません。MSI スコアに 1 枚あたりのグラムを掛けると設計段階の推定には使えますが、公表できる製品カーボンフットプリントでも ESG 報告に載せられる数値でもありません。公表には ISO 14067 の算定が必要で、境界、データ品質、配分方法、検証手段を明示し、第三者検証を受けます。用途が違います。前者は設計の判断、後者は対外コミットメントです。",
        "ko": "MSI는 특정 지역의 특정 소재에 대한 산업 평균을 킬로그램 기준으로 제시합니다. 이 주문의 인쇄 방식, 잉크 종류, 공장 전력망, 운송 거리, 로스는 포함하지 않습니다. MSI 점수에 개당 그램을 곱하면 설계 단계 추정에는 유용하지만, 공개할 수 있는 제품 탄소발자국도 ESG 보고서에 넣을 수 있는 수치도 아닙니다. 공개하려면 ISO 14067 산정이 필요하며, 경계·데이터 품질·배분 방법·검증 경로를 명시하고 제3자 검증을 받아야 합니다. 용도가 다릅니다. 전자는 설계 판단, 후자는 대외 약속입니다.",
    }),
    ("h2", {
        "zh": "四、印刷廠與織造廠真的能自證的四個數字",
        "en": "4. Four numbers a printing or weaving plant can genuinely stand behind",
        "fr": "4. Quatre chiffres qu'une usine peut réellement assumer",
        "es": "4. Cuatro cifras que una planta sí puede sostener",
        "ja": "4. 工場が実際に裏づけられる四つの数値",
        "ko": "4. 공장이 실제로 입증할 수 있는 네 가지 수치",
    }),
    ("p", {
        "zh": "與其硬湊一個看起來漂亮的總分，不如把四項可以直接量測的營運數據做好，這四項在多數品牌的問卷裡都吃分，而且不需要第三方就能拿出來。",
        "en": "Rather than assembling a flattering total score, get four measurable operating numbers right. They carry weight in most brand questionnaires and need no third party to produce.",
        "fr": "Plutôt que de fabriquer un score flatteur, soignez quatre chiffres d'exploitation mesurables : ils comptent dans la plupart des questionnaires et ne demandent aucun tiers.",
        "es": "Antes que fabricar una puntuación halagadora, cuide cuatro cifras operativas medibles: pesan en casi todos los cuestionarios y no exigen terceros.",
        "ja": "見栄えのする総合スコアを組み立てるより、測定できる四つの操業数値を整えるほうが効きます。多くのブランドの質問票で評価され、第三者なしで出せます。",
        "ko": "보기 좋은 총점을 짜맞추기보다 측정 가능한 네 가지 운영 수치를 갖추는 편이 낫습니다. 대부분 브랜드 질문지에서 평가되며 제3자 없이 제시할 수 있습니다.",
    }),
    ("ul", [
        {"zh": "每千件的用電量（kWh／千件）：電表月讀數 ÷ 當月產量，附產量定義（含不良與否要說明）。",
         "en": "Electricity per thousand pieces: monthly meter reading divided by monthly output, with output defined — whether rejects are counted must be stated.",
         "fr": "Électricité par millier de pièces : relevé mensuel divisé par la production du mois, en précisant si les rebuts sont comptés.",
         "es": "Electricidad por millar de piezas: lectura mensual dividida por la producción del mes, indicando si se cuentan las mermas.",
         "ja": "1,000 枚あたりの電力（kWh／千枚）。月次の検針値を当月生産量で割り、不良を含むかどうかを明記します。",
         "ko": "1,000장당 전력(kWh/천장): 월 검침값을 월 생산량으로 나누고, 불량 포함 여부를 명시합니다."},
        {"zh": "用水量與廢水處理方式（m³／月）：自來水與回用水分開列，廢水是自處理還是接管網。",
         "en": "Water volume and wastewater route in m³ per month: mains and recycled water listed separately, and whether effluent is treated on site or discharged to a sewer.",
         "fr": "Volume d'eau et filière des effluents en m³ par mois : réseau et eau recyclée séparés, traitement sur site ou rejet au réseau.",
         "es": "Volumen de agua y destino de vertidos en m³ al mes: red y agua reciclada por separado, y si el efluente se trata en planta o va al alcantarillado.",
         "ja": "用水量と排水の経路（m³／月）。上水と再利用水を分け、排水は自家処理か下水道放流かを明記します。",
         "ko": "용수량과 폐수 경로(m³/월): 상수도와 재이용수를 구분하고, 폐수는 자체 처리인지 하수도 방류인지 밝힙니다."},
        {"zh": "廢料率（%）與去化方式：邊角料、廢標、廢紙分開統計，去化是回收、焚化還是掩埋。",
         "en": "Waste rate in percent and its destination: trim waste, rejected labels and waste paper counted separately, with recycling, incineration or landfill named.",
         "fr": "Taux de déchets en % et destination : chutes, étiquettes rebutées et vieux papiers comptés à part, avec recyclage, incinération ou enfouissement nommés.",
         "es": "Tasa de residuos en % y destino: recortes, etiquetas rechazadas y papel usado por separado, indicando reciclaje, incineración o vertedero.",
         "ja": "ロス率（%）と処理先。裁断くず、不良ラベル、古紙を分けて集計し、リサイクル・焼却・埋立の別を明記します。",
         "ko": "폐기율(%)과 처리 경로: 재단 부스러기, 불량 라벨, 폐지를 구분 집계하고 재활용·소각·매립을 명시합니다."},
        {"zh": "化學品清單與 ZDHC MRSL 符合性：油墨、膠水、洗劑逐項列，並標明是否有 MRSL 符合聲明與版本。",
         "en": "Chemical inventory and ZDHC MRSL conformance: inks, adhesives and detergents listed line by line, each flagged with a conformance statement and its version.",
         "fr": "Inventaire chimique et conformité ZDHC MRSL : encres, colles et détergents ligne par ligne, chacun avec une déclaration de conformité et sa version.",
         "es": "Inventario químico y conformidad ZDHC MRSL: tintas, adhesivos y detergentes línea por línea, cada uno con declaración de conformidad y versión.",
         "ja": "化学物質リストと ZDHC MRSL 適合性。インク、接着剤、洗剤を品目ごとに挙げ、適合宣言とその版を添えます。",
         "ko": "화학물질 목록과 ZDHC MRSL 적합성: 잉크·접착제·세제를 항목별로 나열하고 적합 선언과 버전을 표시합니다."},
    ]),
    ("h2", {
        "zh": "五、驗證、年份，以及「不能給」的那部分",
        "en": "5. Verification, data year, and the part you should not supply",
        "fr": "5. Vérification, année des données et ce qu'il ne faut pas fournir",
        "es": "5. Verificación, año de los datos y lo que no conviene entregar",
        "ja": "5. 検証、データ年、そして「出してはいけない」部分",
        "ko": "5. 검증, 데이터 연도, 그리고 '주면 안 되는' 부분",
    }),
    ("p", {
        "zh": "FEM 有自評與驗證兩條路徑，兩者的可信度不同。客戶若要「驗證版」，你得先確認今年是否已排驗證、驗證機構是否在平台名單內；沒驗證就只能給自評，並在文件名稱上寫清楚是哪一版、哪一年。年份這件事比多數人想像的重要：2026 年遞交的問卷，很多欄位問的是 2025 日曆年，如果拿 2026 上半年的數據去填，數字會漂亮但站不住腳。另外一種「不能給」的，是替客戶把我們的材料數據直接寫成他們的產品碳足跡——那不是我們的邊界，也不是我們的責任。",
        "en": "FEM has two routes, self-assessment and verified, and they do not carry the same weight. If the buyer wants the verified version, first check whether verification is scheduled this year and whether the body is on the platform's list; without it you can only send a self-assessment, clearly labelled with version and year. The year matters more than people expect: a questionnaire submitted in 2026 usually asks for calendar year 2025, and filling it with first-half 2026 data yields flattering but indefensible numbers. The other thing not to supply is our material data written straight into the buyer's product carbon footprint — that is neither our boundary nor our liability.",
        "fr": "La FEM a deux voies, l'auto-évaluation et la vérification, de valeur inégale. Si l'acheteur veut la version vérifiée, vérifiez d'abord si une vérification est programmée cette année et si l'organisme figure sur la liste de la plateforme ; sinon, vous n'envoyez qu'une auto-évaluation, clairement datée et versionnée. L'année compte plus qu'on ne croit : un questionnaire déposé en 2026 porte souvent sur l'année civile 2025, et le remplir avec le premier semestre 2026 donne des chiffres flatteurs mais indéfendables. L'autre chose à ne pas fournir : nos données matière recopiées telles quelles dans l'empreinte produit de l'acheteur — ce n'est ni notre périmètre ni notre responsabilité.",
        "es": "La FEM tiene dos vías, autoevaluación y verificada, y no pesan igual. Si el comprador quiere la verificada, compruebe primero si hay verificación programada este año y si el organismo está en la lista de la plataforma; sin ella solo puede enviar una autoevaluación, etiquetada con versión y año. El año importa más de lo que parece: un cuestionario presentado en 2026 suele pedir el año natural 2025, y rellenarlo con datos del primer semestre de 2026 da cifras halagadoras pero indefendibles. Lo otro que no conviene entregar son nuestros datos de material copiados en la huella de producto del comprador: no es nuestro alcance ni nuestra responsabilidad.",
        "ja": "FEM には自己評価と検証の二経路があり、信頼度は同じではありません。買い手が検証版を求めるなら、今年検証を予定しているか、検証機関がプラットフォームの名簿にあるかを先に確認します。なければ自己評価のみを、版と年を明記して提出します。年は想像以上に重要です。2026 年に提出する質問票は多くが 2025 暦年を問うので、2026 年前半のデータで埋めると数字は良くても説明できません。もう一つ出してはいけないのは、当社の素材データをそのまま買い手の製品カーボンフットプリントに書き込むことです。それは当社の境界でも責任でもありません。",
        "ko": "FEM은 자체평가와 검증 두 경로가 있고 신뢰도가 다릅니다. 바이어가 검증본을 원하면 올해 검증 일정이 있는지, 검증기관이 플랫폼 명단에 있는지 먼저 확인합니다. 없으면 자체평가만 제출하고 버전과 연도를 명확히 표시합니다. 연도는 생각보다 중요합니다. 2026년에 제출하는 질문지는 대개 2025 회계연도를 묻는데, 2026년 상반기 데이터로 채우면 숫자는 좋아도 설명할 수 없습니다. 또 하나 주면 안 되는 것은 당사 소재 데이터를 바이어의 제품 탄소발자국에 그대로 옮겨 적는 일입니다. 그것은 당사 경계도 책임도 아닙니다.",
    }),
    ("h2", {
        "zh": "六、各市場對「碳」與「環境聲稱」的要求",
        "en": "6. What each market requires of carbon and environmental claims",
        "fr": "6. Ce que chaque marché exige sur le carbone et les allégations",
        "es": "6. Qué exige cada mercado sobre carbono y alegaciones",
        "ja": "6. 各市場が炭素と環境表示に求めるもの",
        "ko": "6. 각 시장이 탄소와 환경 표시에 요구하는 것",
    }),
    ("table", (
        [
            {"zh": "市場", "en": "Market", "fr": "Marché", "es": "Mercado", "ja": "市場", "ko": "시장"},
            {"zh": "規則", "en": "Rule", "fr": "Règle", "es": "Norma", "ja": "規則", "ko": "규칙"},
            {"zh": "對供應商數據的要求", "en": "What it asks of supplier data", "fr": "Ce qu'elle exige du fournisseur", "es": "Qué exige al proveedor", "ja": "供給側データへの要求", "ko": "공급사 데이터 요구"},
        ],
        [
            [
                {"zh": "歐盟", "en": "European Union", "fr": "Union européenne", "es": "Unión Europea", "ja": "EU", "ko": "EU"},
                {"zh": "règlement (UE) 2025/40（包裝）、CSRD 價值鏈資料", "en": "Regulation (EU) 2025/40 on packaging, plus CSRD value-chain data", "fr": "règlement (UE) 2025/40 (emballages) et données de chaîne de valeur CSRD", "es": "Reglamento (UE) 2025/40 (envases) y datos de cadena de valor CSRD", "ja": "Regulation (EU) 2025/40（包装）と CSRD のバリューチェーン資料", "ko": "Regulation (EU) 2025/40(포장) 및 CSRD 가치사슬 자료"},
                {"zh": "包裝可回收性與重量資料、每批的再生含量證明；對外碳聲稱須有核算與查證", "en": "packaging recyclability and weight data, recycled content proof per lot; external carbon claims need a calculation and verification", "fr": "recyclabilité et poids des emballages, preuve de contenu recyclé par lot ; une allégation carbone externe exige calcul et vérification", "es": "reciclabilidad y peso del envase, prueba de reciclado por lote; una alegación de carbono externa exige cálculo y verificación", "ja": "包装の再資源化性と重量、ロットごとの再生素材証明。対外の炭素表示は算定と検証が必要", "ko": "포장 재활용성과 중량, 로트별 재생 함량 증빙. 대외 탄소 표시는 산정과 검증이 필요"},
            ],
            [
                {"zh": "法國", "en": "France", "fr": "France", "es": "Francia", "ja": "フランス", "ko": "프랑스"},
                {"zh": "loi AGEC 環境標示、décret n° 2022-748（環境品質資訊）", "en": "loi AGEC environmental display, décret n° 2022-748 on environmental qualities", "fr": "affichage environnemental de la loi AGEC, décret n° 2022-748", "es": "etiquetado ambiental de la loi AGEC, décret n° 2022-748", "ja": "loi AGEC の環境表示、décret n° 2022-748", "ko": "loi AGEC 환경 표시, décret n° 2022-748"},
                {"zh": "紡織品的環境資訊須可舉證；供應商要能說明資料來源與年份", "en": "textile environmental information must be substantiated; the supplier must state the data source and year", "fr": "l'information environnementale textile doit être justifiable ; le fournisseur indique source et année", "es": "la información ambiental textil debe justificarse; el proveedor indica fuente y año", "ja": "繊維製品の環境情報は立証可能であること。供給側は出所と年を示す", "ko": "섬유제품 환경 정보는 입증 가능해야 하며, 공급사는 출처와 연도를 제시"},
            ],
            [
                {"zh": "西班牙", "en": "Spain", "fr": "Espagne", "es": "España", "ja": "スペイン", "ko": "스페인"},
                {"zh": "Real Decreto 1055/2022、Ley 7/2022", "en": "Real Decreto 1055/2022, Ley 7/2022", "fr": "Real Decreto 1055/2022, Ley 7/2022", "es": "Real Decreto 1055/2022, Ley 7/2022", "ja": "Real Decreto 1055/2022、Ley 7/2022", "ko": "Real Decreto 1055/2022, Ley 7/2022"},
                {"zh": "包裝登記與回收責任資料；重量以 kg 計，需與出貨明細對得上", "en": "packaging registration and take-back data; weights in kg that reconcile with the packing list", "fr": "données d'enregistrement et de reprise ; poids en kg concordants avec le colisage", "es": "datos de registro y recogida; pesos en kg que cuadren con el packing list", "ja": "包装登録と回収責任の資料。重量は kg で梱包明細と一致させる", "ko": "포장 등록·회수 책임 자료. 중량은 kg로 패킹리스트와 일치"},
            ],
            [
                {"zh": "日本", "en": "Japan", "fr": "Japon", "es": "Japón", "ja": "日本", "ko": "일본"},
                {"zh": "景品表示法（環境表示ガイドライン）、家庭用品品質表示法", "en": "Act against Unjustifiable Premiums and Misleading Representations, with its environmental claims guideline; Household Goods Quality Labelling Act", "fr": "loi japonaise sur les représentation trompeuses et son guide environnemental ; loi sur l'étiquetage de qualité", "es": "ley japonesa de representaciones engañosas y su guía ambiental; ley de etiquetado de calidad", "ja": "景品表示法（環境表示ガイドライン）、家庭用品品質表示法", "ko": "일본 경품표시법(환경 표시 가이드라인), 가정용품 품질표시법"},
                {"zh": "環境聲稱須有合理依據與出處；標籤須含混用率與洗濯表示，尺寸以 cm 計", "en": "claims need a reasonable basis and a cited source; labels carry fibre content and care symbols, sizes in cm", "fr": "allégations fondées et sourcées ; étiquettes avec composition et symboles d'entretien, tailles en cm", "es": "alegaciones con base razonable y fuente citada; etiquetas con composición y símbolos, tallas en cm", "ja": "表示には合理的根拠と出所が必要。ラベルに混用率と取扱い表示、寸法は cm", "ko": "표시에는 합리적 근거와 출처가 필요. 라벨에 혼용률과 취급 표시, 치수는 cm"},
            ],
            [
                {"zh": "韓國", "en": "South Korea", "fr": "Corée du Sud", "es": "Corea del Sur", "ja": "韓国", "ko": "한국"},
                {"zh": "표시광고법、품질경영 및 공산품 안전관리법", "en": "Act on Fair Labelling and Advertising; Quality Management and Industrial Products Safety Act", "fr": "loi sur la publicité et l'étiquetage ; loi qualité et sécurité", "es": "ley de publicidad y etiquetado; ley de calidad y seguridad", "ja": "表示広告法、品質経営及び工産品安全管理法", "ko": "표시광고법, 품질경영 및 공산품 안전관리법"},
                {"zh": "環境與減碳聲稱須能舉證；標示義務含混用率與原產地，尺寸以 cm 計", "en": "environmental and carbon-reduction claims must be provable; labelling duty covers fibre content and origin, sizes in cm", "fr": "les allégations environnementales doivent être prouvables ; composition et origine obligatoires, tailles en cm", "es": "las alegaciones ambientales deben poder probarse; composición y origen obligatorios, tallas en cm", "ja": "環境・削減表示は立証可能であること。混用率と原産国が義務、寸法は cm", "ko": "환경·감축 표시는 입증 가능해야 하며, 혼용률과 원산지 표시 의무, 치수는 cm"},
            ],
            [
                {"zh": "中國大陸", "en": "Mainland China", "fr": "Chine continentale", "es": "China continental", "ja": "中国本土", "ko": "중국 본토"},
                {"zh": "GB/T 24040、GB/T 24044（生命週期評估）、GB 5296.4", "en": "GB/T 24040 and GB/T 24044 for life cycle assessment, GB 5296.4 for instructions", "fr": "GB/T 24040 et GB/T 24044 (analyse de cycle de vie), GB 5296.4", "es": "GB/T 24040 y GB/T 24044 (análisis de ciclo de vida), GB 5296.4", "ja": "GB/T 24040、GB/T 24044（ライフサイクル評価）、GB 5296.4", "ko": "GB/T 24040, GB/T 24044(전과정평가), GB 5296.4"},
                {"zh": "碳足跡核算依生命週期方法；纖維含量與使用說明須合規，克重寫 g/m²", "en": "carbon work follows the life-cycle method; fibre content and instructions must comply, weights in g/m²", "fr": "le carbone suit la méthode cycle de vie ; composition et notices conformes, grammage en g/m²", "es": "el carbono sigue el método de ciclo de vida; composición e instrucciones conformes, gramaje en g/m²", "ja": "炭素算定はライフサイクル手法に従う。混用率と取扱説明は適合必須、坪量は g/m²", "ko": "탄소 산정은 전과정 방법을 따르며, 혼용률과 사용 설명은 적합해야 하고 평량은 g/m²"},
            ],
        ],
    )),
    ("h2", {
        "zh": "七、回信前的五項檢查",
        "en": "7. Five checks before you hit reply",
        "fr": "7. Cinq vérifications avant de répondre",
        "es": "7. Cinco comprobaciones antes de responder",
        "ja": "7. 返信前の五つの確認",
        "ko": "7. 회신 전 다섯 가지 점검",
    }),
    ("ul", [
        {"zh": "對方要的是材料層還是工廠層？一句話先問清楚，勝過寄三份附件。",
         "en": "Material level or factory level? One question up front beats three attachments.",
         "fr": "Niveau matière ou niveau usine ? Une question en amont vaut mieux que trois pièces jointes.",
         "es": "¿Nivel material o nivel fábrica? Una pregunta previa vale más que tres adjuntos.",
         "ja": "素材レベルか工場レベルか。最初に一言確認するほうが、添付三つより効きます。",
         "ko": "소재 수준인가 공장 수준인가? 먼저 한마디 확인하는 편이 첨부 세 개보다 낫습니다."},
        {"zh": "每個數字都標了年份與單位嗎？kg、m³、kWh、g/m² 不要混用。",
         "en": "Does every figure carry its year and unit? Do not mix kg, m³, kWh and g/m².",
         "fr": "Chaque chiffre porte-t-il son année et son unité ? Ne mélangez pas kg, m³, kWh, g/m².",
         "es": "¿Cada cifra lleva año y unidad? No mezcle kg, m³, kWh y g/m².",
         "ja": "各数値に年と単位を付けましたか。kg・m³・kWh・g/m² を混ぜないこと。",
         "ko": "모든 수치에 연도와 단위를 표시했습니까? kg·m³·kWh·g/m²를 섞지 마십시오."},
        {"zh": "驗證狀態寫清楚了嗎？「自評」與「已驗證」不能共用同一個標題。",
         "en": "Is the verification status explicit? Self-assessment and verified cannot share a heading.",
         "fr": "Le statut de vérification est-il explicite ? Auto-évaluation et vérifié ne partagent pas un titre.",
         "es": "¿Está explícito el estado de verificación? Autoevaluación y verificado no comparten encabezado.",
         "ja": "検証状況を明記しましたか。自己評価と検証済みを同じ見出しにしないこと。",
         "ko": "검증 상태를 명시했습니까? 자체평가와 검증 완료는 같은 제목을 쓸 수 없습니다."},
        {"zh": "有沒有承諾了做不到的事？例如「碳中和吊牌」——除非有核算與抵換憑證，別寫。",
         "en": "Have you promised something you cannot deliver, such as a carbon-neutral hang tag? Do not write it without a calculation and offset proof.",
         "fr": "Avez-vous promis l'impossible, type étiquette neutre en carbone ? Pas sans calcul ni preuve de compensation.",
         "es": "¿Ha prometido algo imposible, como una etiqueta neutra en carbono? Sin cálculo ni prueba de compensación, no se escribe.",
         "ja": "できない約束をしていませんか。「カーボンニュートラルなタグ」は算定とオフセット証明なしに書かないこと。",
         "ko": "지킬 수 없는 약속을 했습니까? '탄소중립 행택'은 산정과 상쇄 증빙 없이 쓰지 마십시오."},
        {"zh": "副本給誰：合規、採購、還是兩邊都要？同一份數據給兩個部門，版本要一致。",
         "en": "Who gets the copy — compliance, purchasing, or both? One dataset, one version, across departments.",
         "fr": "Qui reçoit la copie : conformité, achats, ou les deux ? Un jeu de données, une version.",
         "es": "¿Quién recibe la copia: cumplimiento, compras o ambos? Un solo conjunto de datos, una sola versión.",
         "ja": "控えは誰に渡すか。コンプライアンスか購買か両方か。同じデータは同じ版で。",
         "ko": "사본은 누구에게 주는가? 컴플라이언스, 구매, 아니면 둘 다? 같은 데이터는 같은 버전으로."},
    ]),
    ("callout", {
        "zh": "一句實務提醒：客戶的問卷往往由採購起草、合規審核，兩邊對「Higg 資料」的理解不同。回信時把材料層與工廠層分成兩個附件，並在郵件正文用兩行說明各是什麼——這一步花五分鐘，能省掉三輪來回。",
        "en": "A practical note: these questionnaires are usually drafted by purchasing and signed off by compliance, and the two read Higg differently. Send material-level and factory-level data as two separate attachments, with two lines in the email body explaining each. Five minutes there saves three rounds.",
        "fr": "Note pratique : ces questionnaires sont rédigés par les achats et validés par la conformité, qui ne lisent pas Higg de la même façon. Envoyez matière et usine en deux pièces jointes distinctes, avec deux lignes d'explication dans le corps du message. Cinq minutes gagnent trois allers-retours.",
        "es": "Nota práctica: estos cuestionarios los redacta compras y los aprueba cumplimiento, y no leen Higg igual. Envíe material y fábrica en dos adjuntos separados, con dos líneas en el cuerpo explicando cada uno. Cinco minutos ahorran tres rondas.",
        "ja": "実務メモ：こうした質問票は購買が起案し、コンプライアンスが承認します。両者の Higg の理解は同じではありません。素材と工場を別々の添付に分け、本文にそれぞれ何かを二行で書いてください。5 分の手間で往復三回が消えます。",
        "ko": "실무 메모: 이런 질문지는 구매가 작성하고 컴플라이언스가 승인하며, 둘의 Higg 이해는 같지 않습니다. 소재와 공장을 별도 첨부로 나누고 본문에 각각 무엇인지 두 줄로 적으십시오. 5분이 왕복 세 번을 줄입니다.",
    }),
    ("h2", {
        "zh": "相關文章", "en": "Related reading", "fr": "Articles liés", "es": "Artículos relacionados",
        "ja": "関連記事", "ko": "관련 글",
    }),
    ("ul", [
        {"zh": "<a href='hang-tag-supplier-carbon-data-scope2.html'>吊牌供應商的 Scope 2 碳數據：客戶會問的五個數字</a>",
         "en": "<a href='hang-tag-supplier-carbon-data-scope2.html'>Scope 2 carbon data from a hang tag supplier: five numbers buyers ask for</a>",
         "fr": "<a href='hang-tag-supplier-carbon-data-scope2.html'>Données carbone Scope 2 d'un fournisseur d'étiquettes : cinq chiffres</a>",
         "es": "<a href='hang-tag-supplier-carbon-data-scope2.html'>Datos de carbono Scope 2 de un proveedor de etiquetas: cinco cifras</a>",
         "ja": "<a href='hang-tag-supplier-carbon-data-scope2.html'>ハングタグ供給会社の Scope 2 データ：買い手が聞く五つの数値</a>",
         "ko": "<a href='hang-tag-supplier-carbon-data-scope2.html'>행택 공급사의 Scope 2 탄소 데이터: 바이어가 묻는 다섯 수치</a>"},
        {"zh": "<a href='trims-carbon-footprint-guide.html'>輔料碳足跡怎麼算：邊界、分配與常見錯誤</a>",
         "en": "<a href='trims-carbon-footprint-guide.html'>How a trim carbon footprint is calculated: boundary, allocation and common errors</a>",
         "fr": "<a href='trims-carbon-footprint-guide.html'>Calculer l'empreinte carbone d'un accessoire : périmètre et erreurs</a>",
         "es": "<a href='trims-carbon-footprint-guide.html'>Calcular la huella de carbono de un accesorio: alcance y errores</a>",
         "ja": "<a href='trims-carbon-footprint-guide.html'>副資材のカーボンフットプリント算定：境界・配分・よくある誤り</a>",
         "ko": "<a href='trims-carbon-footprint-guide.html'>부자재 탄소발자국 산정: 경계·배분·흔한 오류</a>"},
        {"zh": "<a href='garment-trims-certifications.html'>服裝輔料環保認證指南：OEKO-TEX、GRS、FSC 怎麼選</a>",
         "en": "<a href='garment-trims-certifications.html'>Apparel trim certifications: choosing between OEKO-TEX, GRS and FSC</a>",
         "fr": "<a href='garment-trims-certifications.html'>Certifications d'accessoires : choisir entre OEKO-TEX, GRS et FSC</a>",
         "es": "<a href='garment-trims-certifications.html'>Certificaciones de accesorios: elegir entre OEKO-TEX, GRS y FSC</a>",
         "ja": "<a href='garment-trims-certifications.html'>副資材の環境認証：OEKO-TEX・GRS・FSC の選び方</a>",
         "ko": "<a href='garment-trims-certifications.html'>부자재 환경 인증: OEKO-TEX·GRS·FSC 선택</a>"},
        {"zh": "<a href='trim-supplier-scorecard-guide.html'>供應商評分表怎麼設：把碳與合規放進同一張表</a>",
         "en": "<a href='trim-supplier-scorecard-guide.html'>Building a supplier scorecard that holds carbon and compliance together</a>",
         "fr": "<a href='trim-supplier-scorecard-guide.html'>Construire une fiche d'évaluation fournisseur carbone et conformité</a>",
         "es": "<a href='trim-supplier-scorecard-guide.html'>Construir una ficha de proveedor con carbono y cumplimiento</a>",
         "ja": "<a href='trim-supplier-scorecard-guide.html'>炭素とコンプライアンスを一表にするサプライヤースコアカード</a>",
         "ko": "<a href='trim-supplier-scorecard-guide.html'>탄소와 컴플라이언스를 한 표에 담는 공급사 스코어카드</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把客戶那封「請提供 Higg 資料」的郵件轉給我們，我們按材料層與工廠層分別回覆，標明每個數字的年份、單位與驗證狀態。",
            "en": "Forward the email that asks for Higg data. We answer twice — material level and factory level — with the year, unit and verification status marked on every figure.",
            "fr": "Transférez le courriel demandant les données Higg. Nous répondons en deux volets, matière et usine, avec année, unité et statut de vérification sur chaque chiffre.",
            "es": "Reenvíe el correo que pide datos Higg. Respondemos en dos partes, material y fábrica, con año, unidad y estado de verificación en cada cifra.",
            "ja": "「Higg データをください」というメールを転送してください。素材レベルと工場レベルに分けて回答し、各数値に年・単位・検証状況を明記します。",
            "ko": "'Higg 데이터를 달라'는 이메일을 전달해 주십시오. 소재 수준과 공장 수준으로 나누어 회신하고, 각 수치에 연도·단위·검증 상태를 표시합니다.",
        },
        "btn": {"zh": "索取數據回覆範本", "en": "Request the data reply template",
                "fr": "Demander le modèle de réponse", "es": "Pedir la plantilla de respuesta",
                "ja": "データ回答テンプレートを依頼", "ko": "데이터 회신 템플릿 요청"},
    }),
]

if __name__ == "__main__":
    slug = "higg-msi-fem-trims-data-guide"
    body = render(BODY)
    body = '  <section class="article-body">\n    <div class="container">\n\n' + body + "\n\n    </div>\n  </section>"
    build_page(slug, TITLE, DESC, CAT, H1, M, body, "blog/%s.html" % slug)
    print("EN desc chars:", len(DESC["en"]))
    for l in LANGS:
        print(l, "title", len(TITLE[l]), "| desc", len(DESC[l]))
