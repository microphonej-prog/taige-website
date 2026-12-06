# -*- coding: utf-8 -*-
"""2026-11-24 14:00 第一篇：再生含量聲明與 GRS/RCS 交易證書鏈（英文主稿，zh/fr/es/ja/ko 從英文翻譯）"""

SLUG = "recycled-content-claims-trims-grs-rcs.html"
CAT = {"zh": "環保合規", "en": "Eco Compliance", "fr": "Conformité environnementale",
       "es": "Cumplimiento ambiental", "ja": "環境コンプライアンス", "ko": "환경 컴플라이언스"}
TITLE = {
    "zh": "再生含量聲明怎麼寫：客製織嘜與吊牌的 GRS／RCS 交易證書鏈",
    "en": "Recycled Content Claims on Custom Hang Tags and Woven Labels: GRS, RCS and the TC Chain",
    "fr": "Allégations de contenu recyclé sur étiquettes tissées et étiquettes pendantes : GRS, RCS et la chaîne des TC",
    "es": "Alegaciones de contenido reciclado en etiquetas tejidas y colgantes: GRS, RCS y la cadena de TC",
    "ja": "再生材比率の表示：受注製織りラベルと下げ札の GRS／RCS と TC の連鎖",
    "ko": "재생 소재 함량 표시: 주문 제작 직조 라벨과 행택의 GRS·RCS, TC 체인",
}
DESC = {
    "zh": "再生含量聲明要靠三份文件站住：供應商範圍證書、逐批交易證書、寫明再生流的規格。GRS 與 RCS 門檻、織嘜吊牌膠袋的實務寫法、五國法規讀法與三種最常見的錯誤寫法。",
    "en": "Recycled content claims need a scope certificate, a transaction certificate per shipment and a spec naming the stream. GRS/RCS thresholds and wording fixes.",
    "fr": "Une allégation de contenu recyclé tient sur trois documents : certificat de périmètre, certificat de transaction par expédition et une fiche qui nomme le flux recyclé. Seuils GRS et RCS, cas réels et trois erreurs de formulation.",
    "es": "Una alegación de contenido reciclado se sostiene en tres documentos: certificado de alcance, certificado de transacción por envío y una ficha que nombre el flujo reciclado. Umbrales GRS y RCS y tres errores de redacción.",
    "ja": "再生材比率の表示は 3 つの文書で支えます。範囲証明書、出荷ごとの取引証明書、そして再生材の由来を明記した仕様書です。GRS と RCS の基準、実際の副資材、よくある 3 つの誤った書き方。",
    "ko": "재생 함량 표시는 세 가지 문서로 뒷받침됩니다. 범위 인증서, 선적별 거래 인증서, 재생 원료 흐름을 명시한 사양서입니다. GRS와 RCS 기준, 실제 부자재 적용, 세 가지 흔한 표기 오류.",
}
H1 = {
    "zh": "再生含量聲明：吊牌上能寫與不能寫的",
    "en": "Recycled Content Claims: What a Hang Tag Can and Cannot Promise",
    "fr": "Allégations de contenu recyclé : ce qu'une étiquette peut promettre",
    "es": "Alegaciones de contenido reciclado: qué puede prometer una etiqueta",
    "ja": "再生材比率の表示：下げ札に書けること、書けないこと",
    "ko": "재생 함량 표시: 행택에 쓸 수 있는 것과 없는 것",
}
DATE = {"zh": "泰閣包裝 · 更新於 2026年11月24日",
        "en": "By TAGE Packaging &nbsp;·&nbsp; Updated November 24, 2026",
        "fr": "Par TAGE Packaging &nbsp;·&nbsp; Mis à jour le 24 novembre 2026",
        "es": "Por TAGE Packaging &nbsp;·&nbsp; Actualizado el 24 de noviembre de 2026",
        "ja": "泰閣包装 · 2026年11月24日更新",
        "ko": "TAGE 패키징 · 2026년 11월 24일 업데이트"}


def d(zh, en, fr, es, ja, ko):
    return {"zh": zh, "en": en, "fr": fr, "es": es, "ja": ja, "ko": ko}


