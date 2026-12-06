# -*- coding: utf-8 -*-
"""CTR 优化 2026-12-06：仅替换 <title> 与 <meta name="description"> 的六语 data-* 值与静态文本。
不改正文、h1、css/js、hreflang。"""
import re, csv, html, io, os

FILES = [
 'blog/clothing-tagging-gun-swift-tack-guide.html',
 'blog/garment-label-sewing-defect-troubleshooting.html',
 'blog/clothing-label-compliance-australia.html',
 'blog/leather-patch-labels.html',
 'blog/underwear-label-guide.html',
]

NEW = {
 'blog/clothing-tagging-gun-swift-tack-guide.html': {
  'title': {
   'zh': '吊牌槍與膠針選購：針長、針型與禁用面料 | TAGE',
   'en': 'Tagging Gun Guide: Pin Sizes, Gauges & 5 Fabrics to Avoid',
   'fr': "Pistolet à étiquettes : longueurs, calibres et tissus à éviter",
   'es': 'Pistola etiquetadora: longitudes, calibres y tejidos a evitar',
   'ja': 'タグガン選び方：ピンの長さ・太さと使えない生地',
   'ko': '태깅 건 구매 가이드: 핀 길이·굵기와 피해야 할 원단',
  },
  'desc': {
   'zh': '吊牌槍與膠針怎麼配：針長、針徑與針型對應哪類吊牌，哪五類面料不能打孔，斷針登記與檢針記錄怎麼做，還有按千支計的採購成本與上線前檢查清單，一次講清該怎麼配。',
   'en': 'Pin lengths, needle gauges and pin types by hang tag, five fabrics that must never be pierced, needle-break logs, inspection records and cost per 1,000 pins.',
   'fr': "Longueurs, calibres et types d'attaches selon le hangtag, cinq tissus à ne jamais percer, registre des aiguilles cassées et coût pour 1 000 attaches.",
   'es': 'Longitudes, calibres y tipos de grapa según la etiqueta, cinco tejidos que no deben perforarse, registro de agujas rotas y coste por 1.000 grapas.',
   'ja': 'タグ別のピン長・針径・形状、穴を開けてはいけない五つの生地、折れ針の記録と検針、1,000本あたりのコストまで実務目線で整理します。',
   'ko': '행택별 핀 길이·바늘 굵기·형태, 구멍을 내면 안 되는 다섯 가지 원단, 파손 핀 기록과 검침, 1,000개당 비용까지 실무 기준으로 정리했습니다.',
  },
 },
 'blog/garment-label-sewing-defect-troubleshooting.html': {
  'title': {
   'zh': '標籤車縫缺陷：起皺、歪斜、起拱 6 種對策 | TAGE',
   'en': 'Label Sewing Defects: 6 Fixes for Wrinkling, Skew & Curl',
   'fr': "Défauts de couture : 6 solutions aux plis, décalages et gondolements",
   'es': 'Defectos de costura: 6 soluciones a arrugas, desvíos y abombamientos',
   'ja': 'ラベル縫製不良：しわ・傾き・反りの6つの処方',
   'ko': '라벨 봉제 불량: 주름·기울어짐·뜸 6가지 해결법',
  },
  'desc': {
   'zh': '標籤起皺、歪斜、洗後起拱，多數不是標籤廠做壞，而是標籤規格與車縫工藝沒對上。一張表列六種高頻缺陷的成因與對策，講清縮水率匹配、折法與縫份、驗收標準與技術包怎麼寫。',
   'en': 'Wrinkled, skewed or curled labels are often a spec vs sewing mismatch. One table covers six defects, shrink matching, fold allowances and acceptance limits.',
   'fr': "Des étiquettes plissées, décalées ou gondolées sont souvent un décalage entre spécification et couture. Tableau des 6 défauts, retrait et critères de réception.",
   'es': 'Etiquetas arrugadas, torcidas o abombadas suelen ser un desajuste entre especificación y costura. Tabla de 6 defectos, encogimiento y criterios de recepción.',
   'ja': 'しわ・傾き・洗濯後の反りは、仕様と縫製工程のミスマッチが原因のことが大半。6つの不良を一表にまとめ、収縮率、折り代、受入基準まで解説します。',
   'ko': '주름·기울어짐·세탁 후 뜸은 대부분 사양과 봉제 공정의 불일치입니다. 여섯 가지 불량을 한 표로 정리하고 수축률, 접힘 시접, 합격 기준까지 설명합니다.',
  },
 },
 'blog/clothing-label-compliance-australia.html': {
  'title': {
   'zh': '澳新服裝標籤合規：AS/NZS 1957 與 ACCC 要求 | TAGE',
   'en': 'Australia Clothing Labels: AS/NZS 1957 & ACCC Rules',
   'ja': '豪州の衣料ラベル：AS/NZS 1957 と ACCC の要件',
   'ko': '호주 의류 라벨: AS/NZS 1957 과 ACCC 요건',
   'fr': 'Étiquetage vêtement Australie : AS/NZS 1957 et règles ACCC',
   'es': 'Etiquetado de ropa en Australia: AS/NZS 1957 y reglas ACCC',
  },
  'desc': {
   'zh': '出口澳新的服裝標籤要求與美歐不同：護理標籤在澳大利亞屬強制信息標準，纖維成分參照 AS/NZS 2622，原產地聲明受《競爭與消費者法》約束，兒童睡衣另有阻燃警告標籤要求。',
   'en': 'Australia and New Zealand label rules: mandatory care labelling, AS/NZS 1957 symbols, AS/NZS 2622 fibre content, origin claims and nightwear warnings.',
   'ja': '豪州・NZの衣料ラベル要件：取扱い表示の義務、AS/NZS 1957 の記号、AS/NZS 2622 の繊維組成、原産地表示、子供用ナイトウェアの警告表示を整理します。',
   'ko': '호주·뉴질랜드 라벨 요건: 의무 세탁 표시, AS/NZS 1957 기호, AS/NZS 2622 섬유 조성, 원산지 표시, 아동 나이트웨어 경고 표시를 정리했습니다.',
   'fr': "Règles d'étiquetage en Australie et Nouvelle-Zélande : entretien obligatoire, symboles AS/NZS 1957, composition AS/NZS 2622, origine et vêtements de nuit enfants.",
   'es': 'Reglas de etiquetado en Australia y Nueva Zelanda: cuidado obligatorio, símbolos AS/NZS 1957, composición AS/NZS 2622, origen y ropa de dormir infantil.',
  },
 },
 'blog/leather-patch-labels.html': {
  'title': {
   'zh': '皮牌是什麼？真皮、PU 與超纖皮標對比 | TAGE',
   'en': 'Leather Patch Labels: Real vs PU Leather, MOQ & Cost',
   'ja': 'レザーパッチとは：本革・PU・マイクロファイバー比較',
   'ko': '가죽 패치란: 천연가죽·PU·극세사 비교',
   'fr': 'Patches en cuir : véritable, PU et microfibre, MOQ et coût',
   'es': 'Parches de cuero: genuino, PU y microfibra, MOQ y coste',
  },
  'desc': {
   'zh': '皮牌（皮標）是牛仔、皮衣與箱包常用的高端輔料。真皮、二層皮、PU 與超纖皮牌的材質差異、壓印與燙金工藝、設計與規格要點、起訂量、打樣驗收標準，一篇講清服裝品牌該怎麼選。',
   'en': 'Leather patch labels for denim, jackets and bags: real versus split leather, PU and microfiber, embossing and foil stamping, specs, MOQ and sample checks.',
   'ja': 'デニム・レザーウェア・バッグの高級副資材、レザーパッチ。本革と二層革、PU、マイクロファイバーの違い、型押し・箔押し、仕様、最小ロット、サンプル検収を解説します。',
   'ko': '데님·가죽 재킷·가방에 쓰는 고급 부자재, 가죽 패치. 천연가죽과 이층 가죽, PU, 극세사의 차이, 각인·금박, 사양, 최소 주문량, 샘플 검수를 설명합니다.',
   'fr': 'Patches en cuir pour denim, vestes et sacs : cuir pleine fleur ou croûte, PU et microfibre, gaufrage, dorure, spécifications, MOQ et contrôle des échantillons.',
   'es': 'Parches de cuero para denim, chaquetas y bolsos: cuero flor o flor partida, PU y microfibra, grabado, estampado, especificaciones, MOQ y control de muestras.',
  },
 },
 'blog/underwear-label-guide.html': {
  'title': {
   'zh': '內衣標籤怎麼選：緞面織嘜 vs 無感印標 | TAGE',
   'en': 'Underwear Labels: Satin Woven vs Tagless Print',
   'ja': '下着ラベル：サテン織りと無感印字の選び方',
   'ko': '속옷 라벨: 새틴 직조와 무감 인쇄 선택',
   'fr': 'Étiquettes lingerie : satin tissé ou impression sans étiquette',
   'es': 'Etiquetas de ropa interior: satén tejido o impresión sin etiqueta',
  },
  'desc': {
   'zh': '洗水標扎人、主嘜發硬發癢是貼身衣物退貨的主因。對比緞面織嘜、平紋織嘜與無感印標的舒適度與成本，講清洗護標註、特殊尺碼體系與直接接觸皮膚的安全要求，附打樣三件事。',
   'en': 'Itchy care labels and stiff main labels drive returns in lingerie. Compare satin woven, plain woven and tagless prints, plus care marking and skin-safety rules.',
   'ja': 'チクチクする洗濯表示や硬い主ラベルは下着の返品要因。サテン織り、平織り、無感印字を快適性とコストで比較し、ケア表示、特殊サイズ、皮膚接触の安全要件を解説します。',
   'ko': '따가운 세탁 라벨과 뻣뻣한 메인 라벨은 속옷 반품의 주원인입니다. 새틴 직조, 평직, 무감 인쇄를 착용감과 비용으로 비교하고 케어 표기, 특수 사이즈, 피부 접촉 안전 요건을 정리했습니다.',
   'fr': "Des étiquettes qui grattent font retourner la lingerie. Comparaison satin tissé, tissé plat et impression sans étiquette, marquage d'entretien et contact cutané.",
   'es': 'Las etiquetas que pican disparan las devoluciones en ropa interior. Comparamos satén tejido, tejido plano e impresión sin etiqueta, marcado y contacto con la piel.',
  },
 },
}

