# -*- coding: utf-8 -*-
"""文章 B（2026-11-26 20:00）：無酚熱感價格貼紙（材料與工藝）"""
import _eco_build_lib as lib

SLUG = "bpa-free-thermal-price-ticket-guide.html"

HEAD = [
    {"zh": "顯色劑", "en": "Developer", "fr": "Révélateur", "es": "Revelador", "ja": "顕色剤", "ko": "현색제"},
    {"zh": "法規與買家態度", "en": "Rule and Buyer Attitude", "fr": "Règle et position des acheteurs", "es": "Norma y postura del comprador", "ja": "法規とバイヤーの姿勢", "ko": "규제와 바이어 태도"},
    {"zh": "回收端反應", "en": "What Recyclers Say", "fr": "Ce qu'en disent les recycleurs", "es": "Qué dicen los recicladores", "ja": "再生側の反応", "ko": "재활용 업계 반응"},
]
ROWS = [
    [
        {"zh": "雙酚 A（BPA）", "en": "Bisphenol A (BPA)", "fr": "Bisphénol A (BPA)", "es": "Bisfenol A (BPA)", "ja": "ビスフェノール A（BPA）", "ko": "비스페놀 A(BPA)"},
        {"zh": "歐盟 REACH 附件 XVII 第 66 項：熱感紙 ≤0.02%", "en": "EU REACH Annex XVII entry 66: 0.02% or less in thermal paper", "fr": "REACH annexe XVII entrée 66 : 0,02 % maximum dans le papier thermique", "es": "REACH anexo XVII entrada 66: 0,02 % máximo en papel térmico", "ja": "EU REACH 附属書 XVII 第 66 項：感熱紙で 0.02% 以下", "ko": "EU REACH 부속서 XVII 제66항: 감열지 0.02% 이하"},
        {"zh": "造紙廠普遍拒收，視為污染物", "en": "Widely rejected by mills as a contaminant", "fr": "Refusé par les papetiers comme contaminant", "es": "Rechazado por las papeleras como contaminante", "ja": "製紙工場は汚染物質として事実上拒否", "ko": "제지 공장이 오염물로 사실상 거부"},
    ],
    [
        {"zh": "雙酚 S（BPS）", "en": "Bisphenol S (BPS)", "fr": "Bisphénol S (BPS)", "es": "Bisfenol S (BPS)", "ja": "ビスフェノール S（BPS）", "ko": "비스페놀 S(BPS)"},
        {"zh": "未被同一條文限制，但屬雙酚家族，品牌多已自行排除", "en": "Not caught by that entry, still a bisphenol; most brands exclude it by policy", "fr": "Hors du champ de cette entrée, mais reste un bisphénol ; la plupart des marques l'excluent", "es": "Fuera de esa entrada, pero sigue siendo un bisfenol; casi todas las marcas lo excluyen", "ja": "同項の規制対象外だがビスフェノール類。多くのブランドが自主的に排除", "ko": "해당 항목 규제 대상은 아니나 비스페놀류. 대부분 브랜드가 자율 배제"},
        {"zh": "同樣不易在散漿中去除", "en": "Equally hard to remove in repulping", "fr": "Aussi difficile à éliminer en désintégration", "es": "Igual de difícil de eliminar en la desintegración", "ja": "離解工程でも同様に除去しにくい", "ko": "해리 공정에서도 제거가 어려움"},
    ],
    [
        {"zh": "無酚型（如 Pergafast 類）", "en": "Phenol-free (Pergafast type)", "fr": "Sans phénol (type Pergafast)", "es": "Sin fenol (tipo Pergafast)", "ja": "無フェノール（Pergafast 系）", "ko": "무페놀(Pergafast 계열)"},
        {"zh": "目前最容易被品牌法務接受，成本較高", "en": "Easiest for brand legal teams to accept today; higher cost", "fr": "Le plus acceptable pour les juristes de marque ; coût plus élevé", "es": "El más aceptable para el jurídico de la marca; coste mayor", "ja": "現状でブランド法務が最も受け入れやすい。コストは高い", "ko": "현재 브랜드 법무가 가장 수용하기 쉬움. 원가 높음"},
        {"zh": "對回收紙漿的干擾顯著降低", "en": "Markedly less interference with recycled pulp", "fr": "Gêne nettement moindre pour la pâte recyclée", "es": "Interferencia notablemente menor en la pasta reciclada", "ja": "再生パルプへの影響が明確に小さい", "ko": "재생 펄프에 대한 간섭이 뚜렷이 적음"},
    ],
    [
        {"zh": "鋅鹽／維生素 C 體系", "en": "Zinc-salt / ascorbic acid systems", "fr": "Systèmes sel de zinc / acide ascorbique", "es": "Sistemas de sal de zinc / ácido ascórbico", "ja": "亜鉛塩・アスコルビン酸系", "ko": "아연염·아스코르브산 계열"},
        {"zh": "多用於食品接觸情境，服裝吊牌屬少數", "en": "Mainly food-contact use; rare on garment tickets", "fr": "Surtout au contact alimentaire ; rare sur les tickets textile", "es": "Sobre todo en contacto alimentario; raro en tickets de prendas", "ja": "食品接触用途が中心。衣料用では少数", "ko": "주로 식품 접촉용. 의류용에서는 드묾"},
        {"zh": "回收友善，但顯色對比與耐候較弱", "en": "Recycler-friendly, weaker contrast and weather resistance", "fr": "Favorable au recyclage, contraste et tenue moindres", "es": "Favorable al reciclaje, menor contraste y resistencia", "ja": "再生に優しいがコントラストと耐候性は劣る", "ko": "재활용에 유리하나 대비와 내후성 약함"},
    ],
]

