# -*- coding: utf-8 -*-
"""2026-11-24 08:00 第一篇：服裝輔料功能分類清單（英文主稿，zh/fr/es/ja/ko 从英文翻译）"""

SLUG = "garment-trims-category-list-guide.html"
CAT = {"zh": "輔料基礎", "en": "Trims Basics", "fr": "Bases des accessoires",
       "es": "Fundamentos de accesorios", "ja": "副資材の基本", "ko": "부자재 기초"}
TITLE = {
    "zh": "服裝輔料分類大全：八類清單與選型要點 | TAGE",
    "en": "Types of Garment Trims: The Complete List by Function | TAGE",
    "fr": "Types d'accessoires de confection : la liste complète par fonction | TAGE",
    "es": "Tipos de accesorios de confección: la lista completa por función | TAGE",
    "ja": "衣料用副資材の種類：機能別の完全リスト | TAGE",
    "ko": "의류 부자재 종류: 기능별 완전 목록 | TAGE",
}
DESC = {
    "zh": "服裝輔料按功能分八類：閉合、結構、標識吊牌、懸掛零售、彈性織帶、裝飾、包裝與功能安全，每類附關鍵規格與負責人。",
    "en": "Every garment trim sorted by function: closures, structure, labels, hang tags, retail, elastic, decoration, packaging, plus the number buyers must write down.",
    "fr": "Tous les accessoires de confection classés par fonction : fermetures, structure, étiquettes, étiquettes pendantes, élastiques, décoration, emballage.",
    "es": "Todos los accesorios de confección ordenados por función: cierres, estructura, etiquetas, colgantes, elásticos, decoración, embalaje y seguridad.",
    "ja": "衣料用副資材を機能別に 8 分類。閉合、構造、表示ラベル、下げ札、伸縮テープ、装飾、包装、機能安全と、仕様書に書く数値を整理します。",
    "ko": "의류 부자재를 기능별 여덟 가지로 분류했습니다. 여밈, 구조, 라벨, 행택, 신축 테이프, 장식, 포장, 기능 안전과 사양서에 적어야 할 수치.",
}
H1 = {
    "zh": "服裝輔料分類大全：為什麼按功能分類比按材質更管用",
    "en": "Types of Garment Trims: Why You Should Sort Them by Function, Not Material",
    "fr": "Types d'accessoires de confection : pourquoi trier par fonction, pas par matière",
    "es": "Tipos de accesorios de confección: por qué ordenarlos por función y no por material",
    "ja": "衣料用副資材の種類：素材ではなく機能で分類すべき理由",
    "ko": "의류 부자재 종류: 소재가 아니라 기능으로 분류해야 하는 이유",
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
        "服裝輔料通常是照著一份傳承下來的清單在買。清單把材質和功能混在一起——金屬、塑膠、紙——於是沒有人注意到洗水標和膠袋是由不同的人、在不同日期核准的。按功能而不是按材質分類能解決這個問題：每一組只有一個責任方、一組要簽核的數字、一種失敗方式。這份指南列出我們在每一份 BOM 上都會看到的八個功能分組、各組包含哪些輔料，以及規格書裡絕不該漏掉的那一個數字。",
        "Garment trims are usually bought from a list somebody inherited. That list mixes material with function — metal, plastic, paper — so nobody notices that the care label and the poly bag were approved by different people on different dates. Sorting by function instead of material fixes this: one group, one owner, one set of numbers to sign off, one failure mode. This guide lists the eight functional groups that appear in every BOM, the trims that belong in each, and the single number that should never be missing from the specification.",
        "On achète les accessoires de confection à partir d'une liste héritée. Cette liste mélange matières et fonctions — métal, plastique, papier — si bien que personne ne remarque que l'étiquette d'entretien et le sachet polyéthylène ont été validés par des personnes différentes, à des dates différentes. Trier par fonction plutôt que par matière règle le problème : un groupe, un responsable, un jeu de chiffres à valider, un mode de défaillance. Ce guide présente les huit groupes fonctionnels présents dans toute nomenclature, les accessoires qu'ils contiennent et le chiffre qui ne doit jamais manquer au cahier des charges.",
        "Los accesorios de confección se compran a partir de una lista heredada. Esa lista mezcla materiales y funciones —metal, plástico, papel—, de modo que nadie advierte que la etiqueta de cuidado y la bolsa de polietileno las aprobaron personas distintas en fechas distintas. Ordenar por función y no por material resuelve el problema: un grupo, un responsable, un juego de cifras que aprobar y un modo de fallo. Esta guía presenta los ocho grupos funcionales que aparecen en toda lista de materiales, los accesorios que incluyen y la cifra que nunca debe faltar en la ficha técnica.",
        "衣料用副資材は、たいてい誰かから引き継いだリストで発注されています。そのリストは素材と機能が混ざり、金属・プラスチック・紙という括りになっているため、洗濯表示ラベルとポリ袋を別の人が別の日に承認していることに誰も気づきません。素材ではなく機能で分類すれば解決します。1 グループにつき責任者は 1 人、承認すべき数値も 1 組、故障の仕方も 1 種類になります。本稿では、どの BOM にも現れる 8 つの機能グループと、そこに属する副資材、そして仕様書から絶対に落としてはいけない数値を整理します。",
        "의류 부자재는 대개 누군가에게 물려받은 목록으로 구매합니다. 그 목록은 소재와 기능이 뒤섞여 금속, 플라스틱, 종이로 묶여 있어서, 케어라벨과 폴리백을 서로 다른 사람이 다른 날짜에 승인한다는 사실을 아무도 눈치채지 못합니다. 소재가 아니라 기능으로 분류하면 해결됩니다. 그룹마다 책임자가 하나, 승인할 수치가 한 세트, 고장 방식이 하나가 됩니다. 이 글은 어떤 BOM에서나 보이는 여덟 개 기능 그룹과 각 그룹의 부자재, 그리고 사양서에서 절대 빠져서는 안 되는 숫자를 정리합니다.",
    )),

    ("h2", d("一、八個功能分組，不是八種材質",
             "1. Eight Functional Groups, Not Eight Materials",
             "1. Huit groupes fonctionnels, pas huit matières",
             "1. Ocho grupos funcionales, no ocho materiales",
             "1. 8 つの機能グループ、8 つの素材ではない",
             "1. 여덟 개 소재가 아니라 여덟 개 기능 그룹")),

    ("p", d(
        "按材質排的 BOM 看起來整齊，卻把責任藏了起來；按功能排的 BOM 會告訴你誰簽核。下面八組涵蓋一件衣服真正需要的東西，落在這八組之外的，要麼屬於衣服本身，要麼屬於零售道具。分成八組還有一個好處：同一組的輔料通常共用一個顏色標準與一次簽核會議，漏掉一項就等於整組重開一次會。",
        "A BOM sorted by material looks tidy and hides responsibility. A BOM sorted by function tells you who signs off. The eight groups below cover what a garment actually needs; anything outside them belongs either to the garment itself or to the retail fixture. There is a second benefit: trims in the same group usually share one colour standard and one approval meeting, so a missing line means reopening the whole group.",
        "Une nomenclature triée par matière paraît nette et cache les responsabilités. Triée par fonction, elle indique qui valide. Les huit groupes ci-dessous couvrent ce dont un vêtement a réellement besoin ; ce qui reste en dehors appartient soit au vêtement lui-même, soit au présentoir du point de vente. Second avantage : les accessoires d'un même groupe partagent souvent une seule référence couleur et une seule réunion de validation, si bien qu'une ligne oubliée fait rouvrir tout le groupe.",
        "Una lista ordenada por material parece limpia y esconde responsabilidades. Ordenada por función, dice quién aprueba. Los ocho grupos siguientes cubren lo que una prenda necesita de verdad; lo que queda fuera pertenece a la prenda misma o al expositor de la tienda. Hay una segunda ventaja: los accesorios de un mismo grupo suelen compartir una referencia de color y una sola reunión de aprobación, así que una línea olvidada obliga a reabrir el grupo entero.",
        "素材順に並べた BOM は見た目が整う代わりに責任を隠します。機能順に並べれば、誰が承認するかが分かります。以下の 8 グループで、衣服が実際に必要とするものはほぼ網羅できます。ここに入らないものは、衣服本体か店頭什器のどちらかに属します。もう 1 つ利点があります。同じグループの副資材は色基準と承認会議を共有することが多く、1 行抜けるとグループ全体をやり直すことになります。",
        "소재순으로 정리한 BOM은 깔끔해 보이지만 책임을 감춥니다. 기능순으로 정리하면 누가 승인하는지가 보입니다. 아래 여덟 그룹이면 의류가 실제로 필요로 하는 것을 거의 덮습니다. 여기에 들지 않는 것은 의류 본체나 매장 집기 쪽에 속합니다. 장점이 하나 더 있습니다. 같은 그룹의 부자재는 대개 색 기준과 승인 회의를 공유하므로, 한 줄이 빠지면 그룹 전체를 다시 열어야 합니다.",
    )),

    ("table", {
        "head": [
            d("功能分組", "Group", "Groupe", "Grupo", "グループ", "그룹"),
            d("典型輔料", "Typical trims", "Accessoires typiques", "Accesorios típicos", "代表的な副資材", "대표 부자재"),
            d("規格書必寫的數字", "The number to write down", "Le chiffre à écrire", "La cifra que hay que escribir", "仕様書に書く数値", "사양서에 써야 하는 수치"),
        ],
        "rows": [
            [
                d("閉合與固定", "Closure and fastening", "Fermeture", "Cierre y sujeción", "閉合・固定", "여밈과 고정"),
                d("拉鍊、鈕扣、四合扣、風紀扣帶、魔術貼", "zippers, buttons, snap fasteners, hook-and-eye tape, hook-and-loop",
                  "fermetures à glissière, boutons, pressions, agrafes, velcro", "cremalleras, botones, broches de presión, corchetes, velcro",
                  "ファスナー、ボタン、スナップ、ホックテープ、面ファスナー", "지퍼, 단추, 스냅, 고리 단추 테이프, 벨크로"),
                d("拉脫力 N", "pull-off strength in N", "force d'arrachement en N", "resistencia al desgarre en N",
                  "引張強度 N", "인장강도 N"),
            ],
            [
                d("結構與加固", "Structure and reinforcement", "Structure et renfort", "Estructura y refuerzo", "構造・補強", "구조와 보강"),
                d("黏合襯、嵌條、肩墊、後領織帶、鬆緊腰頭", "fusible interlining, piping, shoulder pads, back-neck tape, elastic waistband",
                  "thermocollante, passepoil, épaulettes, ruban d'encolure, ceinture élastique", "entretela termofijable, vivo, hombreras, cinta de cogote, cintura elástica",
                  "接着芯、パイピング、肩パッド、後ろ襟テープ、ゴムウエスト", "접착심지, 파이핑, 숄더패드, 뒤목 테이프, 고무 허리밴드"),
                d("克重 g/m² 加工收縮率 %", "g/m² plus shrinkage %", "g/m² et retrait en %", "g/m² y merma en %",
                  "g/m² と収縮率 %", "g/m²와 수축률 %"),
            ],
            [
                d("標識與標籤", "Identification and labelling", "Identification et étiquetage", "Identificación y etiquetado", "表示・ラベル", "표시와 라벨"),
                d("主嘜、洗水標、尺碼標、熱轉印標、條碼貼", "woven main label, care label, size label, heat transfer label, barcode sticker",
                  "étiquette principale tissée, étiquette d'entretien, étiquette de taille, transfert thermique, code-barres",
                  "etiqueta principal tejida, etiqueta de cuidado, etiqueta de talla, transfer térmico, código de barras",
                  "織りネーム、洗濯表示ラベル、サイズ表示、熱転写ラベル、バーコードラベル", "직조 메인 라벨, 케어라벨, 사이즈 라벨, 열전사 라벨, 바코드 스티커"),
                d("成分用語加洗護標準", "fibre content wording plus care standard", "libellé de composition et norme d'entretien",
                  "texto de composición y norma de cuidado", "混用率の文言と取扱表示の規格", "혼용률 문구와 취급 표시 규격"),
            ],
            [
                d("懸掛與零售", "Hanging and retail", "Suspension et détail", "Colgado y retail", "吊り下げ・店頭", "걸이와 매장"),
                d("吊牌、吊繩或膠針、價標、防盜標、歐孔", "hang tag, string or plastic fastener, price ticket, security tag, euro hole",
                  "étiquette pendante, fil ou fixation plastique, étiquette de prix, antivol, oeillet euro", "etiqueta colgante, hilo o precinto, etiqueta de precio, etiqueta antirrobo, ojal euro",
                  "下げ札、紐またはプラスチック止め、価格タグ、防盗タグ、ユーロ穴", "행택, 끈 또는 플라스틱 고정구, 가격표, 도난방지 태그, 유로 홀"),
                d("吊牌尺寸 mm 加固定方式", "tag size in mm plus attachment type", "dimensions en mm et type de fixation",
                  "medidas en mm y tipo de sujeción", "下げ札サイズ mm と取付方法", "행택 크기 mm와 부착 방식"),
            ],
            [
                d("彈性與織帶", "Elastic and tape", "Élastiques et rubans", "Elásticos y cintas", "伸縮・テープ", "신축과 테이프"),
                d("梭織與針織鬆緊帶、織帶、緞帶、包邊條", "woven and knitted elastic, webbing, ribbon, binding tape",
                  "élastiques tissés et tricotés, sangle, ruban, biais", "elásticos tejidos y de punto, cincha, cinta, bies",
                  "織ゴム・編ゴム、ウェビング、リボン、バイアステープ", "직조·편직 고무밴드, 웨빙, 리본, 바이어스 테이프"),
                d("寬度 mm 加回彈率 %", "width in mm plus recovery %", "largeur en mm et récupération en %",
                  "ancho en mm y recuperación en %", "幅 mm と伸び回復率 %", "폭 mm와 회복률 %"),
            ],
            [
                d("裝飾", "Decoration", "Décoration", "Decoración", "装飾", "장식"),
                d("繡花、布章、花邊、流蘇、珠片、燙鑽", "embroidery, patches, lace, fringe, sequins, hotfix stones",
                  "broderie, écussons, dentelle, franges, sequins, strass à chaud", "bordado, parches, encaje, flecos, lentejuelas, pedrería termoadhesiva",
                  "刺しゅう、ワッペン、レース、フリンジ、スパンコール、ホットフィックス", "자수, 패치, 레이스, 프린지, 스팽글, 핫픽스 스톤"),
                d("針密或每 cm² 粒數", "stitch density or stones per cm²", "densité de points ou strass par cm²",
                  "densidad de puntadas o piedras por cm²", "針密度または 1 cm² あたりの粒数", "바늘 밀도 또는 cm²당 스톤 수"),
            ],
            [
                d("包裝", "Packaging", "Emballage", "Embalaje", "包装", "포장"),
                d("膠袋、紙袋、快遞袋、頭卡、雪梨紙、乾燥劑", "poly bag, paper bag, mailer, header card, tissue paper, desiccant",
                  "sachet plastique, sac papier, pochette d'expédition, carte d'en-tête, papier de soie, dessiccant",
                  "bolsa de plástico, bolsa de papel, sobre de envío, cabecera, papel de seda, desecante",
                  "ポリ袋、紙袋、メーラー、ヘッダーカード、薄葉紙、乾燥剤", "폴리백, 종이백, 메일러, 헤더카드, 박엽지, 건조제"),
                d("厚度 µm 或克重 g/m²", "thickness in µm or g/m²", "épaisseur en µm ou g/m²", "espesor en µm o g/m²",
                  "厚さ µm または g/m²", "두께 µm 또는 g/m²"),
            ],
            [
                d("功能與安全", "Functional and safety", "Fonctionnel et sécurité", "Funcional y seguridad", "機能・安全", "기능과 안전"),
                d("反光條、阻燃輔料、抗菌整理、檢針要求", "reflective tape, FR trim, antibacterial finish, needle-detection requirement",
                  "bande réfléchissante, accessoire ignifuge, finition antibactérienne, exigence de détection d'aiguille",
                  "cinta reflectante, accesorio ignífugo, acabado antibacteriano, requisito de detección de aguja",
                  "反射テープ、難燃副資材、抗菌加工、針検出の要件", "반사 테이프, 난연 부자재, 항균 가공, 바늘 검출 요건"),
                d("宣稱所依據的標準", "the standard the claim rests on", "la norme sur laquelle repose l'allégation",
                  "la norma en que se basa la declaración", "根拠となる規格", "근거가 되는 규격"),
            ],
        ],
    }),

    ("h2", d("二、標識類：被當成印刷品的那一組",
             "2. Identification Labels: The Group Mistaken for Printing",
             "2. Étiquettes : le groupe que l'on prend pour de l'imprimerie",
             "2. Etiquetas: el grupo que se confunde con impresión",
             "2. 表示ラベル：印刷物と誤解されるグループ",
             "2. 표시 라벨: 인쇄물로 오해받는 그룹")),

    ("p", d(
        "標籤看起來像印刷品，報價也像印刷品，但它其實是法律文件。歐盟的纖維成分必須依 (EU) 1007/2011 標示，洗護符號依 EN ISO 3758；美國的成分與洗護規則來自 FTC 的紡織品規定，童裝還要加追蹤標。實務上的結論是：標識組是唯一「改一句文案就等於改合規」的一組，所以不該由排版吊牌的人順手修改。",
        "Labels look like printing and are quoted like printing, but they are legal documents. In the EU, fibre composition must be stated under Regulation (EU) 1007/2011 and care symbols follow EN ISO 3758; in the US, content and care rules come from the FTC textile regulations, and children's items add a tracking label. The practical consequence: this is the only group where editing a sentence changes compliance, so it should never be edited by whoever is laying out the hang tag.",
        "Une étiquette ressemble à de l'imprimerie et se chiffre comme telle, mais c'est un document juridique. Dans l'Union européenne, la composition des fibres doit être indiquée conformément au règlement (UE) 1007/2011 et les symboles d'entretien suivent l'EN ISO 3758 ; en France, le Code de la consommation encadre les mentions obligatoires et impose que l'étiquetage soit rédigé en français. Conséquence pratique : c'est le seul groupe où modifier une phrase modifie la conformité, et il ne doit donc jamais être retouché par la personne qui met en page l'étiquette pendante.",
        "Una etiqueta parece impresión y se cotiza como impresión, pero es un documento legal. En la Unión Europea la composición de fibras debe indicarse conforme al Reglamento (UE) 1007/2011 y los símbolos de cuidado siguen la UNE-EN ISO 3758; en España la información obligatoria del etiquetado debe figurar en castellano. Consecuencia práctica: es el único grupo donde cambiar una frase cambia el cumplimiento, así que nunca debe retocarlo quien maqueta la etiqueta colgante.",
        "ラベルは印刷物のように見え、印刷物のように見積もられますが、法的な文書です。EU では繊維組成を規則 (EU) 1007/2011 に基づいて表示し、取扱い絵表示は EN ISO 3758 に従います。日本では家庭用品品質表示法により、組成（混用率）と取扱表示が義務づけられています。実務上の結論は明快です。文言を 1 つ変えると適合性が変わるのはこのグループだけで、下げ札をレイアウトしている人がついでに直してよい場所ではありません。",
        "라벨은 인쇄물처럼 보이고 인쇄물처럼 견적이 나오지만 법적 문서입니다. EU에서는 섬유 조성을 규정 (EU) 1007/2011에 따라 표시하고 취급 기호는 EN ISO 3758을 따릅니다. 한국에서는 전기용품 및 생활용품 안전관리법에 따라 품질 표시(혼용률과 취급 방법)가 의무입니다. 실무적 결론은 분명합니다. 문장 하나를 바꾸면 적합성이 바뀌는 유일한 그룹이므로, 행택을 조판하는 사람이 옆에서 고쳐서는 안 됩니다.",
    )),

    ("ul", [
        d("主嘜：品牌標記與尺碼，不承擔合規聲明", "Main label: brand mark and size, carrying no compliance claim",
          "Étiquette principale : marque et taille, sans allégation de conformité",
          "Etiqueta principal: marca y talla, sin declaración de cumplimiento",
          "織りネーム：ブランド表示とサイズのみ。適合性の主張は載せない",
          "메인 라벨: 브랜드 표시와 사이즈만. 적합성 주장은 넣지 않는다"),
        d("洗水標：纖維成分加上洗、漂、乾、熨、專業護理五類符號",
          "Care label: fibre content plus the five symbol families for wash, bleach, dry, iron and professional care",
          "Étiquette d'entretien : composition des fibres et les cinq familles de symboles de lavage, blanchiment, séchage, repassage et entretien professionnel",
          "Etiqueta de cuidado: composición de fibras y las cinco familias de símbolos de lavado, blanqueo, secado, planchado y cuidado profesional",
          "洗濯表示ラベル：組成（混用率）と、洗濯・漂白・乾燥・アイロン・専門処理の 5 種類の絵表示",
          "케어라벨: 혼용률과 세탁·표백·건조·다림질·전문 관리의 취급 표시 기호"),
        d("尺碼標：用市場習慣的尺碼體系，不要直譯",
          "Size label: the size system the market expects, not a translation of one",
          "Étiquette de taille : le système de tailles attendu sur le marché (34 à 48 pour la femme en France), pas une traduction littérale",
          "Etiqueta de talla: el sistema que espera el mercado (tallas 34 a 48 en mujer en España), no una traducción literal",
          "サイズ表示：市場が慣れているサイズ体系（日本なら サイズ S〜3L や 号）を使い、直訳しない",
          "사이즈 라벨: 시장이 쓰는 사이즈 체계(한국은 90·100 같은 호수나 S~XL)를 쓰고 직역하지 않는다"),
        d("價標：零售端使用，通常在當地印，避免為滯銷庫存付運費",
          "Price ticket: a retail tool, usually printed locally so dead stock does not travel twice",
          "Étiquette de prix : outil de détail, souvent imprimée localement pour ne pas faire voyager deux fois les invendus",
          "Etiqueta de precio: herramienta de tienda, a menudo impresa localmente para no transportar dos veces el stock parado",
          "価格タグ：店頭用で、多くは現地で印刷し、売れ残り在庫を二度運ばない",
          "가격표: 매장용이며 대개 현지에서 인쇄해 재고를 두 번 운송하지 않는다"),
        d("條碼貼：GTIN 加批次，量產前先驗到合格等級",
          "Barcode sticker: GTIN plus batch, verified to an acceptable grade before mass printing",
          "Étiquette code-barres : GTIN et lot, vérifiée à un grade acceptable avant l'impression de masse",
          "Etiqueta de código de barras: GTIN y lote, verificada a un grado aceptable antes de la impresión masiva",
          "バーコードラベル：GTIN とロット。量産前に合格グレードまで検証する",
          "바코드 스티커: GTIN과 로트. 양산 전에 합격 등급까지 검증한다"),
    ]),

    ("h2", d("三、閉合與結構：便宜的輔料怎麼變貴",
             "3. Closure and Structure: How a Cheap Trim Gets Expensive",
             "3. Fermetures et structure : comment un accessoire bon marché coûte cher",
             "3. Cierres y estructura: cómo un accesorio barato se vuelve caro",
             "3. 閉合と構造：安い副資材が高くつく理由",
             "3. 여밈과 구조: 저렴한 부자재가 비싸지는 방식")),

    ("p", d(
        "一條拉鍊失效，整件衣服就下架；一塊襯布縮 3%，整批貨就變形。這兩者都由容易寫進規格、也容易被跳過的數字決定。每一個閉合件要拉脫力（牛頓），每一塊黏合襯要克重 g/m² 加上貼合溫度下的收縮率。40 g/m² 和 60 g/m² 的襯布在樣布冊上長得一樣，洗過一次 40 °C 之後就完全不同。",
        "A zipper that fails takes the garment off the rail; an interlining that shrinks 3 % takes the whole lot out of shape. Both are decided by numbers that are easy to put in a specification and easy to skip. Ask for pull-off strength in newtons for every closure, and for g/m² plus shrinkage at the fusing temperature for every fusible. A 40 g/m² interlining and a 60 g/m² one look identical in a swatch book and behave completely differently after one wash at 40 °C.",
        "Une fermeture qui lâche retire le vêtement du portant ; une thermocollante qui se rétracte de 3 % déforme tout le lot. L'un et l'autre dépendent de chiffres faciles à écrire au cahier des charges et faciles à oublier. Exigez une force d'arrachement en newtons pour chaque fermeture, et un grammage en g/m² avec le retrait à la température de collage pour chaque thermocollante. Une thermocollante de 40 g/m² et une de 60 g/m² sont identiques dans un nuancier et se comportent autrement après un lavage à 40 °C.",
        "Una cremallera que falla retira la prenda del expositor; una entretela que encoge un 3 % deforma todo el lote. Ambas cosas dependen de cifras fáciles de escribir en una ficha técnica y fáciles de omitir. Pida resistencia al desgarre en newtons para cada cierre y gramaje en g/m² con la merma a la temperatura de termofijado para cada entretela. Una entretela de 40 g/m² y otra de 60 g/m² son idénticas en un muestrario y se comportan de forma distinta tras un lavado a 40 °C.",
        "ファスナーが壊れれば商品は店頭から下ろされ、接着芯が 3 % 縮めばロット全体が型崩れします。どちらも仕様書に書きやすく、飛ばしやすい数値で決まります。閉合部品には引張強度を N で、接着芯には g/m² と接着温度での収縮率を要求してください。40 g/m² と 60 g/m² の芯地は見本帳では同じに見え、40 °C で 1 回洗濯した後の挙動はまったく違います。",
        "지퍼 하나가 고장 나면 의류가 매대에서 내려가고, 심지가 3 % 줄면 로트 전체가 형태를 잃습니다. 둘 다 사양서에 쓰기 쉽고 빠뜨리기 쉬운 수치로 결정됩니다. 모든 여밈 부품에는 인장강도를 N으로, 모든 접착심지에는 g/m²와 접착 온도에서의 수축률을 요구하세요. 40 g/m²와 60 g/m² 심지는 견본집에서는 같아 보이지만 40 °C 세탁 한 번 뒤에는 완전히 다르게 거동합니다.",
    )),

    ("callout", d(
        "第一次下單的經驗法則：凡是承受拉力的輔料（閉合件、背帶、吊繩），採購單上一定要有數值化的強度；凡是會改變尺寸的輔料（鬆緊帶、襯布、織帶），規格要寫 mm 公差並附一次測試洗滌。",
        "A rule of thumb for a first order: any trim that carries load (closures, straps, hang tag strings) gets a numeric strength value on the purchase order; any trim that changes dimension (elastic, interlining, tape) gets a tolerance in mm and one test wash.",
        "Règle simple pour une première commande : tout accessoire qui travaille en traction (fermetures, sangles, fils d'étiquette) doit porter une valeur de résistance chiffrée sur le bon de commande ; tout accessoire qui change de dimensions (élastique, thermocollante, ruban) doit porter une tolérance en mm et un lavage d'essai.",
        "Regla práctica para un primer pedido: todo accesorio que trabaja a tracción (cierres, cinchas, hilos de etiqueta) lleva un valor de resistencia numérico en el pedido; todo accesorio que cambia de dimensión (elástico, entretela, cinta) lleva una tolerancia en mm y un lavado de ensayo.",
        "初回発注の経験則です。引張りがかかる副資材（閉合部品、ストラップ、下げ札の紐）は発注書に強度の数値を必ず入れます。寸法が変わる副資材（ゴムテープ、芯地、テープ）は mm 単位の公差と試験洗濯 1 回を仕様に加えます。",
        "첫 주문의 경험칙입니다. 인장을 받는 부자재(여밈 부품, 스트랩, 행택 끈)는 발주서에 강도 수치를 반드시 넣고, 치수가 변하는 부자재(고무밴드, 심지, 테이프)는 mm 단위 공차와 시험 세탁 1회를 사양에 넣습니다.",
    )),

    ("h2", d("四、包裝：唯一由客戶打分的輔料",
             "4. Packaging: The Only Trim the Customer Grades",
             "4. Emballage : le seul accessoire noté par le client",
             "4. Embalaje: el único accesorio que puntúa el cliente",
             "4. 包装：顧客が評価する唯一の副資材",
             "4. 포장: 고객이 평가하는 유일한 부자재")),

    ("p", d(
        "其他輔料都由工廠檢驗，只有包裝是由拆包裹的人檢驗，而那個判斷會在品檢報告之前就變成評價。決定體驗的通常只有兩個數字：膠袋厚度（µm），它決定袋子摸起來像袋子還是一層膜；以及印刷標記，它決定包裹看起來是「發出來的」還是「寄出來的」。",
        "Every other trim is inspected by the factory. Packaging is inspected by the person who opens the parcel, and that judgement becomes a review before the quality report arrives. Two numbers decide most of the experience: bag thickness in micrometres, which settles whether the bag feels like a bag or a film, and the printed mark, which is what makes a parcel look dispatched rather than merely shipped.",
        "Tous les autres accessoires sont contrôlés par l'usine. L'emballage est contrôlé par la personne qui ouvre le colis, et ce jugement devient un avis client avant même que le rapport qualité n'arrive. Deux chiffres décident de l'essentiel : l'épaisseur du sachet en micromètres, qui fait qu'il ressemble à un sachet ou à un film, et le marquage imprimé, qui fait qu'un colis semble expédié plutôt que simplement transporté.",
        "Todos los demás accesorios los inspecciona la fábrica. El embalaje lo inspecciona quien abre el paquete, y ese juicio se convierte en una reseña antes de que llegue el informe de calidad. Dos cifras deciden casi todo: el espesor de la bolsa en micrómetros, que determina si parece una bolsa o un film, y el marcado impreso, que hace que un paquete parezca despachado y no solo enviado.",
        "他の副資材は工場が検査しますが、包装を検査するのは荷物を開ける人であり、その判断は品質報告書より先にレビューになります。体験の大半は 2 つの数値で決まります。袋の厚さ（µm）は袋らしく感じるかフィルムのように感じるかを、印刷表示は「発送された」荷物に見えるか「ただ運ばれた」荷物に見えるかを決めます。",
        "다른 부자재는 공장이 검사하지만 포장은 택배를 여는 사람이 검사하고, 그 판단은 품질 보고서보다 먼저 리뷰가 됩니다. 경험의 대부분은 두 수치로 결정됩니다. 봉투 두께(µm)는 봉투처럼 느껴지는지 필름처럼 느껴지는지를, 인쇄 표시는 발송된 택배인지 그냥 운송된 택배인지를 결정합니다.",
    )),

    ("h2", d("五、第一份 BOM 幾乎一定會漏的三項",
             "5. Three Items Missing From Almost Every First BOM",
             "5. Trois lignes absentes de presque toute première nomenclature",
             "5. Tres líneas que faltan en casi toda primera lista de materiales",
             "5. 最初の BOM でほぼ必ず抜ける 3 項目",
             "5. 첫 BOM에서 거의 반드시 빠지는 세 항목")),

    ("p", d("我們每天都在看客人寄來的 BOM，同樣三行反覆缺席。",
            "We read incoming BOMs for a living, and the same three lines are missing again and again.",
            "Nous lisons des nomenclatures toute la journée, et les trois mêmes lignes manquent systématiquement.",
            "Leemos listas de materiales a diario, y las mismas tres líneas faltan una y otra vez.",
            "当社は日々、送られてくる BOM を確認していますが、同じ 3 行が繰り返し抜けています。",
            "저희는 매일 들어오는 BOM을 검토하는데, 늘 같은 세 줄이 빠져 있습니다.")),

    ("ul", [
        d("備用鈕扣袋與它自己的標籤：成本極低，卻是客人第一個找的東西",
          "Spare button bag with its own label: nearly free to add, and the first thing a customer reaches for",
          "Le sachet de boutons de rechange avec sa propre étiquette : presque gratuit, et la première chose que le client cherche",
          "La bolsa de botones de repuesto con su propia etiqueta: casi gratis y lo primero que busca el cliente",
          "予備ボタン袋とその専用ラベル。ほとんどコストがかからず、お客様が最初に探すもの",
          "여분 단추 봉투와 그 전용 라벨. 거의 비용이 들지 않지만 고객이 가장 먼저 찾는 것"),
        d("洗水標的第二語言：法國、西班牙、日本、韓國等市場期待本地語言，只寫英文不合格",
          "A second care label language: France, Spain, Japan and Korea expect the wording in the local language, and English alone will not pass",
          "Une deuxième langue sur l'étiquette d'entretien : la France, l'Espagne et le Japon exigent les mentions dans la langue du marché, l'anglais seul ne suffit pas",
          "Un segundo idioma en la etiqueta de cuidado: España y los mercados latinoamericanos exigen la información obligatoria en la lengua del mercado; el inglés solo no basta",
          "洗濯表示の 2 言語目。日本市場では家庭用品品質表示法に基づく日本語の品質表示が前提で、英語だけでは通りません",
          "케어라벨 두 번째 언어. 한국 시장은 전기용품 및 생활용품 안전관리법에 따른 한국어 품질 표시가 전제이므로 영어만으로는 통과되지 않습니다"),
        d("乾燥劑與膠袋透氣孔要一起決定：只有其一，結果不是悶住濕氣就是讓濕氣進來",
          "Desiccant and bag venting decided together: one without the other either traps moisture or lets it in",
          "Dessiccant et ventilation du sachet décidés ensemble : l'un sans l'autre emprisonne l'humidité ou la laisse entrer",
          "Desecante y ventilación de la bolsa decididos juntos: uno sin el otro atrapa la humedad o la deja entrar",
          "乾燥剤と袋の通気孔は同時に決める。片方だけでは湿気を閉じ込めるか、逆に入れます",
          "건조제와 봉투 통기공은 함께 결정. 하나만 있으면 습기를 가두거나 반대로 들여보냅니다"),
    ]),

    ("h2", d("六、從清單到規格書：六個欄位就夠",
             "6. From List to Specification: Six Fields Are Enough",
             "6. De la liste au cahier des charges : six champs suffisent",
             "6. De la lista a la ficha técnica: bastan seis campos",
             "6. リストから仕様書へ：6 項目で足りる",
             "6. 목록에서 사양서로: 여섯 항목이면 충분")),

    ("p", d(
        "一行輔料在不需要追問的情況下就能報價，需要六個欄位：料號與版次、材質與等級或克重、尺寸（mm，含公差）、顏色基準與可接受的 Delta E、包裝數量與外箱數、以及驗收測試與依據標準。再加上核准人與核准日期，這份清單就變成一份管控文件——也是輔料訂單從「對話」變成「可比較」的那一刻。",
        "A trim line can be quoted without a follow-up email once it carries six fields: reference and revision, material with grade or g/m², size in mm with tolerance, colour reference with an acceptable Delta E, packing quantity with carton count, and the acceptance test with the standard it rests on. Add the approver's name and the date, and the list becomes a control document. That is also the moment a trim order stops being a conversation and becomes comparable between suppliers.",
        "Une ligne d'accessoire peut être chiffrée sans relance dès qu'elle porte six champs : référence et indice de révision, matière avec le grammage en g/m², dimensions en mm avec tolérance, référence couleur avec un Delta E acceptable, quantité conditionnée et nombre de cartons, et l'essai de réception avec la norme sur laquelle il s'appuie. Ajoutez le nom du valideur et la date : la liste devient un document de contrôle, et la commande cesse d'être une conversation pour devenir comparable entre fournisseurs.",
        "Una línea de accesorio se puede cotizar sin correos de ida y vuelta cuando lleva seis campos: referencia y revisión, material con gramaje en g/m², medidas en mm con tolerancia, referencia de color con un Delta E aceptable, cantidad de empaque y número de cajas, y el ensayo de recepción con la norma en que se basa. Añada el nombre de quien aprueba y la fecha: la lista se convierte en un documento de control y el pedido deja de ser una conversación para volverse comparable entre proveedores.",
        "副資材の 1 行は、6 つの項目が揃えば追加の問い合わせなしで見積もれます。品番と版数、材質とグレードまたは g/m²、mm 単位の寸法と公差、色基準と許容できる Delta E、梱包数量と外装ケース数、そして受入試験とその根拠規格です。承認者名と承認日を加えれば、そのリストは管理文書になります。資材発注が会話ではなく比較できるものになる瞬間でもあります。",
        "부자재 한 줄은 여섯 항목이 갖춰지면 추가 문의 없이 견적이 나옵니다. 품번과 개정 번호, 소재와 등급 또는 g/m², mm 단위 치수와 공차, 색 기준과 허용 Delta E, 포장 수량과 외장 박스 수, 그리고 입고 시험과 그 근거 규격입니다. 승인자 이름과 승인 날짜를 더하면 그 목록은 관리 문서가 되고, 부자재 발주가 대화에서 비교 가능한 것으로 바뀌는 지점입니다.",
    )),
]

