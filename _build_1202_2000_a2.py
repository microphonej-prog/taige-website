# -*- coding: utf-8 -*-
"""2026-12-02 20:00 每日 FAQ（环保×辅料）第二篇：
② 大豆与植物基油墨印吊牌、纸袋：真正改变的是什么（环保材料与工艺）
slug=soy-vegetable-ink-hang-tag-paper-bag
英文主稿 → zh/fr/es/ja/ko 从英文翻译。de/pt 已下线，不生成。
"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
TEMPLATE = "blog/cbam-metal-trims-carbon-data.html"
OLD_TITLE_ZH = "CBAM 與金屬輔料：鋼製鈕扣、鉚釘與氣眼的碳數據怎麼給"
OLD_SLUG = "cbam-metal-trims-carbon-data"

M = {
    "zh": "泰閣包裝 · 更新於 2026年12月2日",
    "en": "By TAGE Packaging · Updated December 2, 2026",
    "fr": "Par TAGE Packaging · Mis à jour le 2 décembre 2026",
    "es": "Por TAGE Packaging · Actualizado el 2 de diciembre de 2026",
    "ja": "泰閣包装 · 2026年12月2日更新",
    "ko": "TAGE 패키징 · 2026년 12월 2일 업데이트",
}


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
        elif kind == "callout":
            out.append('      <div class="callout" %s>%s</div>' % (A(data), esc(data["zh"])))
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


T2 = {
    "zh": "大豆油墨印吊牌與紙袋：真正改變的是什麼｜TAGE",
    "en": "Soy Ink on Custom Hang Tags and Paper Bags: What It Actually Changes | TAGE",
    "fr": "Encres végétales sur étiquettes et sacs papier : ce qui change vraiment | TAGE",
    "es": "Tintas vegetales en etiquetas y bolsas de papel: qué cambia de verdad | TAGE",
    "ja": "大豆インキの吊り札と紙袋：実際に何が変わるのか｜TAGE",
    "ko": "콩기름 잉크 행택과 종이봉투: 실제로 무엇이 달라지는가 | TAGE",
}
D2 = {
    "zh": "大豆與植物基油墨真正改變的是 VOC、脫墨與礦物油風險，不是光澤。四種油墨體系怎麼選、要什麼測試報告、能印什麼聲稱。",
    "en": "Soy and vegetable inks change VOC, deinking and mineral-oil risk, not gloss. How four ink systems compare, what to test, and which claim you can print.",
    "fr": "Les encres végétales changent les COV, le désencrage et le risque d'huiles minérales, pas la brillance. Comparer quatre systèmes, tester, alléguer.",
    "es": "Las tintas vegetales cambian los COV, el desentintado y el riesgo de aceites minerales, no el brillo. Comparar cuatro sistemas, ensayar y alegar.",
    "ja": "大豆・植物系インキが変えるのは VOC、脱墨性、鉱物油リスクであり、光沢ではありません。四つの方式の比較、試験、表示の書き方を整理します。",
    "ko": "콩기름·식물계 잉크가 바꾸는 것은 VOC, 탈묵성, 광물유 위험이며 광택이 아닙니다. 네 가지 방식의 비교와 시험, 표시 문구를 정리합니다.",
}
CAT2 = {
    "zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux durables",
    "es": "Materiales sostenibles", "ja": "環境配慮素材と加工", "ko": "친환경 소재와 공정",
}
H1_2 = {
    "zh": "大豆油墨不是環保標章：它到底改變了什麼",
    "en": "Soy Ink Is Not a Green Badge: What It Actually Changes",
    "fr": "L'encre végétale n'est pas un label : ce qu'elle change réellement",
    "es": "La tinta vegetal no es un sello verde: qué cambia realmente",
    "ja": "大豆インキは環境ラベルではない：実際に変わるもの",
    "ko": "콩기름 잉크는 친환경 마크가 아니다: 실제로 달라지는 것",
}

BODY2 = [
    ("p", {
        "zh": "越來越多品牌在吊牌與紙袋的印前會議上問一句：「可以用大豆油墨嗎？」這個問題值得回答，但答案不是「可以，很環保」。大豆油墨是一套以植物油替代部分礦物油載體的膠印油墨，它真正改變的是揮發性有機物（VOC）的來源、脫墨與回漿的表現、以及紙張裡礦物油殘留的風險；它不改變的是光澤上限、乾燥速度與成本結構。把這三件事分清，你才知道自己買到了什麼。",
        "en": "More and more brands ask one question in the prepress meeting: can we print with soy ink? It deserves an answer, but the answer is not yes, it is eco-friendly. Soy ink is an offset ink that replaces part of the mineral-oil vehicle with vegetable oil. What it really changes is where volatile organic compounds (VOC) come from, how the sheet deinks and repulps, and the mineral-oil residue risk in the paper; what it does not change is the gloss ceiling, drying speed or cost structure. Separate those three and you know what you bought.",
        "fr": "De plus en plus de marques posent une question en réunion prépresse : peut-on imprimer en encre végétale ? Elle mérite une réponse, mais pas « oui, c'est écologique ». Une encre végétale est une encre offset qui remplace une partie du véhicule à base d'huile minérale par une huile végétale. Ce qu'elle change réellement : l'origine des composés organiques volatils (COV), le comportement au désencrage et à la mise en pâte, et le risque de résidus d'huiles minérales dans le papier. Ce qu'elle ne change pas : le plafond de brillance, la vitesse de séchage et la structure de coût.",
        "es": "Cada vez más marcas preguntan en la reunión de preprensa: ¿podemos imprimir con tinta vegetal? Merece respuesta, pero no es sí, es ecológica. Una tinta vegetal es una tinta offset que sustituye parte del vehículo de aceite mineral por aceite vegetal. Lo que cambia de verdad es el origen de los compuestos orgánicos volátiles (COV), el comportamiento en el desentintado y el repulpado, y el riesgo de residuos de aceite mineral en el papel; lo que no cambia es el techo de brillo, la velocidad de secado ni la estructura de costes.",
        "ja": "刷版前の打ち合わせで「大豆インキで印刷できますか」と聞かれることが増えました。答える価値はありますが、「はい、環境に優しいです」ではありません。大豆インキは、鉱物油ワニスの一部を植物油に置き換えたオフセットインキです。実際に変わるのは、揮発性有機化合物（VOC）の発生源、脱墨と離解の挙動、紙中の鉱物油残留リスクです。変わらないのは、光沢の上限、乾燥速度、コスト構造です。この三つを分けて考えれば、何を買ったのかが分かります。",
        "ko": "인쇄 준비 회의에서 \"콩기름 잉크로 인쇄할 수 있나요\"라는 질문이 늘었습니다. 답할 가치는 있지만 \"네, 친환경입니다\"는 아닙니다. 콩기름 잉크는 광물유 바니시 일부를 식물유로 바꾼 오프셋 잉크입니다. 실제로 달라지는 것은 휘발성유기화합물(VOC) 발생원, 탈묵과 해리 거동, 종이 내 광물유 잔류 위험입니다. 달라지지 않는 것은 광택 상한, 건조 속도, 원가 구조입니다. 이 셋을 나눠 보면 무엇을 산 것인지 알 수 있습니다.",
    }),
    ("h2", {
        "zh": "一、「大豆油墨」的成分與標誌門檻",
        "en": "1. What soy ink is made of, and what the mark actually requires",
        "fr": "1. De quoi est faite une encre végétale, et ce qu'exige le label",
        "es": "1. De qué está hecha una tinta vegetal y qué exige el sello",
        "ja": "1. 大豆インキの成分とマークの要件",
        "ko": "1. 콩기름 잉크의 성분과 마크 요건",
    }),
    ("p", {
        "zh": "膠印油墨由顏料、樹脂、溶劑與助劑組成，其中「載體油」決定乾燥與轉移行為。傳統單張紙膠印油墨用礦物油（餾程較窄的石油餾分），大豆油墨則用環氧大豆油或精煉大豆油替代其中一部分，比例通常在兩成到四成之間，其餘仍是礦物油與樹脂——所以它不是「全植物」。美國大豆委員會的 SoySeal 標誌按印刷方式（單張紙膠印、輪轉熱固、報紙）設不同的最低大豆油含量門檻，門檻與配方比例都不是「100%」。採購時該要的是油墨供應商的成分聲明（載體油種類與比例、顏料索引號、是否含礦物油），而不是包裝上的葉子圖案。",
        "en": "An offset ink is pigment, resin, solvent and additives, and the carrier oil dictates drying and transfer. Conventional sheetfed ink uses mineral oil, a narrow petroleum distillate, while soy ink replaces part of it with epoxidised or refined soybean oil, typically 20 to 40 percent, with mineral oil and resin still in the formula. It is not all-plant. The SoySeal mark from the United Soybean Board sets different minimum soy-oil thresholds by printing process — sheetfed, heatset web and news — none of them 100 percent. What you should request is the ink maker's composition statement: carrier oil type and percentage, pigment index numbers, and whether mineral oil is present. Not the leaf on the can.",
        "fr": "Une encre offset, c'est pigment, résine, solvant et additifs, et c'est l'huile porteuse qui décide du séchage et du transfert. L'encre offset classique utilise une huile minérale, une coupe pétrolière étroite ; l'encre végétale en remplace une partie par de l'huile de soja époxydée ou raffinée, généralement 20 à 40 %, le reste demeurant huile minérale et résine. Elle n'est donc pas entièrement végétale. Le label SoySeal du United Soybean Board fixe des seuils minimaux différents selon le procédé — offset feuille, rotative heatset, journal — aucun à 100 %. Ce qu'il faut demander, c'est la déclaration de composition du fabricant d'encre : type et pourcentage d'huile porteuse, index colour index des pigments et présence ou non d'huile minérale. Pas la feuille sur le pot.",
        "es": "Una tinta offset es pigmento, resina, disolvente y aditivos, y el aceite vehículo decide el secado y la transferencia. La tinta offset convencional usa aceite mineral, una fracción de petróleo estrecha; la vegetal sustituye parte por aceite de soja epoxidado o refinado, normalmente entre un 20 y un 40 %, y el resto sigue siendo aceite mineral y resina. No es totalmente vegetal. El sello SoySeal del United Soybean Board fija umbrales mínimos distintos según el proceso —offset de hoja, rotativa heatset, prensa de periódico— y ninguno es del 100 %. Lo que hay que pedir es la declaración de composición del fabricante: tipo y porcentaje de aceite vehículo, índices de color de los pigmentos y si hay aceite mineral. No la hoja del bote.",
        "ja": "オフセットインキは顔料・樹脂・溶剤・添加剤からなり、乾燥と転移はキャリア油で決まります。従来の枚葉インキは鉱物油（狭い留分の石油系）を使い、大豆インキはその一部をエポキシ化大豆油や精製大豆油で置き換えます。割合は通常 2〜4 割で、残りは鉱物油と樹脂です。つまり「完全植物」ではありません。米国大豆委員会の SoySeal マークは印刷方式（枚葉、ヒートセット輪転、新聞）ごとに最低大豆油率の基準を定めており、いずれも 100% ではありません。求めるべきはインキメーカーの成分宣言（キャリア油の種類と比率、顔料のカラーインデックス番号、鉱物油の有無）であり、缶の葉っぱマークではありません。",
        "ko": "오프셋 잉크는 안료·수지·용제·첨가제로 구성되며 건조와 전이는 캐리어 오일이 결정합니다. 기존 매엽 잉크는 광물유(좁은 유분의 석유계)를 쓰고, 콩기름 잉크는 그 일부를 에폭시화 대두유나 정제 대두유로 바꿉니다. 비율은 보통 20~40%이며 나머지는 광물유와 수지입니다. 즉 '완전 식물성'이 아닙니다. 미국대두위원회의 SoySeal 마크는 인쇄 방식(매엽, 히트셋 윤전, 신문)별로 최소 대두유 함량 기준을 다르게 두며 어느 것도 100%가 아닙니다. 요구할 것은 잉크 제조사의 성분 선언(캐리어 오일 종류와 비율, 안료 컬러인덱스 번호, 광물유 포함 여부)이지 통에 그려진 잎사귀가 아닙니다.",
    }),
    ("h2", {
        "zh": "二、VOC：省在哪一段，不是省在油墨罐上",
        "en": "2. VOC: which part of the process it saves, not the ink tin",
        "fr": "2. COV : ce qui baisse dans le procédé, pas dans le pot",
        "es": "2. COV: qué baja en el proceso, no en el bote",
        "ja": "2. VOC：減るのは工程のどこか、缶の中ではない",
        "ko": "2. VOC: 줄어드는 지점은 공정이지 잉크 통이 아니다",
    }),
    ("p", {
        "zh": "單張紙膠印的 VOC 大頭不是油墨本身，而是潤版液（異丙醇或替代醇）與洗車水。把礦物油墨換成大豆油墨，對這一段的排放影響有限；真正大的槓桿在別處：軟包裝與薄膜印刷若從溶劑型凹印改成水性柔印，VOC 與溶劑殘留是數量級的差別；紙袋若用大豆油膠印替代溶劑型上光，也能同時去掉一批芳香烴。中國 GB 38507-2020 對油墨中 VOC 含量設了限值，按油墨類型分檔，這是目前少數能直接寫進驗收條款的硬指標；歐盟端則靠溶劑排放指令與工廠許可，不在油墨標籤上。要判斷「大豆墨到底省了多少」，得問印刷廠的溶劑使用清單與廢氣處理方式，而不是油墨型號。",
        "en": "In sheetfed offset the VOC load comes mainly from fountain solution, that is isopropyl alcohol or its replacements, and from wash-up solvent, not from the ink itself. Swapping mineral for soy ink barely moves that number. The larger levers sit elsewhere: if a flexible-packaging job moves from solvent gravure to water-based flexo, VOC and solvent residue change by an order of magnitude, and a paper bag printed with soy-based offset instead of solvent varnish also removes a batch of aromatics. China's GB 38507-2020 sets VOC content limits for inks, graded by ink type, and is one of the few hard numbers you can write into an acceptance clause; in the EU the control runs through solvent-emission rules and site permits rather than an ink label. To know how much a soy ink actually saves, ask the printer for its solvent inventory and abatement setup, not the ink grade.",
        "fr": "En offset feuille, la charge de COV vient surtout de la solution de mouillage, alcool isopropylique ou substituts, et du solvant de nettoyage, pas de l'encre. Remplacer une encre minérale par une végétale ne bouge presque pas ce chiffre. Les vrais leviers sont ailleurs : passer un emballage souple de l'héliogravure solvant à la flexographie aqueuse change les COV et les résidus de solvant d'un ordre de grandeur, et un sac papier imprimé en offset végétal au lieu d'un vernis solvant élimine aussi une série d'aromatiques. La norme chinoise GB 38507-2020 fixe des limites de COV par type d'encre, l'un des rares chiffres durs utilisables dans une clause de réception ; côté UE, le contrôle passe par les règles d'émission de solvants et les autorisations d'exploitation, pas par l'étiquette de l'encre. Pour savoir ce qu'une encre végétale économise, demandez à l'imprimeur son inventaire de solvants et son traitement des rejets, pas la référence d'encre.",
        "es": "En offset de hoja, la carga de COV viene sobre todo de la solución de mojado —alcohol isopropílico o sus sustitutos— y del disolvente de limpieza, no de la tinta. Cambiar tinta mineral por vegetal apenas mueve esa cifra. Las palancas grandes están en otro sitio: si un trabajo de envase flexible pasa de huecograbado con disolvente a flexografía al agua, los COV y el residuo de disolvente cambian un orden de magnitud, y una bolsa de papel impresa con offset vegetal en lugar de barniz disolvente elimina además una tanda de aromáticos. La norma china GB 38507-2020 fija límites de COV por tipo de tinta, una de las pocas cifras duras que se pueden escribir en una cláusula de aceptación; en la UE el control va por normas de emisión de disolventes y permisos de planta, no por la etiqueta de la tinta. Para saber cuánto ahorra una tinta vegetal, pida al impresor su inventario de disolventes y su sistema de depuración, no la referencia de tinta.",
        "ja": "枚葉オフセットの VOC の主因はインキではなく、湿し水（イソプロピルアルコールや代替アルコール）と洗浄溶剤です。鉱物油インキを大豆インキに替えても、この数字はほとんど動きません。大きなレバーは別にあります。軟包装を溶剤グラビアから水性フレキソへ変えれば、VOC と溶剤残留は桁で変わります。紙袋で溶剤系ニスの代わりに大豆油系オフセットを使えば、芳香族もまとめて減ります。中国の GB 38507-2020 はインキ種類別に VOC 含有量の上限を定めており、受入条項に書ける数少ない数値です。EU 側は溶剤排出規制と工場許可で管理され、インキのラベルでは判断できません。大豆インキがどれだけ減らすかは、インキ品番ではなく印刷会社の溶剤使用リストと排ガス処理方式を聞いて判断してください。",
        "ko": "매엽 오프셋의 VOC 주범은 잉크가 아니라 습수액(이소프로필알코올 또는 대체 알코올)과 세척 용제입니다. 광물유 잉크를 콩기름 잉크로 바꿔도 이 수치는 거의 움직이지 않습니다. 큰 지렛대는 다른 곳에 있습니다. 연포장을 용제 그라비어에서 수성 플렉소로 바꾸면 VOC와 용제 잔류가 자릿수로 달라지고, 종이봉투를 용제 바니시 대신 콩기름 오프셋으로 인쇄하면 방향족도 함께 줄어듭니다. 중국 GB 38507-2020은 잉크 유형별 VOC 함량 한도를 정하며 합격 조항에 쓸 수 있는 드문 수치입니다. EU는 용제 배출 규정과 공장 허가로 관리하며 잉크 라벨로 판단하지 않습니다. 콩기름 잉크가 얼마나 줄이는지는 잉크 품번이 아니라 인쇄사의 용제 사용 목록과 배기가스 처리 방식을 물어 판단하십시오.",
    }),
    ("h2", {
        "zh": "三、脫墨與回漿：油墨很少是障礙，覆膜才是",
        "en": "3. Deinking and repulping: the ink is rarely the problem, the laminate is",
        "fr": "3. Désencrage et mise en pâte : l'encre rarement, le pelliculage souvent",
        "es": "3. Desentintado y repulpado: la tinta rara vez, el laminado a menudo",
        "ja": "3. 脱墨と離解：障壁はインキよりラミネート",
        "ko": "3. 탈묵과 해리: 걸림돌은 잉크보다 라미네이트",
    }),
    ("p", {
        "zh": "紙張回收廠評判一批紙能不能脫墨，用的是標準化方法——INGEDE 方法 11 就是業界常用的脫墨性評估，用回收紙在實驗室浮選後量測亮度與殘墨點。以大豆油或植物油為載體的膠印墨，在這類測試裡通常表現正常；真正讓整批紙降級的，是 PE 覆膜、UV 上光、金属箔與不乾膠殘膠。所以如果品牌的目標是「紙袋與吊牌能回到造紙廠」，優先順序應該是：去覆膜 → 改水性光油 → 控制實地墨面積 → 最後才是換油墨種類。只換油墨而保留覆膜，等於在漏水的桶上換水龍頭。",
        "en": "A paper mill judges deinkability with a standardised method, and INGEDE Method 11 is the one the industry commonly uses: recycled stock is floated in the lab and brightness plus residual ink specks are measured. Offset inks carried by soy or vegetable oil generally behave well in that test. What actually downgrades a load is PE lamination, UV varnish, metallic foil and adhesive residue. So if the brand's goal is for bags and tags to return to a paper mill, the order of work is: remove the lamination, move to water-based varnish, control solid ink area, and only then change ink chemistry. Swapping the ink while keeping the laminate is changing the tap on a leaking bucket.",
        "fr": "Une papeterie juge la désencrabilité par une méthode normalisée, et la méthode INGEDE 11 est la plus courante : la matière recyclée est flottée en laboratoire et l'on mesure la blancheur et les points d'encre résiduels. Les encres offset à huile végétale s'y comportent généralement bien. Ce qui dégrade réellement un lot, c'est le pelliculage PE, le vernis UV, le film métallique et les résidus d'adhésif. Si l'objectif de la marque est que sacs et étiquettes retournent en papeterie, l'ordre est donc : supprimer le pelliculage, passer au vernis aqueux, maîtriser la surface d'encre en aplat, et seulement ensuite changer la chimie de l'encre. Changer l'encre en gardant le pelliculage, c'est changer le robinet d'un seau percé.",
        "es": "Una papelera juzga el desentintado con un método normalizado, y el método INGEDE 11 es el más habitual: la materia reciclada se flota en laboratorio y se miden blancura y puntos de tinta residuales. Las tintas offset con aceite vegetal suelen comportarse bien. Lo que realmente degrada un lote es el laminado PE, el barniz UV, la lámina metálica y el residuo de adhesivo. Si el objetivo de la marca es que bolsas y etiquetas vuelvan a la papelera, el orden es: quitar el laminado, pasar a barniz acuoso, controlar la superficie de tinta en pleno y solo después cambiar la química de la tinta. Cambiar la tinta manteniendo el laminado es cambiar el grifo de un cubo agujereado.",
        "ja": "製紙工場は脱墨性を標準法で評価します。代表的が INGEDE 法 11 で、再生原料を実験室で浮選し、白色度と残墨点を測ります。植物油キャリアのオフセットインキはこの試験でおおむね良好です。実際にロット全体を低級化するのは、PE ラミネート、UV ニス、金属箔、粘着剤の残りです。ブランドの目的が「袋と吊り札を製紙工場に戻すこと」なら、順序はラミを外す → 水系ニスへ → ベタ墨面積を抑える → 最後にインキの化学を変える、です。ラミを残したままインキだけ替えるのは、穴の開いた桶の蛇口を替えるようなものです。",
        "ko": "제지 공장은 탈묵성을 표준법으로 평가하며, 대표적인 것이 INGEDE법 11입니다. 재생 원료를 실험실에서 부상 분리해 백색도와 잔묵 점을 측정합니다. 식물유 캐리어 오프셋 잉크는 이 시험에서 대체로 양호합니다. 실제로 로트 전체를 저급화하는 것은 PE 라미네이트, UV 바니시, 금속박, 접착제 잔여물입니다. 브랜드 목표가 '봉투와 행택을 제지 공장으로 되돌리는 것'이라면 순서는 라미네이트 제거 → 수성 바니시 → 전면 잉크 면적 억제 → 마지막으로 잉크 화학 변경입니다. 라미네이트를 두고 잉크만 바꾸는 것은 구멍 난 양동이의 수도꼭지를 바꾸는 일입니다.",
    }),
    ("h2", {
        "zh": "四、生產端的代價：乾燥、光澤與色域",
        "en": "4. What it costs on press: drying, gloss and gamut",
        "fr": "4. Ce que cela coûte en production : séchage, brillance, gamut",
        "es": "4. Lo que cuesta en máquina: secado, brillo y gama",
        "ja": "4. 生産現場の代償：乾燥・光沢・色域",
        "ko": "4. 생산 현장의 대가: 건조·광택·색역",
    }),
    ("ul", [
        {"zh": "乾燥：植物油靠氧化結膜，比礦物油慢。塗佈紙上差異小，未塗佈的牛皮紙與再生紙上必須加噴粉、降低堆疊高度或延長晾乾，否則會背面沾黏。厚紙袋（200–250 g/m²）雙面滿版時最明顯。",
         "en": "Drying: vegetable oils set by oxidation and are slower than mineral oils. On coated stock the difference is small; on uncoated kraft and recycled paper you need more anti-setoff spray, lower pile heights or longer curing, or the sheets block. It shows most on a heavy 200 to 250 g/m² bag printed both sides.",
         "fr": "Séchage : les huiles végétales sèchent par oxydation, plus lentement que les minérales. Sur couché l'écart est faible ; sur kraft non couché et papier recyclé, il faut plus d'antimaculant, des piles plus basses ou un séchage prolongé, sinon les feuilles maculent. Cela se voit surtout sur un sac kraft de 200 à 250 g/m² au format 32 × 45 cm imprimé recto-verso.",
         "es": "Secado: los aceites vegetales secan por oxidación y más despacio que los minerales. Sobre estucado la diferencia es pequeña; sobre kraft no estucado y papel reciclado hacen falta más antimaculante, pilas más bajas o más curado, o las hojas se pegan. Se nota sobre todo en una bolsa kraft de 200 a 250 g/m² en formato 32 × 45 cm impresa a dos caras.",
         "ja": "乾燥：植物油は酸化重合で乾くため、鉱物油より遅い。コート紙では差は小さいですが、未塗工のクラフト紙や再生紙では、裏移り防止パウダーの増量、積み高さを下げる、乾燥時間を延ばすのいずれかが必要です。200〜250 g/m² の厚手袋を両面ベタ印刷すると最も顕著に出ます。",
         "ko": "건조: 식물유는 산화 중합으로 건조되어 광물유보다 느립니다. 코팅지에서는 차이가 작지만, 비코팅 크라프트지와 재생지에서는 방지분을 늘리거나 적재 높이를 낮추거나 건조 시간을 늘려야 하며, 아니면 뒷묻음이 생깁니다. 200~250 g/m² 두꺼운 봉투를 양면 전면 인쇄할 때 가장 두드러집니다."},
        {"zh": "光澤：植物油的折射率與礦物油接近，但成膜較軟，實地黑與深藍在高光銅版紙上的鏡面感略低。要極致光澤，實務上是上水性或 UV 光油解決，而不是換油墨。",
         "en": "Gloss: the refractive index is close, but the film is softer, so solid black and deep blue read slightly less mirror-like on high-gloss art paper. For maximum gloss the practical answer is a water-based or UV varnish, not a different ink.",
         "fr": "Brillance : l'indice de réfraction est proche, mais le film est plus souple, donc un noir ou un bleu profond paraît un peu moins miroir sur couché brillant. Pour une brillance maximale, la réponse pratique est un vernis aqueux déposé à 3 à 5 g/m², ou un UV, pas une autre encre.",
         "es": "Brillo: el índice de refracción es parecido, pero la película es más blanda, así que el negro pleno y el azul profundo se ven algo menos espejo sobre estucado brillante. Para brillo máximo la respuesta práctica es un barniz acuoso de 3 a 5 g/m² o un UV, no otra tinta.",
         "ja": "光沢：屈折率は近いものの皮膜が軟らかく、高光沢コート紙のベタ黒や濃紺は鏡面感がわずかに下がります。最大光沢が必要なら、インキを替えるのではなく水系または UV ニスで解決するのが実務的です。",
         "ko": "광택: 굴절률은 비슷하지만 피막이 무르므로 고광택 아트지의 전면 검정과 진한 남색은 거울 같은 느낌이 약간 떨어집니다. 최대 광택이 필요하면 잉크를 바꾸는 것이 아니라 수성 또는 UV 바니시로 해결하는 것이 실무적입니다."},
        {"zh": "色域：大豆墨的顏料體系與傳統墨相同，色域沒有本質差別；但同一專色在不同油墨品牌間的匹配要靠打樣確認，別用上一批的墨色資料直接放行。吊牌要對色時，仍以分光光度計的 dE 值驗收，不靠目視。",
         "en": "Gamut: the pigment systems are the same as conventional inks, so there is no inherent gamut penalty, but matching one spot colour across ink brands still needs a drawdown or proof. Do not release on last season's ink data. Where a tag must match, accept on a spectrophotometer dE value, not on the eye.",
         "fr": "Gamut : les systèmes pigmentaires sont les mêmes que les encres classiques, donc pas de perte intrinsèque ; mais l'accord d'une couleur d'accompagnement entre deux marques d'encre exige une tireuse ou une épreuve. Ne validez pas sur les données de la saison passée. Là où l'étiquette doit s'accorder, réceptionnez sur un dE au spectrophotomètre, pas à l'œil.",
         "es": "Gama: los sistemas de pigmento son los mismos que en tintas convencionales, así que no hay pérdida intrínseca; pero igualar un color directo entre marcas de tinta exige un testigo o una prueba. No libere con los datos de la temporada pasada. Donde la etiqueta deba casar, acepte por valor dE de espectrofotómetro, no a ojo.",
         "ja": "色域：顔料系は従来インキと同じで、本質的な色域劣化はありません。ただし同一の特色をインキブランド間で合わせるには、展色やプルーフでの確認が必要です。前シーズンのインキデータで承認しないでください。吊り札を合わせる場合は、目視ではなく分光光度計の dE 値で受入します。",
         "ko": "색역: 안료 계는 기존 잉크와 같아 본질적 색역 손실은 없습니다. 다만 같은 별색을 잉크 브랜드 간에 맞추려면 전색 시편이나 프루프가 필요합니다. 지난 시즌 잉크 데이터로 승인하지 마십시오. 행택을 맞춰야 할 때는 육안이 아니라 분광측색계 dE 값으로 합격 판정하십시오."},
        {"zh": "成本：大豆墨的單價通常高於同檔礦物油墨，但單位印刷面積的用量相近，整張吊牌的成本增幅多在個位數百分比；真正拉高成本的是「同時要求大豆墨＋去覆膜＋水性光油」這種組合，因為它改變了後道工序。",
         "en": "Cost: soy ink typically prices above the equivalent mineral ink, but consumption per printed area is similar, so the increase on a finished tag usually stays in the single digits of a percent. What really raises cost is demanding soy ink plus no lamination plus water-based varnish at once, because that changes the finishing line.",
         "fr": "Coût : une encre végétale se situe au-dessus de l'équivalent minéral, mais la consommation par surface imprimée est proche, donc la hausse sur une étiquette finie reste souvent à un chiffre en pourcentage. Ce qui renchérit vraiment, c'est d'exiger en même temps encre végétale, absence de pelliculage et vernis aqueux, car cela modifie la finition.",
         "es": "Coste: la tinta vegetal suele situarse por encima de la mineral equivalente, pero el consumo por superficie impresa es parecido, así que la subida en una etiqueta acabada suele quedar en un dígito porcentual. Lo que encarece de verdad es exigir a la vez tinta vegetal, sin laminado y barniz acuoso, porque cambia la línea de acabado.",
         "ja": "コスト：大豆インキは同等の鉱物油インキより単価が高いのが通常ですが、印刷面積あたりの使用量は近く、吊り札完成品での上昇は一桁台の％に収まることが多いです。本当にコストを押し上げるのは「大豆インキ＋ラミなし＋水系ニス」を同時に求めることで、後工程が変わるためです。",
         "ko": "원가: 콩기름 잉크는 동급 광물유 잉크보다 단가가 높은 것이 보통이지만 인쇄 면적당 사용량은 비슷해 완성 행택 기준 상승 폭은 한 자릿수 퍼센트에 머무는 경우가 많습니다. 실제로 원가를 올리는 것은 '콩기름 잉크+라미네이트 없음+수성 바니시'를 동시에 요구하는 조합이며, 후가공 공정이 바뀌기 때문입니다."},
    ]),
    ("h2", {
        "zh": "五、食品接觸與礦物油：紙袋最容易踩的那條線",
        "en": "5. Food contact and mineral oil: where paper bags get caught",
        "fr": "5. Contact alimentaire et huiles minérales : le piège des sacs papier",
        "es": "5. Contacto alimentario y aceites minerales: la trampa de las bolsas de papel",
        "ja": "5. 食品接触と鉱物油：紙袋が最も引っかかる線",
        "ko": "5. 식품 접촉과 광물유: 종이봉투가 가장 잘 걸리는 선",
    }),
    ("p", {
        "zh": "同一隻紙袋如果可能裝食品（烘焙、糖果、外賣二次包裝），就落入食品接觸材料範疇：歐盟側看 Regulation (EC) No 1935/2004 的通用安全要求，油墨還要符合食品接觸油墨的 GMP 與正面清單慣例（瑞士 SR 817.023.21 的清單是業界最常被引用的參照）；中國要符合 GB 9685 對添加劑的使用規定；日本受食品衛生法約束；韓國按食品用器具、容器、包裝的基準與規格管理。更隱蔽的風險是礦物油烴（MOSH/MOAH）：再生紙纖維本身可能帶有來自舊報紙的礦物油，若再用礦物油墨印刷，總量會疊加。這也是「再生紙＋植物油墨」在食品包裝上比「原生紙＋礦物油墨」更容易通過迁移測試的原因——遷移測試依 EU 10/2011 與各國方法，要以實際條件（溫度、時間、脂肪模擬物）出報告。",
        "en": "If the same paper bag may hold food — bakery, confectionery, secondary takeaway packaging — it falls inside food-contact rules: in the EU the general safety requirement of Regulation (EC) No 1935/2004 applies, and inks follow food-contact GMP plus positive-list practice, of which the Swiss list in SR 817.023.21 is the most cited reference; China requires compliance with GB 9685 for additives; Japan applies the Food Sanitation Act; Korea manages it under the standards and specifications for food utensils, containers and packaging. The quieter risk is mineral oil hydrocarbons, MOSH and MOAH: recycled fibre may already carry mineral oil from old newsprint, and printing with mineral-oil ink stacks on top. That is why recycled paper with vegetable ink is often easier to clear on food packaging than virgin paper with mineral ink — and migration testing must be reported under actual conditions of temperature, time and fatty simulant, following EU 10/2011 and national methods.",
        "fr": "Si le même sac papier peut contenir des aliments — boulangerie, confiserie, emballage secondaire de vente à emporter — il entre dans le champ des matériaux au contact des denrées : dans l'UE s'applique l'exigence de sécurité générale du règlement (CE) n° 1935/2004, et les encres suivent les bonnes pratiques de fabrication et les listes positives, la liste suisse du SR 817.023.21 étant la référence la plus citée ; en Chine, il faut respecter GB 9685 pour les additifs ; au Japon, la loi sur l'hygiène alimentaire s'applique ; en Corée, les normes et spécifications des ustensiles, contenants et emballages alimentaires. Le risque plus discret, ce sont les hydrocarbures d'huiles minérales (MOSH/MOAH) : la fibre recyclée peut déjà porter de l'huile minérale issue de vieux journaux, et une encre minérale s'y ajoute. C'est pourquoi papier recyclé et encre végétale passent souvent mieux les essais de migration que papier vierge et encre minérale — essais à réaliser dans les conditions réelles de température, de durée et de simulant gras, selon le règlement (UE) 10/2011 et les méthodes nationales.",
        "es": "Si la misma bolsa de papel puede contener alimentos —panadería, confitería, envase secundario de comida para llevar— entra en el ámbito de materiales en contacto con alimentos: en la UE aplica el requisito general de seguridad del Reglamento (CE) n.º 1935/2004 y las tintas siguen las buenas prácticas de fabricación y las listas positivas, siendo la lista suiza del SR 817.023.21 la referencia más citada; en China hay que cumplir GB 9685 para aditivos; en Japón aplica la ley de sanidad alimentaria; en Corea se gestiona por las normas y especificaciones de utensilios, recipientes y envases alimentarios. El riesgo más silencioso son los hidrocarburos de aceite mineral (MOSH/MOAH): la fibra reciclada puede traer ya aceite mineral del papel prensa viejo y la tinta mineral se suma. Por eso papel reciclado con tinta vegetal suele superar mejor los ensayos de migración que papel virgen con tinta mineral, con informe en condiciones reales de temperatura, tiempo y simulante graso según el Reglamento (UE) 10/2011 y métodos nacionales.",
        "ja": "同じ紙袋が食品を入れる可能性があるなら（ベーカリー、菓子、テイクアウトの二次包装）、食品接触材料の範囲に入ります。EU では Regulation (EC) No 1935/2004 の一般安全要件が適用され、インキは食品接触の GMP とポジティブリストの慣行に従います。最も引用されるのがスイスの SR 817.023.21 のリストです。中国は添加剤について GB 9685、日本は食品衛生法、韓国は食品用器具・容器・包装の基準及び規格で管理されます。より見えにくいリスクは鉱物油炭化水素（MOSH/MOAH）です。再生繊維には古新聞由来の鉱物油が既に含まれることがあり、そこに鉱物油インキが積み上がります。再生紙＋植物油インキが、バージン紙＋鉱物油インキより移行試験を通しやすいのはこのためです。試験は実際の温度・時間・脂肪性模擬溶媒の条件で、EU 10/2011 と各国法に沿って報告書を取ってください。",
        "ko": "같은 종이봉투가 식품을 담을 수 있다면(베이커리, 제과, 테이크아웃 2차 포장) 식품접촉 재료 범위에 들어갑니다. EU에서는 Regulation (EC) No 1935/2004의 일반 안전 요건이 적용되고, 잉크는 식품접촉 GMP와 포지티브리스트 관행을 따르며, 가장 많이 인용되는 참조가 스위스 SR 817.023.21 목록입니다. 중국은 첨가제에 대해 GB 9685, 일본은 식품위생법, 한국은 식품용 기구·용기·포장의 기준 및 규격으로 관리합니다. 더 조용한 위험은 광물유 탄화수소(MOSH/MOAH)입니다. 재생 섬유에는 오래된 신문지 유래 광물유가 이미 있을 수 있고 여기에 광물유 잉크가 더해집니다. 재생지+식물유 잉크가 신소재지+광물유 잉크보다 이행 시험을 통과하기 쉬운 이유입니다. 시험은 실제 온도·시간·지방성 모사용매 조건에서 EU 10/2011과 각국 방법에 따라 성적서를 받으십시오.",
    }),
    ("h2", {
        "zh": "六、能印什麼說法：各市場的標示與聲稱口徑",
        "en": "6. What you may print: labelling and claims by market",
        "fr": "6. Ce que vous pouvez imprimer : étiquetage et allégations par marché",
        "es": "6. Qué puede imprimir: etiquetado y alegaciones por mercado",
        "ja": "6. 印刷できる表現：市場別の表示と表示規制",
        "ko": "6. 인쇄할 수 있는 문구: 시장별 표시와 표시 규제",
    }),
    ("p", {
        "zh": "先說結論：不要在吊牌上寫「環保油墨」或「eco-friendly ink」這種泛稱。歐盟的綠色聲稱指令（Directive (EU) 2024/825）要求環境聲稱有據可查、不得用籠統詞彙；法國《消費法典》（Code de la consommation）與 AGEC 法（loi n° 2020-105）同時管包裝的 Triman 標示與聲稱；西班牙 Ley 7/2022 要求包裝標示材質與分選去向，聲稱受 Ley 3/1991 不正當競爭規範約束；日本環境聲稱受景品表示法管，纖維與材質標示受家庭用品品質表示法管；韓國環境表述受 표시광고법 管，包裝另有 분리배출 표시 의무。可以寫的是具體且可核的句子：「外袋使用大豆油系油墨印刷」「紙張為 FSC 認證、未覆膜、可回漿」——把形容詞換成可驗證的名詞與製程。真要宣稱 VOC 降低，就引用 GB 38507-2020 的限值或印刷廠的溶劑清單數據，來源寫在旁邊。",
        "en": "Start with the conclusion: do not print eco-friendly ink, or 环保油墨, or any generic phrase. The EU green claims directive, Directive (EU) 2024/825, requires environmental claims to be substantiated and rules out vague wording; in France the Code de la consommation and the AGEC law (loi n° 2020-105) govern both the Triman mark on packaging and the claim itself; Spain's Ley 7/2022 requires material and sorting information on packaging, with claims policed under Ley 3/1991 on unfair competition; Japan governs environmental claims under the Act against Unjustifiable Premiums and Misleading Representations and material labelling under the Household Goods Quality Labelling Act; Korea governs environmental wording under the Act on Fair Labelling and Advertising, with a separate separate-discharge marking duty on packaging. What you can print is specific and checkable: the outer bag is printed with soy-based ink; the paper is FSC certified, unlaminated and repulpable. Replace the adjective with a verifiable noun and a process. If you claim lower VOC, cite the GB 38507-2020 limit or the printer's solvent inventory, and put the source next to the claim.",
        "fr": "Commençons par la conclusion : n'imprimez pas « encre écologique » ni aucune formule générique. La directive européenne sur les allégations vertes, directive (UE) 2024/825, exige des allégations étayées et exclut les formulations vagues ; en France, le Code de la consommation et la loi AGEC (loi n° 2020-105) encadrent à la fois la marque Triman sur l'emballage et l'allégation elle-même ; en Espagne, la Ley 7/2022 impose les informations de matériau et de tri, les allégations relevant de la Ley 3/1991 sur la concurrence déloyale ; au Japon, les allégations environnementales relèvent de la loi contre les primes injustifiables et les représentations trompeuses, et le marquage des matériaux de la loi sur l'étiquetage de qualité des biens de consommation ; en Corée, les formulations environnementales relèvent de la loi sur l'étiquetage et la publicité équitables, avec une obligation distincte de marquage du tri sélectif. Ce que vous pouvez imprimer est précis et vérifiable : le sac extérieur est imprimé à l'encre à base d'huile de soja ; le papier est certifié FSC, sans pelliculage et repulpable. Remplacez l'adjectif par un nom et un procédé vérifiables. Si vous annoncez moins de COV, citez la limite GB 38507-2020 ou l'inventaire de solvants de l'imprimeur, source à côté.",
        "es": "Empecemos por la conclusión: no imprima tinta ecológica ni ninguna fórmula genérica. La directiva europea de alegaciones verdes, Directiva (UE) 2024/825, exige alegaciones fundamentadas y descarta formulaciones vagas; en Francia, el Code de la consommation y la ley AGEC (loi n° 2020-105) regulan tanto la marca Triman del envase como la alegación; en España, la Ley 7/2022 exige información de material y destino de triaje, y las alegaciones se rigen por la Ley 3/1991 de competencia desleal; en Japón las alegaciones ambientales se rigen por la ley contra primas injustificables y representaciones engañosas y el marcado de materiales por la ley de etiquetado de calidad de bienes de consumo; en Corea las expresiones ambientales se rigen por la ley de etiquetado y publicidad justos, con una obligación aparte de marcado de vertido separado. Lo que sí puede imprimir es concreto y verificable: la bolsa exterior está impresa con tinta de base de aceite de soja; el papel es FSC, sin laminado y repulpable. Sustituya el adjetivo por un sustantivo verificable y un proceso. Si alega menos COV, cite el límite GB 38507-2020 o el inventario de disolventes del impresor, con la fuente al lado.",
        "ja": "結論から言えば、「環境に優しいインキ」「エコインキ」といった漠然とした表現は印刷しないことです。EU のグリーンクレーム指令 Directive (EU) 2024/825 は環境表示に根拠を求め、曖昧な語を排除します。フランスは Code de la consommation と AGEC 法（loi n° 2020-105）が包装の Triman 表示と表示内容の両方を規制し、スペインは Ley 7/2022 が材質と分別先の表示を求め、表示は Ley 3/1991 の不正競争法の対象です。日本は環境表示が景品表示法、材質表示が家庭用品品質表示法の対象です。韓国は環境表現が 표시광고법 の対象で、包装には 분리배출 표시 의무 が別途あります。書けるのは具体的で検証可能な文です。「外袋は大豆油系インキで印刷」「紙は FSC 認証、ラミネートなし、離解可能」。形容詞を検証できる名詞と工程に置き換えてください。VOC 削減を訴えるなら、GB 38507-2020 の上限値か印刷会社の溶剤リストを根拠として併記します。",
        "ko": "결론부터 말하면 '친환경 잉크' 같은 막연한 표현은 인쇄하지 마십시오. EU 그린클레임 지침 Directive (EU) 2024/825는 환경 표시에 근거를 요구하고 모호한 표현을 배제합니다. 프랑스는 Code de la consommation과 AGEC법(loi n° 2020-105)이 포장의 Triman 표시와 표시 내용을 함께 규율하고, 스페인은 Ley 7/2022가 재질과 분리배출처 표시를 요구하며 표시는 Ley 3/1991 부정경쟁법 대상입니다. 일본은 환경 표시가 景品表示法, 재질 표시가 家庭用品品質表示法 대상입니다. 한국은 환경 표현이 표시광고법 대상이며 포장에는 분리배출 표시 의무가 별도로 있습니다. 쓸 수 있는 것은 구체적이고 검증 가능한 문장입니다. '겉봉투는 대두유계 잉크로 인쇄', '종이는 FSC 인증, 라미네이트 없음, 해리 가능'. 형용사를 검증 가능한 명사와 공정으로 바꾸십시오. VOC 저감을 주장하려면 GB 38507-2020 한도나 인쇄사 용제 목록을 근거로 함께 적으십시오.",
    }),
    ("table", (
        [
            {"zh": "油墨體系", "en": "Ink system", "fr": "Système d'encre", "es": "Sistema de tinta", "ja": "インキ方式", "ko": "잉크 방식"},
            {"zh": "VOC 主要來源", "en": "Main VOC source", "fr": "Source principale de COV", "es": "Fuente principal de COV", "ja": "VOC の主な発生源", "ko": "VOC 주 발생원"},
            {"zh": "脫墨/回漿", "en": "Deink / repulp", "fr": "Désencrage / pâte", "es": "Desentintado / pasta", "ja": "脱墨／離解", "ko": "탈묵/해리"},
            {"zh": "適用", "en": "Best for", "fr": "Idéal pour", "es": "Adecuado para", "ja": "適する用途", "ko": "적합 용도"},
        ],
        [
            [{"zh": "礦物油膠印", "en": "Mineral-oil offset", "fr": "Offset huile minérale", "es": "Offset de aceite mineral", "ja": "鉱物油オフセット", "ko": "광물유 오프셋"},
             {"zh": "潤版液與洗車水", "en": "Fountain solution and wash", "fr": "Solution de mouillage et lavage", "es": "Solución de mojado y lavado", "ja": "湿し水と洗浄", "ko": "습수액과 세척"},
             {"zh": "可，但礦物油殘留高", "en": "Yes, but higher mineral-oil residue", "fr": "Oui, mais résidus minéraux élevés", "es": "Sí, pero más residuo mineral", "ja": "可。ただし鉱物油残留は多い", "ko": "가능하나 광물유 잔류 많음"},
             {"zh": "短單、鏡面光澤要求高的吊牌", "en": "Short runs and high-gloss tags", "fr": "Petits tirages, étiquettes très brillantes", "es": "Tiradas cortas y etiquetas muy brillantes", "ja": "小ロット、高光沢の吊り札", "ko": "소량, 고광택 행택"}],
            [{"zh": "大豆油膠印", "en": "Soy-oil offset", "fr": "Offset huile de soja", "es": "Offset de aceite de soja", "ja": "大豆油オフセット", "ko": "대두유 오프셋"},
             {"zh": "潤版液（油墨本身較低）", "en": "Fountain solution; ink itself lower", "fr": "Solution de mouillage ; encre plus basse", "es": "Solución de mojado; la tinta, menos", "ja": "湿し水（インキ自体は低い）", "ko": "습수액(잉크 자체는 낮음)"},
             {"zh": "好，殘墨點少", "en": "Good, fewer ink specks", "fr": "Bon, moins de points d'encre", "es": "Bueno, menos motas", "ja": "良好、残墨点が少ない", "ko": "양호, 잔묵 점 적음"},
             {"zh": "再生紙吊牌、未覆膜紙袋", "en": "Recycled-paper tags, unlaminated bags", "fr": "Étiquettes en recyclé, sacs sans pelliculage", "es": "Etiquetas de papel reciclado, bolsas sin laminar", "ja": "再生紙の吊り札、ラミなし紙袋", "ko": "재생지 행택, 라미 없는 종이봉투"}],
            [{"zh": "水性柔印", "en": "Water-based flexo", "fr": "Flexographie aqueuse", "es": "Flexografía al agua", "ja": "水性フレキソ", "ko": "수성 플렉소"},
             {"zh": "極低，主要是乾燥段", "en": "Very low, mostly the drying stage", "fr": "Très bas, surtout le séchage", "es": "Muy bajo, sobre todo el secado", "ja": "非常に低い（主に乾燥工程）", "ko": "매우 낮음(주로 건조 단계)"},
             {"zh": "好，但塗層厚時較慢", "en": "Good, slower when the coat is heavy", "fr": "Bon, plus lent si le dépôt est épais", "es": "Bueno, más lento con capa gruesa", "ja": "良好。厚塗りだと遅い", "ko": "양호하나 도포가 두꺼우면 느림"},
             {"zh": "牛皮紙袋、瓦楞外箱", "en": "Kraft bags and corrugated cartons", "fr": "Sacs kraft, cartons ondulés", "es": "Bolsas kraft y cartón ondulado", "ja": "クラフト袋、段ボール", "ko": "크라프트 봉투, 골판지"}],
            [{"zh": "UV 固化", "en": "UV-cured", "fr": "UV", "es": "UV", "ja": "UV 硬化", "ko": "UV 경화"},
             {"zh": "幾乎為零（無溶劑）", "en": "Near zero, solvent-free", "fr": "Quasi nul, sans solvant", "es": "Casi nulo, sin disolvente", "ja": "ほぼゼロ（無溶剤）", "ko": "거의 없음(무용제)"},
             {"zh": "差，膜層難脫墨", "en": "Poor, the film resists deinking", "fr": "Faible, le film résiste", "es": "Malo, la película resiste", "ja": "不良。皮膜が脱墨を妨げる", "ko": "나쁨, 피막이 탈묵을 방해"},
             {"zh": "高光澤、耐磨的特種吊牌", "en": "High-gloss, scuff-resistant specialty tags", "fr": "Étiquettes spéciales brillantes et résistantes", "es": "Etiquetas especiales brillantes y resistentes", "ja": "高光沢・耐摩耗の特殊吊り札", "ko": "고광택·내마모 특수 행택"}],
        ],
    )),
    ("callout", {
        "zh": "如果只做一個決定：把「換大豆油墨」和「去 PE 覆膜」一起做，因為前者對回收幾乎無影響，後者才是決定這張吊牌能不能回造紙廠的那一刀。反過來，只在礦物油墨上貼一張「環保印刷」貼紙、覆膜照舊，是這一行最常見、也最容易被買家一眼看穿的綠色洗白。",
        "en": "If you make one decision, pair the ink change with removing the PE lamination, because the ink barely affects recovery while the laminate decides whether the tag goes back to a paper mill at all. Conversely, putting a green printing sticker on mineral-oil ink while keeping the laminate is the most common, and most easily spotted, greenwash in this trade.",
        "fr": "S'il ne fallait qu'une décision : associer le changement d'encre à la suppression du pelliculage PE, car l'encre pèse peu sur la valorisation alors que le film décide si l'étiquette retourne en papeterie. À l'inverse, coller un autocollant « impression verte » sur une encre minérale en gardant le pelliculage est le greenwashing le plus courant du métier, et le plus vite repéré.",
        "es": "Si toma una sola decisión, empareje el cambio de tinta con quitar el laminado PE: la tinta apenas influye en la valorización mientras el laminado decide si la etiqueta vuelve a la papelera. Al contrario, poner una pegatina de impresión verde sobre tinta mineral manteniendo el laminado es el greenwashing más habitual del sector y el más fácil de detectar.",
        "ja": "一つだけ決めるなら、「インキの変更」と「PE ラミの除去」をセットにしてください。インキは回収への影響が小さく、ラミの有無が吊り札を製紙工場に戻せるかを決めます。逆に、鉱物油インキのままラミを残して「環境印刷」シールを貼るのは、この業界で最も多く、最も見抜かれやすいグリーンウォッシュです。",
        "ko": "결정을 하나만 한다면 잉크 교체와 PE 라미네이트 제거를 함께 하십시오. 잉크는 회수에 거의 영향이 없고, 라미네이트가 행택을 제지 공장으로 되돌릴 수 있는지를 결정합니다. 반대로 광물유 잉크에 라미네이트를 그대로 두고 '친환경 인쇄' 스티커를 붙이는 것이 이 업계에서 가장 흔하고 가장 쉽게 간파되는 그린워싱입니다.",
    }),
    ("h2", {
        "zh": "相關文章",
        "en": "Related reading",
        "fr": "Articles liés",
        "es": "Artículos relacionados",
        "ja": "関連記事",
        "ko": "관련 글",
    }),
    ("ul", [
        {"zh": "<a href='hang-tag-ink-safety-guide.html'>吊牌油墨安全：重金屬、遷移與氣味</a>",
         "en": "<a href='hang-tag-ink-safety-guide.html'>Hang tag ink safety: heavy metals, migration and odour</a>",
         "fr": "<a href='hang-tag-ink-safety-guide.html'>Sécurité des encres : métaux lourds, migration, odeur</a>",
         "es": "<a href='hang-tag-ink-safety-guide.html'>Seguridad de tintas: metales pesados, migración y olor</a>",
         "ja": "<a href='hang-tag-ink-safety-guide.html'>吊り札インキの安全：重金属・移行・臭気</a>",
         "ko": "<a href='hang-tag-ink-safety-guide.html'>행택 잉크 안전: 중금속·이행·냄새</a>"},
        {"zh": "<a href='packaging-printing-ink-compliance-guide.html'>包装印刷油墨合规：从配方到报告</a>",
         "en": "<a href='packaging-printing-ink-compliance-guide.html'>Packaging ink compliance: from formula to test report</a>",
         "fr": "<a href='packaging-printing-ink-compliance-guide.html'>Conformité des encres d'emballage : de la formule au rapport</a>",
         "es": "<a href='packaging-printing-ink-compliance-guide.html'>Conformidad de tintas de envase: de la fórmula al informe</a>",
         "ja": "<a href='packaging-printing-ink-compliance-guide.html'>包装印刷インキの適合：処方から報告書まで</a>",
         "ko": "<a href='packaging-printing-ink-compliance-guide.html'>포장 인쇄 잉크 적합성: 배합에서 성적서까지</a>"},
        {"zh": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>PE 淋膜與水性塗層紙袋：回收表現的差別</a>",
         "en": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>PE-coated vs water-based paper bags: the recycling difference</a>",
         "fr": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>Sacs papier PE ou couchage aqueux : la différence au recyclage</a>",
         "es": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>Bolsas de papel con PE o con recubrimiento acuoso</a>",
         "ja": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>PE ラミ紙袋と水系コート紙袋：回収性の違い</a>",
         "ko": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>PE 라미 종이봉투와 수성 코팅 종이봉투</a>"},
        {"zh": "<a href='nir-sortable-garment-bag-hang-tag.html'>近紅外可分選：黑膠袋與黑吊牌為什麼消失</a>",
         "en": "<a href='nir-sortable-garment-bag-hang-tag.html'>NIR sortability: why black bags and black tags vanish</a>",
         "fr": "<a href='nir-sortable-garment-bag-hang-tag.html'>Triabilité NIR : pourquoi les sacs et étiquettes noirs disparaissent</a>",
         "es": "<a href='nir-sortable-garment-bag-hang-tag.html'>Separabilidad NIR: por qué desaparecen bolsas y etiquetas negras</a>",
         "ja": "<a href='nir-sortable-garment-bag-hang-tag.html'>NIR 選別性：黒い袋と黒い吊り札が消える理由</a>",
         "ko": "<a href='nir-sortable-garment-bag-hang-tag.html'>NIR 선별성: 검은 봉투와 검은 행택이 사라지는 이유</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把您的紙袋克重、吊牌尺寸、印刷色數與目標市場發給我們，我們回一份油墨與後道建議：哪些件可以走大豆油墨、哪些必須保留鏡面光油、食品接觸項要出什麼遷移報告，以及每項聲稱可以怎麼寫。",
            "en": "Send your bag basis weight, tag size, print colours and destination market, and we return an ink and finishing recommendation: what can run soy, what needs to keep a gloss varnish, which migration report a food-contact item needs, and how each claim should be written.",
            "fr": "Envoyez le grammage de vos sacs, le format d'étiquette, le nombre de couleurs et le marché visé : nous renvoyons une recommandation d'encre et de finition — ce qui peut passer en végétal, ce qui doit garder un vernis brillant, quel rapport de migration exiger et comment formuler chaque allégation.",
            "es": "Envíe la gramatura de sus bolsas, el formato de etiqueta, el número de colores y el mercado destino: devolvemos una recomendación de tinta y acabado, qué puede ir con vegetal, qué debe conservar barniz brillante, qué informe de migración hace falta y cómo redactar cada alegación.",
            "ja": "袋の坪量、吊り札のサイズ、印刷色数、仕向市場をお送りください。インキと後加工の提案を返します。大豆油で対応できる件、光沢ニスを残すべき件、食品接触で必要な移行報告、各表示の書き方まで整理します。",
            "ko": "봉투 평량, 행택 사이즈, 인쇄 색수, 목적지 시장을 보내주시면 잉크와 후가공 제안을 회신합니다. 대두유로 가능한 건, 광택 바니시를 유지해야 할 건, 식품 접촉에 필요한 이행 성적서, 각 표시 문구 작성법까지 정리합니다.",
        },
        "btn": {"zh": "索取油墨與後道建議", "en": "Request an ink and finishing recommendation", "fr": "Demander une recommandation encre et finition",
                "es": "Pedir una recomendación de tinta y acabado", "ja": "インキと後加工の提案を依頼", "ko": "잉크·후가공 제안 요청"},
    }),
]

slug = "soy-vegetable-ink-hang-tag-paper-bag"
html = render(BODY2)
html = '  <section class="article-body">\n    <div class="container">\n\n' + html + "\n\n    </div>\n  </section>"
build_page(slug, T2, D2, CAT2, H1_2, M, html, "blog/%s.html" % slug)
print("  EN title len:", len(T2["en"]), "| EN desc len:", len(D2["en"]))
