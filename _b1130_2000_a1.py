# -*- coding: utf-8 -*-
"""2026-11-30 20:00 每日 FAQ 第 1 篇：CBAM × 金屬輔料（法規合規類）"""
import importlib.util
import sys

spec = importlib.util.spec_from_file_location("blib", "_b1130_lib.py")
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)

M = {
    "zh": "泰閣包裝 · 更新於 2026年11月30日", "en": "By TAGE Packaging · Updated November 30, 2026",
    "fr": "Par TAGE Packaging · Mis à jour le 30 novembre 2026",
    "es": "Por TAGE Packaging · Actualizado el 30 de noviembre de 2026",
    "ja": "泰閣包装 · 2026年11月30日更新", "ko": "TAGE 패키징 · 2026년 11월 30일 업데이트",
}

T1 = {
    "zh": "CBAM 與金屬輔料：鋼製鈕扣、鉚釘與氣眼的碳數據怎麼給",
    "en": "CBAM Carbon Data for Metal Trims: Custom Snaps and Rivets | TAGE",
    "fr": "Données carbone CBAM pour accessoires métalliques : boutons et rivets | TAGE",
    "es": "Datos de carbono CBAM para complementos metálicos: botones y remaches | TAGE",
    "ja": "CBAMと金属副資材：スナップ・リベットの炭素データ提出ガイド｜TAGE",
    "ko": "CBAM와 금속 부자재: 스냅·리벳 탄소 데이터 제출 가이드｜TAGE",
}

D1 = {
    "zh": "哪些金屬輔料落在 CBAM 附件一、鈕扣與鉚釘廠能拿出什麼嵌入式排放文件、哪些只能往上游要，以及同一顆鈕扣還要過的鎳釋放與標籤義務。",
    "en": "Which metal trims fall inside CBAM Annex I, what embedded-emissions data a snap and rivet supplier can document for EU orders, and what it must pass upstream.",
    "fr": "Quels accessoires métalliques entrent dans l'annexe I du CBAM, quelles données d'émissions un fabricant de boutons peut documenter, et ce qu'il ne peut que transmettre.",
    "es": "Qué complementos metálicos entran en el anexo I del CBAM, qué datos de emisiones puede documentar un fabricante de botones y qué solo puede transmitir.",
    "ja": "CBAM 附属書 I に入る金属副資材はどれか、スナップ・リベット工場が示せる排出量データと、上流にしかないデータの線引きを整理します。",
    "ko": "CBAM 부속서 I에 포함되는 금속 부자재, 스냅·리벳 공장이 제시할 수 있는 배출량 데이터와 상류에만 있는 데이터의 경계를 정리합니다.",
}

CAT1 = {"zh": "環保法規與合規", "en": "Regulation & Compliance", "fr": "Réglementation et conformité",
        "es": "Normativa y cumplimiento", "ja": "環境規制とコンプライアンス", "ko": "환경 규제와 컴플라이언스"}

H1_1 = {
    "zh": "CBAM 下的金屬輔料排放：一家鈕扣供應商到底能提供什麼文件",
    "en": "Metal Trim Emissions Under CBAM: What a Snap Button Supplier Can Document",
    "fr": "Émissions des accessoires métalliques : ce qu'un fabricant de boutons peut documenter",
    "es": "Emisiones de los complementos metálicos: qué puede documentar un proveedor de botones",
    "ja": "CBAM 下の金属副資材排出量：スナップ工場が出せる書類は何か",
    "ko": "CBAM 금속 부자재 배출량: 스냅 공장이 제출할 수 있는 서류",
}