RELATED = [
    {"slug": "garment-trims-bom-consumption-guide.html",
     "zh": "輔料 BOM 與用量計算", "en": "Trim BOM and consumption", "fr": "Nomenclature et consommation",
     "es": "Lista de materiales y consumo", "ja": "副資材 BOM と使用量", "ko": "부자재 BOM과 소요량"},
    {"slug": "apparel-trims-spec-sheet-guide.html",
     "zh": "輔料規格書怎麼寫", "en": "How to write a trim spec sheet", "fr": "Rédiger une fiche technique accessoires",
     "es": "Cómo redactar una ficha técnica", "ja": "副資材仕様書の書き方", "ko": "부자재 사양서 작성법"},
    {"slug": "garment-tags-terminology.html",
     "zh": "服裝標籤術語中英對照", "en": "Label and trim terminology", "fr": "Terminologie des étiquettes",
     "es": "Terminología de etiquetas", "ja": "タグ・表示の用語対照", "ko": "라벨 용어 대조"},
]

CTA_P = d("需要把這份清單落成可以直接發出去詢價的規格書？我們可以按你的 BOM 逐項補齊，並標出每一項該由誰簽核。",
          "Need this list turned into a specification you can send out for quotation? We will fill in each line of your BOM and mark who has to approve it.",
          "Besoin de transformer cette liste en cahier des charges envoyable en consultation ? Nous complétons chaque ligne de votre nomenclature et indiquons qui doit la valider.",
          "¿Necesita convertir esta lista en una ficha técnica que pueda enviar a cotizar? Completamos cada línea de su lista de materiales e indicamos quién debe aprobarla.",
          "このリストを、そのまま見積依頼に出せる仕様書にしたい場合はご相談ください。BOM の各行を補完し、誰が承認すべきかを明記します。",
          "이 목록을 바로 견적 요청에 쓸 수 있는 사양서로 만들고 싶다면 문의하세요. BOM의 각 줄을 채우고 누가 승인해야 하는지 표시해 드립니다.")

CTA_BTN = d("取得報價", "Request a quote", "Demander un devis", "Solicitar cotización", "見積もりを依頼", "견적 요청")
