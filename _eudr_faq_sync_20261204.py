# -*- coding: utf-8 -*-
"""EUDR 样板页同步：给 fr/es/ja/ko/zh 五个语种加 §6 FAQ + FAQPage 结构化数据（真翻译）。
日文版标题不动（已 5.1 名 / CTR 6.6%）。
"""
import json
import os

ROOT = r"C:\Users\micro\taige-website"

# 每语种：(文件路径, 锚点 H2, 章节标题, [(问题, 答案)×3], inLanguage)
DATA = {
    "fr": (r"fr\blog\eu-deforestation-regulation-packaging.html", "<h2>Articles connexes</h2>",
           "6. FAQ EUDR (emballage papier)", "fr", [
        ("Un sac en papier ou une étiquette kraft est-il réellement concerné par l'EUDR ?",
         "En général oui, mais le critère est le code SH, pas l'apparence du produit. Le papier, le carton et les produits imprimés issus de pâte de bois relèvent du groupe « bois », ce qui explique pourquoi les sacs kraft, les étiquettes et les cartons reviennent sans cesse dans les questionnaires acheteurs. Deux exceptions méritent d'être vérifiées : un produit fabriqué uniquement à partir de fibres recyclées a toujours besoin d'une déclaration d'origine défendable, et un sac complexé ou doublé plastique peut relever d'un code différent de celui de la partie papier."),
        ("Quels codes SH et codes TARIC le fournisseur doit-il communiquer ?",
         "Donnez le code par composant, pas par commande : le corps du sac, l'anse, une fenêtre plastique et l'encart imprimé peuvent chacun porter un numéro différent. L'acheteur les rattache ensuite aux lignes TARIC utilisées à l'importation ; un fournisseur capable de fournir cette liste détaillée dès la première demande fait gagner une semaine d'allers-retours. Si vous ne connaissez que le code du sac, dites-le et proposez de confirmer le reste avec le papetier."),
        ("Comment vérifier qu'un fournisseur est réellement prêt pour l'EUDR ?",
         "Demandez trois éléments et observez le délai de réponse : le numéro FSC ou PEFC avec les catégories de produits couvertes, la déclaration du papetier indiquant l'origine des fibres du papier réellement utilisé, et la preuve qu'un numéro de commande peut être relié à un lot de bobine. Un fournisseur qui a fait ce travail répond en une journée ; celui qui a seulement lu un article sur l'EUDR répond par une plaquette commerciale."),
    ]),
    "es": (r"es\blog\eu-deforestation-regulation-packaging.html", "<h2>Artículos relacionados</h2>",
           "6. Preguntas frecuentes sobre EUDR en envases", "es", [
        ("¿Una bolsa de papel o una etiqueta kraft están realmente incluidas en el EUDR?",
         "Normalmente sí, pero el criterio es el código HS, no el aspecto del producto. El papel, el cartón y los impresos derivados de pasta de madera pertenecen al grupo de productos «madera», y por eso las bolsas kraft, las etiquetas y los estuches aparecen una y otra vez en los cuestionarios de compradores. Hay dos excepciones que conviene comprobar: un producto fabricado solo con fibra recuperada sigue necesitando una declaración de origen defendible, y una bolsa laminada o con interior plástico puede llevar un código distinto al de la parte de papel."),
        ("¿Qué códigos HS y TARIC debe facilitar el proveedor?",
         "Dé el código por componente, no por pedido: el cuerpo de la bolsa, el asa, una ventana de plástico y el encarte impreso pueden llevar números distintos. El comprador los cruza después con las líneas TARIC de importación, así que un proveedor que entrega la lista detallada a la primera petición ahorra una semana de correos. Si solo conoce el código de la bolsa, dígalo y ofrezca confirmar el resto con el fabricante de papel."),
        ("¿Cómo comprobar si un proveedor está realmente preparado para el EUDR?",
         "Pida tres cosas y mida el tiempo de respuesta: el número FSC o PEFC con las categorías de producto que cubre, la declaración del fabricante de papel con el origen de la fibra realmente utilizada, y la prueba de que un número de pedido se puede rastrear hasta un lote de bobina. Un proveedor que ya hizo este trabajo responde en un día; el que solo ha leído sobre el EUDR responde con un catálogo."),
    ]),
    "ja": (r"ja\blog\eu-deforestation-regulation-packaging.html", "<h2>関連記事</h2>",
           "6. EUDR 包装のよくある質問", "ja", [
        ("紙袋やクラフト吊り札は本当に EUDR の対象になりますか？",
         "多くの場合は対象です。ただし判断基準は見た目ではなく HS コードです。木材パルプ由来の紙・板紙・印刷物は「木材」の対象グループに入るため、クラフト袋・吊り札・化粧箱がバイヤーの質問票に繰り返し出てきます。確認しておきたい例外は二つあります。再生繊維だけを使った製品でも由来を説明できる資料は必要ですし、ラミネートやプラスチックライナー付きの袋は紙部分とは別のコードになることがあります。"),
        ("HS コードと TARIC コードは何を提供すべきですか？",
         "注文単位ではなく部材単位で出してください。袋本体、持ち手、プラスチック窓、同梱の印刷物はそれぞれ別の番号を持つことがあります。バイヤーはそれを輸入時の TARIC 行に紐づけますので、最初の依頼で明細を出せるサプライヤーは往復一週間分を短縮できます。袋本体のコードしか分からない場合は、その旨を伝えたうえで残りを製紙メーカーに確認すると申し出てください。"),
        ("EUDR に本当に対応できているサプライヤーかどうかは、どう確認しますか？",
         "三つを依頼し、返答の速さを見てください。対象製品カテゴリーが分かる FSC または PEFC の CoC 番号、実際に使う紙の繊維由来を示す製紙メーカーの証明、そして注文番号から原反ロットまで追える証拠です。この作業を済ませているサプライヤーは一日以内に返します。EUDR を記事で読んだだけの相手は、パンフレットで返してきます。"),
    ]),
    "ko": (r"ko\blog\eu-deforestation-regulation-packaging.html", "<h2>관련 기사</h2>",
           "6. EUDR 포장 자주 묻는 질문", "ko", [
        ("종이백이나 크라프트 행택도 실제로 EUDR 대상인가요?",
         "대부분 그렇습니다. 다만 판단 기준은 겉모습이 아니라 HS 코드입니다. 목재 펄프에서 나온 종이, 판지, 인쇄물은 '목재' 대상군에 속하기 때문에 크라프트백, 행택, 케이스가 바이어 설문에 계속 등장합니다. 확인해 볼 예외는 두 가지입니다. 재생 섬유만 쓴 제품도 원산지를 설명할 자료는 필요하고, 라미네이팅이나 플라스틱 라이너가 있는 백은 종이 부분과 다른 코드로 분류될 수 있습니다."),
        ("HS 코드와 TARIC 코드는 무엇을 제공해야 하나요?",
         "주문 단위가 아니라 부품 단위로 주세요. 백 본체, 손잡이, 플라스틱 창, 동봉 인쇄물은 각각 다른 번호를 가질 수 있습니다. 바이어는 이를 수입 시 TARIC 라인에 연결하기 때문에, 첫 요청에 항목별 목록을 주는 공급사는 일주일치 왕복을 줄여 줍니다. 백 코드만 안다면 그렇게 밝히고 나머지는 제지사와 확인하겠다고 제안하세요."),
        ("공급사가 EUDR에 실제로 준비됐는지는 어떻게 확인하나요?",
         "세 가지를 요청하고 응답 속도를 보세요. 대상 제품군이 표시된 FSC 또는 PEFC CoC 번호, 실제 사용하는 종이의 섬유 원산지를 밝힌 제지사 확인서, 그리고 주문번호에서 원단 롯트까지 추적되는 증거입니다. 이 작업을 마친 공급사는 하루 안에 답합니다. EUDR 기사를 읽기만 한 업체는 브로슈어로 답합니다."),
    ]),
    "zh": (r"blog\eu-deforestation-regulation-packaging.html", "<h2>相關文章</h2>",
           "六、EUDR 包裝常見問題", "zh-Hant", [
        ("紙袋或牛皮紙吊牌真的屬於 EUDR 範圍嗎？",
         "多數情況下是，但判斷依據是 HS 編碼，不是外觀。木材紙漿製成的紙、紙板與印刷品屬於「木材」類管制範圍，所以牛皮紙袋、吊牌、紙盒會反覆出現在買家的問卷裡。有兩個例外值得先確認：純回收纖維製成的產品仍需要能說清楚來源的資料；淋膜或內襯塑膠的紙袋，紙材部分與塑膠部分可能適用不同編碼。"),
        ("供應方應該提供哪些 HS 與 TARIC 編碼？",
         "請按部件提供，而不是按整張訂單。袋身、提把、塑膠開窗、隨附印刷品可能各自對應不同編號。買家會再把這些編號對應到進口時使用的 TARIC 稅則，所以能在第一次詢問就給出明細的供應方，等於幫客戶省下一週往返。如果只知道袋身的編碼，直接說明，並提出其餘部分可向造紙廠確認。"),
        ("怎麼判斷一家供應方是否真的準備好 EUDR？",
         "要三樣東西，並觀察回覆速度：標明涵蓋產品類別的 FSC 或 PEFC CoC 編號、標示實際使用紙材纖維來源的造紙廠聲明，以及訂單編號能追溯到原紙捲批號的證據。已經做完這些工作的供應方，一天內就能回覆；只讀過 EUDR 報導的，會回一份產品型錄。"),
    ]),
}