BODY1 = [
    ("p", {
        "zh": "2026 年，碳數據不再是品牌總部的加分項。採購歐盟訂單的買家在下季訂單前就會問：每公斤鋼材的嵌入式排放是多少。原因很簡單——歐盟碳邊境調節機制（CBAM）在 2026 年 1 月 1 日進入正式期。一顆鈕扣很小，但它同時是鋼鐵製品，文件就從這裡開始。",
        "en": "In 2026 the carbon question stopped being a brand-level nice-to-have. Buyers placing EU orders now ask for embedded emissions per kilogram of steel before the seasonal order is confirmed, and the reason is simple: the EU carbon border adjustment mechanism (CBAM) entered its definitive phase on 1 January 2026. A snap button is small, but it is also iron and steel, and that is where the paperwork starts.",
        "fr": "En 2026, la question carbone n'est plus un bonus de siège social. Les acheteurs qui passent commande pour l'UE demandent désormais les émissions intrinsèques par kilogramme d'acier avant de confirmer la saison, et la raison est simple : le mécanisme d'ajustement carbone aux frontières (CBAM) est entré dans sa phase définitive le 1er janvier 2026. Un bouton pression est petit, mais il est aussi en acier, et c'est là que le dossier commence.",
        "es": "En 2026 la pregunta por el carbono dejó de ser un extra de la central. Los compradores que hacen pedidos para la UE ya piden las emisiones incorporadas por kilogramo de acero antes de confirmar la temporada, y la razón es simple: el mecanismo de ajuste en frontera por carbono (CBAM) entró en su fase definitiva el 1 de enero de 2026. Un botón de presión es pequeño, pero también es acero, y ahí empieza el expediente.",
        "ja": "2026 年、炭素データは本社向けの加点要素ではなくなりました。EU 向けの発注では、シーズン確定前に鋼材 1 キロ当たりの内部排出量を求められます。理由は単純で、EU 炭素国境調整メカニズム（CBAM）が 2026 年 1 月 1 日に本格施行に入ったからです。スナップは小さい部品ですが鉄鋼製品でもあり、書類仕事はそこから始まります。",
        "ko": "2026년, 탄소 데이터는 본사용 가산점이 아닙니다. EU 발주를 진행하는 바이어는 시즌 오더 확정 전에 철강 1킬로그램당 내재 배출량을 요구합니다. 이유는 단순합니다. EU 탄소국경조정제도(CBAM)가 2026년 1월 1일 본격 시행에 들어갔기 때문입니다. 스냅 단추는 작지만 철강 제품이기도 하며, 서류 작업은 그 지점에서 시작됩니다.",
    }),
    ("h2", {
        "zh": "一、CBAM 管什麼，為什麼一顆金屬鈕扣會被問到",
        "en": "1. What CBAM covers, and why a metal button gets asked about",
        "fr": "1. Ce que couvre le CBAM, et pourquoi un bouton métallique est concerné",
        "es": "1. Qué cubre el CBAM y por qué preguntan por un botón metálico",
        "ja": "1. CBAM の対象範囲と、金属ボタンが質問される理由",
        "ko": "1. CBAM의 적용 범위와 금속 단추가 질문받는 이유",
    }),
    ("p", {
        "zh": "CBAM（歐盟條例 (EU) 2023/956）對一份固定清單內的進口貨物課徵碳價，清單按 CN 海關碼界定，不按產品名稱：水泥、電力、肥料、氫、鋁，以及鋼鐵。過渡期（2023 年 10 月 1 日至 2025 年 12 月 31 日）只要求申報；2026 年 1 月 1 日起，進口商必須以授權申報人身份購買並繳交 CBAM 憑證。申報責任在歐盟進口商身上，但排放數據只能從供應鏈來——而這條鏈的末端，是一家輔料廠。",
        "en": "CBAM (Regulation (EU) 2023/956) puts a carbon price on a fixed list of goods imported into the EU, defined by CN code rather than product name: cement, electricity, fertilisers, hydrogen, aluminium, and iron and steel. During the transitional period (1 October 2023 to 31 December 2025) importers only reported. From 1 January 2026 an authorised declarant must buy and surrender CBAM certificates. The declaration duty sits with the EU importer, but the emissions data can only come from the supply chain, and that chain ends at a trim factory.",
        "fr": "Le CBAM (règlement (UE) 2023/956) applique un prix du carbone à une liste fermée de marchandises importées dans l'UE, définie par code NC et non par nom de produit : ciment, électricité, engrais, hydrogène, aluminium, fer et acier. Pendant la période transitoire (1er octobre 2023 – 31 décembre 2025), il suffisait de déclarer. Depuis le 1er janvier 2026, un déclarant autorisé doit acheter et restituer des certificats CBAM. L'obligation déclarative pèse sur l'importateur européen, mais les données d'émissions ne peuvent venir que de la chaîne d'approvisionnement — et cette chaîne se termine dans une usine d'accessoires.",
        "es": "El CBAM (Reglamento (UE) 2023/956) aplica un precio al carbono a una lista cerrada de mercancías importadas en la UE, definida por código NC y no por nombre de producto: cemento, electricidad, fertilizantes, hidrógeno, aluminio y hierro y acero. En el periodo transitorio (1 de octubre de 2023 a 31 de diciembre de 2025) solo se declaraba. Desde el 1 de enero de 2026, un declarante autorizado debe comprar y entregar certificados CBAM. La obligación recae en el importador europeo, pero los datos de emisiones solo pueden venir de la cadena de suministro, y esa cadena termina en una fábrica de complementos.",
        "ja": "CBAM（EU 規則 2023/956）は、製品名ではなく CN コードで定義された対象品目に炭素価格を課します。セメント、電力、肥料、水素、アルミニウム、そして鉄鋼です。移行期間（2023 年 10 月 1 日〜2025 年 12 月 31 日）は報告のみでしたが、2026 年 1 月 1 日以降は認定申告者が CBAM 証明書を購入・償却します。申告義務は EU の輸入者にありますが、排出量データはサプライチェーンからしか出てきません。その末端が副資材工場です。",
        "ko": "CBAM(EU 규정 2023/956)은 제품명이 아니라 CN 코드로 정의된 품목에 탄소 가격을 부과합니다. 시멘트, 전력, 비료, 수소, 알루미늄, 철강입니다. 전환기간(2023년 10월 1일~2025년 12월 31일)에는 보고만 했지만, 2026년 1월 1일부터는 인증 신고인이 CBAM 인증서를 구매해 제출해야 합니다. 신고 의무는 EU 수입자에게 있으나 배출량 데이터는 공급망에서만 나올 수 있고, 그 끝에는 부자재 공장이 있습니다.",
    }),
    ("h2", {
        "zh": "二、先看材質與 CN 碼：什麼真的落在附件一",
        "en": "2. Material and CN code first: what really falls inside Annex I",
        "fr": "2. Matériau et code NC d'abord : ce qui entre réellement dans l'annexe I",
        "es": "2. Primero material y código NC: qué entra realmente en el anexo I",
        "ja": "2. まず材質と CN コード：附属書 I に入るのはどこまでか",
        "ko": "2. 먼저 재질과 CN 코드: 부속서 I에 실제로 들어가는 범위",
    }),
    ("p", {
        "zh": "一件輔料只有在金屬部分被歸入鋼鐵章節時才落入名單。鋼製鉚釘與螺絲多歸 CN 7318，沖壓鋼片與鋼製飾片多歸 CN 7326，兩者都在附件一；鋁製吊牌或銘牌落在 CN 7601 至 7609，也在名單內。反之，銅合金或鋅合金的鈕扣、氣眼、拉頭若按 CN 8308（賤金屬雜項製品）申報，就不在名單裡——客戶還是會問碳數據，但沒有憑證要繳。最終歸類以報關行核定為準，別用供應商口頭說法當依據。",
        "en": "A trim only falls in scope when the metal part is classified in the iron and steel chapters. Steel rivets and screws usually sit in CN 7318; stamped steel plates and decorative steel parts in CN 7326 — both are in Annex I. Aluminium hang tags or nameplates sit in CN 7601 to 7609, also in scope. Conversely, brass or zinc-alloy buttons, eyelets and zipper sliders cleared under CN 8308 (miscellaneous articles of base metal) are outside the list: the customer will still ask for carbon data, but there is no certificate to surrender. Final classification is the customs broker's call, not a supplier's verbal opinion.",
        "fr": "Un accessoire n'entre dans le champ que si la partie métallique relève des chapitres consacrés au fer et à l'acier. Les rivets et vis en acier relèvent le plus souvent du code NC 7318 ; les pièces embouties et décoratives en acier du code NC 7326 — les deux figurent à l'annexe I. Les étiquettes ou plaques en aluminium relèvent des codes NC 7601 à 7609, également visés. À l'inverse, les boutons, œillets et curseurs en laiton ou en alliage de zinc déclarés sous le code NC 8308 (ouvrages divers en métaux communs) sont hors liste : le client demandera quand même des données, mais il n'y aura pas de certificat à restituer. Le classement final appartient au commissionnaire en douane, pas à l'avis verbal d'un fournisseur.",
        "es": "Un complemento solo entra en el ámbito si la parte metálica se clasifica en los capítulos del hierro y el acero. Los remaches y tornillos de acero suelen ir al código NC 7318; las piezas estampadas y decorativas de acero al código NC 7326, y ambos figuran en el anexo I. Las etiquetas o placas de aluminio van de los códigos NC 7601 a 7609, también incluidos. En cambio, los botones, ojetes y tiradores de latón o aleación de zinc declarados bajo el código NC 8308 (manufacturas diversas de metal común) quedan fuera: el cliente pedirá datos igualmente, pero no habrá certificado que entregar. La clasificación final corresponde al agente de aduanas, no a la opinión verbal de un proveedor.",
        "ja": "副資材は、金属部分が鉄鋼の章に分類される場合に限り対象になります。鋼製リベットやねじは CN 7318、打ち抜き鋼板や鋼製飾りは CN 7326 が多く、いずれも附属書 I に含まれます。アルミ製の下げ札や銘板は CN 7601〜7609 で、これも対象です。一方、黄銅や亜鉛合金のボタン・ハトメ・スライダーを CN 8308（卑金属のその他の製品）で申告する場合は対象外です。顧客はデータを求めますが、償却する証明書はありません。最終的な分類は通関業者の判断であり、サプライヤーの口頭説明を根拠にしないでください。",
        "ko": "부자재는 금속 부분이 철강 장에 분류될 때만 적용 대상이 됩니다. 강제 리벳과 나사는 CN 7318, 프레스 강판과 장식용 강 부품은 CN 7326이 많고 둘 다 부속서 I에 포함됩니다. 알루미늄 행택이나 명판은 CN 7601~7609로 역시 대상입니다. 반대로 황동·아연 합금 단추, 아일렛, 슬라이더를 CN 8308(비금속 기타 제품)로 신고하면 대상이 아닙니다. 고객은 데이터를 요구하겠지만 제출할 인증서는 없습니다. 최종 분류는 관세사의 판단이며, 공급사의 구두 설명을 근거로 삼지 마십시오.",
    }),
    ("table", (
        [
            {"zh": "部件", "en": "Part", "fr": "Pièce", "es": "Pieza", "ja": "部品", "ko": "부품"},
            {"zh": "常見材質與 CN 碼", "en": "Typical material and CN code", "fr": "Matériau et code NC usuels",
             "es": "Material y código NC habituales", "ja": "代表的な材質と CN コード", "ko": "일반적 재질과 CN 코드"},
            {"zh": "是否在 CBAM 附件一", "en": "Inside CBAM Annex I?", "fr": "Dans l'annexe I du CBAM ?",
             "es": "¿En el anexo I del CBAM?", "ja": "CBAM 附属書 I の対象か", "ko": "CBAM 부속서 I 대상 여부"},
        ],
        [
            [
                {"zh": "鋼製鉚釘、螺絲", "en": "Steel rivets and screws", "fr": "Rivets et vis en acier",
                 "es": "Remaches y tornillos de acero", "ja": "鋼製リベット・ねじ", "ko": "강제 리벳·나사"},
                {"zh": "碳鋼、鍍鎳，CN 7318", "en": "carbon steel, nickel plated, CN 7318", "fr": "acier au carbone, nickelé, NC 7318",
                 "es": "acero al carbono, niquelado, NC 7318", "ja": "炭素鋼・ニッケルめっき、CN 7318", "ko": "탄소강·니켈 도금, CN 7318"},
                {"zh": "在名單內", "en": "in scope", "fr": "dans le champ", "es": "incluido", "ja": "対象", "ko": "대상"},
            ],
            [
                {"zh": "沖壓鋼片、鋼製飾片", "en": "Stamped steel plates and ornaments", "fr": "Plaques et ornements emboutis en acier",
                 "es": "Placas y adornos estampados de acero", "ja": "打ち抜き鋼板・鋼製飾り", "ko": "프레스 강판·장식 부품"},
                {"zh": "碳鋼，CN 7326", "en": "carbon steel, CN 7326", "fr": "acier au carbone, NC 7326",
                 "es": "acero al carbono, NC 7326", "ja": "炭素鋼、CN 7326", "ko": "탄소강, CN 7326"},
                {"zh": "在名單內", "en": "in scope", "fr": "dans le champ", "es": "incluido", "ja": "対象", "ko": "대상"},
            ],
            [
                {"zh": "鋁製吊牌、銘牌", "en": "Aluminium hang tags and nameplates", "fr": "Étiquettes et plaques en aluminium",
                 "es": "Etiquetas y placas de aluminio", "ja": "アルミ製下げ札・銘板", "ko": "알루미늄 행택·명판"},
                {"zh": "鋁，CN 7601–7609", "en": "aluminium, CN 7601–7609", "fr": "aluminium, NC 7601–7609",
                 "es": "aluminio, NC 7601–7609", "ja": "アルミ、CN 7601–7609", "ko": "알루미늄, CN 7601–7609"},
                {"zh": "在名單內", "en": "in scope", "fr": "dans le champ", "es": "incluido", "ja": "対象", "ko": "대상"},
            ],
            [
                {"zh": "銅／鋅合金鈕扣、氣眼", "en": "Brass or zinc-alloy buttons and eyelets", "fr": "Boutons et œillets en laiton ou alliage de zinc",
                 "es": "Botones y ojetes de latón o aleación de zinc", "ja": "黄銅・亜鉛合金のボタン・ハトメ", "ko": "황동·아연 합금 단추·아일렛"},
                {"zh": "CN 8308（以報關核定為準）", "en": "CN 8308 (subject to customs ruling)", "fr": "NC 8308 (selon classement douanier)",
                 "es": "NC 8308 (según clasificación aduanera)", "ja": "CN 8308（通関判定による）", "ko": "CN 8308(통관 판정 기준)"},
                {"zh": "不在名單內", "en": "out of scope", "fr": "hors champ", "es": "fuera del ámbito", "ja": "対象外", "ko": "대상 아님"},
            ],
        ],
    )),
    ("h2", {
        "zh": "三、嵌入式排放：實際值、默認值，還有誰來查驗",
        "en": "3. Embedded emissions: actual values, default values, and who verifies",
        "fr": "3. Émissions intrinsèques : valeurs réelles, valeurs par défaut et vérification",
        "es": "3. Emisiones incorporadas: valores reales, valores por defecto y quién verifica",
        "ja": "3. 内部排出量：実測値・デフォルト値・検証の主体",
        "ko": "3. 내재 배출량: 실제값, 기본값, 검증 주체",
    }),
    ("p", {
        "zh": "算法本質上是「重量乘排放係數」：每噸貨物的直接排放，鋼與鋁以直接排放為主，用電的間接排放在過渡期仍要申報。實際值需要工廠級數據——每噸產品的燃料與電力消耗，加上生鐵、鋼坯這類前驅材料的排放。拿不到經查驗的實際值，就適用歐委會公佈的默認值，而默認值刻意偏高。過渡期的申報格式由實施條例 (EU) 2023/1773 規定，它的欄位清單至今仍是最好的實務核對表。",
        "en": "The calculation is weight multiplied by an emissions factor: direct emissions per tonne of goods, with steel and aluminium assessed mainly on direct emissions, while indirect electricity emissions still had to be reported in the transitional period. Actual values need plant-level data — fuel and electricity per tonne, plus the emissions of precursors such as pig iron or billet. Without verified actual values, the Commission's default values apply, and they are deliberately conservative. The transitional reporting format was set by Implementing Regulation (EU) 2023/1773, and its field list is still the best practical checklist.",
        "fr": "Le calcul revient à multiplier un poids par un facteur d'émission : les émissions directes par tonne, l'acier et l'aluminium étant évalués principalement sur les émissions directes, les émissions indirectes liées à l'électricité restant à déclarer pendant la période transitoire. Les valeurs réelles exigent des données d'usine — combustible et électricité par tonne, plus les émissions des précurseurs comme la fonte brute ou la brame. Sans valeurs réelles vérifiées, les valeurs par défaut de la Commission s'appliquent, et elles sont volontairement majorées. Le format de déclaration transitoire était fixé par le règlement d'exécution (UE) 2023/1773, et sa liste de champs reste la meilleure check-list pratique.",
        "es": "El cálculo es peso por factor de emisión: emisiones directas por tonelada, con el acero y el aluminio evaluados sobre todo por emisiones directas, mientras que las indirectas de electricidad seguían declarándose en el periodo transitorio. Los valores reales exigen datos de planta: combustible y electricidad por tonelada, más las emisiones de precursores como el arrabio o el desbaste. Sin valores reales verificados se aplican los valores por defecto de la Comisión, deliberadamente conservadores. El formato transitorio lo fijó el Reglamento de Ejecución (UE) 2023/1773 y su lista de campos sigue siendo la mejor lista de comprobación.",
        "ja": "計算は「重量 × 排出係数」です。鋼とアルミは直接排出を中心に評価し、電力由来の間接排出も移行期間は報告対象でした。実測値には工場単位のデータ、すなわち 1 トン当たりの燃料と電力、さらに銑鉄やビレットなど前駆材の排出量が必要です。検証済みの実測値がなければ欧州委員会のデフォルト値が適用され、これは意図的に高めに設定されています。移行期間の報告様式は実施規則 (EU) 2023/1773 で定められ、その項目一覧は今も実務的なチェックリストとして使えます。",
        "ko": "계산은 중량에 배출계수를 곱하는 구조입니다. 철강과 알루미늄은 직접 배출을 중심으로 평가하며, 전력에서 발생하는 간접 배출도 전환기간에는 보고 대상이었습니다. 실제값은 공장 단위 데이터, 즉 톤당 연료와 전력, 그리고 선철·빌릿 같은 전구체의 배출량이 필요합니다. 검증된 실제값이 없으면 EU 집행위의 기본값이 적용되며, 이 값은 의도적으로 높게 설정되어 있습니다. 전환기간 보고 형식은 시행규정 (EU) 2023/1773이 정했고, 그 항목 목록은 지금도 실무 점검표로 유용합니다.",
    }),
    ("p", {
        "zh": "量級參考：高爐路線每噸粗鋼約 2 噸二氧化碳當量，電爐路線可以低於 1 噸——同一張訂單裡，兩個供應商能差一倍以上。這也是為什麼「用哪家鋼廠」比「用哪顆鈕扣」更決定碳數字。談規格時先問鋼廠，再問電鍍廠，最後才輪到輔料廠。",
        "en": "Order of magnitude: a blast-furnace route sits near 2 tCO2e per tonne of crude steel, while an electric-arc route can fall below 1 tCO2e — two suppliers on one purchase order can differ by more than a factor of two. That is why the mill matters more than the button. Ask the mill first, then the plater, and only then the trim factory.",
        "fr": "Ordre de grandeur : la filière haut fourneau se situe autour de 2 tCO2e par tonne d'acier brut, la filière électrique peut descendre sous 1 tCO2e — deux fournisseurs sur une même commande peuvent différer de plus du double. C'est pourquoi l'aciérie compte plus que le bouton. Interrogez d'abord l'aciérie, puis le galvanoplaste, et seulement ensuite l'usine d'accessoires.",
        "es": "Orden de magnitud: la ruta de alto horno ronda las 2 tCO2e por tonelada de acero bruto y la ruta de horno de arco eléctrico puede bajar de 1 tCO2e; dos proveedores de un mismo pedido pueden diferir en más del doble. Por eso la acería importa más que el botón. Pregunte primero a la acería, después al galvanizador y solo al final a la fábrica de complementos.",
        "ja": "目安として、高炉ルートは粗鋼 1 トン当たり約 2 tCO2e、電炉ルートは 1 tCO2e を下回ることもあり、同じ発注書の中で 2 倍以上の差が出ます。だからこそボタンより鋼材メーカーが重要です。まず鋼材メーカー、次にめっき工場、最後に副資材工場の順に確認してください。",
        "ko": "대략적인 기준으로 고로 공정은 조강 1톤당 약 2 tCO2e, 전기로 공정은 1 tCO2e 아래로 내려갈 수 있어 같은 발주서 안에서 두 배 이상 차이가 납니다. 그래서 단추보다 제강소가 더 중요합니다. 제강소에 먼저 묻고, 그다음 도금 공장, 마지막으로 부자재 공장에 물으십시오.",
    }),
    ("h2", {
        "zh": "四、輔料廠能給什麼、給不了什麼",
        "en": "4. What a trim factory can hand over, and what it cannot",
        "fr": "4. Ce qu'une usine d'accessoires peut remettre, et ce qu'elle ne peut pas",
        "es": "4. Qué puede entregar una fábrica de complementos y qué no",
        "ja": "4. 副資材工場が出せるもの、出せないもの",
        "ko": "4. 부자재 공장이 줄 수 있는 것과 없는 것",
    }),
    ("ul", [
        {"zh": "部件實測重量（kg/千件）：這是排放計算的分母，輔料廠一定給得出來，而且要按單一部件給，不要給整包淨重。",
         "en": "Measured weight per part in kg per 1,000 pieces: this is the denominator of the calculation, and any trim factory can supply it — per part, not as a bag net weight.",
         "fr": "Poids mesuré par pièce en kg pour 1 000 pièces : c'est le dénominateur du calcul, et toute usine peut le fournir — par pièce, et non comme un poids net de sachet.",
         "es": "Peso medido por pieza en kg por 1.000 unidades: es el denominador del cálculo y cualquier fábrica puede darlo, por pieza y no como peso neto de bolsa.",
         "ja": "部品ごとの実測重量（kg/1,000 個）。計算の分母であり、副資材工場なら必ず出せます。袋の正味重量ではなく部品単位で。",
         "ko": "부품별 실측 중량(kg/1,000개). 계산의 분모이며 부자재 공장이면 반드시 제시할 수 있습니다. 포장 봉지 순중량이 아니라 부품 단위로 받으십시오."},
        {"zh": "材質與製程證明：鋼種牌號、鍍層厚度（µm）、鋼廠的 mill test certificate，可追溯到爐批。",
         "en": "Material and process evidence: steel grade, coating thickness in µm, and the mill's test certificate, traceable to a heat number.",
         "fr": "Preuves de matière et de process : nuance d'acier, épaisseur de revêtement en µm et certificat de l'aciérie, traçable jusqu'au numéro de coulée.",
         "es": "Pruebas de material y proceso: grado de acero, espesor de recubrimiento en µm y certificado de la acería, trazable al número de colada.",
         "ja": "材質・工程の証拠：鋼種、めっき厚（µm）、鋼材メーカーのミルテスト証明書（ヒート番号まで追跡可能）。",
         "ko": "재질·공정 증빙: 강종, 도금 두께(µm), 제강소 밀 테스트 성적서(히트 번호까지 추적 가능)."},
        {"zh": "上游碳數據：只有鋼廠或沖壓廠提供時才有。多數輔料廠是「轉交」，不是「產生」——這句話寫進報價單會讓後面的溝通順很多。",
         "en": "Upstream carbon data: it exists only if the mill or the stamper provides it. Most trim factories pass it through rather than produce it — saying so in the quotation saves a lot of later argument.",
         "fr": "Données carbone amont : elles n'existent que si l'aciérie ou l'emboutisseur les fournissent. La plupart des usines les transmettent plutôt qu'elles ne les produisent — l'écrire dans le devis évite bien des discussions.",
         "es": "Datos de carbono del proveedor anterior: solo existen si la acería o el estampador los facilitan. La mayoría de las fábricas los transmiten, no los generan; decirlo en la cotización ahorra muchas discusiones.",
         "ja": "上流の炭素データ：鋼材メーカーやプレス工場が提供する場合にのみ存在します。多くの副資材工場は「生成」ではなく「転送」です。見積に明記しておくと後の協議が減ります。",
         "ko": "상류 탄소 데이터: 제강소나 프레스 공장이 제공할 때만 존재합니다. 대부분의 부자재 공장은 데이터를 생산하는 것이 아니라 전달합니다. 이를 견적서에 명시하면 뒤의 논쟁이 줄어듭니다."},
        {"zh": "給不了的：經查驗的嵌入式排放值與 CBAM 憑證。若有人說能代辦憑證，先問他的查驗機構是誰、認可編號是什麼。",
         "en": "What it cannot provide: verified embedded-emissions values and CBAM certificates. If a supplier offers to arrange certificates, ask which verifier and which accreditation number.",
         "fr": "Ce qu'elle ne peut pas fournir : des valeurs vérifiées d'émissions intrinsèques et des certificats CBAM. Si un fournisseur propose de les obtenir, demandez quel vérificateur et quel numéro d'accréditation.",
         "es": "Lo que no puede dar: valores verificados de emisiones incorporadas ni certificados CBAM. Si alguien ofrece gestionarlos, pregunte qué verificador y con qué número de acreditación.",
         "ja": "出せないもの：検証済みの内部排出量と CBAM 証明書です。証明書を代行できると言う相手には、検証機関の名称と認定番号を確認してください。",
         "ko": "줄 수 없는 것: 검증된 내재 배출량과 CBAM 인증서입니다. 인증서를 대행할 수 있다고 하면 검증기관과 인정 번호를 먼저 확인하십시오."},
    ]),
    ("callout", {
        "zh": "2025 年歐盟提出把最低豁免門檻提高到每進口商每年 50 噸的簡化方案。確切適用方式與生效日請以最新法規文本核對；即使真的豁免，品牌客戶的問卷也不會跟著豁免。",
        "en": "In 2025 the Commission proposed a simplification raising the de minimis threshold to 50 tonnes per importer per year. Check the final form and application date against the current legal text; even if it applies, a brand's questionnaire will not be exempt.",
        "fr": "En 2025, la Commission a proposé une simplification relevant le seuil de minimis à 50 tonnes par importateur et par an. Vérifiez la forme finale et la date d'application dans le texte en vigueur ; même si elle s'applique, le questionnaire d'une marque ne sera pas exempté.",
        "es": "En 2025 la Comisión propuso una simplificación que eleva el umbral mínimo a 50 toneladas por importador y año. Compruebe la forma final y la fecha de aplicación en el texto vigente; aunque se aplique, el cuestionario de una marca no quedará exento.",
        "ja": "2025 年、欧州委員会は輸入者 1 社あたり年 50 トンまで適用除外を広げる簡素化案を示しました。最終的な形と適用開始日は最新の法規テキストで確認してください。適用除外になっても、ブランドの質問票が免除されるわけではありません。",
        "ko": "2025년 EU 집행위는 수입자당 연 50톤까지 최소 적용 기준을 높이는 간소화안을 제안했습니다. 최종 형태와 적용일은 최신 법규 문본으로 확인하십시오. 적용 제외가 되더라도 브랜드의 설문은 면제되지 않습니다.",
    }),
    ("h2", {
        "zh": "五、同一顆鈕扣還要過的：鎳釋放與標籤義務",
        "en": "5. The same button still owes: nickel release and labelling duties",
        "fr": "5. Le même bouton doit aussi : libération de nickel et obligations d'étiquetage",
        "es": "5. El mismo botón debe además: liberación de níquel y obligaciones de etiquetado",
        "ja": "5. 同じボタンに課される：ニッケル溶出と表示義務",
        "ko": "5. 같은 단추에 붙는 의무: 니켈 용출과 표시 의무",
    }),
    ("p", {
        "zh": "CBAM 是最新的要求，不是唯一的要求。長時間接觸皮膚的金屬件落在 REACH 附錄 XVII 第 27 條：鎳釋放不得超過 0.5 µg/cm²/週，方法為 EN 1811，並以 EN 12472 模擬磨耗與腐蝕。一個內徑 4.5 mm 的氣眼和它背後的鉚釘，正是便宜電鍍最容易失守的位置——這一項被退貨的頻率遠高於碳數據。",
        "en": "CBAM is the newest requirement, not the only one. Metal parts in prolonged skin contact fall under REACH Annex XVII entry 27: nickel release must stay at or below 0.5 µg/cm²/week, tested by EN 1811 with EN 12472 simulating wear and corrosion. A 4.5 mm eyelet and the rivet behind it are exactly where cheap plating fails first — this causes far more rejections than carbon data ever will.",
        "fr": "Le CBAM est la plus récente des exigences, pas la seule. Les pièces métalliques en contact prolongé avec la peau relèvent de l'annexe XVII, entrée 27, du règlement REACH : la libération de nickel doit rester à 0,5 µg/cm²/semaine au maximum, mesurée selon EN 1811 et EN 12472 (usure et corrosion simulées). Un œillet de 4,5 mm de diamètre intérieur et son rivet sont précisément les points où un traitement bon marché lâche en premier — ce motif de refus est bien plus fréquent que le carbone.",
        "es": "El CBAM es el requisito más reciente, no el único. Las piezas metálicas en contacto prolongado con la piel entran en el anexo XVII, entrada 27, del reglamento REACH: la liberación de níquel no debe superar 0,5 µg/cm²/semana, medida según EN 1811 y EN 12472 (desgaste y corrosión simulados). Un ojal de 4,5 mm de diámetro interior y su remache son justo donde falla primero un recubrimiento barato; este motivo de rechazo es mucho más frecuente que el carbono.",
        "ja": "CBAM は最新の要件であり、唯一の要件ではありません。長時間皮膚に接する金属部品は REACH 附属書 XVII 第 27 項の対象で、ニッケル溶出は 0.5 µg/cm²/週以下、試験は EN 1811、摩耗と腐食の模擬は EN 12472 です。内径 4.5 mm のハトメとその裏のリベットは、安価なめっきが最初に破綻する箇所であり、返品理由としては炭素データよりはるかに多い項目です。",
        "ko": "CBAM은 최신 요건일 뿐 유일한 요건이 아닙니다. 피부에 장시간 접촉하는 금속 부품은 REACH 부속서 XVII 제27항 대상이며, 니켈 용출은 0.5 µg/cm²/주 이하, 시험은 EN 1811, 마모·부식 모사는 EN 12472입니다. 내경 4.5 mm 아일렛과 그 뒤의 리벳은 저가 도금이 가장 먼저 무너지는 지점이며, 이로 인한 반품이 탄소 데이터보다 훨씬 많습니다.",
    }),
    ("p", {
        "zh": "標籤義務跟著同一張訂單走：法國要求依《消費法典》給出強制標示與護理標識；西班牙依其消費者法規要求相應標示；日本《家庭用品品質表示法》要求纖維組成與取扱表示必須附在商品本體上——可拆的吊牌不算；韓國依《電器用品及生活用品安全管理法》下的家庭用纖維安全標準，要求在品質標示上寫明混用率與洗護指示；中國 GB 5296.4 與 GB/T 8685 覆蓋同一塊內容。這些條文都不提碳，但都在同一次驗貨裡被查。",
        "en": "Labelling duties travel with the same order: France requires mandatory mentions and care marking under the Code de la consommation; Spain under its consumer rules; Japan's Household Goods Quality Labelling Act requires fibre composition and care instructions on an attached label — a removable hang tag does not count; Korea requires fibre content and care instructions on the quality label under the safety standards for household textiles made under the Electrical Appliances and Consumer Products Safety Control Act; China's GB 5296.4 and GB/T 8685 cover the same ground. None of these mention carbon, and all of them are checked in the same inspection.",
        "fr": "Les obligations d'étiquetage suivent la même commande : la France impose des mentions obligatoires et le marquage de l'entretien au titre du Code de la consommation ; l'Espagne selon ses règles de consommation ; le Japon exige, en vertu de la loi sur l'étiquetage de qualité des articles à usage domestique, la composition des fibres et les instructions d'entretien sur une étiquette fixée au produit — une étiquette suspendue amovible ne suffit pas ; la Corée exige le taux de mélange et les instructions d'entretien sur l'étiquette de qualité, selon les normes de sécurité des textiles domestiques ; la Chine couvre le même terrain avec GB 5296.4 et GB/T 8685. Aucun de ces textes ne parle de carbone, et tous sont vérifiés lors de la même inspection.",
        "es": "Las obligaciones de etiquetado viajan con el mismo pedido: Francia exige menciones obligatorias y marcado de conservación según el Code de la consommation; España según su normativa de consumo; Japón exige, por la ley de etiquetado de calidad de artículos de uso doméstico, composición de fibras e instrucciones de cuidado en una etiqueta fijada al producto (una etiqueta colgante extraíble no vale); Corea exige contenido de fibras e instrucciones de cuidado en la etiqueta de calidad, según las normas de seguridad de textiles de uso doméstico; China cubre lo mismo con GB 5296.4 y GB/T 8685. Ninguno menciona el carbono y todos se revisan en la misma inspección.",
        "ja": "表示義務も同じ発注に付いてきます。フランスは消費法典に基づく義務表示と取扱表示、スペインは消費者規則に基づく表示、日本は家庭用品品質表示法により繊維の組成と取扱表示を商品本体に付したラベルへ表示する必要があり、取り外せる下げ札では足りません。韓国は電気用品及び生活用品安全管理法に基づく家庭用繊維の安全基準で混用率と取扱表示を品質表示に求め、中国は GB 5296.4 と GB/T 8685 が同じ範囲を扱います。いずれも炭素には触れていませんが、同じ検品で確認されます。",
        "ko": "표시 의무도 같은 발주에 따라붙습니다. 프랑스는 소비자법전에 따른 의무 표시와 취급 표시, 스페인은 소비자 규정에 따른 표시, 일본은 가정용품 품질표시법에 따라 섬유 조성과 취급 표시를 제품 본체에 부착된 라벨에 표시해야 하며 떼어낼 수 있는 행택으로는 부족합니다. 한국은 전기용품 및 생활용품 안전관리법에 따른 가정용 섬유 안전기준으로 혼용률과 취급 표시를 품질 표시에 요구하고, 중국은 GB 5296.4와 GB/T 8685가 같은 범위를 다룹니다. 어느 문본도 탄소를 언급하지 않지만 같은 검품에서 함께 확인됩니다.",
    }),
    ("h2", {
        "zh": "六、怎麼把它寫進採購單",
        "en": "6. How to write it into the purchase order",
        "fr": "6. Comment l'inscrire dans la commande",
        "es": "6. Cómo incluirlo en el pedido",
        "ja": "6. 発注書にどう書き込むか",
        "ko": "6. 발주서에 어떻게 반영할까",
    }),
    ("p", {
        "zh": "把資料義務寫進採購單，而不是留在郵件串裡：每件重量、鋼種牌號、mill test certificate、以及鋼廠能否出具經查驗的嵌入式排放。成本只用影響因素說明，不報具體價格——查驗按裝置與年度計費，所以把同一鋼種集中在兩個季別，通常比為了一個色差再開一個鋼種便宜。順序建議：先向鋼廠要排放係數，再向輔料廠要報價。",
        "en": "Put the data obligation in the PO, not in an email thread: weight per piece, steel grade, mill test certificate, and whether the mill can release verified embedded emissions. Speak in cost drivers rather than prices: verification is charged per installation and per year, so concentrating one steel grade across two seasons usually costs less than adding a second grade for a colour difference. Ask the mill for its emissions factor before asking the trim factory for a quotation.",
        "fr": "Inscrivez l'obligation documentaire dans la commande, pas dans un fil d'e-mails : poids par pièce, nuance d'acier, certificat de l'aciérie et capacité de celle-ci à fournir des émissions intrinsèques vérifiées. Parlez en facteurs de coût, pas en prix : la vérification se facture par installation et par an, donc regrouper une même nuance sur deux saisons coûte généralement moins que d'ajouter une seconde nuance pour un écart de teinte. Demandez le facteur d'émission à l'aciérie avant de demander un devis à l'usine d'accessoires.",
        "es": "Incluya la obligación documental en el pedido, no en un hilo de correos: peso por pieza, grado de acero, certificado de la acería y si esta puede facilitar emisiones incorporadas verificadas. Hable de factores de coste, no de precios: la verificación se factura por instalación y por año, así que concentrar un mismo grado de acero en dos temporadas suele costar menos que añadir un segundo grado por una diferencia de color. Pida el factor de emisión a la acería antes de pedir cotización a la fábrica de complementos.",
        "ja": "資料義務はメールのやり取りではなく発注書に書きます。部品当たり重量、鋼種、ミルテスト証明書、そして鋼材メーカーが検証済みの内部排出量を出せるかどうか。コストは価格ではなく要因で語ります。検証は設備単位・年単位で課金されるため、同じ鋼種を 2 シーズンにまとめるほうが、色差のためにもう 1 鋼種を追加するより安く済むのが通常です。副資材工場に見積を求める前に、鋼材メーカーへ排出係数を確認してください。",
        "ko": "자료 의무는 메일 스레드가 아니라 발주서에 적으십시오. 부품당 중량, 강종, 밀 테스트 성적서, 그리고 제강소가 검증된 내재 배출량을 제공할 수 있는지 여부입니다. 비용은 가격이 아니라 요인으로 설명합니다. 검증은 설비 단위·연 단위로 과금되므로 같은 강종을 두 시즌에 모으는 편이 색차 때문에 두 번째 강종을 추가하는 것보다 대개 저렴합니다. 부자재 공장에 견적을 요청하기 전에 제강소에 배출계수를 먼저 확인하십시오.",
    }),
    ("p", {
        "zh": "實務順序：① 與報關行確認 CN 歸類；② 把每個金屬部件對應到具體鋼廠；③ 索取實際值，只有在供應商規模太小時才接受默認值；④ 證據包與採購單一起歸檔，品牌問卷就能在幾天內回完，而不是幾週。",
        "en": "Practical sequence: (1) confirm the CN classification with the customs broker; (2) map every metal part to a specific mill; (3) request actual values and accept defaults only where the supplier is genuinely small; (4) file the evidence pack with the PO so a brand questionnaire is answered in days, not weeks.",
        "fr": "Séquence pratique : (1) confirmer le classement NC avec le commissionnaire en douane ; (2) rattacher chaque pièce métallique à une aciérie précise ; (3) demander les valeurs réelles et n'accepter les valeurs par défaut que si le fournisseur est réellement petit ; (4) archiver le dossier de preuves avec la commande pour répondre au questionnaire d'une marque en quelques jours.",
        "es": "Secuencia práctica: (1) confirmar la clasificación NC con el agente de aduanas; (2) vincular cada pieza metálica a una acería concreta; (3) pedir valores reales y aceptar los de por defecto solo si el proveedor es realmente pequeño; (4) archivar el expediente de pruebas con el pedido para responder al cuestionario de una marca en días, no en semanas.",
        "ja": "実務の順序：(1) 通関業者と CN 分類を確認する、(2) 各金属部品を具体的な鋼材メーカーに対応づける、(3) 実測値を求め、よほど小規模な供給者の場合に限りデフォルト値を容認する、(4) 証拠一式を発注書と一緒に保管し、ブランドの質問票に数週間ではなく数日で回答できるようにする。",
        "ko": "실무 순서: (1) 관세사와 CN 분류를 확정하고, (2) 각 금속 부품을 구체적 제강소에 연결하며, (3) 실제값을 요구하고 공급사가 정말 소규모일 때만 기본값을 수용하며, (4) 증빙 패키지를 발주서와 함께 보관해 브랜드 설문에 몇 주가 아니라 며칠 안에 답할 수 있게 합니다.",
    }),
    ("h2", {
        "zh": "相關文章", "en": "Related reading", "fr": "Articles liés", "es": "Artículos relacionados",
        "ja": "関連記事", "ko": "관련 글",
    }),
    ("ul", [
        {"zh": "<a href='metal-trims-nickel-release-guide.html'>金屬輔料的鎳釋放：EN 1811 與 EN 12472 怎麼測</a>",
         "en": "<a href='metal-trims-nickel-release-guide.html'>Nickel release on metal trims: how EN 1811 and EN 12472 are run</a>",
         "fr": "<a href='metal-trims-nickel-release-guide.html'>Libération de nickel : comment sont menés EN 1811 et EN 12472</a>",
         "es": "<a href='metal-trims-nickel-release-guide.html'>Liberación de níquel: cómo se ejecutan EN 1811 y EN 12472</a>",
         "ja": "<a href='metal-trims-nickel-release-guide.html'>金属副資材のニッケル溶出：EN 1811 と EN 12472 の試験方法</a>",
         "ko": "<a href='metal-trims-nickel-release-guide.html'>금속 부자재 니켈 용출: EN 1811과 EN 12472 시험 방법</a>"},
        {"zh": "<a href='trims-carbon-footprint-guide.html'>輔料的碳足跡怎麼算：邊界、分配與分配給誰</a>",
         "en": "<a href='trims-carbon-footprint-guide.html'>Carbon footprint of trims: boundaries, allocation and who owns the number</a>",
         "fr": "<a href='trims-carbon-footprint-guide.html'>Empreinte carbone des accessoires : périmètre, allocation et propriétaire du chiffre</a>",
         "es": "<a href='trims-carbon-footprint-guide.html'>Huella de carbono de complementos: límites, asignación y quién responde</a>",
         "ja": "<a href='trims-carbon-footprint-guide.html'>副資材のカーボンフットプリント：境界・配分・責任の所在</a>",
         "ko": "<a href='trims-carbon-footprint-guide.html'>부자재 탄소발자국: 경계, 배분, 책임 소재</a>"},
        {"zh": "<a href='pfas-restrictions-apparel-trims-guide.html'>PFAS 限制與服裝輔料：防水整理的下一個風險</a>",
         "en": "<a href='pfas-restrictions-apparel-trims-guide.html'>PFAS restrictions and apparel trims: the next exposure</a>",
         "fr": "<a href='pfas-restrictions-apparel-trims-guide.html'>Restrictions PFAS et accessoires : le prochain risque</a>",
         "es": "<a href='pfas-restrictions-apparel-trims-guide.html'>Restricciones de PFAS y complementos: el siguiente riesgo</a>",
         "ja": "<a href='pfas-restrictions-apparel-trims-guide.html'>PFAS 規制と衣料副資材：次のリスク</a>",
         "ko": "<a href='pfas-restrictions-apparel-trims-guide.html'>PFAS 규제와 의류 부자재: 다음 리스크</a>"},
        {"zh": "<a href='eu-ppwr-packaging-compliance.html'>PPWR 包裝合規：吊牌與包裝袋要改什麼</a>",
         "en": "<a href='eu-ppwr-packaging-compliance.html'>PPWR compliance: what changes for hang tags and bags</a>",
         "fr": "<a href='eu-ppwr-packaging-compliance.html'>Conformité PPWR : ce qui change pour étiquettes et sacs</a>",
         "es": "<a href='eu-ppwr-packaging-compliance.html'>Cumplimiento del PPWR: qué cambia en etiquetas y bolsas</a>",
         "ja": "<a href='eu-ppwr-packaging-compliance.html'>PPWR 対応：下げ札と袋は何を変えるか</a>",
         "ko": "<a href='eu-ppwr-packaging-compliance.html'>PPWR 대응: 행택과 포장 봉지의 변경 사항</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把下一張金屬輔料訂單的部件清單發給我們：我們按部件給出重量、材質與可追溯文件，並標明哪些數據要向鋼廠索取、哪些歸類會讓它掉出名單之外。",
            "en": "Send the part list of your next metal trim order: we return weight per part, material and traceability documents, and mark which figures must be requested from the mill and which classifications would put a part outside the scope.",
            "fr": "Envoyez la nomenclature de votre prochaine commande d'accessoires métalliques : nous renvoyons le poids par pièce, la matière, les documents de traçabilité, et signalons quelles données doivent venir de l'aciérie et quels classements sortent la pièce du champ.",
            "es": "Envíe la lista de piezas de su próximo pedido de complementos metálicos: devolvemos peso por pieza, material y documentos de trazabilidad, e indicamos qué cifras hay que pedir a la acería y qué clasificaciones dejan la pieza fuera del ámbito.",
            "ja": "次回の金属副資材発注の部品リストをお送りください。部品ごとの重量・材質・トレーサビリティ書類を返し、どの数値は鋼材メーカーに求めるべきか、どの分類だと対象外になるかを明示します。",
            "ko": "다음 금속 부자재 발주서의 부품 목록을 보내주시면 부품별 중량, 재질, 추적 서류를 회신하고 어떤 수치를 제강소에 요청해야 하는지, 어떤 분류가 대상에서 빠지는지 표시해 드립니다.",
        },
        "btn": {"zh": "索取部件文件清單", "en": "Request the part document list", "fr": "Demander la liste documentaire",
                "es": "Pedir la lista documental", "ja": "部品書類リストを依頼", "ko": "부품 서류 목록 요청"},
    }),
]

body1 = L.render(BODY1)
body1 = '  <section class="article-body">\n    <div class="container">\n\n' + body1 + "\n\n    </div>\n  </section>"

L.build_page("cbam-metal-trims-carbon-data", T1, D1, CAT1, H1_1, M, body1,
             "blog/cbam-metal-trims-carbon-data.html")

print("EN desc:", len(D1["en"]), "| EN title:", len(T1["en"]))