LANGS = ('zh', 'en', 'fr', 'es', 'ja', 'ko')

def at(v):
    """属性值转义：只处理 & < > "（撇号保持裸写，与站内既有写法一致）。"""
    return v.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')

def set_data(el, lang, val):
    pat = re.compile(r'data-%s="[^"]*"' % lang)
    n = len(pat.findall(el))
    assert n == 1, 'data-%s 出现 %d 次' % (lang, n)
    return pat.sub(lambda m: 'data-%s="%s"' % (lang, at(val)), el, count=1)

records = []
for f in FILES:
    s = open(f, encoding='utf-8').read()
    new = NEW[f]

    # ---- title ----
    m = re.search(r'<title\b[^>]*>.*?</title>', s, re.S)
    assert m, 'no title in %s' % f
    old_title_el = m.group(0)
    langs_in_title = re.findall(r'data-([a-z]{2})=', old_title_el)
    assert set(langs_in_title) == set(LANGS), 'title langs=%s' % langs_in_title
    t_el = old_title_el
    for l in LANGS:
        t_el = set_data(t_el, l, new['title'][l])
    t_el = re.sub(r'>.*?</title>', '>%s</title>' % at(new['title']['zh']), t_el, count=1, flags=re.S)
    s = s.replace(old_title_el, t_el, 1)

    # ---- description ----
    m = re.search(r'<meta\s+name="description"[^>]*>', s, re.S)
    assert m, 'no desc in %s' % f
    old_desc_el = m.group(0)
    langs_in_desc = re.findall(r'data-([a-z]{2})=', old_desc_el)
    assert set(langs_in_desc) == set(LANGS), 'desc langs=%s' % langs_in_desc
    d_el = old_desc_el
    for l in LANGS:
        d_el = set_data(d_el, l, new['desc'][l])
    # 静态 content 与 data-zh 一致
    assert len(re.findall(r'\bcontent="[^"]*"', d_el)) == 1, 'content 个数异常'
    d_el = re.sub(r'\bcontent="[^"]*"', 'content="%s"' % at(new['desc']['zh']), d_el, count=1)

    s = s.replace(old_desc_el, d_el, 1)
    open(f, 'w', encoding='utf-8', newline='').write(s)

    old_title = re.search(r'<title\b[^>]*>(.*?)</title>', old_title_el, re.S).group(1)
    records.append((f, old_title, new['title']['zh']))
    print('OK', f)