for lang, (rel, anchor, h2, inlang, qas) in DATA.items():
    p = os.path.join(ROOT, rel)
    html = open(p, encoding="utf-8").read()
    if "FAQPage" in html:
        print("跳过（已有 FAQPage）:", rel)
        continue

    # 正文 FAQ 块
    block = ['      <h2>%s</h2>' % h2, ""]
    for q, a in qas:
        block += ["      <h3>%s</h3>" % q, "      <p>%s</p>" % a, ""]
    block = "\n".join(block) + "\n      "

    assert html.count(anchor) == 1, (rel, "锚点不唯一", html.count(anchor))
    html = html.replace(anchor, block + anchor)

    # FAQPage JSON-LD
    ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "@id": "https://taigetag.com/%sblog/eu-deforestation-regulation-packaging.html#faq" % ("" if lang == "zh" else lang + "/"),
        "inLanguage": inlang,
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qas],
    }
    script = '<script type="application/ld+json">\n%s\n</script>\n</head>' % json.dumps(ld, ensure_ascii=False, indent=1)
    assert html.count("</head>") == 1, (rel, "head 不唯一")
    html = html.replace("</head>", script)

    open(p, "w", encoding="utf-8", newline="\n").write(html)
    print("已写入:", rel, "| h3:", html.count("<h3"), "| FAQPage:", html.count("FAQPage"))