art = {
    "slug": SLUG,
    "title": {
        "zh": "無酚熱感價格貼紙：顯色劑、膠與回收的三個選擇｜訂製廠家",
        "en": "BPA-Free Thermal Price Tickets: Developer, Adhesive, Recycling | Custom Manufacturer",
        "fr": "Tickets thermiques sans BPA : révélateur, colle, recyclage | Fabricant sur mesure",
        "es": "Tickets térmicos sin BPA: revelador, adhesivo y reciclaje | Fabricante a medida",
        "ja": "無フェノール感熱価格シール：顕色剤・粘着剤・再資源化の選択｜受注製造",
        "ko": "무페놀 감열 가격 스티커: 현색제·점착제·재활용의 선택 | 맞춤 제조사",
    },
    "desc": {
        "zh": "價格貼紙是整箱輔料裡最小的一片，卻最常跟著包裝袋一起進回收。BPA、BPS 與無酚顯色劑的差別，膠與離型紙的取捨，以及五個要寫進採購單的數字。",
        "en": "The price sticker is the smallest trim in the carton and the one that follows the bag into recycling. BPA, BPS and phenol-free developers, adhesive and liner choices, and the numbers to put on the PO.",
        "fr": "Le ticket de prix est le plus petit accessoire du carton et celui qui suit le sac au recyclage. BPA, BPS, révélateurs sans phénol, colle, doublure : les choix et les chiffres à porter au bon de commande.",
        "es": "El ticket de precio es el accesorio más pequeño de la caja y el que acompaña a la bolsa al reciclaje. BPA, BPS, reveladores sin fenol, adhesivo y soporte: los criterios y las cifras del pedido.",
        "ja": "価格シールは段ボールの中で最も小さい副資材であり、袋と一緒に古紙回収へ流れるもの。BPA・BPS・無フェノール顕色剤の違い、粘着剤と台紙の取捨、発注書に書く五つの数値を整理します。",
        "ko": "가격 스티커는 박스 안에서 가장 작은 부자재이면서 봉투와 함께 재활용으로 흘러가는 품목입니다. BPA·BPS·무페놀 현색제의 차이, 점착제와 이형지의 선택, 발주서에 적어야 할 다섯 수치를 정리합니다.",
    },
    "crumb": {
        "zh": "環保材料與工藝", "en": "Materials & Processes", "fr": "Matériaux et procédés",
        "es": "Materiales y procesos", "ja": "素材と加工", "ko": "소재와 공정",
    },
    "h1": {
        "zh": "價格貼紙最小，卻是最先被追問環保的那一片",
        "en": "The Price Sticker Is the Smallest Trim, and the First One Questioned",
        "fr": "Le ticket de prix est le plus petit accessoire, et le premier interrogé",
        "es": "El ticket de precio es el accesorio más pequeño y el primero en ser cuestionado",
        "ja": "価格シールは最も小さい副資材であり、最初に環境を問われる一片です",
        "ko": "가격 스티커는 가장 작은 부자재이면서 가장 먼저 환경을 질문받는 조각입니다",
    },
    "blocks": [
        ("p", {
            "zh": "一件衣服出廠時會貼上 2–4 張貼紙：價格、條碼、尺碼、產地。它們的面積加起來不到一張吊牌，卻幾乎全部黏在包裝袋上，跟著袋子一起被買家撕下、一起進紙類回收或一起進焚化爐。正因為小，很少人管它的化學成分——直到品牌法務開始問「這張貼紙會不會污染客戶的再生紙漿」。這篇講熱感貼紙的三個變數：顯色劑、膠、離型紙；以及它們各自怎麼影響回收、成本與你該拿到的證明。",
            "en": "A garment leaves the factory with two to four stickers on it: price, barcode, size, origin. Their combined area is smaller than one hang tag, yet almost all of them stay stuck to the poly bag, get peeled off by the buyer and end up either in paper recycling or in incineration. Because they are small, almost nobody audits their chemistry — until a brand's legal team asks whether the sticker contaminates the customer's recycled pulp. This guide covers the three variables in a thermal sticker: developer, adhesive and liner, and how each affects recyclability, cost and the evidence you should hold.",
            "fr": "Un vêtement quitte l'usine avec deux à quatre autocollants : prix, code-barres, taille, origine. Leur surface cumulée est inférieure à celle d'une étiquette, mais ils restent presque tous collés au sac, sont décollés par l'acheteur et finissent en recyclage papier ou en incinération. Parce qu'ils sont petits, presque personne n'audite leur chimie — jusqu'au jour où le juridique d'une marque demande si l'autocollant contamine la pâte recyclée du client. Ce guide traite les trois variables d'un ticket thermique : révélateur, colle, doublure, et leur effet sur la recyclabilité, le coût et les preuves à conserver.",
            "es": "Una prenda sale de fábrica con dos a cuatro pegatinas: precio, código de barras, talla, origen. Su superficie sumada es menor que la de una etiqueta colgante, pero casi todas quedan pegadas a la bolsa, el comprador las despega y acaban en reciclaje de papel o en incineración. Como son pequeñas, casi nadie audita su química, hasta que el jurídico de una marca pregunta si la pegatina contamina la pasta reciclada del cliente. Esta guía cubre las tres variables de un ticket térmico: revelador, adhesivo y soporte, y su efecto en reciclabilidad, coste y pruebas que conviene conservar.",
            "ja": "1 着の衣料は 2〜4 枚のシールを貼って出荷されます。価格、バーコード、サイズ、原産地。合計面積は下げ札一枚より小さいのに、ほとんどがポリ袋に貼られたまま、バイヤーに剥がされ、古紙回収か焼却へ流れます。小さいがゆえに化学成分を監査されることがほとんどありません。ブランドの法務が「このシールは客先の再生パルプを汚染しないか」と訊き始めるまでは。本稿は感熱シールの三つの変数、顕色剤・粘着剤・台紙を扱い、再資源化、コスト、保持すべき証拠への影響を整理します。",
            "ko": "의류 한 벌은 출고 시 2~4장의 스티커가 붙습니다. 가격, 바코드, 사이즈, 원산지. 합친 면적은 행택 한 장보다 작지만, 대부분 비닐봉투에 붙은 채 바이어에게 떼어지고 종이 재활용이나 소각으로 흘러갑니다. 작기 때문에 화학 조성을 감사받는 일이 거의 없습니다. 브랜드 법무가 '이 스티커가 고객의 재생 펄프를 오염시키는가'를 묻기 전까지는. 이 글은 감열 스티커의 세 변수, 즉 현색제·점착제·이형지를 다루고 재활용성, 원가, 보유해야 할 증빙에 미치는 영향을 정리합니다.",
        }),
        ("h2", {
            "zh": "一、塗層裡到底有什麼",
            "en": "1. What Is Actually in the Coating",
            "fr": "1. Ce que contient réellement le revêtement",
            "es": "1. Qué contiene realmente el recubrimiento",
            "ja": "1. 塗工層に実際に入っているもの",
            "ko": "1. 도포층에 실제로 들어 있는 것",
        }),
        ("p", {
            "zh": "直熱感紙的原理很簡單：塗層裡有無色的隱色染料、顯色劑與敏化劑，印字頭加熱時顯色劑熔融、與染料反應而變黑。真正決定環保屬性的不是紙，是那個顯色劑。雙酚 A 是最經典的選擇，成本低、顯色深、耐候好；但它在歐盟已被 REACH 附件 XVII 第 66 項限制，熱感紙中不得超過 0.02%（重量比），自 2020 年 1 月 2 日起適用。替代路線有三條：雙酚 S（同屬雙酚家族，只是沒被同一條文點名）、無酚型顯色劑（如 Pergafast 類），以及鋅鹽或維生素 C 體系。",
            "en": "Direct thermal paper works simply: the coating holds a colourless leuco dye, a developer and a sensitiser. The print head heats the coating, the developer melts and reacts with the dye, and the image turns black. What decides the environmental profile is not the paper but the developer. Bisphenol A was the classic choice — cheap, dense, weather-resistant — and it is restricted in the EU by REACH Annex XVII entry 66 at 0.02% by weight in thermal paper, applicable since 2 January 2020. Three routes replace it: bisphenol S (still a bisphenol, merely not named in that entry), phenol-free developers of the Pergafast type, and zinc-salt or ascorbic-acid systems.",
            "fr": "Le papier thermique direct est simple : le revêtement contient un colorant leuco incolore, un révélateur et un sensibilisateur. La tête d'impression chauffe, le révélateur fond et réagit avec le colorant, l'image noircit. Ce qui décide du profil environnemental n'est pas le papier, mais le révélateur. Le bisphénol A était le choix classique — bon marché, dense, résistant — et il est limité dans l'UE par l'annexe XVII, entrée 66, du règlement REACH à 0,02 % en masse dans le papier thermique, applicable depuis le 2 janvier 2020. Trois voies le remplacent : le bisphénol S (toujours un bisphénol, simplement non visé par cette entrée), les révélateurs sans phénol de type Pergafast, et les systèmes à sel de zinc ou à acide ascorbique.",
            "es": "El papel térmico directo es sencillo: el recubrimiento contiene un colorante leuco incoloro, un revelador y un sensibilizador. El cabezal calienta, el revelador funde y reacciona con el colorante, y la imagen ennegrece. Lo que decide el perfil ambiental no es el papel, sino el revelador. El bisfenol A era la opción clásica —barata, densa, resistente— y está limitado en la UE por el anexo XVII, entrada 66, del reglamento REACH a 0,02 % en masa en papel térmico, aplicable desde el 2 de enero de 2020. Tres vías lo sustituyen: bisfenol S (sigue siendo un bisfenol, solo que no está nombrado en esa entrada), reveladores sin fenol tipo Pergafast y sistemas de sal de zinc o ácido ascórbico.",
            "ja": "ダイレクト感熱紙の仕組みは単純です。塗工層に無色のロイコ染料、顕色剤、増感剤が入り、サーマルヘッドの熱で顕色剤が溶けて染料と反応し、黒く発色します。環境特性を決めるのは紙ではなく顕色剤です。ビスフェノール A は最も古典的な選択で、安価で発色が濃く耐候性も良好ですが、EU では REACH 附属書 XVII 第 66 項により感熱紙中の含有量が 0.02 質量% 以下に制限され、2020 年 1 月 2 日から適用されています。代替は三系統です。ビスフェノール S（同じビスフェノール類だが同項の対象外）、Pergafast 系などの無フェノール顕色剤、亜鉛塩・アスコルビン酸系です。",
            "ko": "직접 감열지는 원리가 단순합니다. 도포층에 무색 류코 염료, 현색제, 감응제가 들어 있고, 프린트 헤드의 열로 현색제가 녹아 염료와 반응하며 검게 발색합니다. 환경 특성을 결정하는 것은 종이가 아니라 현색제입니다. 비스페놀 A는 가장 전통적인 선택으로 저렴하고 발색이 진하며 내후성이 좋지만, EU에서는 REACH 부속서 XVII 제66항으로 감열지 내 0.02 중량% 이하로 제한되며 2020년 1월 2일부터 적용됩니다. 대체는 세 갈래입니다. 비스페놀 S(같은 비스페놀류지만 해당 항목에 명시되지 않음), Pergafast 계열 무페놀 현색제, 아연염·아스코르브산 계열입니다.",
        }),
        ("h2", {
            "zh": "二、為什麼顯色劑決定能不能被回收",
            "en": "2. Why the Developer Decides Recyclability",
            "fr": "2. Pourquoi le révélateur décide de la recyclabilité",
            "es": "2. Por qué el revelador decide la reciclabilidad",
            "ja": "2. 顕色剤が再資源化を決める理由",
            "ko": "2. 현색제가 재활용성을 결정하는 이유",
        }),
        ("p", {
            "zh": "紙類回收的流程是散漿、篩選、脫墨、抄紙。雙酚類顯色劑在這條線上幾乎不被破壞，也不被脫墨帶走，它會留在紙漿裡，最後出現在再生紙製品上——這是造紙廠不願意收含酚熱感紙的真正原因，不是「不環保」這種模糊說法。歐盟的 EN 13430 把「可材料回收」定義成可依現有工藝再製成產品，散漿可行性可用 ISO 5263 的濕式離解試驗評估；換句話說，一張貼紙能不能被回收，是可以用試驗數據回答的問題，不必靠形容詞。無酚顯色劑的價值就在這裡：它讓「貼紙跟著袋子一起回收」這句話成立。",
            "en": "Paper recycling runs through repulping, screening, deinking and papermaking. Bisphenol developers survive that line almost intact and are not carried off by deinking: they stay in the pulp and reappear in recycled paper products. That, not a vague claim about being ungreen, is why mills refuse phenol-containing thermal paper. EN 13430 defines recoverability by material recycling as the ability to be turned into a product with existing processes, and repulpability can be assessed with the wet-disintegration test in ISO 5263. In other words, whether a sticker is recyclable is a question test data can answer, without adjectives. That is the value of a phenol-free developer: it makes the sentence the sticker goes into recycling with the bag factually true.",
            "fr": "Le recyclage papier enchaîne désintégration, épuration, désencrage et fabrication. Les révélateurs bisphénoliques traversent cette ligne presque intacts et ne sont pas emportés au désencrage : ils restent dans la pâte et réapparaissent dans les produits recyclés. C'est cela, et non un flou sur l'écologie, qui pousse les papetiers à refuser le papier thermique phénolé. La norme EN 13430 définit l'aptitude au recyclage matière comme la capacité à redevenir un produit avec les procédés existants, et la désintégrabilité s'évalue par l'essai de désintégration humide ISO 5263. Autrement dit, la recyclabilité d'un autocollant est une question à laquelle des essais répondent, sans adjectifs. C'est là l'intérêt d'un révélateur sans phénol : il rend vraie la phrase selon laquelle l'autocollant part au recyclage avec le sac.",
            "es": "El reciclaje de papel encadena desintegración, depuración, destintado y fabricación. Los reveladores bisfenólicos atraviesan esa línea casi intactos y no se eliminan en el destintado: quedan en la pasta y reaparecen en los productos reciclados. Eso, y no una vaguedad sobre lo ecológico, es lo que lleva a las papeleras a rechazar el papel térmico con fenol. La norma EN 13430 define la aptitud para el reciclado material como la capacidad de volver a ser producto con procesos existentes, y la desintegración se evalúa con el ensayo de desintegración húmeda ISO 5263. Dicho de otro modo, la reciclabilidad de una pegatina es una pregunta que los datos de ensayo responden, sin adjetivos. Ahí está el valor de un revelador sin fenol: hace verdadera la frase de que la pegatina va al reciclaje con la bolsa.",
            "ja": "古紙リサイクルは離解、選別、脱墨、抄紙の流れです。ビスフェノール系顕色剤はこの工程でほとんど分解されず、脱墨でも除かれません。パルプに残り、再生紙製品に現れます。製紙工場がフェノール系感熱紙を嫌う本当の理由はこれで、「環境に悪い」という曖昧な話ではありません。EN 13430 は材料リサイクル可能性を、既存プロセスで製品に戻せる能力と定義し、離解性は ISO 5263 の湿式離解試験で評価できます。つまりシールが再生できるかは、形容詞ではなく試験データで答えられる問いです。無フェノール顕色剤の価値はここにあり、「シールは袋と一緒に再生される」という一文を事実にします。",
            "ko": "종이 재활용은 해리, 선별, 탈묵, 초지 순서입니다. 비스페놀계 현색제는 이 공정에서 거의 파괴되지 않고 탈묵으로도 제거되지 않습니다. 펄프에 남아 재생지 제품에 다시 나타납니다. 제지 공장이 페놀계 감열지를 꺼리는 진짜 이유가 이것이며, '환경에 나쁘다'는 모호한 표현이 아닙니다. EN 13430은 재질 재활용 가능성을 기존 공정으로 제품화할 수 있는 능력으로 정의하고, 해리성은 ISO 5263의 습식 해리 시험으로 평가합니다. 즉 스티커가 재활용되는지는 형용사가 아니라 시험 데이터로 답할 수 있는 질문입니다. 무페놀 현색제의 가치는 여기에 있습니다. '스티커는 봉투와 함께 재활용된다'는 문장을 사실로 만듭니다.",
        }),
        ("h2", {
            "zh": "三、膠與離型紙：另外兩個變數",
            "en": "3. Adhesive and Liner: The Other Two Variables",
            "fr": "3. Colle et doublure : les deux autres variables",
            "es": "3. Adhesivo y soporte: las otras dos variables",
            "ja": "3. 粘着剤と台紙：残る二つの変数",
            "ko": "3. 점착제와 이형지: 나머지 두 변수",
        }),
        ("ul", [
            {"zh": "可移除水性壓敏膠：撕下不殘膠、不污染布料，適合試穿與退貨率高的品類", "en": "Removable water-based pressure-sensitive adhesive: peels cleanly, leaves no residue on fabric, suits high try-on and return rates", "fr": "Adhésif acrylique aqueux détachable : se décolle proprement, sans résidu sur le tissu, adapté aux forts taux d'essayage", "es": "Adhesivo acrílico acuoso removible: se despega limpio, sin residuo en la tela, apto para alta prueba y devolución", "ja": "再剥離性の水系粘着剤。きれいに剥がれ、布に糊残りしない。試着や返品が多い品番に向く", "ko": "재박리 수성 점착제. 깔끔하게 떨어지고 원단에 잔사가 없어 착용·반품이 많은 품목에 적합"},
            {"zh": "橡膠系熱熔膠：初黏強、耐低溫，但撕下易拉絲、在細密布料上留痕", "en": "Rubber hot-melt: strong initial tack and cold resistance, but strings when peeled and marks fine fabrics", "fr": "Hot-melt caoutchouc : tack initial élevé et résistance au froid, mais file au décollement et marque les tissus fins", "es": "Hot-melt de caucho: alta pegajosidad inicial y resistencia al frío, pero forma hilos al despegar y marca tejidos finos", "ja": "ゴム系ホットメルト。初期粘着と耐寒性に優れるが、剥がすと糸を引き、目細か素材に跡が残る", "ko": "고무계 핫멜트. 초기 점착과 내한성이 강하지만 떼면 실이 늘어나고 촘촘한 원단에 자국을 남김"},
            {"zh": "玻璃紙（glassine）離型紙：矽塗層讓它幾乎無法散漿，是貼紙整體回收的真正瓶頸", "en": "Glassine liner: the silicone coating makes it nearly impossible to repulp — the real bottleneck for sticker recycling", "fr": "Doublure glassine : le silicone rend la désintégration quasi impossible, véritable goulot d'étranglement", "es": "Soporte glassine: el silicona hace casi imposible la desintegración, el verdadero cuello de botella", "ja": "グラシン台紙。シリコーン塗工のため離解がほぼ不可能で、シール全体の再資源化の真のボトルネック", "ko": "글라신 이형지. 실리콘 코팅 때문에 해리가 거의 불가능해 스티커 전체 재활용의 실제 병목"},
            {"zh": "無底紙（linerless）：直接用感熱面反向塗矽，省掉整層台紙，也省掉搬運與廢棄量", "en": "Linerless: silicone is coated on the reverse of the thermal face, removing the liner layer, its freight and its waste", "fr": "Sans doublure (linerless) : le silicone est appliqué au dos de la face thermique, supprimant la doublure, son transport et ses déchets", "es": "Sin soporte (linerless): el silicona va al dorso de la cara térmica, eliminando el soporte, su transporte y sus residuos", "ja": "ライナーレス。感熱面の裏にシリコーンを塗り、台紙ごと省く。輸送も廃棄も減る", "ko": "라이나리스. 감열면 뒷면에 실리콘을 도포해 이형지 층과 그 운송·폐기물을 없앰"},
        ]),
        ("p", {
            "zh": "很多「貼紙不環保」的指責其實指錯了對象：問題常在那層薄薄的玻璃紙離型紙，而不是貼紙本體。矽塗層無法散漿，一張 A4 大小的離型紙能讓整疊貼紙的回收價值歸零。實務上的解法有二：改成無底紙卷標（需要門市有對應印表機），或把離型紙與貼紙分開收集（多數工廠做不到）。品牌若真的在意，先問一件小事：這批貼紙出貨時，廢棄的離型紙有多少公斤。",
            "en": "Most accusations that stickers are not eco-friendly aim at the wrong part. The problem is usually the thin glassine liner, not the sticker itself. A silicone coating cannot be repulped, and one A4-sized sheet of liner can wipe out the recycling value of the whole stack. There are two practical answers: switch to linerless rolls, which requires a compatible printer at the store, or collect liner separately from the stickers, which most factories do not manage. If a brand genuinely cares, start with one small question: how many kilograms of waste liner does this sticker order generate.",
            "fr": "La plupart des reproches faits aux autocollants visent la mauvaise pièce : le coupable est souvent la fine doublure glassine, pas l'autocollant. Un revêtement silicone ne se désintègre pas, et une seule feuille A4 de doublure peut annuler la valeur de recyclage de toute la pile. Deux réponses pratiques : passer au rouleau sans doublure, ce qui suppose une imprimante compatible en magasin, ou collecter la doublure séparément, ce que peu d'ateliers organisent. Si une marque s'y intéresse vraiment, une question suffit pour commencer : combien de kilos de doublure usagée cette commande produit-elle.",
            "es": "La mayoría de las acusaciones de que las pegatinas no son ecológicas apuntan a la pieza equivocada: el culpable suele ser el fino soporte glassine, no la pegatina. Un recubrimiento de silicona no se desintegra, y una sola hoja A4 de soporte puede anular el valor de reciclaje de todo el taco. Hay dos respuestas prácticas: pasar a rollo sin soporte, lo que exige una impresora compatible en tienda, o recoger el soporte por separado, algo que pocas fábricas organizan. Si a una marca le importa de verdad, basta una pregunta para empezar: cuántos kilos de soporte usado genera este pedido.",
            "ja": "「シールは環境に悪い」という指摘の多くは、狙いがずれています。問題は薄いグラシン台紙であって、シール本体ではないことが多いのです。シリコーン塗工は離解できず、A4 一枚分の台紙が束全体の再資源化価値を帳消しにします。実務的な解は二つ。ライナーレス巻きに変える（店頭に対応プリンタが必要）、台紙をシールと分けて回収する（多くの工場では未整備）。ブランドが本気なら、まず一つ訊くだけで足ります。この発注で出る使用済み台紙は何 kg か。",
            "ko": "'스티커는 친환경적이지 않다'는 지적의 상당수는 대상을 잘못 짚습니다. 문제는 얇은 글라신 이형지이지 스티커 본체가 아닙니다. 실리콘 코팅은 해리되지 않으며, A4 한 장 분량의 이형지가 묶음 전체의 재활용 가치를 없앱니다. 실무적 해법은 두 가지입니다. 라이나리스 롤로 바꾸거나(매장에 호환 프린터 필요), 이형지를 스티커와 분리 수거하는 것(대부분 공장은 미비). 브랜드가 진심이라면 질문 하나로 시작하면 됩니다. 이 발주에서 배출되는 사용 이형지는 몇 kg인가.",
        }),
        ("h2", {
            "zh": "四、貼紙上必須印什麼：價格標示是法律問題",
            "en": "4. What Must Be Printed: Price Display Is a Legal Question",
            "fr": "4. Ce qui doit être imprimé : l'affichage du prix est juridique",
            "es": "4. Qué debe imprimirse: el precio es una cuestión legal",
            "ja": "4. 何を印字するか：価格表示は法律の問題",
            "ko": "4. 무엇을 인쇄하는가: 가격 표시는 법률 문제",
        }),
        ("p", {
            "zh": "價格貼紙的內容不是設計自由，而是各市場的法定標示。法國由消費法典（Code de la consommation）要求對消費者明示售價，含稅、以歐元計；西班牙依商業零售法（Ley 7/1996）要求標示最終售價並含稅；日本受景品表示法約束，雙重標價（原價劃線 + 現價）須能說明比較基準與期間，否則構成不當表示；韓國依표시·광고의 공정화에 관한 법률（표시광고법）管理虛偽誇大標示。另一件常被混淆的事：纖維組成與洗護符號屬洗水標（歐盟 (EU) No 1007/2011、日本家庭用品品質表示法），價格貼紙不能代替那份法定標籤。",
            "en": "What goes on a price sticker is not a design choice but statutory labelling in each market. France requires the retail price to be shown to consumers inclusive of tax and in euros under the Code de la consommation. Spain requires the final sale price, tax included, under its retail commerce law (Ley 7/1996). Japan's Act against Unjustifiable Premiums and Misleading Representations governs dual pricing: a crossed-out former price needs a defensible comparison basis and period, or it becomes a misleading representation. Korea's Act on Fair Labelling and Advertising covers exaggerated claims. One thing often confused: fibre composition and care symbols belong to the care label under (EU) No 1007/2011 in Europe and the Household Goods Quality Labelling Act in Japan; a price sticker cannot replace that legal label.",
            "fr": "Le contenu d'un ticket de prix n'est pas un choix graphique mais un affichage légal, marché par marché. En France, le Code de la consommation impose d'indiquer au consommateur le prix de vente TTC en euros. En Espagne, la loi sur le commerce de détail (Ley 7/1996) exige le prix final, taxes comprises. Au Japon, la loi contre les représentations trompeuses encadre la double tarification : un prix barré doit reposer sur une base et une période défendables, sinon c'est une représentation trompeuse. En Corée, la loi sur la publicité honnête vise les mentions exagérées. Une confusion fréquente : la composition des fibres et les symboles d'entretien relèvent de l'étiquette d'entretien — règlement (UE) n° 1007/2011 en Europe, loi sur l'étiquetage de qualité au Japon. Un ticket de prix ne remplace pas cette étiquette légale.",
            "es": "El contenido de un ticket de precio no es una decisión de diseño sino un etiquetado legal, mercado por mercado. En Francia, el Code de la consommation obliga a mostrar al consumidor el precio de venta con impuestos incluidos y en euros. En España, la Ley 7/1996 de comercio minorista exige el precio final con impuestos. En Japón, la ley contra representaciones engañosas regula la doble tarifa: un precio tachado necesita una base y un periodo defendibles o se convierte en representación engañosa. En Corea, la ley de publicidad leal cubre las menciones exageradas. Una confusión habitual: la composición de fibras y los símbolos de cuidado pertenecen a la etiqueta de cuidado —Reglamento (UE) 1007/2011 en Europa, ley de etiquetado de calidad en Japón—; el ticket de precio no sustituye esa etiqueta legal.",
            "ja": "価格シールの内容はデザインの自由ではなく、市場ごとの法定表示です。フランスは消費法典により税込・ユーロでの小売価格表示を求めます。スペインは小売商業法（Ley 7/1996）で税込最終価格の表示を義務づけます。日本は景品表示法の規律下にあり、二重価格表示（元価格の取消線と現価格）は比較の根拠と期間を説明できなければ不当表示になります。韓国は표시·광고의 공정화에 관한 법률により虚偽・誇大表示を規制します。よく混同される点として、繊維組成と取扱い記号は洗濯表示ラベルの領域です（欧州は (EU) No 1007/2011、日本は家庭用品品質表示法）。価格シールはその法定ラベルの代わりになりません。",
            "ko": "가격 스티커의 내용은 디자인 선택이 아니라 시장별 법정 표시입니다. 프랑스는 소비자법(Code de la consommation)에 따라 부가세 포함 유로 표시 판매가를 요구합니다. 스페인은 소매업법(Ley 7/1996)으로 세금 포함 최종 판매가 표시를 의무화합니다. 일본은 표시광고법의 규율을 받으며, 이중 가격 표시(정상가 취소선과 판매가)는 비교 기준과 기간을 설명할 수 없으면 오인 표시가 됩니다. 한국은 표시·광고의 공정화에 관한 법률로 허위·과장 표시를 규제합니다. 자주 혼동되는 점은 섬유 혼용률과 취급 기호가 취급표시 라벨의 영역이라는 것입니다(유럽 (EU) No 1007/2011, 일본 생활용품 품질표시법). 가격 스티커는 그 법정 라벨을 대체하지 못합니다.",
        }),
        ("h2", {
            "zh": "五、採購單上要寫的五個數字",
            "en": "5. Five Numbers to Put on the Purchase Order",
            "fr": "5. Cinq chiffres à porter sur le bon de commande",
            "es": "5. Cinco cifras que deben figurar en el pedido",
            "ja": "5. 発注書に書く五つの数値",
            "ko": "5. 발주서에 적어야 할 다섯 수치",
        }),
        ("ul", [
            {"zh": "克重：70–80 g/m² 是主流，太薄的紙在高速貼標機上易捲邊", "en": "Grammage: 70–80 g/m² is standard; thinner stock curls on high-speed applicators", "fr": "Grammage : 70 à 80 g/m² en standard ; plus fin, le papier se recroqueville en pose rapide", "es": "Gramaje: 70–80 g/m² es lo habitual; más fino se riza en aplicadores rápidos", "ja": "坪量：70〜80 g/m² が標準。薄いと高速貼付機でカールする", "ko": "평량: 70~80 g/m²가 표준. 얇으면 고속 라벨러에서 말림"},
            {"zh": "顯色劑類別與實測含量：要求 HPLC 測試報告，而非口頭保證", "en": "Developer class and measured content: ask for an HPLC test report, not a verbal assurance", "fr": "Classe de révélateur et teneur mesurée : exiger un rapport HPLC, pas une parole", "es": "Clase de revelador y contenido medido: pida informe HPLC, no una promesa verbal", "ja": "顕色剤の種類と実測含有率。口頭保証ではなく HPLC 試験報告書を求める", "ko": "현색제 종류와 실측 함량. 구두 보증이 아닌 HPLC 시험 성적서 요구"},
            {"zh": "膠的初黏與 180° 剝離力（N/25 mm），並註明測試布種", "en": "Initial tack and 180° peel (N/25 mm), with the test fabric named", "fr": "Tack initial et pelage à 180° (N/25 mm), avec le tissu d'essai nommé", "es": "Pegajosidad inicial y despegue a 180° (N/25 mm), indicando el tejido de ensayo", "ja": "初期粘着と 180° 剥離力（N/25 mm）。試験布の種類を明記", "ko": "초기 점착과 180° 박리력(N/25 mm), 시험 원단 명기"},
            {"zh": "卷寬與每卷張數：40 mm 與 58 mm 兩種規格不可混用", "en": "Roll width and labels per roll: 40 mm and 58 mm are not interchangeable", "fr": "Largeur de rouleau et nombre par rouleau : 40 et 58 mm ne sont pas interchangeables", "es": "Ancho de rollo y etiquetas por rollo: 40 y 58 mm no son intercambiables", "ja": "巻幅と 1 巻あたり枚数。40 mm と 58 mm は互換不可", "ko": "롤 폭과 롤당 매수. 40 mm와 58 mm는 호환 불가"},
            {"zh": "儲存條件：35 °C 以下、避開含塑化劑的軟 PVC 接觸，否則顯色會提前衰退", "en": "Storage: below 35 °C and away from plasticiser-containing flexible PVC, which fades the print early", "fr": "Stockage : sous 35 °C et à l'écart du PVC souple plastifié, qui fait pâlir l'impression", "es": "Almacenaje: por debajo de 35 °C y lejos del PVC flexible con plastificantes, que apaga la impresión", "ja": "保管：35 °C 以下、可塑剤を含む軟質 PVC との接触を避ける。印字が早期に退色する", "ko": "보관: 35 °C 이하, 가소제 함유 연질 PVC 접촉 회피. 인쇄가 조기 퇴색"},
        ]),
        ("table", (HEAD, ROWS)),
        ("callout", {
            "zh": "客戶問「這張貼紙環不環保」時，先答三件事：顯色劑是不是無酚、離型紙怎麼處理、貼紙撕下後能不能跟著袋子一起進紙類回收。三個都能拿數據回答，就不必用形容詞。",
            "en": "When a customer asks whether the sticker is eco-friendly, answer three things first: is the developer phenol-free, what happens to the liner, and can the sticker go into paper recycling with the bag. All three answer with data, so no adjectives are needed.",
            "fr": "Quand un client demande si l'autocollant est écologique, répondez d'abord à trois points : le révélateur est-il sans phénol, que devient la doublure, l'autocollant peut-il partir au recyclage papier avec le sac. Trois réponses chiffrées valent mieux que des adjectifs.",
            "es": "Cuando un cliente pregunte si la pegatina es ecológica, responda primero a tres cosas: ¿el revelador está libre de fenol?, ¿qué pasa con el soporte?, ¿puede la pegatina ir al reciclaje de papel con la bolsa? Las tres se contestan con datos, sin adjetivos.",
            "ja": "「このシールは環境に良いのか」と訊かれたら、まず三つに答えます。顕色剤は無フェノールか、台紙はどう処理するか、剥がしたシールは袋と一緒に古紙回収へ出せるか。三つともデータで答えられるなら、形容詞は要りません。",
            "ko": "'이 스티커가 친환경인가'라는 질문에는 먼저 세 가지로 답합니다. 현색제가 무페놀인가, 이형지는 어떻게 처리하는가, 뗀 스티커가 봉투와 함께 종이 재활용으로 갈 수 있는가. 세 가지 모두 데이터로 답할 수 있다면 형용사는 필요 없습니다.",
        }),
        ("h2", {
            "zh": "六、成本在哪裡分歧",
            "en": "6. Where the Cost Diverges",
            "fr": "6. Où le coût diverge",
            "es": "6. Dónde diverge el coste",
            "ja": "6. コストが分かれるところ",
            "ko": "6. 비용이 갈리는 지점",
        }),
        ("p", {
            "zh": "同一尺寸的價格貼紙，價差主要來自顯色劑（無酚型高於雙酚型）、膠種（可移除水性膠高於通用熱熔膠）、與是否無底紙（省下台紙成本但要換設備）。真正拉開總成本的往往不是單價，而是退貨與客訴：貼紙撕不乾淨、殘膠、印字在倉庫放三個月就淡掉，這些問題的處理成本遠高於每張貼紙的差價。若品牌正在談包裝 EPR 費用申報（西班牙 RD 1055/2022 或德國 LUCID 一類），貼紙的克重與材質也會進入申報重量——這也是為什麼規格表上要寫清楚克重，而不只寫「熱感紙」。",
            "en": "For the same sticker size, the price gap comes from the developer (phenol-free costs more than bisphenol), the adhesive (removable water-based costs more than general-purpose hot-melt) and whether the roll is linerless (saves liner cost, needs new equipment). What widens total cost is rarely the unit price but returns and complaints: stickers that tear, leave residue, or fade after three months in a warehouse cost far more to handle than the per-sticker difference. If a brand is filing packaging EPR declarations — Spain's Real Decreto 1055/2022 or Germany's LUCID register — the sticker's grammage and material also enter the declared weight, which is why the spec sheet must state grammage rather than just thermal paper.",
            "fr": "À format égal, l'écart de prix vient du révélateur (sans phénol plus cher que bisphénol), de la colle (acrylique aqueux détachable plus cher que hot-melt standard) et du sans-doublure (économie de doublure, investissement machine). Ce qui creuse le coût total, c'est rarement le prix unitaire, mais les retours et réclamations : autocollants qui se déchirent, laissent de la colle ou pâlissent après trois mois en entrepôt coûtent bien plus que l'écart par ticket. Si une marque dépose des déclarations REP emballages — Real Decreto 1055/2022 en Espagne, registre LUCID en Allemagne — le grammage et la matière du ticket entrent dans le poids déclaré : d'où l'exigence d'indiquer le grammage, et pas seulement « papier thermique ».",
            "es": "A igual tamaño, la diferencia de precio viene del revelador (sin fenol cuesta más que bisfenol), del adhesivo (acrílico acuoso removible cuesta más que hot-melt estándar) y de si el rollo es sin soporte (ahorra soporte, exige equipo nuevo). Lo que ensancha el coste total rara vez es el precio unitario, sino las devoluciones y reclamaciones: pegatinas que se rompen, dejan residuo o se apagan tras tres meses en almacén cuestan mucho más que la diferencia por ticket. Si la marca presenta declaraciones EPR de envases —Real Decreto 1055/2022 en España o registro LUCID en Alemania— el gramaje y el material del ticket entran en el peso declarado; por eso la ficha debe decir gramaje y no solo papel térmico.",
            "ja": "同じ寸法でも価格差は、顕色剤（無フェノールはビスフェノールより高い）、粘着剤（再剥離水系は汎用ホットメルトより高い）、ライナーレスかどうか（台紙コストは減るが設備変更が要る）から生まれます。総コストを押し上げるのは単価よりも、返品とクレームです。破れる、糊が残る、倉庫で三か月置くと印字が薄くなる。これらの処理コストは一枚あたりの差額をはるかに超えます。ブランドが容器包装の EPR 申告（スペインの Real Decreto 1055/2022、ドイツの LUCID など）を行う場合、シールの坪量と材質も申告重量に入ります。仕様書に「感熱紙」ではなく坪量を書くべき理由です。",
            "ko": "같은 크기라도 가격 차이는 현색제(무페놀은 비스페놀보다 고가), 점착제(재박리 수성은 범용 핫멜트보다 고가), 라이나리스 여부(이형지 비용은 줄지만 설비 변경 필요)에서 나옵니다. 총비용을 키우는 것은 단가보다 반품과 클레임입니다. 찢어짐, 잔사, 창고에서 석 달 뒤 흐려지는 인쇄는 장당 차액을 훨씬 넘는 처리 비용을 만듭니다. 브랜드가 포장 EPR 신고(스페인 Real Decreto 1055/2022, 독일 LUCID 등)를 한다면 스티커의 평량과 재질도 신고 중량에 들어갑니다. 규격서에 '감열지'가 아니라 평량을 적어야 하는 이유입니다.",
        }),
    ],
    "related": [
        ("index.html", {"zh": "輔料 FAQ 全部文章", "en": "All trims FAQ articles", "fr": "Tous les articles FAQ", "es": "Todos los artículos FAQ", "ja": "副資材 FAQ 全記事", "ko": "부자재 FAQ 전체 글"}),
        ("linerless-labels-release-liner-waste.html", {"zh": "無底紙標籤與離型紙廢棄量", "en": "Linerless labels and release-liner waste", "fr": "Étiquettes sans doublure et déchets de silicone", "es": "Etiquetas sin soporte y residuos de silicona", "ja": "ライナーレスラベルと台紙の廃棄量", "ko": "라이나리스 라벨과 이형지 폐기량"}),
        ("clothing-price-ticket-guide.html", {"zh": "服裝價格吊牌與貼紙規格", "en": "Garment price ticket and sticker specs", "fr": "Tickets de prix et autocollants textile", "es": "Tickets de precio y pegatinas de prenda", "ja": "衣料の価格札とシールの仕様", "ko": "의류 가격표와 스티커 규격"}),
        ("garment-label-adhesive-types-guide.html", {"zh": "服裝標籤膠種怎麼選", "en": "Choosing an adhesive for garment labels", "fr": "Choisir la colle d'une étiquette textile", "es": "Elegir adhesivo para etiquetas de prenda", "ja": "衣料ラベルの粘着剤の選び方", "ko": "의류 라벨 점착제 선택"}),
    ],
    "cta": {
        "p": {"zh": "需要無酚熱感貼紙、可移除膠或無底紙方案？把卷寬、克重與年度用量發給我們，我們附上顯色劑與膠種的檢驗資料一起回。",
              "en": "Need phenol-free thermal stock, removable adhesive or a linerless format? Send roll width, grammage and annual volume; we reply with developer and adhesive test data attached.",
              "fr": "Besoin de papier thermique sans phénol, de colle détachable ou d'un format sans doublure ? Envoyez largeur, grammage et volume annuel ; nous répondons avec les essais du révélateur et de la colle.",
              "es": "¿Necesita papel térmico sin fenol, adhesivo removible o formato sin soporte? Envíe ancho, gramaje y volumen anual; respondemos con los ensayos de revelador y adhesivo.",
              "ja": "無フェノール感熱紙、再剥離粘着、ライナーレスが必要ですか。巻幅・坪量・年間数量をお知らせください。顕色剤と粘着剤の試験データを添えて回答します。",
              "ko": "무페놀 감열지, 재박리 점착제, 라이나리스 형식이 필요하십니까. 롤 폭, 평량, 연간 수량을 보내주시면 현색제와 점착제 시험 데이터를 첨부해 답변드립니다."},
        "btn": {"zh": "取得規格與報價 →", "en": "Request specs and a quote →", "fr": "Demander la fiche et un devis →", "es": "Solicitar ficha y cotización →", "ja": "仕様と見積もりを依頼 →", "ko": "규격과 견적 요청 →"},
    },
}

print(lib.build(art))