BLOCKS = [
    ("p", d(
        "吊牌上寫「60% 再生含量」不是一句文案，而是一項有文件支撐的聲明。支撐它的是三個環節：供應商的範圍證書、對應這一票貨的交易證書、以及一份寫明百分比針對哪一種再生流的規格。少任何一個，這個數字就從資產變成負債——因為從 2026 年起，歐美買家在下單前先要證書，再談價格。",
        "A hang tag that says 60% recycled content is not a marketing line; it is a claim with a paper trail. The trail has three links: a scope certificate for the supplier, a transaction certificate for that specific shipment, and a specification that names which recycled stream the percentage refers to. Remove any one of the three and the number turns from an asset into a liability, because from 2026 onward buyers in Europe and North America ask for the certificate before they ask for the price.",
        "Une étiquette qui affiche 60 % de contenu recyclé n'est pas une accroche marketing : c'est une allégation adossée à un dossier. Ce dossier a trois maillons : un certificat de périmètre pour le fournisseur, un certificat de transaction pour l'expédition concernée, et une fiche qui précise à quel flux recyclé se rapporte le pourcentage. Retirez un seul maillon et le chiffre devient un risque au lieu d'un atout : depuis 2026, les acheteurs européens et nord-américains demandent le certificat avant de parler prix.",
        "Una etiqueta que dice 60 % de contenido reciclado no es una frase de marketing: es una alegación con un expediente detrás. Ese expediente tiene tres eslabones: el certificado de alcance del proveedor, el certificado de transacción del envío concreto y una ficha que indique a qué flujo reciclado se refiere el porcentaje. Quite uno y la cifra pasa de activo a riesgo, porque desde 2026 los compradores europeos y norteamericanos piden el certificado antes de hablar de precio.",
        "下げ札に「再生材 60%」と書くのは宣伝文句ではなく、書類で裏づける表示です。裏づけは 3 つ。供給者の範囲証明書、その出荷に対応する取引証明書、そして割合がどの再生材の流れを指すかを明記した仕様書です。どれか 1 つ欠けると、その数字は資産から負債に変わります。2026 年以降、欧米のバイヤーは価格より先に証明書を求めるからです。",
        "행택에 '재생 함량 60%'라고 쓰는 것은 홍보 문구가 아니라 서류로 뒷받침되는 표시입니다. 뒷받침은 세 가지입니다. 공급사의 범위 인증서, 해당 선적에 대응하는 거래 인증서, 그리고 비율이 어떤 재생 원료 흐름을 가리키는지 명시한 사양서입니다. 하나라도 빠지면 그 숫자는 자산이 아니라 부담이 됩니다. 2026년부터 유럽과 북미 바이어는 가격보다 인증서를 먼저 요구합니다.",
    )),

    ("p", d(
        "本文寫給正在採購織嘜、吊牌、包裝袋與緞帶的品牌與採購團隊：GRS 與 RCS 到底認證什麼、交易證書鎖住了哪些欄位、同一句話在法國、西班牙、日本與韓國的消費者法下怎麼被讀、以及三種最容易把好的環保專案變成綠色洗白投訴的寫法。",
        "This guide is written for brands and sourcing teams buying woven labels, hang tags, packaging bags and ribbon. It covers what GRS and RCS actually certify, which fields a transaction certificate locks down, how the same sentence is read under French, Spanish, Japanese and Korean consumer law, and the three wording habits that turn a sound sustainability programme into a greenwashing complaint.",
        "Ce guide s'adresse aux marques et aux équipes d'approvisionnement qui achètent étiquettes tissées, étiquettes pendantes, sacs d'emballage et rubans. Il précise ce que certifient réellement GRS et RCS, quels champs un certificat de transaction verrouille, comment la même phrase est lue par le Code de la consommation français, par la réglementation espagnole, japonaise et coréenne, et les trois formulations qui transforment un bon programme en réclamation pour écoblanchiment.",
        "Esta guía está escrita para marcas y equipos de compras que adquieren etiquetas tejidas, etiquetas colgantes, bolsas de embalaje y cintas. Explica qué certifican realmente GRS y RCS, qué campos fija un certificado de transacción, cómo se lee la misma frase bajo el derecho de consumo español, francés, japonés y coreano, y las tres redacciones que convierten un buen programa en una denuncia por blanqueo ecológico.",
        "本稿は、織りラベル・下げ札・包装袋・リボンを調達するブランドと購買チーム向けです。GRS と RCS が実際に何を認証するのか、取引証明書がどの項目を固定するのか、同じ一文がフランス・スペインの消費者法や日本の景品表示法、韓国の表示広告法でどう読まれるのか、そして良い取り組みをグリーンウォッシング指摘に変えてしまう 3 つの書き方を整理します。",
        "이 글은 직조 라벨, 행택, 포장 봉투, 리본을 구매하는 브랜드와 소싱 팀을 위한 것입니다. GRS와 RCS가 실제로 무엇을 인증하는지, 거래 인증서가 어떤 항목을 고정하는지, 같은 문장이 프랑스·스페인의 소비자법과 일본의 경품표시법, 한국의 표시광고법에서 어떻게 읽히는지, 그리고 좋은 친환경 프로그램을 그린워싱 신고로 바꾸는 세 가지 표기 습관을 정리합니다.",
    )),

    ("h2", d("一、再生含量是文件，不是一句話",
             "1. Recycled Content Is a Document, Not a Sentence",
             "1. Le contenu recyclé est un dossier, pas une phrase",
             "1. El contenido reciclado es un expediente, no una frase",
             "1. 再生材比率は文書であり、一文ではない",
             "1. 재생 함량은 서류이며 한 문장이 아니다")),

    ("p", d(
        "技術上，再生含量 = 再生材料質量 ÷ 產品總質量。真正決定這句話站不站得住的，是「再生流」有沒有被指名：工廠邊角料與回絲（消費前）跟回收瓶片、舊衣（消費後）是兩種成本、兩種審查強度的聲明。ISO 14021 對自我環境聲明的定義要求寫明是消費前還是消費後、以及百分比；只寫「環保材質」或「含再生材料」，在審核眼裡等於沒有資訊。對輔料供應商而言，這意味著規格書要能回答：哪一種再生流、佔比多少、依哪個標準計算、由誰驗證。",
        "Technically, recycled content is the mass of recycled material divided by the total mass of the product. What actually decides whether the sentence survives scrutiny is whether the stream is named: mill offcuts and spool waste (pre-consumer) and collected bottles or garments (post-consumer) are two different claims, with different costs and different levels of scrutiny. ISO 14021, the definition set for self-declared environmental claims, expects the claim to state pre-consumer or post-consumer and the percentage; a tag that says only eco material or contains recycled content carries no information for an auditor. For a trim supplier this means the specification must answer four questions: which stream, what share, calculated under which standard, verified by whom.",
        "Techniquement, le contenu recyclé est la masse de matière recyclée divisée par la masse totale du produit. Ce qui décide vraiment de la solidité de la phrase, c'est de nommer le flux : chutes d'usine et déchets de bobine (pré-consommation) et bouteilles ou vêtements collectés (post-consommation) sont deux allégations différentes, avec des coûts et un niveau d'examen différents. L'ISO 14021, référentiel des allégations environnementales auto-déclarées, attend que l'allégation précise pré ou post-consommation et le pourcentage ; une étiquette qui dit seulement matière écologique n'apporte aucune information à un auditeur. Pour un fournisseur d'accessoires, la fiche technique doit donc répondre à quatre questions : quel flux, quelle part, calculée selon quelle norme, vérifiée par qui.",
        "Técnicamente, el contenido reciclado es la masa de material reciclado dividida por la masa total del producto. Lo que decide si la frase resiste es si se nombra el flujo: recortes de fábrica y restos de bobina (preconsumo) y botellas o prendas recogidas (posconsumo) son dos alegaciones distintas, con costes y niveles de escrutinio distintos. La norma ISO 14021, referencia de las alegaciones ambientales autodeclaradas, espera que la alegación indique preconsumo o posconsumo y el porcentaje; una etiqueta que solo dice material ecológico no aporta información a un auditor. Para un proveedor de accesorios, la ficha técnica debe responder cuatro preguntas: qué flujo, qué proporción, calculada bajo qué norma y verificada por quién.",
        "技術的には、再生材比率は再生材料の質量を製品総質量で割った値です。その一文が耐えるかどうかを決めるのは、どの再生材の流れかを名指ししているかです。工場端材や糸巻き残り（消費前）と、回収されたペットボトルや古着（消費後）は、コストも審査の厳しさも異なる別の表示です。自己環境宣言の定義を定める ISO 14021 は、消費前か消費後か、そして割合を明記することを求めます。環境素材とだけ書いた下げ札は、監査者にとって情報ゼロです。副資材の供給者にとっては、仕様書が 4 つに答えられることが条件になります。どの流れか、どの割合か、どの規格で計算したか、誰が検証したか。",
        "기술적으로 재생 함량은 재생 소재 질량을 제품 총질량으로 나눈 값입니다. 그 문장이 견디는지를 결정하는 것은 어떤 재생 원료 흐름인지 명시했는가입니다. 공장 자투리와 실패 잔사(소비 전)와 수거된 페트병·헌 옷(소비 후)은 비용도 심사 강도도 다른 별개의 표시입니다. 자기 환경 선언의 정의를 정한 ISO 14021은 소비 전인지 소비 후인지, 그리고 비율을 밝히도록 요구합니다. 친환경 소재라고만 적은 행택은 심사자에게 정보가 없습니다. 부자재 공급사에게는 사양서가 네 가지에 답해야 한다는 뜻입니다. 어떤 흐름인지, 비율은 얼마인지, 어느 규격으로 계산했는지, 누가 검증했는지.",
    )),

    ("h2", d("二、GRS、RCS 與 ISO 14021：三種不同的承諾",
             "2. GRS, RCS and ISO 14021: Three Different Promises",
             "2. GRS, RCS et ISO 14021 : trois promesses différentes",
             "2. GRS, RCS e ISO 14021: tres promesas distintas",
             "2. GRS・RCS・ISO 14021：3 つの異なる約束",
             "2. GRS, RCS, ISO 14021: 서로 다른 세 가지 약속")),

    ("p", d(
        "GRS（Global Recycled Standard，4.0 版）是自願性認證，認證門檻為再生含量至少 20%，產品上要掛 GRS 標誌則需達 50%。RCS（Recycled Claim Standard，3.0 版）門檻低得多，從 5% 起，達 95% 以上可標 RCS 100——一條 30% 再生紗的織嘜走的是這條路。兩者都由 Textile Exchange 持有，都建立在產銷監管鏈上：先有範圍證書（SC）說明「這家工廠能做什麼」，再逐批開交易證書（TC）證明「這一票貨確實用了」。ISO 14021 不是認證而是寫法規則，它管的是你怎麼措辭，不管你有沒有工廠審核。",
        "GRS, the Global Recycled Standard (version 4.0), is a voluntary certification with a 20% recycled minimum to be certified and a 50% minimum to carry the GRS logo on a product. RCS, the Recycled Claim Standard (version 3.0), starts much lower at 5%, with an RCS 100 mark at 95% or above — which is why a woven label made with 30% recycled yarn usually runs on RCS rather than GRS. Both are owned by Textile Exchange and both rest on chain of custody: a scope certificate says what a facility is allowed to produce, and a transaction certificate proves, shipment by shipment, that it did. ISO 14021 is not a certification at all; it is the wording rule, and it governs how you phrase a claim, not whether anyone audited the factory.",
        "Le GRS, Global Recycled Standard (version 4.0), est une certification volontaire : 20 % de contenu recyclé minimum pour être certifié, 50 % minimum pour porter le logo GRS sur un produit. Le RCS, Recycled Claim Standard (version 3.0), part beaucoup plus bas, à 5 %, avec la marque RCS 100 au-delà de 95 % : c'est pourquoi une étiquette tissée en fil 30 % recyclé passe le plus souvent par le RCS. Les deux sont détenus par Textile Exchange et reposent sur une chaîne de contrôle : le certificat de périmètre dit ce qu'une usine est autorisée à produire, le certificat de transaction prouve, expédition par expédition, qu'elle l'a fait. L'ISO 14021 n'est pas une certification mais une règle de rédaction : elle encadre la formulation, pas l'audit de l'usine.",
        "El GRS, Global Recycled Standard (versión 4.0), es una certificación voluntaria: exige un mínimo del 20 % de contenido reciclado para certificarse y del 50 % para llevar el logotipo GRS en un producto. El RCS, Recycled Claim Standard (versión 3.0), parte mucho más bajo, desde el 5 %, con la marca RCS 100 a partir del 95 %: por eso una etiqueta tejida con hilo 30 % reciclado suele ir por RCS. Ambos son de Textile Exchange y se apoyan en la cadena de custodia: el certificado de alcance dice qué puede producir una planta y el certificado de transacción prueba, envío a envío, que lo hizo. La ISO 14021 no es una certificación sino una regla de redacción: ordena cómo se formula la alegación, no si alguien auditó la fábrica.",
        "GRS（Global Recycled Standard 4.0）は任意認証で、認証には再生材 20% 以上、製品に GRS ロゴを付けるには 50% 以上が必要です。RCS（Recycled Claim Standard 3.0）の基準はもっと低く 5% から、95% 以上で RCS 100 を名乗れます。再生糸 30% の織りラベルが RCS を使うのはこのためです。どちらも Textile Exchange が所有し、サプライチェーン管理体制に立脚します。範囲証明書はその工場が何を生産できるかを示し、取引証明書はその出荷が実際にそうであったことを証明します。ISO 14021 は認証ではなく文章の規則で、表現の仕方を定めるもので、工場監査の有無を扱いません。",
        "GRS(Global Recycled Standard 4.0)는 자발적 인증으로, 인증에는 재생 함량 20% 이상, 제품에 GRS 로고를 달려면 50% 이상이 필요합니다. RCS(Recycled Claim Standard 3.0)는 기준이 훨씬 낮아 5%부터 시작하며 95% 이상이면 RCS 100을 표시할 수 있습니다. 재생사 30% 직조 라벨이 RCS를 쓰는 이유입니다. 둘 다 Textile Exchange가 보유하며 공급망 관리 체계에 기반합니다. 범위 인증서는 그 공장이 무엇을 생산할 수 있는지 보여주고, 거래 인증서는 해당 선적이 실제로 그러했음을 증명합니다. ISO 14021은 인증이 아니라 문장 규칙으로, 표현 방식을 규율할 뿐 공장 심사 여부를 다루지 않습니다.",
    )),

    ("table", {
        "head": [
            d("標準", "Standard", "Référentiel", "Norma", "規格", "규격"),
            d("最低再生含量", "Minimum recycled", "Minimum recyclé", "Mínimo reciclado", "最低再生比率", "최소 재생 함량"),
            d("誰簽發", "Issued by", "Délivré par", "Emitido por", "発行主体", "발급 주체"),
            d("買家拿到什麼", "What the buyer gets", "Ce que reçoit l'acheteur", "Qué recibe el comprador", "バイヤーが受け取るもの", "바이어가 받는 것"),
        ],
        "rows": [
            [d("GRS 4.0", "GRS 4.0", "GRS 4.0", "GRS 4.0", "GRS 4.0", "GRS 4.0"),
             d("20%（標誌需 50%）", "20% (50% for the logo)", "20 % (50 % pour le logo)", "20 % (50 % para el logotipo)", "20%（ロゴは 50%）", "20%(로고는 50%)"),
             d("認證機構（CB）", "Certification body", "Organisme certificateur", "Organismo certificador", "認証機関（CB）", "인증기관(CB)"),
             d("範圍證書＋逐批交易證書", "Scope certificate plus a TC per shipment", "Certificat de périmètre et un TC par expédition", "Certificado de alcance y un TC por envío", "範囲証明書＋出荷ごとの取引証明書", "범위 인증서 + 선적별 거래 인증서")],
            [d("RCS 3.0", "RCS 3.0", "RCS 3.0", "RCS 3.0", "RCS 3.0", "RCS 3.0"),
             d("5%（RCS 100 需 ≥95%）", "5% (RCS 100 at 95%+)", "5 % (RCS 100 à 95 % et plus)", "5 % (RCS 100 desde 95 %)", "5%（RCS 100 は 95% 以上）", "5%(RCS 100은 95% 이상)"),
             d("認證機構（CB）", "Certification body", "Organisme certificateur", "Organismo certificador", "認証機関（CB）", "인증기관(CB)"),
             d("同上，門檻較低", "Same set, lower threshold", "Même jeu, seuil plus bas", "Mismo juego, umbral más bajo", "同上、基準は低い", "동일하나 기준이 낮음")],
            [d("ISO 14021", "ISO 14021", "ISO 14021", "ISO 14021", "ISO 14021", "ISO 14021"),
             d("無門檻，規範寫法", "No threshold, wording rules", "Aucun seuil, règles de rédaction", "Sin umbral, reglas de redacción", "基準なし、表現の規則", "기준 없음, 표기 규칙"),
             d("企業自我聲明", "The company itself", "L'entreprise elle-même", "La propia empresa", "企業の自己宣言", "기업 자체 선언"),
             d("內部佐證文件（買家可索取）", "Internal evidence the buyer may request", "Preuves internes exigibles par l'acheteur", "Pruebas internas que el comprador puede pedir", "社内の裏づけ資料（バイヤーは請求可）", "내부 근거 자료(바이어 요청 가능)")],
        ]}),

    ("h2", d("三、交易證書到底鎖住了什麼",
             "3. What a Transaction Certificate Locks Down",
             "3. Ce que verrouille un certificat de transaction",
             "3. Qué fija un certificado de transacción",
             "3. 取引証明書が固定する項目",
             "3. 거래 인증서가 고정하는 항목")),

    ("ul", [
        d("逐批，而非逐款：TC 綁的是某一票貨的發票與重量，不是「我們家這款織嘜都有認證」。",
          "Per shipment, not per style: the TC binds one invoice and one weight, not the statement that our labels are certified.",
          "Par expédition, pas par modèle : le TC engage une facture et un poids, pas l'affirmation que nos étiquettes sont certifiées.",
          "Por envío, no por modelo: el TC vincula una factura y un peso, no la frase de que nuestras etiquetas están certificadas.",
          "出荷単位であり品番単位ではありません。TC は 1 枚の請求書と 1 つの重量に結びつき、当社のラベルは認証済みという一般論ではありません。",
          "선적 단위이며 품번 단위가 아닙니다. TC는 특정 인보이스와 중량에 결합되고, 당사 라벨은 인증되었다는 일반론이 아닙니다."),
        d("買方名稱必須對得上：TC 上的買方是你的公司或你的貿易商；若寫的是中間商，請再要一層連結文件。",
          "The buyer name must match: the TC should name your company or your trading partner. If it names an intermediary, ask for the next link in the chain.",
          "Le nom de l'acheteur doit correspondre : le TC doit désigner votre société ou votre négociant. S'il nomme un intermédiaire, demandez le maillon suivant.",
          "El nombre del comprador debe coincidir: el TC debe nombrar a su empresa o a su comercializadora. Si nombra a un intermediario, pida el eslabón siguiente.",
          "バイヤー名の一致が条件です。TC には自社または商社名が入ります。中間業者が名義なら、次の連鎖の書類を求めてください。",
          "바이어 이름이 일치해야 합니다. TC에는 자사 또는 무역업체 이름이 들어갑니다. 중간상 명의라면 다음 연결 서류를 요청하십시오."),
        d("產品、重量、百分比與監管鏈模式要同時出現：缺哪一項，就無法回推這個百分比是怎麼算出來的。",
          "Product, weight, percentage and custody model appear together: drop any field and the percentage can no longer be traced back to a calculation.",
          "Produit, poids, pourcentage et modèle de chaîne de contrôle figurent ensemble : sans un champ, le pourcentage n'est plus traçable jusqu'au calcul.",
          "Producto, peso, porcentaje y modelo de custodia aparecen juntos: si falta un campo, el porcentaje deja de ser trazable hasta el cálculo.",
          "製品・重量・比率・管理方式が同時に記載されます。1 つ欠けると、その比率の算出根拠をたどれません。",
          "제품, 중량, 비율, 관리 방식이 함께 기재됩니다. 하나라도 빠지면 그 비율의 산출 근거를 추적할 수 없습니다."),
        d("有效期與補發規則先問清楚：SC 每年更新，TC 通常在出貨後限期申請，過期補辦很麻煩。",
          "Ask about validity and re-issue rules up front: scope certificates are renewed annually and TCs are usually applied for within a window after shipment, which is painful to fix later.",
          "Demandez d'emblée les règles de validité et de réédition : le certificat de périmètre est renouvelé chaque année et le TC se demande dans un délai après expédition, difficile à rattraper.",
          "Pregunte desde el inicio por vigencia y reemisión: el certificado de alcance se renueva cada año y el TC se solicita dentro de un plazo tras el envío, algo difícil de corregir después.",
          "有効期間と再発行の規則を先に確認します。範囲証明書は毎年更新、TC は出荷後の一定期間内に申請が原則で、後からの手当ては厄介です。",
          "유효 기간과 재발급 규칙을 먼저 확인하십시오. 범위 인증서는 매년 갱신되고 TC는 선적 후 일정 기간 내 신청이 원칙이라 나중에 바로잡기 어렵습니다."),
    ]),

    ("h2", d("四、落到具體輔料：織嘜、吊牌、膠袋、緞帶",
             "4. Applying It to Real Trims: Labels, Tags, Bags, Ribbon",
             "4. Application aux accessoires réels : labels, étiquettes, sacs, rubans",
             "4. Aplicación a accesorios reales: etiquetas, colgantes, bolsas, cintas",
             "4. 実際の副資材への適用：織りラベル・下げ札・袋・リボン",
             "4. 실제 부자재 적용: 라벨, 행택, 봉투, 리본")),

    ("p", d(
        "織嘜的再生路線通常是 rPET 紗（50–150 denier），走 GRS 或 RCS；若再生比例低於 20%，只有 RCS 走得通。吊牌的紙張聲明不歸 GRS 管，走的是 FSC Recycled 或 FSC Mix 的產銷監管鏈，須拿到紙廠的 FSC 發票聲明。膠袋用 30–80% 再生 LDPE 很常見，追溯標準是 EN 15343。緞帶與織帶的 rPET 版本手感已接近原生聚酯，主要差別在染色批次穩定性。",
        "For woven labels the usual recycled route is rPET yarn in the 50–150 denier range, certified under GRS or RCS; below 20% recycled content only RCS is available. Paper claims on hang tags do not run through GRS at all — they run through FSC Recycled or FSC Mix chain of custody, which means asking the mill for an FSC invoice claim. Poly bags commonly use 30–80% recycled LDPE, with EN 15343 as the traceability standard. Recycled polyester ribbon and tape now feel close to virgin polyester; the real difference shows up in dye-lot consistency.",
        "Pour les étiquettes tissées, la voie recyclée habituelle est le fil rPET de 50 à 150 deniers, certifié GRS ou RCS ; sous 20 % de contenu recyclé, seul le RCS est accessible. L'allégation papier des étiquettes pendantes ne passe pas par le GRS mais par la chaîne de contrôle FSC Recycled ou FSC Mix : il faut demander à la papeterie une facture avec mention FSC. Les sachets utilisent couramment 30 à 80 % de PEBD recyclé, avec l'EN 15343 comme norme de traçabilité. Les rubans en polyester recyclé approchent aujourd'hui le toucher du vierge ; l'écart réel apparaît sur la régularité des bains de teinture.",
        "En las etiquetas tejidas la vía reciclada habitual es el hilo rPET de 50 a 150 deniers, certificado GRS o RCS; por debajo del 20 % solo cabe RCS. La alegación de papel en las etiquetas colgantes no pasa por GRS sino por la cadena de custodia FSC Recycled o FSC Mix: hay que pedir a la papelera la factura con mención FSC. Las bolsas suelen usar un 30 a 80 % de LDPE reciclado, con la EN 15343 como norma de trazabilidad. Las cintas de poliéster reciclado ya se acercan al tacto del virgen; la diferencia real aparece en la regularidad de los baños de tintura.",
        "織りラベルの再生ルートは通常 50〜150 デニールの rPET 糸で、GRS または RCS の認証対象です。再生比率が 20% 未満なら RCS のみが使えます。下げ札の紙の表示は GRS ではなく、FSC Recycled または FSC Mix のサプライチェーン管理で、製紙会社の FSC 請求書証明が必要です。袋は再生 LDPE 30〜80% が一般的で、トレーサビリティ規格は EN 15343 です。再生ポリエステルのリボンやテープは風合いがバージンに近づいており、実際の差は染色ロットの安定性に出ます。",
        "직조 라벨의 재생 경로는 보통 50~150 데니어 rPET사이며 GRS 또는 RCS 인증 대상입니다. 재생 비율이 20% 미만이면 RCS만 가능합니다. 행택의 종이 표시는 GRS가 아니라 FSC Recycled 또는 FSC Mix 공급망 관리를 따르며, 제지사에서 FSC 인보이스 확인서를 받아야 합니다. 봉투는 재생 LDPE 30~80%가 일반적이고 추적 규격은 EN 15343입니다. 재생 폴리에스터 리본과 테이프는 촉감이 버진에 가까워졌고, 실제 차이는 염색 로트 안정성에서 나타납니다.",
    )),

    ("ul", [
        d("中國市場：自我環境聲明按 GB/T 24021 執行，紡織品使用說明按 GB 5296.4；出口訂單與內銷訂單的標籤文字不要共用一版。",
          "China: self-declared environmental claims follow GB/T 24021 and textile instructions follow GB 5296.4. Do not let one label artwork serve both domestic and export orders.",
          "Chine : les allégations auto-déclarées suivent la GB/T 24021 et les instructions textiles la GB 5296.4. Ne faites pas servir un seul visuel à la fois au marché intérieur et à l'export.",
          "China: las alegaciones autodeclaradas siguen la GB/T 24021 y las instrucciones textiles la GB 5296.4. No use un solo arte para pedidos nacionales y de exportación.",
          "中国：自己環境宣言は GB/T 24021、繊維製品の取扱表示は GB 5296.4 に従います。内販と輸出で同じ版の下げ札を使い回さないでください。",
          "중국: 자기 환경 선언은 GB/T 24021, 섬유 제품 취급 표시는 GB 5296.4를 따릅니다. 내수와 수출 주문에 같은 판의 행택을 함께 쓰지 마십시오."),
        d("歐盟市場：包裝可回收性看 PPWR (EU) 2025/40；再生含量與可回收是兩件事，別讓一句話同時承擔兩種承諾。",
          "EU market: packaging recyclability is governed by PPWR (EU) 2025/40. Recycled content and recyclability are two different promises; do not let one sentence carry both.",
          "Marché de l'UE : la recyclabilité des emballages relève du PPWR (UE) 2025/40. En France, l'étiquetage environnemental reste encadré par le Code de la consommation et les mentions obligatoires doivent correspondre au dossier, avec le Triman sur les emballages. Contenu recyclé et recyclabilité sont deux promesses distinctes ; ne les faites pas porter par une seule phrase.",
          "Mercado de la UE: la reciclabilidad de envases se rige por el PPWR (UE) 2025/40. En España, la Ley 7/2022 de residuos exige que la información obligatoria del etiquetado corresponda al expediente del producto. Contenido reciclado y reciclabilidad son dos promesas distintas; no las cargue en una sola frase.",
          "EU 市場：包装のリサイクル適性は PPWR（EU）2025/40 が根拠です。再生材比率とリサイクル適性は別の約束で、一文に両方を背負わせないでください。",
          "EU 시장: 포장 재활용 적합성은 PPWR(EU) 2025/40이 근거입니다. 재생 함량과 재활용 적합성은 다른 약속이므로 한 문장에 둘을 함께 싣지 마십시오."),
        d("克重與尺寸要一起寫：g/m² 決定吊牌挺度，mm 決定穿孔與掛法，兩者都會影響這張吊牌能不能撐到消費者手上。",
          "Grammage and size belong in the same line: g/m² decides stiffness and mm decides the hole and the attachment, and both decide whether the tag survives to the consumer's hand.",
          "Grammage et format vont sur la même ligne : le g/m² décide de la tenue, le mm du perçage et de la fixation, et les deux décident si l'étiquette arrive intacte au consommateur.",
          "Gramaje y formato van en la misma línea: los g/m² deciden la rigidez, los mm el taladro y la sujeción, y ambos deciden si la etiqueta llega intacta al consumidor.",
          "坪量と寸法は同じ行に書きます。g/m² が腰の強さを、mm が穴と取付方法を決め、両方が消費者に届くまで保つかを左右します。",
          "평량과 치수는 같은 줄에 씁니다. g/m²는 강성을, mm는 구멍과 부착 방식을 결정하며 둘 다 소비자에게 온전히 도달하는지를 좌우합니다."),
    ]),

    ("h2", d("五、三種最常見的寫法錯誤",
             "5. Three Wording Failures That Get Noticed",
             "5. Trois formulations qui se font repérer",
             "5. Tres redacciones que se detectan",
             "5. 指摘されやすい 3 つの書き方",
             "5. 지적받기 쉬운 세 가지 표기")),

    ("ul", [
        d("<strong>寫「100% 再生」卻拿不出 TC。</strong>改成可驗證的寫法：made with X% recycled content（post-consumer PET），並在買家索取時 24 小時內給出 TC 影本。",
          "<strong>Claiming 100% recycled with no TC.</strong> Rewrite it as made with X% recycled content (post-consumer PET) and commit to sending the TC within 24 hours of a buyer request.",
          "<strong>Annoncer 100 % recyclé sans TC.</strong> Reformulez en made with X % recycled content (PET post-consommation) et engagez-vous à fournir le TC sous 24 heures.",
          "<strong>Anunciar 100 % reciclado sin TC.</strong> Reescríbalo como fabricado con X % de contenido reciclado (PET posconsumo) y comprométase a enviar el TC en 24 horas.",
          "<strong>TC がないのに 100% 再生と書く。</strong>made with X% recycled content（post-consumer PET）という検証可能な表現に変え、バイヤー請求から 24 時間以内に TC を出すと約束します。",
          "<strong>TC 없이 100% 재생이라고 쓰는 것.</strong> made with X% recycled content(post-consumer PET)처럼 검증 가능한 표현으로 바꾸고, 바이어 요청 시 24시간 내 TC 사본을 제공하겠다고 약속하십시오."),
        d("<strong>把「再生」當成「可回收」。</strong>再生含量講的是原料來源，PPWR 講的是用後能不能進回收流；一張 100% 再生紙吊牌配塑膠膠針，可回收性反而更差。",
          "<strong>Treating recycled as recyclable.</strong> Recycled content is about where the material came from; PPWR is about whether the item re-enters a recycling stream. A 100% recycled paper tag with a plastic barb is worse on the second count.",
          "<strong>Confondre recyclé et recyclable.</strong> Le contenu recyclé décrit l'origine de la matière ; le PPWR décrit la capacité à réintégrer une filière. Une étiquette 100 % papier recyclé avec attache plastique est moins bonne sur le second point.",
          "<strong>Confundir reciclado con reciclable.</strong> El contenido reciclado describe el origen del material; el PPWR describe si el artículo vuelve a un flujo de reciclaje. Una etiqueta de papel 100 % reciclado con pinza plástica empeora en lo segundo.",
          "<strong>再生とリサイクル可能の混同。</strong>再生材比率は原料の出所、PPWR は使用後に回収流へ戻せるかです。100% 再生紙の下げ札でもプラスチック留め具が付いていれば後者では不利になります。",
          "<strong>재생과 재활용 가능의 혼동.</strong> 재생 함량은 원료의 출처, PPWR은 사용 후 재활용 흐름으로 돌아갈 수 있는지입니다. 100% 재생지 행택도 플라스틱 고정구가 붙으면 후자에서 불리합니다."),
        d("<strong>換算成「幾個瓶子」。</strong>瓶子重量假設一旦被追問，整句就崩了；保留質量百分比，比保留故事安全。",
          "<strong>Converting the claim into bottle counts.</strong> The moment someone asks for the assumed bottle weight, the sentence collapses. Keep the mass percentage and drop the story.",
          "<strong>Convertir en nombre de bouteilles.</strong> Dès qu'on demande le poids moyen supposé, la phrase s'effondre. Gardez le pourcentage massique.",
          "<strong>Convertirlo en número de botellas.</strong> En cuanto alguien pregunta por el peso medio supuesto, la frase se cae. Conserve el porcentaje en masa.",
          "<strong>ペットボトル本数に換算する。</strong>想定重量を問われた時点で破綻します。質量比率を残し、物語は捨ててください。",
          "<strong>페트병 개수로 환산하는 것.</strong> 가정 중량을 묻는 순간 문장이 무너집니다. 질량 비율을 남기고 이야기는 버리십시오."),
    ]),

    ("callout", d(
        "一句話自檢：如果把這句聲明從吊牌上拿掉，你手上的文件會與它矛盾嗎？不會，就站得住；會，要修的是文件，不是吊牌。",
        "A one-sentence audit: if the claim were removed from the tag, would any document in your files contradict it? If not, it holds. If yes, fix the document, not the tag.",
        "Un test en une phrase : si l'allégation disparaissait de l'étiquette, un document de vos dossiers la contredirait-il ? Si non, elle tient. Si oui, corrigez le dossier, pas l'étiquette.",
        "Una prueba de una frase: si la alegación desapareciera de la etiqueta, ¿algún documento de su archivo la contradiría? Si no, se sostiene. Si sí, corrija el expediente, no la etiqueta.",
        "一文での自己点検です。この表示を下げ札から外したとき、手元の書類がそれを否定するなら、直すべきは下げ札ではなく書類です。否定しないなら、その表示はもちます。",
        "한 문장 자체 점검입니다. 이 표시를 행택에서 뺐을 때 보유 서류가 이를 부정한다면, 고칠 것은 행택이 아니라 서류입니다. 부정하지 않는다면 그 표시는 유지됩니다.",
    )),

    ("h2", d("六、成本、起訂量與交期",
             "6. Cost, MOQ and Lead Time",
             "6. Coûts, quantités minimales et délais",
             "6. Coste, pedido mínimo y plazo",
             "6. コスト・最小ロット・納期",
             "6. 비용, 최소 주문량, 리드타임")),

    ("p", d(
        "再生含量帶來的成本不是單一數字：rPET 紗線相對原生聚酯有溢價、TC 的申請與管理有行政成本、再生紙板的批次色差會拉高打樣次數。真正的變數是起訂量——認證紗線常以整箱起訂，一款 3,000 件的織嘜分攤下來的認證溢價，比 30,000 件高出數倍。",
        "The cost of a recycled claim is never one number: rPET yarn carries a premium over virgin polyester, TC applications add administrative cost, and dye-lot variation in recycled board drives extra proof rounds. The real variable is order quantity, because certified yarn is often sold by the full case, so the certification premium spread over 3,000 labels is several times what it is over 30,000.",
        "Le coût d'une allégation recyclée n'est jamais un chiffre unique : le fil rPET supporte une prime sur le vierge, les demandes de TC ajoutent des frais administratifs, et la variabilité des bains sur carton recyclé multiplie les épreuves. La vraie variable est la quantité, car le fil certifié se vend souvent au carton complet : la prime répartie sur 3 000 étiquettes est plusieurs fois celle répartie sur 30 000.",
        "El coste de una alegación reciclada nunca es una sola cifra: el hilo rPET tiene prima sobre el virgen, las solicitudes de TC añaden coste administrativo y la variación de baño en cartón reciclado multiplica las pruebas. La variable real es la cantidad, porque el hilo certificado suele venderse por caja completa: la prima repartida entre 3.000 etiquetas es varias veces la de 30.000.",
        "再生材のコストは単一の数字になりません。rPET 糸はバージンに対する割増があり、TC の申請には事務コストがかかり、再生紙の染色・抄紙ロット差は校正回数を増やします。本当の変数は数量です。認証糸はケース単位で販売されることが多く、3,000 枚に配賦する認証割増は 30,000 枚の数倍になります。",
        "재생 표시의 비용은 하나의 숫자가 아닙니다. rPET사는 버진 대비 할증이 있고, TC 신청에는 행정 비용이 들며, 재생 판지의 로트 편차는 교정 횟수를 늘립니다. 실제 변수는 수량입니다. 인증사는 박스 단위로 판매되는 경우가 많아 3,000장에 배분되는 인증 할증은 30,000장의 몇 배가 됩니다.",
    )),

    ("table", {
        "head": [
            d("項目", "Item", "Poste", "Concepto", "項目", "항목"),
            d("常見區間", "Typical range", "Plage courante", "Rango habitual", "一般的な範囲", "일반 범위"),
        ],
        "rows": [
            [d("rPET 紗線溢價", "rPET yarn premium", "Prime du fil rPET", "Prima del hilo rPET", "rPET 糸の割増", "rPET사 할증"),
             d("相對原生聚酯 +10–30%", "+10–30% over virgin polyester", "+10 à 30 % sur le vierge", "+10 a 30 % sobre el virgen", "バージン比 +10〜30%", "버진 대비 +10~30%")],
            [d("TC 行政成本", "TC administration", "Frais de TC", "Coste de TC", "TC 事務コスト", "TC 행정 비용"),
             d("每批固定費用，與貨值無關", "A fixed fee per shipment, unrelated to value", "Forfait par expédition, indépendant de la valeur", "Tarifa fija por envío, ajena al valor", "出荷ごとの固定費で、貨物価値と無関係", "선적당 고정 비용, 화물 가액과 무관")],
            [d("起訂量", "MOQ", "Quantité minimale", "Pedido mínimo", "最小ロット", "최소 주문량"),
             d("每款 3,000–5,000 件（織嘜）", "3,000–5,000 per design for woven labels", "3 000 à 5 000 par modèle (labels tissés)", "3.000–5.000 por modelo (etiquetas tejidas)", "品番ごとに 3,000〜5,000 枚（織りラベル）", "품번당 3,000~5,000장(직조 라벨)")],
            [d("交期增量", "Lead time add-on", "Délai supplémentaire", "Plazo adicional", "納期の追加", "추가 리드타임"),
             d("認證紗線備料 +5–10 個工作日", "+5–10 working days to source certified yarn", "+5 à 10 jours ouvrés pour approvisionner le fil certifié", "+5 a 10 días hábiles para conseguir el hilo certificado", "認証糸の手配に +5〜10 営業日", "인증사 조달에 +5~10영업일")],
        ]}),
]