# ---- 回读校验 ----
print('\n=== 回读校验 ===')
for f in FILES:
    s = open(f, encoding='utf-8').read()
    t = re.search(r'<title\b[^>]*>(.*?)</title>', s, re.S)
    inner = t.group(1)
    el = t.group(0)
    d = re.search(r'<meta\s+name="description"[^>]*>', s, re.S).group(0)
    zn = re.search(r'data-zh="([^"]*)"', el).group(1)
    dn = re.search(r'data-zh="([^"]*)"', d).group(1)
    content = re.search(r'\bcontent="([^"]*)"', d).group(1)
    print(f)
    print('  title inner == data-zh:', html.unescape(inner) == html.unescape(zn), '| langs:', len(re.findall(r'data-[a-z]{2}=', el)))
    print('  desc content == data-zh:', content == dn, '| langs:', len(re.findall(r'data-[a-z]{2}=', d)))
    print('  EN title len:', len(html.unescape(re.search(r'data-en="([^"]*)"', el).group(1))))
    print('  EN desc len:', len(html.unescape(re.search(r'data-en="([^"]*)"', d).group(1))))

with open('F:/hermes/cache/scratch/ctr_records_20261206.csv', 'w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh)
    for f, o, n in records:
        w.writerow([f, o, n])
print('\nrecords -> F:/hermes/cache/scratch/ctr_records_20261206.csv')
