#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""老文章升级 2026-12-05 14:00
A) blog/paper-bag-types.html   —— 补袋型对比表、尺寸参考表、选型长尾段、下单检查清单、5 条 FAQ + FAQPage
B) blog/hang-tag-paper-types.html —— 补「选纸到交货」时间表、3 条 FAQ（交期/多 SKU/开料损耗）+ FAQPage 追加
六语：zh/en/ja/ko/fr/es（de/pt 已于 2026-11-11 下线，禁止写回）
"""
import re, json, sys

LANGS = ['zh', 'en', 'ja', 'ko', 'fr', 'es']
NL = '\r\n'


def esc(v):
    # 属性值转义：& -> &amp;、" -> &quot;；单引号保留（站内既有 href='x' 约定）
    return v.replace('&', '&amp;').replace('"', '&quot;')


def el(tag, vals, cls=None):
    assert len(vals) == 6, (tag, vals)
    attrs = ' '.join('data-%s="%s"' % (l, esc(v)) for l, v in zip(LANGS, vals))
    c = ' class="%s"' % cls if cls else ''
    return '<%s%s %s>%s</%s>' % (tag, c, attrs, esc(vals[0]), tag)


def table(headers_by_lang, rows):
    # headers_by_lang: 6 个列表（每语言一行表头单元格）；rows: [ [cell6, cell6, ...], ... ]
    assert len(headers_by_lang) == 6
    ncol = len(headers_by_lang[0])
    out = ['<table>']
    ths = [el('th', [headers_by_lang[li][ci] for li in range(6)]) for ci in range(ncol)]
    out.append('        <tr>' + ''.join(ths) + '</tr>')
    for r in rows:
        assert len(r) == ncol
        out.append('        <tr>' + ''.join(el('td', c) for c in r) + '</tr>')
    out.append('      </table>')
    return NL.join(out)


# ---------------------------------------------------------------- paper-bag-types
PB_T2_LEAD = [
    '五種常見紙袋的結構、克重與適用場景對比如下：',
    'The five common paper bag styles, compared by structure, grammage and typical use:',
    'よく使う5種類の紙袋を、構造・坪量・用途で比較します。',
    '자주 쓰는 종이백 5종을 구조, 평량, 용도로 비교합니다.',
    'Les cinq types de sacs papier courants, comparés par structure, grammage et usage :',
    'Los cinco tipos de bolsa de papel habituales, comparados por estructura, gramaje y uso:',
]
PB_T2_HEAD = [
    ['袋型', '結構特點', '常用克重', '承重參考', '適用場景'],
    ['Bag style', 'Structure', 'Typical grammage', 'Load guide', 'Best for'],
    ['袋の種類', '構造', '一般的な坪量', '耐荷重の目安', '用途'],
    ['백 유형', '구조', '일반 평량', '하중 기준', '적합 용도'],
    ['Type de sac', 'Structure', 'Grammage courant', 'Charge indicative', 'Usage'],
    ['Tipo de bolsa', 'Estructura', 'Gramaje habitual', 'Carga orientativa', 'Uso'],
]
PB_T2_ROWS = [
    [['手提袋（紙繩或棉繩）', 'Carry bag (paper or cotton rope)', '手提げ袋（紙紐・綿紐）', '손잡이백(종이끈·면끈)', 'Sac à poignées (papier ou coton)', 'Bolsa con asas (papel o algodón)'],
     ['折邊穿繩，展開即用', 'Folded top with rope, ready to use', '折り返しに紐を通し、すぐ使える', '상단 접이 후 끈 결합, 즉시 사용', 'Rabat plié avec corde, prêt à l\'emploi', 'Solapa plegada con asa, lista para usar'],
     ['120–200 g/m²', '120–200 gsm', '120〜200 g/m²', '120~200 g/m²', '120–200 g/m²', '120–200 g/m²'],
     ['3–6 kg，視提手與粘合', '3–6 kg depending on handle and glue', '3〜6kg（紐と接着による）', '3~6 kg(끈과 접착에 따름)', '3–6 kg selon anse et collage', '3–6 kg según asa y encolado'],
     ['門店、展會、禮品', 'Retail, trade shows, gifts', '店舗、展示会、ギフト', '매장, 전시회, 선물', 'Boutique, salons, cadeaux', 'Tienda, ferias, regalos']],
    [['平口袋', 'Flat bag', '平袋', '평봉투', 'Sac plat', 'Bolsa plana'],
     ['三邊封或糊底，無提手', 'Three-side seal or pasted bottom, no handle', '三方シールまたは底貼り、取手なし', '삼방 실링 또는 바닥 접착, 손잡이 없음', 'Trois soudures ou fond collé, sans anse', 'Tres sellados o fondo pegado, sin asa'],
     ['80–150 g/m²', '80–150 gsm', '80〜150 g/m²', '80~150 g/m²', '80–150 g/m²', '80–150 g/m²'],
     ['1–3 kg', '1–3 kg', '1〜3kg', '1~3 kg', '1–3 kg', '1–3 kg'],
     ['電商發貨、配件包裝', 'E-commerce shipping, accessories', 'EC発送、小物包装', '이커머스 발송, 액세서리 포장', 'Expédition e-commerce, accessoires', 'Envío e-commerce, accesorios']],
    [['服裝專用袋（開窗或尺碼標）', 'Garment bag (window or size label)', '衣料品専用袋（窓・サイズ表示）', '의류 전용백(창·사이즈 라벨)', 'Sac textile (fenêtre ou étiquette taille)', 'Bolsa textil (ventana o etiqueta de talla)'],
     ['開窗覆膜或貼標，正面可視', 'Window with film or applied label', '窓付きラミネートまたはラベル貼付', '창 라미네이트 또는 라벨 부착', 'Fenêtre pelliculée ou étiquette', 'Ventana laminada o etiqueta'],
     ['150–250 g/m²', '150–250 gsm', '150〜250 g/m²', '150~250 g/m²', '150–250 g/m²', '150–250 g/m²'],
     ['2–5 kg', '2–5 kg', '2〜5kg', '2~5 kg', '2–5 kg', '2–5 kg'],
     ['品牌零售、套裝', 'Brand retail, sets', 'ブランド小売、セット', '브랜드 리테일, 세트', 'Retail de marque, ensembles', 'Retail de marca, conjuntos']],
    [['禮盒紙袋', 'Gift bag', 'ギフト袋', '선물백', 'Sac cadeau', 'Bolsa de regalo'],
     ['卡紙裱糊，配絲帶或磁扣', 'Card wrap with ribbon or magnet', 'カード貼り合わせ、リボン・マグネット', '카드지 합지, 리본·자석', 'Carton contrecollé, ruban ou aimant', 'Cartón laminado, cinta o imán'],
     ['250–350 g/m²', '250–350 gsm', '250〜350 g/m²', '250~350 g/m²', '250–350 g/m²', '250–350 g/m²'],
     ['3–8 kg', '3–8 kg', '3〜8kg', '3~8 kg', '3–8 kg', '3–8 kg'],
     ['高端零售、節慶', 'Premium retail, holidays', '高級小売、季節催事', '프리미엄 리테일, 시즌', 'Retail premium, fêtes', 'Retail premium, fiestas']],
    [['覆膜防水袋', 'Laminated water-resistant bag', 'ラミネート防水袋', '라미네이트 방수백', 'Sac pelliculé étanche', 'Bolsa laminada impermeable'],
     ['單面覆膜或淋膜', 'Single-side film or extrusion coating', '片面ラミネートまたは押出コート', '단면 라미네이트 또는 압출 코팅', 'Pelliculage simple face ou couchage', 'Laminado una cara o extrusión'],
     ['150–250 g/m²', '150–250 gsm', '150〜250 g/m²', '150~250 g/m²', '150–250 g/m²', '150–250 g/m²'],
     ['2–6 kg', '2–6 kg', '2〜6kg', '2~6 kg', '2–6 kg', '2–6 kg'],
     ['雨季、冷鏈外袋', 'Rainy season, cold-chain outer bag', '雨季、コールドチェーン外袋', '우기, 콜드체인 외포장', 'Saison des pluies, emballage froid', 'Temporada de lluvias, cadena de frío']],
]

PB_T3_LEAD = [
    '以下為服裝行業常用參考尺寸，實際應按折疊體積、內襯紙與吊牌的厚度再確認：',
    'Reference sizes used in the apparel industry; confirm against the actual folded volume plus tissue and hang tags:',
    '衣料業界でよく使う参考寸法です。実際は折り畳み後の厚み、薄葉紙、ハングタグを含めて確認してください。',
    '의류 업계에서 쓰는 참고 치수입니다. 실제로는 접힌 부피와 속지, 행택 두께를 함께 확인하십시오.',
    'Tailles indicatives du secteur de l\'habillement ; à confirmer avec le volume plié réel, le papier de soie et les étiquettes :',
    'Tamaños orientativos del sector textil; confirma con el volumen plegado real, el papel de seda y las etiquetas:',
]
PB_T3_HEAD = [
    ['品類', '參考尺寸（寬×深×高，mm）', '常用袋型', '克重建議'],
    ['Garment', 'Reference size (W×D×H, mm)', 'Typical bag', 'Suggested grammage'],
    ['品目', '参考寸法（幅×マチ×高さ、mm）', '一般的な袋', '坪量の目安'],
    ['품목', '참고 치수(폭×깊이×높이, mm)', '일반 백', '평량 제안'],
    ['Article', 'Taille indicative (l×p×h, mm)', 'Sac courant', 'Grammage conseillé'],
    ['Prenda', 'Tamaño orientativo (an×f×al, mm)', 'Bolsa habitual', 'Gramaje sugerido'],
]
_BAG_CARRY = ['手提袋', 'Carry bag', '手提げ袋', '손잡이백', 'Sac à poignées', 'Bolsa con asas']
_BAG_FLAT = ['平口袋', 'Flat bag', '平袋', '평봉투', 'Sac plat', 'Bolsa plana']
PB_T3_ROWS = [
    [['T恤、襯衫', 'T-shirts, shirts', 'Tシャツ、シャツ', '티셔츠, 셔츠', 'T-shirts, chemises', 'Camisetas, camisas'],
     ['250×100×350', '250×100×350', '250×100×350', '250×100×350', '250×100×350', '250×100×350'], _BAG_CARRY,
     ['120–160 g/m²', '120–160 gsm', '120〜160 g/m²', '120~160 g/m²', '120–160 g/m²', '120–160 g/m²']],
    [['褲裝', 'Trousers', 'パンツ', '팬츠', 'Pantalons', 'Pantalones'],
     ['300×110×400', '300×110×400', '300×110×400', '300×110×400', '300×110×400', '300×110×400'], _BAG_CARRY,
     ['140–180 g/m²', '140–180 gsm', '140〜180 g/m²', '140~180 g/m²', '140–180 g/m²', '140–180 g/m²']],
    [['連衣裙、薄外套', 'Dresses, light jackets', 'ワンピース、薄手アウター', '원피스, 얇은 재킷', 'Robes, vestes légères', 'Vestidos, chaquetas ligeras'],
     ['300×120×420', '300×120×420', '300×120×420', '300×120×420', '300×120×420', '300×120×420'], _BAG_CARRY,
     ['150–200 g/m²', '150–200 gsm', '150〜200 g/m²', '150~200 g/m²', '150–200 g/m²', '150–200 g/m²']],
    [['外套、大衣', 'Coats, outerwear', 'コート、アウター', '코트, 아우터', 'Manteaux, outerwear', 'Abrigos, prendas de abrigo'],
     ['350×130×450', '350×130×450', '350×130×450', '350×130×450', '350×130×450', '350×130×450'], _BAG_CARRY,
     ['180–220 g/m²', '180–220 gsm', '180〜220 g/m²', '180~220 g/m²', '180–220 g/m²', '180–220 g/m²']],
    [['鞋盒', 'Shoeboxes', '靴箱', '신발 상자', 'Boîtes à chaussures', 'Cajas de zapatos'],
     ['350×150×250', '350×150×250', '350×150×250', '350×150×250', '350×150×250', '350×150×250'], _BAG_CARRY,
     ['150–200 g/m²', '150–200 gsm', '150〜200 g/m²', '150~200 g/m²', '150–200 g/m²', '150–200 g/m²']],
    [['配飾、小件', 'Accessories, small items', '小物・アクセサリー', '액세서리, 소품', 'Accessoires, petits articles', 'Accesorios, artículos pequeños'],
     ['220×90×280', '220×90×280', '220×90×280', '220×90×280', '220×90×280', '220×90×280'], _BAG_FLAT,
     ['100–140 g/m²', '100–140 gsm', '100〜140 g/m²', '100~140 g/m²', '100–140 g/m²', '100–140 g/m²']],
]

PB_SEC6 = [
    ['6. 選型要點：克重、提手與環保對比', '6. Choosing Between Grammages, Handles and Materials', '6. 選定の要点：坪量・取手・環境比較', '6. 선택 포인트: 평량, 손잡이, 친환경 비교', '6. Choisir : grammage, anses et comparaison environnementale', '6. Cómo elegir: gramaje, asas y comparación ambiental'],
    ['克重決定挺度與成本。電商發貨的平口袋 80–150 g/m² 就夠，再厚只增加運費；門店手提袋多在 150–250 g/m²，薄了裝兩件衣服就塌邊；禮盒袋 250 g/m² 以上才有卡片感。同克重下白卡紙比牛皮紙挺，但牛皮紙的纖維韌性更好、更耐折。',
     'Grammage sets both stiffness and cost. Flat bags for e-commerce are fine at 80–150 gsm; anything heavier only adds freight. Retail carry bags usually sit at 150–250 gsm — thinner stock sags at the edges once two garments go in. Gift bags need 250 gsm and up to feel like card. At the same weight, white card is stiffer while kraft has tougher, more fold-resistant fibres.',
     '坪量は腰の強さとコストを決めます。EC用の平袋は80〜150g/m²で十分で、厚くすると送料が増えるだけです。店舗用手提げ袋は150〜250g/m²が中心で、薄いと衣料2枚で口元がへたります。ギフト袋は250g/m²以上でカードらしい手触りになります。同坪量なら白カード紙の方が腰が強く、クラフト紙は繊維が粘って折りに強いです。',
     '평량은 강성과 비용을 함께 결정합니다. 이커머스용 평봉투는 80~150 g/m²로 충분하며 더 두꺼우면 운송비만 늘어납니다. 매장용 손잡이백은 대개 150~250 g/m²이고, 얇으면 옷 두 벌만 넣어도 입구가 처집니다. 선물백은 250 g/m² 이상이어야 카드 같은 손맛이 납니다. 같은 평량이면 백상지는 더 뻣뻣하고 크라프트지는 섬유 질김으로 접힘에 강합니다.',
     'Le grammage détermine la tenue et le coût. Pour l\'e-commerce, 80–150 g/m² suffisent ; plus épais n\'ajoute que du fret. Les sacs de boutique se situent à 150–250 g/m² — plus fin, le bord s\'affaisse dès deux vêtements. Les sacs cadeaux demandent 250 g/m² et plus pour un toucher carton. À poids égal, le carton blanc est plus rigide, le kraft plus résistant au pli.',
     'El gramaje define rigidez y coste. Para e-commerce bastan 80–150 g/m²; más grosor solo añade flete. Las bolsas de tienda suelen ir a 150–250 g/m²: con menos, el borde cede al meter dos prendas. Las de regalo necesitan 250 g/m² o más para tacto de cartulina. A igual gramaje, el cartón blanco es más rígido y el kraft resiste mejor el pliegue.'],
    ['提手是承重與成本的關鍵。紙繩最經濟，承重約 3 kg，適合輕量服裝；棉繩手感好，承重可到 6 kg；織帶最結實但成本最高；沖孔提手省料，適合一次性促銷袋。提手與袋身的粘合位是斷裂高發點，打樣時要裝入實際重量做提拉測試。',
     'The handle drives both load capacity and cost. Paper-twist rope is the cheapest at roughly 3 kg, fine for light garments; cotton rope feels softer and carries up to about 6 kg; woven tape is the strongest and the most expensive; die-cut handles save material and suit one-off promotional bags. The handle-to-body joint is where bags fail first, so load a sample with the real weight and pull-test it.',
     '取手は耐荷重とコストの要です。紙紐は最も安く3kg程度で軽量衣料向き、綿紐は手触りが良く6kg程度まで、織りテープは最も丈夫で高価、抜き型取手は資材を節約し単発販促袋に向きます。取手と本体の接着部が破断しやすいので、サンプルに実重量を入れて引張試験をしてください。',
     '손잡이는 하중과 비용의 핵심입니다. 종이끈은 가장 저렴하고 약 3 kg로 가벼운 의류에 적합하며, 면끈은 감촉이 좋고 약 6 kg까지 견딥니다. 직조 테이프는 가장 튼튼하지만 비싸고, 타발 손잡이는 자재를 아껴 일회성 판촉백에 맞습니다. 손잡이와 몸체 접착부가 가장 먼저 끊어지므로 샘플에 실제 무게를 넣어 인장 테스트를 하십시오.',
     'L\'anse conditionne la charge et le coût. La corde papier est la moins chère (environ 3 kg), adaptée aux vêtements légers ; le coton, plus agréable, monte à 6 kg ; le sangle tissée est le plus solide et le plus cher ; l\'anse découpée économise la matière pour les sacs promotionnels. La jonction anse/corps casse en premier : chargez un échantillon au poids réel et faites un test de traction.',
     'El asa define carga y coste. La cuerda de papel es la más barata (unos 3 kg) para prendas ligeras; el algodón es más agradable y llega a 6 kg; la cinta tejida es la más resistente y cara; el asa troquelada ahorra material para bolsas promocionales. La unión asa-cuerpo falla primero: carga una muestra con el peso real y haz una prueba de tracción.'],
    ['環保對比要說清楚：紙袋可回收、可降解，但覆膜後多數紙廠不願回收，歐盟包裝法規（PPWR）也要求優先單一材質與可回收設計。品牌若主打環保敘事，未覆膜牛皮紙加水性油墨與紙繩，比看起來高級的覆膜袋更容易通過客戶審查。塑料袋在防水與成本上仍有優勢，可參考<a href=\'poly-bag-types.html\'>塑料袋種類指南</a>。',
     'Be precise about the environmental comparison: paper is recyclable and biodegradable, but most mills will not take laminated paper back, and the EU packaging regulation (PPWR) pushes single-material, recyclable design. A brand building an eco story is better served by uncoated kraft with water-based ink and paper rope than by a laminated bag that only looks premium. Plastic bags still win on water resistance and cost — see our <a href=\'poly-bag-types.html\'>poly bag types guide</a>.',
     '環境比較は正確に。紙はリサイクル可能で生分解しますが、ラミネート加工紙は多くの製紙工場が受け入れず、EU包装規則（PPWR）は単一素材とリサイクル設計を優先します。環境訴求が軸なら、見た目だけ高級なラミネート袋より、未加工クラフト紙＋水性インキ＋紙紐の方が審査を通りやすいです。防水とコストではプラ袋に軍配が上がります。<a href=\'poly-bag-types.html\'>ポリ袋の種類ガイド</a>もご覧ください。',
     '친환경 비교는 정확해야 합니다. 종이는 재활용과 생분해가 가능하지만 라미네이트 종이는 대부분의 제지사가 받지 않으며, EU 포장 규정(PPWR)은 단일 소재와 재활용 설계를 우선합니다. 친환경 스토리가 중심이라면 겉만 고급스러운 라미네이트백보다 미코팅 크라프트지에 수성 잉크와 종이끈을 쓰는 편이 심사를 통과하기 쉽습니다. 방수와 비용에서는 비닐백이 여전히 유리합니다. <a href=\'poly-bag-types.html\'>비닐백 종류 가이드</a>를 참고하십시오.',
     'Soyons précis : le papier est recyclable et biodégradable, mais la plupart des papeteries refusent le papier pelliculé, et le règlement européen (PPWR) privilégie un matériau unique et une conception recyclable. Pour un discours écologique, un kraft non couché avec encre aqueuse et corde papier passe mieux qu\'un sac pelliculé qui ne fait que paraître haut de gamme. Le plastique reste devant sur l\'étanchéité et le coût — voir notre <a href=\'poly-bag-types.html\'>guide des sacs plastique</a>.',
     'Seamos precisos: el papel es reciclable y biodegradable, pero la mayoría de papeleras no acepta papel laminado, y el reglamento europeo (PPWR) prima el material único y el diseño reciclable. Para un discurso ecológico, un kraft sin recubrir con tinta al agua y asa de papel funciona mejor que una bolsa laminada que solo parece premium. La plástica sigue ganando en impermeabilidad y coste: consulta nuestra <a href=\'poly-bag-types.html\'>guía de bolsas plásticas</a>.'],
]

PB_SEC7_TITLE = ['7. 下單前檢查清單', '7. Pre-Order Checklist', '7. 発注前チェックリスト', '7. 주문 전 체크리스트', '7. Liste de contrôle avant commande', '7. Lista de comprobación antes de pedir']
PB_CHECK = [
    ['尺寸：按實際折疊體積量，長寬高各留 5–10 mm 餘量。', 'Size: measure the real folded volume and allow 5–10 mm on each dimension.', '寸法：実際の折り畳み体積で測り、各方向に5〜10mmの余裕を取る。', '치수: 실제 접힌 부피로 재고 각 방향에 5~10 mm 여유를 둡니다.', 'Taille : mesurer le volume plié réel et prévoir 5–10 mm sur chaque dimension.', 'Tamaño: mide el volumen plegado real y deja 5–10 mm en cada dimensión.'],
    ['克重：先索取紙樣，摸過再定，不要只看參數。', 'Grammage: ask for paper swatches and judge by touch, not by spec sheets alone.', '坪量：まず見本紙を取り寄せ、手触りで決める。数値だけで判断しない。', '평량: 먼저 용지 샘플을 받아 촉감으로 정하고 수치만 보고 결정하지 않습니다.', 'Grammage : demander des nuanciers et juger au toucher, pas sur fiche seule.', 'Gramaje: pide muestras y decide al tacto, no solo por ficha técnica.'],
    ['提手：按單袋重量選型，並要求做提拉測試。', 'Handle: choose by the weight per bag and require a pull test.', '取手：1袋あたりの重量で選び、引張試験を依頼する。', '손잡이: 백당 무게로 선택하고 인장 테스트를 요구합니다.', 'Anse : choisir selon le poids par sac et exiger un test de traction.', 'Asa: elige según el peso por bolsa y exige prueba de tracción.'],
    ['印刷：確認單色、四色還是專色，檔案給 CMYK 或 Pantone 號。', 'Printing: confirm one colour, four colour or spot colours, and supply CMYK or Pantone references.', '印刷：1色・4色・特色を確認し、CMYKまたはPantone番号で入稿する。', '인쇄: 1도, 4도, 별색을 확인하고 CMYK 또는 Pantone 번호로 파일을 제공합니다.', 'Impression : confirmer une couleur, le quadri ou des tons directs, et fournir CMYK ou Pantone.', 'Impresión: confirma una tinta, cuatricromía o colores directos, y entrega CMYK o Pantone.'],
    ['表面工藝：燙金、UV、覆膜各自加價並延長交期，提前問清。', 'Finishing: foil, spot UV and lamination each add cost and lead time — ask up front.', '表面加工：箔押し・UV・ラミネートは各々加算され納期も延びる。事前に確認する。', '표면 가공: 박, UV, 라미네이트는 각각 비용과 납기가 늘어나므로 미리 확인합니다.', 'Finitions : dorure, UV sélectif et pelliculage ajoutent coût et délai — à demander d\'avance.', 'Acabados: dorado, UV selectivo y laminado suman coste y plazo; consúltalo antes.'],
    ['數量：按款式分別報價，混款下單要確認換版費。', 'Quantity: price each style separately and confirm plate-change fees for mixed orders.', '数量：柄ごとに見積り、混載発注では版替え費用を確認する。', '수량: 스타일별로 견적하고 혼합 주문 시 판 교체비를 확인합니다.', 'Quantité : chiffrer chaque modèle et confirmer les frais de changement de forme en commande mixte.', 'Cantidad: cotiza cada modelo y confirma el coste de cambio de plancha en pedidos mixtos.'],
    ['認證：出口歐美需 FSC 聲明或回收成分說明，提前告知供應商。', 'Certification: for the US and EU, confirm FSC claims or recycled content with your supplier early.', '認証：欧米向けはFSC声明や再生材含有率の説明が必要。早めに伝える。', '인증: 미국·EU 수출은 FSC 성명이나 재생원료 설명이 필요하므로 미리 알립니다.', 'Certification : pour les USA et l\'UE, valider tôt la déclaration FSC ou le contenu recyclé.', 'Certificación: para EE. UU. y UE, confirma pronto la declaración FSC o el contenido reciclado.'],
    ['交期：把打樣、確認、生產、運輸分開算，別只問「多久能到」。', 'Lead time: calculate sampling, approval, production and shipping separately instead of one vague question.', '納期：サンプル・承認・生産・輸送を分けて計算する。「いつ届くか」だけ聞かない。', '납기: 샘플, 승인, 생산, 운송을 나눠 계산하고 막연히 언제 오는지만 묻지 않습니다.', 'Délais : calculer séparément échantillon, validation, production et transport.', 'Plazos: calcula por separado muestreo, aprobación, producción y transporte.'],
]

PB_SEC8_TITLE = ['8. 常見問題', '8. Frequently Asked Questions', '8. よくある質問', '8. 자주 묻는 질문', '8. Questions fréquentes', '8. Preguntas frecuentes']
PB_FAQ = [
    [['紙袋起訂量是多少？', 'What is the MOQ for paper bags?', '紙袋の最小ロットはどのくらいですか？', '종이백 최소 주문량은 얼마인가요?', 'Quel est le minimum de commande pour des sacs papier ?', '¿Cuál es el pedido mínimo de bolsas de papel?'],
     ['常規 3,000–5,000 個/款起，視尺寸、克重與印刷工藝而定。平口袋門檻較低，帶提手、燙金或異形模切的款式門檻更高。多款合併下單可分攤製版與調機成本，但每款仍需達到最低生產量。',
      'Typically 3,000–5,000 pieces per style, depending on size, grammage and printing. Flat bags have a lower threshold; carry bags with foil or custom die-cuts are higher. Combining styles in one order spreads plate and set-up costs, but each style still needs a minimum production run.',
      '通常3,000〜5,000枚/柄で、寸法・坪量・印刷加工によります。平袋は低め、取手付き・箔押し・特殊型抜きは高めです。複数柄をまとめると製版・段取り費を分散できますが、各柄に最低生産量が必要です。',
      '보통 스타일당 3,000~5,000개이며 크기, 평량, 인쇄 공정에 따라 달라집니다. 평봉투는 기준이 낮고 손잡이·박·특수 타발은 높습니다. 여러 스타일을 묶으면 제판과 세팅 비용을 나눌 수 있지만 스타일별 최소 생산량은 필요합니다.',
      'En général 3 000 à 5 000 pièces par modèle, selon taille, grammage et impression. Les sacs plats ont un seuil plus bas ; les sacs avec anses, dorure ou découpe spéciale, plus haut. Regrouper des modèles répartit les frais de forme, mais chacun garde un minimum de production.',
      'Normalmente 3.000–5.000 unidades por modelo, según tamaño, gramaje e impresión. Las bolsas planas tienen un umbral más bajo; las de asas, estampado o troquel especial, más alto. Agrupar modelos reparte los costes de plancha, pero cada uno mantiene un mínimo de producción.']],
    [['打樣費多少？多久能出樣？', 'How much is sampling, and how long does it take?', 'サンプル費と納期は？', '샘플 비용과 기간은 어떻게 되나요?', 'Combien coûte l\'échantillonnage et quel délai ?', '¿Cuánto cuesta el muestreo y cuánto tarda?'],
     ['打樣按工藝收費：數碼樣最便宜，含開版的燙金、壓凸、異形模切另計，大貨下單後通常可抵扣。樣品一般 3–7 個工作日完成，國際快遞再加 3–5 天。',
      'Sampling is charged by process: digital samples are the cheapest, while foil, embossing and custom dies add plate costs that are usually credited against the bulk order. Samples normally take 3–7 working days, plus 3–5 days for international courier.',
      'サンプルは工程別の課金です。デジタルが最も安く、箔押し・エンボス・特殊型抜きは版代が別途かかり、量産発注時に相殺されるのが一般的です。通常3〜7営業日、国際宅配に3〜5日です。',
      '샘플은 공정별로 청구됩니다. 디지털 샘플이 가장 저렴하고 박·엠보싱·특수 타발은 판 비용이 추가되며 양산 주문 시 상계되는 경우가 많습니다. 보통 3~7영업일, 국제 택배 3~5일이 걸립니다.',
      'L\'échantillonnage est facturé par procédé : le numérique est le moins cher, tandis que dorure, gaufrage et formes spéciales ajoutent des frais de forme, souvent déduits de la commande. Comptez 3 à 7 jours ouvrés, plus 3 à 5 jours de transport express.',
      'El muestreo se cobra por proceso: la muestra digital es la más barata, mientras el estampado, el relieve y los troqueles añaden coste de plancha, que suele descontarse del pedido. Normalmente 3–7 días laborables, más 3–5 días de mensajería.']],
    [['大貨交期多久？', 'What is the production lead time?', '量産の納期は？', '양산 납기는 어떻게 되나요?', 'Quel est le délai de production ?', '¿Cuál es el plazo de producción?'],
     ['常規 10–25 天，視數量與後道工藝而定。旺季（8–10 月）排產緊張，建議提前 3–4 週下單；急單先確認紙張庫存與機台空檔，再給可行日期。',
      'Normally 10–25 days depending on quantity and finishing. Peak season (August–October) is tight, so order 3–4 weeks ahead. For urgent jobs we confirm paper stock and machine availability first, then give a firm date.',
      '通常10〜25日で、数量と後加工によります。8〜10月の繁忙期は混み合うため3〜4週間前の発注をお勧めします。特急は用紙在庫と機械の空きを確認してから回答します。',
      '보통 10~25일이며 수량과 후가공에 따라 달라집니다. 8~10월 성수기에는 3~4주 전에 주문하시길 권합니다. 긴급 건은 용지 재고와 기계 일정을 확인한 뒤 가능한 날짜를 알려드립니다.',
      'Normalement 10 à 25 jours selon la quantité et les finitions. La haute saison (août–octobre) est chargée : commandez 3 à 4 semaines à l\'avance. Pour l\'urgent, nous vérifions stock et disponibilité machine avant de donner une date ferme.',
      'Normalmente 10–25 días según cantidad y acabados. La temporada alta (agosto–octubre) está cargada: pide con 3–4 semanas de antelación. Para urgencias confirmamos stock de papel y disponibilidad de máquina antes de dar una fecha firme.']],
    [['紙袋可以印幾色？能做燙金或 UV 嗎？', 'How many colours can you print, and can you do foil or UV?', '何色まで印刷できますか。箔押しやUVは可能ですか？', '몇 색까지 인쇄되며 박이나 UV도 가능한가요?', 'Combien de couleurs, et peut-on faire dorure ou UV ?', '¿Cuántos colores y se puede hacer estampado o UV?'],
     ['膠印可做四色加專色，通常 1–6 色。燙金、局部 UV、壓凸、擊凸都可做，但各有版費與調機費，數量少時分攤高。水性油墨更環保、氣味小，適合食品與童裝包裝。',
      'Offset printing handles four-colour plus spot colours, typically one to six colours. Foil stamping, spot UV, embossing and debossing are all available, each with plate and set-up costs that weigh more on short runs. Water-based inks are the better choice for food and childrenswear packaging.',
      'オフセットで4色＋特色、概ね1〜6色です。箔押し、部分UV、エンボス、デボスも可能ですが、版代と段取り費がかかり小ロットほど割高になります。水性インキは食品・子供服包装に向きます。',
      '오프셋으로 4도+별색, 보통 1~6색이 가능합니다. 박, 부분 UV, 엠보싱, 데보싱도 가능하나 판 비용과 세팅비가 붙어 소량일수록 단가가 높습니다. 수성 잉크는 식품과 아동복 포장에 적합합니다.',
      'L\'offset couvre le quadri plus tons directs, généralement 1 à 6 couleurs. Dorure, UV sélectif, gaufrage et embossage sont possibles, avec des frais de forme plus lourds sur petites séries. Les encres aqueuses conviennent mieux à l\'alimentaire et au vêtement enfant.',
      'La offset cubre cuatricromía más colores directos, normalmente de 1 a 6 colores. Estampado, UV selectivo, relieve y hundido son posibles, con costes de plancha que pesan más en tiradas cortas. Las tintas al agua son mejores para alimentación e infantil.']],
    [['出口歐盟需要哪些環保文件？', 'What environmental documents do I need for the EU?', 'EU向けに必要な環境書類は？', 'EU 수출에 어떤 환경 서류가 필요한가요?', 'Quels documents environnementaux pour l\'UE ?', '¿Qué documentos ambientales necesito para la UE?'],
     ['至少準備 FSC 產銷監管鏈聲明（客戶要求時）、紙張回收成分說明與油墨成分表。歐盟包裝與包裝廢棄物法規（PPWR）要求可回收設計與標示，含塑料覆膜的袋子需說明材質構成。最終清單按客戶與目的國要求確認。',
      'At minimum an FSC chain-of-custody statement if the buyer requires it, a recycled-content declaration and an ink composition sheet. The EU Packaging and Packaging Waste Regulation (PPWR) asks for recyclable design and labelling, and laminated bags need their material composition declared. Confirm the final list with your buyer and destination country.',
      '買い手の要望に応じたFSC加工流通証明、再生材含有率の説明、インキ成分表が最低限です。EU包装規則（PPWR）はリサイクル可能な設計と表示を求め、ラミネート袋は材質構成の説明が必要です。最終的な書類は買い手と仕向国にご確認ください。',
      '구매자가 요구하면 FSC 관리체인 성명, 재생원료 함량 설명, 잉크 성분표를 최소한 준비합니다. EU 포장 및 포장폐기물 규정(PPWR)은 재활용 가능한 설계와 표시를 요구하며, 라미네이트백은 재질 구성 설명이 필요합니다. 최종 목록은 구매자와 수입국 기준으로 확인하십시오.',
      'Au minimum une attestation FSC si l\'acheteur l\'exige, une déclaration de contenu recyclé et une fiche de composition des encres. Le règlement européen (PPWR) impose une conception recyclable et un étiquetage, et les sacs pelliculés doivent déclarer leur composition. Validez la liste finale avec l\'acheteur et le pays de destination.',
      'Como mínimo una declaración FSC si el comprador la exige, una declaración de contenido reciclado y una ficha de composición de tintas. El reglamento europeo (PPWR) pide diseño reciclable y etiquetado, y las bolsas laminadas deben declarar su composición. Confirma la lista final con el comprador y el país de destino.']],
]

# ------------------------------------------------------------ hang-tag-paper-types
HT_SEC16_TITLE = ['16. 從選紙到下貨：時間表與排程', '16. From Paper Choice to Delivery: Timeline and Scheduling', '16. 用紙選定から納品まで：スケジュール', '16. 용지 선정부터 납품까지: 일정과 스케줄', '16. Du choix du papier à la livraison : calendrier', '16. Del papel a la entrega: calendario y planificación']
HT_SEC16_LEAD = [
    '紙選對了，交期沒算對一樣會誤事。以下是吊牌訂單的常規節點，實際時間隨數量、工藝與旺季排產浮動：',
    'Choosing the right paper is only half the job — a miscalculated lead time still breaks a launch. These are the usual milestones on a hang tag order; actual timing moves with quantity, finishing and peak-season scheduling:',
    '用紙選びが正しくても、納期を読み違えると台無しになります。以下はハングタグ発注の標準的な節目で、実際の所要日数は数量・加工・繁忙期の生産計画で変動します。',
    '용지를 잘 골랐어도 납기를 잘못 계산하면 출시 일정이 틀어집니다. 아래는 행택 주문의 일반적인 단계이며, 실제 기간은 수량·가공·성수기 생산 일정에 따라 달라집니다.',
    'Bien choisir le papier ne suffit pas : un délai mal calculé fait rater un lancement. Voici les étapes habituelles d\'une commande d\'étiquettes ; les durées varient avec la quantité, les finitions et la planification de haute saison :',
    'Elegir bien el papel no basta: un plazo mal calculado arruina un lanzamiento. Estas son las etapas habituales de un pedido de etiquetas; los tiempos varían con cantidad, acabados y planificación de temporada alta:',
]
HT_SEC16_HEAD = [
    ['階段', '常規耗時', '影響因素'],
    ['Stage', 'Typical time', 'What moves it'],
    ['工程', '標準所要日数', '変動要因'],
    ['단계', '일반 소요 기간', '변동 요인'],
    ['Étape', 'Délai courant', 'Facteurs'],
    ['Etapa', 'Plazo habitual', 'Qué lo altera'],
]
HT_SEC16_ROWS = [
    [['報價與紙樣確認', 'Quotation and paper swatches', '見積りと用紙見本', '견적과 용지 샘플', 'Devis et nuanciers', 'Cotización y muestras'],
     ['1–2 個工作日', '1–2 working days', '1〜2営業日', '1~2영업일', '1–2 jours ouvrés', '1–2 días laborables'],
     ['提供尺寸、克重、工藝、數量即可報價', 'Size, grammage, finishing and quantity are enough to quote', '寸法・坪量・加工・数量で見積可能', '치수, 평량, 가공, 수량이면 견적 가능', 'Taille, grammage, finition et quantité suffisent', 'Tamaño, gramaje, acabado y cantidad bastan']],
    [['打樣', 'Sampling', 'サンプル作成', '샘플 제작', 'Échantillonnage', 'Muestreo'],
     ['3–7 個工作日', '3–7 working days', '3〜7営業日', '3~7영업일', '3–7 jours ouvrés', '3–7 días laborables'],
     ['數碼樣快；燙金、壓凸、異形模切需開版', 'Digital is fast; foil, embossing and custom dies need plates', 'デジタルは速い。箔・エンボス・特殊型は版が必要', '디지털은 빠름. 박·엠보싱·특수형은 판 필요', 'Le numérique est rapide ; dorure, gaufrage et formes exigent des formes', 'Lo digital es rápido; dorado, relieve y troqueles exigen planchas']],
    [['簽樣與文件確認', 'Sample approval and artwork check', 'サンプル承認とデータ確認', '샘플 승인과 데이터 확인', 'Validation et contrôle des fichiers', 'Aprobación y revisión de archivos'],
     ['1–3 個工作日', '1–3 working days', '1〜3営業日', '1~3영업일', '1–3 jours ouvrés', '1–3 días laborables'],
     ['確認 Pantone 色號、3 mm 出血與刀線', 'Confirm Pantone references, 3 mm bleed and die lines', 'Pantone番号、3mm塗り足し、トンボを確認', 'Pantone 번호, 3 mm 도련, 도안선 확인', 'Valider Pantone, fond perdu 3 mm et traits de découpe', 'Confirmar Pantone, sangrado 3 mm y líneas de troquel']],
    [['印刷與表面工藝', 'Printing and finishing', '印刷と表面加工', '인쇄와 표면 가공', 'Impression et finitions', 'Impresión y acabados'],
     ['3–5 個工作日', '3–5 working days', '3〜5営業日', '3~5영업일', '3–5 jours ouvrés', '3–5 días laborables'],
     ['膠印需拼版，專色越多版數越多', 'Offset needs impositions; more spot colours mean more plates', 'オフセットは面付けが必要、特色が多いほど版が増える', '오프셋은 판걸이 필요, 별색이 많을수록 판 증가', 'L\'offset exige une imposition ; plus de tons directs, plus de plaques', 'La offset exige imposición; más colores directos, más planchas']],
    [['模切、穿繩與包裝', 'Die-cutting, stringing and packing', '型抜き・紐通し・梱包', '타발, 끈 결합, 포장', 'Découpe, enfilage et emballage', 'Troquelado, enhebrado y embalaje'],
     ['2–4 個工作日', '2–4 working days', '2〜4営業日', '2~4영업일', '2–4 jours ouvrés', '2–4 días laborables'],
     ['異形刀模與手工穿繩更耗時', 'Custom dies and hand stringing take longer', '特殊型と手作業の紐通しは時間がかかる', '특수형과 수작업 끈 결합은 시간이 더 걸림', 'Formes spéciales et enfilage manuel prennent plus de temps', 'Troqueles especiales y enhebrado manual tardan más']],
    [['全檢與出貨', 'Inspection and dispatch', '全数検査と出荷', '전수 검사와 출하', 'Contrôle et expédition', 'Inspección y envío'],
     ['1–2 個工作日', '1–2 working days', '1〜2営業日', '1~2영업일', '1–2 jours ouvrés', '1–2 días laborables'],
     ['全檢按 AQL 2.5；海運船期另計', 'Inspection at AQL 2.5; sea freight schedule is additional', '検査はAQL2.5、船便日程は別途', '검사는 AQL 2.5, 해상 운송 일정 별도', 'Contrôle à AQL 2.5 ; le délai maritime s\'ajoute', 'Inspección AQL 2.5; el tránsito marítimo se suma']],
]
HT_SEC16_NOTE = [
    '常規大貨總週期約 10–15 個工作日（不含運輸）。8–10 月是服裝輔料旺季，紙廠與印刷機台都排滿，建議提前 3–4 週下單；急單可先確認紙張庫存與機台空檔，但旺季不建議承諾插單。印刷與模切的配合細節可參考<a href=\'hang-tag-printing-methods.html\'>吊牌印刷工藝比較</a>。',
    'A normal bulk order runs about 10–15 working days excluding transport. August to October is peak season for apparel trims, when paper mills and presses are fully booked — order 3–4 weeks ahead. For urgent jobs we check paper stock and machine availability, but we do not promise to slot jobs in during peak. For how printing and die-cutting fit together, see our <a href=\'hang-tag-printing-methods.html\'>hang tag printing methods comparison</a>.',
    '通常の量産は輸送を除き約10〜15営業日です。8〜10月は衣料資材の繁忙期で製紙工場も印刷機も埋まるため、3〜4週間前の発注をお勧めします。特急は用紙在庫と機械の空きを確認しますが、繁忙期の割り込みはお約束しません。印刷と型抜きの組み合わせは<a href=\'hang-tag-printing-methods.html\'>ハングタグ印刷工法の比較</a>をご覧ください。',
    '일반 양산은 운송 제외 약 10~15영업일입니다. 8~10월은 의류 부자재 성수기로 제지사와 인쇄기가 모두 차므로 3~4주 전에 주문하시길 권합니다. 긴급 건은 용지 재고와 기계 일정을 확인하지만 성수기에는 끼워넣기를 약속하지 않습니다. 인쇄와 타발의 조합은 <a href=\'hang-tag-printing-methods.html\'>행택 인쇄 공법 비교</a>를 참고하십시오.',
    'Une commande courante demande environ 10 à 15 jours ouvrés, hors transport. D\'août à octobre, la haute saison des accessoires textile sature papeteries et presses : commandez 3 à 4 semaines à l\'avance. Pour l\'urgent, nous vérifions stock et disponibilité machine, sans promettre d\'insertion en pleine saison. Voir notre <a href=\'hang-tag-printing-methods.html\'>comparatif des procédés d\'impression</a>.',
    'Un pedido normal tarda unos 10–15 días laborables sin transporte. De agosto a octubre es temporada alta de accesorios textiles y las papeleras y prensas están saturadas: pide con 3–4 semanas de antelación. Para urgencias revisamos stock y disponibilidad de máquina, sin prometer adelantar en plena temporada. Consulta nuestra <a href=\'hang-tag-printing-methods.html\'>comparativa de impresión</a>.',
]

HT_FAQ = [
    [['吊牌從下單到交貨要多久？急單能插單嗎？', 'How long does a hang tag order take, and can you rush it?', '発注から納品までどのくらい？特急は可能ですか？', '주문부터 납품까지 얼마나 걸리며 긴급 대응이 가능한가요?', 'Quel est le délai d\'une commande, et peut-on l\'accélérer ?', '¿Cuánto tarda un pedido y se puede acelerar?'],
     ['常規 10–15 個工作日，含打樣 3–7 天與印刷後道 5–9 天；數量越大、工藝越多越長。旺季（8–10 月）建議提前 3–4 週下單。急單可先確認紙張現貨與機台空檔，能否插單取決於當時排程，我們會直接告知可行日期而不是先答應。',
      'Normally 10–15 working days, including 3–7 days for sampling and 5–9 days for printing and finishing; larger runs and more processes extend it. In peak season (August–October) order 3–4 weeks ahead. For urgent jobs we check paper stock and machine availability first; whether we can slot you in depends on the schedule, and we give a firm date rather than promise first.',
      '通常10〜15営業日で、サンプル3〜7日と印刷・後加工5〜9日を含みます。数量が多く加工が多いほど長くなります。8〜10月の繁忙期は3〜4週間前の発注をお勧めします。特急は用紙在庫と機械の空きを確認し、割り込み可否はその時の日程次第です。まず約束するのではなく、可能な日付をお伝えします。',
      '보통 10~15영업일이며 샘플 3~7일과 인쇄·후가공 5~9일이 포함됩니다. 수량이 많고 가공이 많을수록 길어집니다. 8~10월 성수기에는 3~4주 전에 주문하십시오. 긴급 건은 용지 재고와 기계 일정을 먼저 확인하며, 끼워넣기 가능 여부는 당시 일정에 따릅니다. 먼저 약속하지 않고 가능한 날짜를 알려드립니다.',
      'Normalement 10 à 15 jours ouvrés, dont 3–7 jours d\'échantillon et 5–9 jours d\'impression et finitions ; de plus grandes séries et plus de procédés allongent le délai. En haute saison (août–octobre), commandez 3 à 4 semaines à l\'avance. Pour l\'urgent, nous vérifions stock et machines ; l\'insertion dépend du planning et nous donnons une date ferme plutôt qu\'une promesse.',
      'Normalmente 10–15 días laborables, incluidos 3–7 de muestreo y 5–9 de impresión y acabados; más cantidad y más procesos lo alargan. En temporada alta (agosto–octubre) pide con 3–4 semanas. Para urgencias revisamos stock y máquinas; adelantar depende del planning y damos una fecha firme en lugar de prometer.']],
    [['同一訂單多個款式或顏色，起訂量與價格怎麼算？', 'With several styles or colours in one order, how are MOQ and price calculated?', '1回の発注で複数デザインや色がある場合、最小ロットと価格は？', '한 주문에 여러 스타일이나 색상이 있으면 최소 수량과 가격은 어떻게 되나요?', 'Plusieurs modèles ou couleurs dans une commande : quel minimum et quel prix ?', '¿Cómo se calculan el mínimo y el precio con varios modelos o colores?'],
     ['起訂量按單款單色計算（常規 3,000–5,000 張/款）。多款同紙同尺寸同工藝可合併生產，製版與調機費攤薄，單價通常更低；若紙種、尺寸或工藝不同，等於多個獨立訂單，換紙與換版時間會反映在單價上。',
      'MOQ is counted per style and colour (usually 3,000–5,000 tags per style). Styles sharing paper, size and finishing can run together, spreading plate and set-up costs and usually lowering the unit price; if paper, size or finishing differ, they behave like separate orders and the changeovers show up in the price.',
      '最小ロットは柄・色ごとの計算です（通常3,000〜5,000枚/柄）。同じ用紙・寸法・加工ならまとめて生産でき、製版と段取り費が薄まり単価は下がります。用紙・寸法・加工が違えば別注文扱いとなり、用紙替えと版替えの時間が単価に反映されます。',
      '최소 수량은 스타일·색상별로 계산합니다(보통 3,000~5,000장/스타일). 같은 용지·치수·가공이면 함께 생산해 제판과 세팅비가 분산되어 단가가 낮아집니다. 용지·치수·가공이 다르면 별도 주문으로 처리되어 용지 교체와 판 교체 시간이 단가에 반영됩니다.',
      'Le minimum se compte par modèle et couleur (souvent 3 000 à 5 000 étiquettes par modèle). À papier, taille et finitions identiques, les modèles se produisent ensemble, ce qui répartit formes et calages et baisse le prix unitaire ; sinon, ce sont des commandes séparées et les changements se retrouvent dans le prix.',
      'El mínimo se cuenta por modelo y color (normalmente 3.000–5.000 etiquetas por modelo). Con el mismo papel, tamaño y acabado se producen juntos, repartiendo planchas y ajustes y bajando el precio; si cambian papel, tamaño o acabado, son pedidos separados y los cambios se reflejan en el precio.']],
    [['吊牌用紙為什麼要比成品尺寸多備？開料怎麼算？', 'Why does a hang tag use more paper than its finished size, and how is cutting calculated?', 'タグの用紙が仕上がり寸法より多く必要になるのはなぜ？紙取りはどう計算しますか？', '행택 용지가 완성 치수보다 더 필요한 이유는 무엇이며, 재단은 어떻게 계산하나요?', 'Pourquoi faut-il plus de papier que la taille finie, et comment calcule-t-on la découpe ?', '¿Por qué se usa más papel que el tamaño final y cómo se calcula el corte?'],
     ['紙張按大度（787×1092 mm）或正度（889×1194 mm）整張採購，成品之間必須留叼口、出血與刀線間距，小尺寸與異形吊牌常常排不滿。實際用紙量通常比成品面積多 10–25%，報價按用紙量而非成品張數計算；數量小的訂單損耗比例更高。',
      'Paper is bought in full sheets (787×1092 mm or 889×1194 mm), and the layout must leave gripper margin, bleed and die-line spacing, so small or irregular tags rarely fill a sheet. Actual paper use runs 10–25% above the finished area, which is why quotes follow paper consumption rather than finished pieces — and short runs lose a higher percentage.',
      '用紙は大判（787×1092mm）または正判（889×1194mm）の全紙で購入し、製品間にくわえ代、塗り足し、トンボ間隔が必要です。小寸法や特殊形状は面付けが埋まりません。実際の用紙量は仕上がり面積より通常10〜25%多く、見積りは完成枚数ではなく用紙量で計算します。小ロットほどロス率は上がります。',
      '용지는 전지(787×1092 mm 또는 889×1194 mm)로 구매하며, 제품 사이에 그리퍼 여백, 도련, 도안선 간격이 필요해 소형·특수형 행택은 판을 다 채우지 못합니다. 실제 용지 사용량은 완성 면적보다 보통 10~25% 많아 견적은 완성 장수가 아니라 용지량으로 계산합니다. 소량 주문은 손실률이 더 높습니다.',
      'Le papier s\'achète en feuilles entières (787×1092 mm ou 889×1194 mm) et l\'imposition doit laisser pince, fond perdu et espacement des traits, si bien que les petites étiquettes ou formes irrégulières remplissent rarement la feuille. La consommation dépasse de 10 à 25 % la surface finie : le devis suit le papier, pas les pièces finies, et les petites séries perdent davantage.',
      'El papel se compra en pliegos completos (787×1092 mm o 889×1194 mm) y la imposición debe dejar pinza, sangrado y separación de líneas, por lo que las etiquetas pequeñas o irregulares rara vez llenan el pliego. El consumo real supera en 10–25 % la superficie final: la cotización sigue el papel, no las piezas, y las tiradas cortas pierden más.']],
]


def build_paper_bag():
    f = 'blog/paper-bag-types.html'
    s = open(f, encoding='utf-8', newline='').read()
    if s.count('8. 常見問題') > 0:
        print('paper-bag-types: 已升级过，跳过')
        return
    orig = s

    # 1) 袋型对比表：插在 section 2 的 </ul> 与 h2-3 之间
    a3 = '<h2 data-zh="3. 定製選項'
    assert s.count(a3) == 1, 'anchor3'
    block2 = (el('p', PB_T2_LEAD) + NL + NL + table(PB_T2_HEAD, PB_T2_ROWS) + NL + NL + '      ')
    s = s.replace(a3, block2 + a3, 1)

    # 2) 尺寸参考表：插在 h2-4 之前
    a4 = '<h2 data-zh="4. 環保認證與出口合規'
    assert s.count(a4) == 1, 'anchor4'
    block3 = (el('p', PB_T3_LEAD) + NL + NL + table(PB_T3_HEAD, PB_T3_ROWS) + NL + NL + '      ')
    s = s.replace(a4, block3 + a4, 1)

    # 3) 新增 6/7/8 三节，插在 related 之前
    related = '<div class="related">'
    assert s.count(related) == 1, 'related'
    parts = []
    parts.append(el('h2', PB_SEC6[0]))
    for p in PB_SEC6[1:]:
        parts.append(el('p', p))
    parts.append(el('h2', PB_SEC7_TITLE))
    parts.append('<ol>')
    for item in PB_CHECK:
        parts.append('  ' + el('li', item))
    parts.append('</ol>')
    parts.append(el('h2', PB_SEC8_TITLE))
    for q, a in PB_FAQ:
        parts.append(el('h3', q))
        parts.append(el('p', a))
    sec = (NL + NL).join(parts) + NL + NL + '      '
    s = s.replace(related, sec + related, 1)

    # 4) FAQPage JSON-LD
    assert 'application/ld+json' in s
    ents = []
    for q, a in PB_FAQ:
        ents.append({
            '@type': 'Question',
            'name': q[0],
            'acceptedAnswer': {'@type': 'Answer', 'text': a[0] + ' / ' + a[1]},
        })
    faq = {
        '@context': 'https://schema.org',
        '@type': 'FAQPage',
        '@id': 'https://taigetag.com/blog/paper-bag-types.html#faq',
        'inLanguage': ['zh-Hant', 'en', 'fr', 'es', 'ja', 'ko'],
        'mainEntity': ents,
    }
    ld = '<script type="application/ld+json">' + NL + json.dumps(faq, ensure_ascii=False, indent=1) + NL + '</script>' + NL
    assert s.count('</head>') == 1
    s = s.replace('</head>', ld + '</head>', 1)

    assert s != orig
    open(f, 'w', encoding='utf-8', newline='').write(s)
    print('paper-bag-types: +%d chars, tables=%d, faq=%d' % (len(s) - len(orig), s.count('<table'), len(ents)))


def build_hang_tag():
    f = 'blog/hang-tag-paper-types.html'
    s = open(f, encoding='utf-8', newline='').read()
    if s.count('16. 從選紙到下貨') > 0:
        print('hang-tag-paper-types: 已升级过，跳过')
        return
    orig = s

    # 1) FAQ 追加到 section 11 末尾（h2-12 之前）
    a12 = '<h2 data-zh="12. 不同品類'
    assert s.count(a12) == 1, 'anchor12'
    parts = []
    for q, a in HT_FAQ:
        parts.append(el('h3', q))
        parts.append(el('p', a))
    s = s.replace(a12, (NL + NL).join(parts) + NL + NL + '      ' + a12, 1)

    # 2) 新增 section 16，插在 related 之前
    related = '<div class="related">'
    assert s.count(related) == 1, 'related'
    parts = [el('h2', HT_SEC16_TITLE), el('p', HT_SEC16_LEAD), table(HT_SEC16_HEAD, HT_SEC16_ROWS), el('p', HT_SEC16_NOTE)]
    s = s.replace(related, (NL + NL).join(parts) + NL + NL + related, 1)

    # 3) FAQPage mainEntity 追加
    data = None
    target = None
    for m in re.finditer(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', s, re.S):
        try:
            cand = json.loads(m.group(1))
        except Exception:
            continue
        if cand.get('@type') == 'FAQPage':
            data, target = cand, m
            break
    assert data is not None, 'faq ld not found'
    for q, a in HT_FAQ:
        data['mainEntity'].append({
            '@type': 'Question',
            'name': q[0],
            'acceptedAnswer': {'@type': 'Answer', 'text': a[0] + ' / ' + a[1]},
        })
    new_ld = '<script type="application/ld+json">' + NL + json.dumps(data, ensure_ascii=False, indent=1) + NL + '</script>'
    s = s.replace(target.group(0), new_ld, 1)

    assert s != orig
    open(f, 'w', encoding='utf-8', newline='').write(s)
    print('hang-tag-paper-types: +%d chars, tables=%d, faq_entries=%d' % (len(s) - len(orig), s.count('<table'), len(data['mainEntity'])))


def update_sitemap(date='2026-12-05'):
    f = 'sitemap.xml'
    s = open(f, encoding='utf-8', newline='').read()
    urls = []
    for slug in ['paper-bag-types', 'hang-tag-paper-types']:
        for pre in ['blog/', 'en/blog/', 'fr/blog/', 'es/blog/', 'ja/blog/', 'ko/blog/']:
            urls.append('https://taigetag.com/%s%s.html' % (pre, slug))
    hit = 0
    for loc in urls:
        pat = re.compile(r'(<loc>%s</loc>\r?\n\s*<lastmod>)[^<]*(</lastmod>)' % re.escape(loc))
        s, n = pat.subn(lambda mm: mm.group(1) + date + mm.group(2), s, count=1)
        if n:
            hit += 1
        else:
            print('  sitemap 未命中:', loc)
    open(f, 'w', encoding='utf-8', newline='').write(s)
    print('sitemap lastmod 更新: %d/%d' % (hit, len(urls)))


if __name__ == '__main__':
    build_paper_bag()
    build_hang_tag()
    update_sitemap()