RELATED = [
    {"slug": "garment-trims-certifications.html",
     "zh": "輔料認證清單與適用範圍", "en": "Trim certifications explained", "fr": "Les certifications d'accessoires",
     "es": "Certificaciones de accesorios", "ja": "副資材の認証一覧", "ko": "부자재 인증 정리"},
    {"slug": "recycled-polyester-trims-guide.html",
     "zh": "再生聚酯輔料：rPET 的實際性能", "en": "Recycled polyester trims", "fr": "Accessoires en polyester recyclé",
     "es": "Accesorios de poliéster reciclado", "ja": "再生ポリエステル副資材", "ko": "재생 폴리에스터 부자재"},
    {"slug": "eu-green-claims-apparel-labels.html",
     "zh": "歐盟綠色聲稱指令與標籤用語", "en": "EU green claims and label wording", "fr": "Allégations vertes et mentions d'étiquette",
     "es": "Alegaciones verdes y etiquetas", "ja": "EU グリーンクレームと表示", "ko": "EU 그린클레임과 라벨 표기"},
    {"slug": "fsc-certified-hang-tags.html",
     "zh": "FSC 認證吊牌怎麼買", "en": "FSC certified hang tags", "fr": "Étiquettes certifiées FSC",
     "es": "Etiquetas certificadas FSC", "ja": "FSC 認証の下げ札", "ko": "FSC 인증 행택"},
]

CTA_P = d("需要把再生含量寫成買家查得下去的版本？我們可以按你的輔料清單，逐項標出該走 GRS、RCS 還是 FSC，並列出手上該持有的文件。",
          "Need the claim written so a buyer can actually verify it? We will mark each trim on your list as GRS, RCS or FSC territory and tell you which documents you should be holding.",
          "Besoin d'une allégation que l'acheteur peut réellement vérifier ? Nous indiquons pour chaque accessoire s'il relève du GRS, du RCS ou du FSC, et les documents à détenir.",
          "¿Necesita que la alegación resista una verificación? Marcamos cada accesorio de su lista como GRS, RCS o FSC y le decimos qué documentos debe tener.",
          "バイヤーが実際に検証できる表示にしたい場合はご相談ください。副資材ごとに GRS・RCS・FSC のどれに当たるかと、保有すべき書類を整理します。",
          "바이어가 실제로 검증할 수 있는 표시가 필요하십니까? 부자재별로 GRS·RCS·FSC 중 어디에 해당하는지와 보유해야 할 서류를 정리해 드립니다.")

CTA_BTN = d("索取合規清單", "Request the compliance list", "Demander la liste de conformité",
            "Solicitar la lista de conformidad", "適合書類リストを依頼", "적합성 서류 목록 요청")
