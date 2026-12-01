# -*- coding: utf-8 -*-
"""2026-12-01 20:00 每日 FAQ #2：绿色声称 × 服装包装袋（氧化降解禁令 / 2024/825）
英文主稿 → zh/fr/es/ja/ko 从英文翻译。
"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
TEMPLATE = "blog/green-claims-hang-tags-japan-korea-china.html"
OLD_TITLE_ZH = "吊牌環保聲明的日韓中紅線：景品表示法、表示廣告法與廣告法怎麼管"
OLD_SLUG = "green-claims-hang-tags-japan-korea-china"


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


M = {
    "zh": "泰閣包裝 · 更新於 2026年12月1日", "en": "By TAGE Packaging · Updated December 1, 2026",
    "fr": "Par TAGE Packaging · Mis à jour le 1er décembre 2026",
    "es": "Por TAGE Packaging · Actualizado el 1 de diciembre de 2026",
    "ja": "泰閣包装 · 2026年12月1日更新", "ko": "TAGE 패키징 · 2026년 12월 1일 업데이트",
}

T2 = {
    "zh": "可降解服裝包裝袋的紅線：氧化降解為何在歐盟被禁 | TAGE",
    "en": "Biodegradable Custom Garment Bags: Which Claims the EU Bans | TAGE",
    "fr": "Sacs d'emballage biodégradables : les allégations interdites | TAGE",
    "es": "Bolsas biodegradables para prendas: qué prohíbe la UE | TAGE",
    "ja": "生分解性をうたう衣料用袋：EU で禁じられる表示｜TAGE",
    "ko": "생분해성 의류 포장백: EU가 금지하는 표시｜TAGE",
}
D2 = {
    "zh": "氧化降解袋自 2021 年起在歐盟被禁，籠統的「生物可降解」宣稱也受 (EU) 2024/825 約束。本文給出三種合規替代路線、可寫的聲明與需要的憑證，附五個該問供應商的問題。",
    "en": "Oxo-degradable bags have been banned in the EU since 2021, and generic biodegradable claims fall under (EU) 2024/825. What a garment bag should say instead.",
    "fr": "Les sacs oxo-dégradables sont interdits dans l'UE depuis 2021 et les allégations biodégradables génériques relèvent de la directive (UE) 2024/825. Ce qu'un sac doit dire à la place.",
    "es": "Las bolsas oxo-degradables están prohibidas en la UE desde 2021 y las alegaciones genéricas de biodegradabilidad caen bajo la Directiva (UE) 2024/825. Qué debe decir la bolsa en su lugar.",
    "ja": "酸化分解性の袋は 2021 年から EU で禁止され、包括的な生分解表示は (EU) 2024/825 の対象です。代わりに何を書くべきかを整理します。",
    "ko": "산화분해성 백은 2021년부터 EU에서 금지되었고 포괄적 생분해 표시는 (EU) 2024/825의 적용을 받습니다. 대신 무엇을 써야 하는지 정리합니다.",
}
CAT2 = {
    "zh": "綠色聲明與綠色洗白", "en": "Green Claims &amp; Greenwashing", "fr": "Allégations et écoblanchiment",
    "es": "Alegaciones y lavado verde", "ja": "グリーン主張とグリーンウォッシュ", "ko": "그린워싱과 표시",
}
H1_2 = {
    "zh": "「可降解」三個字，在歐盟已經不能隨便印",
    "en": "The word biodegradable is no longer free to print in the EU",
    "fr": "Le mot biodégradable n'est plus libre à imprimer dans l'UE",
    "es": "La palabra biodegradable ya no se imprime libremente en la UE",
    "ja": "「生分解性」という一語は、もう自由には刷れません",
    "ko": "'생분해성'이라는 단어는 더 이상 자유롭게 인쇄할 수 없습니다",
}

BODY2 = [
    ("p", {
        "zh": "我們最常收到的不是袋子，而是一行字：「請印上可降解」。在歐洲，這句話現在是最難辯護的一句。自 2021 年 7 月 3 日起，歐盟一次性塑料指令 (EU) 2019/904 第 5 條禁止在市場上投放由氧化降解塑料製成的產品；自 2026 年 9 月 27 日起，(EU) 2024/825 進一步禁止籠統的環境宣稱與以抵消為基礎的中和宣稱。也就是說，袋子還是可以賣，但那句「可降解」得有具體依據、具體處置路徑，否則就是廣告不合規。本文講清氧化降解到底是什麼、三個能定案的標準、合規的替代路線，以及該向供應商要哪些憑證。",
        "en": "What we most often receive from buyers in this area is not a bag but a line of text: please print biodegradable. In Europe that sentence is now the hardest one to defend. Since 3 July 2021, Article 5 of the Single-Use Plastics Directive (EU) 2019/904 has prohibited placing on the market products made from oxo-degradable plastic; from 27 September 2026, Directive (EU) 2024/825 goes further and bans generic environmental claims and neutrality claims based on offsetting. The bag can still be sold. The word cannot be used without a disposal route and a document behind it. This article sets out what oxo-degradable actually does, the three standards that settle the argument, the compliant routes, and the evidence to request from a supplier.",
        "fr": "Ce que les acheteurs nous envoient le plus souvent dans ce domaine n'est pas un sac mais une ligne de texte : merci d'imprimer biodégradable. En Europe, cette phrase est devenue la plus difficile à défendre. Depuis le 3 juillet 2021, l'article 5 de la directive (UE) 2019/904 interdit la mise sur le marché de produits fabriqués à partir de plastique oxo-dégradable ; à compter du 27 septembre 2026, la directive (UE) 2024/825 va plus loin en interdisant les allégations environnementales génériques et les allégations de neutralité fondées sur la compensation. Le sac peut toujours se vendre. Le mot, non, sans filière de traitement et sans document derrière. Cet article expose ce que fait réellement l'oxo-dégradable, les trois normes qui tranchent, les voies conformes et les preuves à demander.",
        "es": "Lo que los compradores nos envían en este terreno no suele ser una bolsa, sino una línea de texto: por favor, imprimir biodegradable. En Europa esa frase es hoy la más difícil de defender. Desde el 3 de julio de 2021, el artículo 5 de la Directiva (UE) 2019/904 prohíbe comercializar productos fabricados con plástico oxo-degradable; desde el 27 de septiembre de 2026, la Directiva (UE) 2024/825 va más lejos y prohíbe las alegaciones ambientales genéricas y las de neutralidad basadas en compensación. La bolsa se puede seguir vendiendo. La palabra no, sin una vía de tratamiento y un documento detrás. Este artículo explica qué hace realmente el oxo-degradable, las tres normas que zanjan la discusión, las rutas conformes y las pruebas que hay que pedir.",
        "ja": "この分野でバイヤーから届くのは袋ではなく、たいてい一文です。「生分解性と印刷してください」。欧州では、この一文が最も弁明しにくい表現になりました。2021 年 7 月 3 日以降、使い捨てプラスチック指令 (EU) 2019/904 第 5 条は酸化分解性プラスチック製製品の上市を禁止しています。さらに 2026 年 9 月 27 日からは、(EU) 2024/825 が包括的な環境主張とオフセットに基づく中立主張を禁じます。袋は売れます。言葉は、処理経路と文書なしには使えません。本稿では酸化分解の実態、決着をつける三つの規格、適合する代替ルート、供給側に求める証拠を整理します。",
        "ko": "이 분야에서 바이어가 보내오는 것은 백이 아니라 대개 한 줄의 문구입니다. '생분해성으로 인쇄해 주세요.' 유럽에서 이 문장은 이제 가장 변호하기 어려운 표현이 되었습니다. 2021년 7월 3일부터 일회용 플라스틱 지침 (EU) 2019/904 제5조는 산화분해성 플라스틱으로 만든 제품의 시장 출하를 금지합니다. 2026년 9월 27일부터는 (EU) 2024/825가 포괄적 환경 주장과 상쇄에 근거한 중립 주장을 금지합니다. 백은 팔 수 있습니다. 단어는 처리 경로와 문서 없이 쓸 수 없습니다. 이 글은 산화분해의 실체, 결론을 내는 세 가지 규격, 적합한 대체 경로, 공급사에 요구할 증거를 정리합니다.",
    }),
    ("h2", {
        "zh": "1. 氧化降解到底做了什麼",
        "en": "1. What oxo-degradable actually does",
        "fr": "1. Ce que fait réellement l'oxo-dégradable",
        "es": "1. Qué hace realmente el oxo-degradable",
        "ja": "1. 酸化分解性が実際にしていること",
        "ko": "1. 산화분해성 소재가 실제로 하는 일",
    }),
    ("p", {
        "zh": "它是聚乙烯加少量促氧化劑（多為鈷或錳的硬脂酸鹽）。紫外線與熱讓分子鏈斷裂，袋子在幾個月內碎成片，再碎成粉。整個過程沒有微生物把碳轉成二氧化碳與水，也沒有任何國際標準說它「生物降解」——它只是把一塊塑料變成很多看不見的塑料。中文市場常寫的「光降解」「氧化生物降解」「環保添加劑袋」通常都是這一類。正因為碎片進了土壤與水體，歐盟把它視為比普通 PE 更糟的方案，而不是更好。",
        "en": "It is polyethylene plus a small dose of pro-oxidant, usually a cobalt or manganese stearate. Ultraviolet light and heat break the polymer chain, and the bag fragments over a few months, then powders. No microorganism converts the carbon to carbon dioxide and water, and no international standard certifies it as biodegradable: it turns one piece of plastic into many invisible ones. In the Chinese-speaking market this family is usually sold as photo-degradable, oxo-biodegradable or eco-additive bags. Because the fragments end up in soil and water, the EU treats it as worse than plain PE, not better.",
        "fr": "C'est du polyéthylène additionné d'une petite dose de pro-oxydant, généralement un stéarate de cobalt ou de manganèse. Les UV et la chaleur coupent la chaîne, le sac se fragmente en quelques mois, puis se pulvérise. Aucun micro-organisme ne transforme le carbone en CO2 et en eau, et aucune norme internationale ne le certifie biodégradable : il transforme un morceau de plastique en beaucoup de morceaux invisibles. Sur le marché sinophone, cette famille est vendue comme photodégradable, oxo-biodégradable ou sac à additif écologique. Comme les fragments finissent dans les sols et l'eau, l'UE la juge pire que le PE simple, pas meilleure.",
        "es": "Es polietileno con una pequeña dosis de prooxidante, normalmente estearato de cobalto o de manganeso. La luz ultravioleta y el calor rompen la cadena, la bolsa se fragmenta en unos meses y luego se pulveriza. Ningún microorganismo convierte el carbono en CO2 y agua, y ninguna norma internacional lo certifica como biodegradable: convierte un trozo de plástico en muchos invisibles. En el mercado sinohablante esta familia se vende como fotodegradable, oxo-biodegradable o bolsa con aditivo ecológico. Como los fragmentos acaban en el suelo y el agua, la UE lo considera peor que el PE simple, no mejor.",
        "ja": "ポリエチレンに少量の酸化促進剤（多くはコバルトまたはマンガンのステアリン酸塩）を加えたものです。紫外線と熱で分子鎖が切れ、数か月で袋は断片化し、やがて粉になります。微生物が炭素を二酸化炭素と水に変えるわけではなく、生分解性を認証する国際規格もありません。一つのプラスチックを多数の見えないプラスチックに変えるだけです。中国語圏では光分解性、酸化生分解性、エコ添加剤袋として売られています。破片が土壌や水域に入るため、EU は通常の PE より悪い選択肢と見なします。",
        "ko": "폴리에틸렌에 소량의 산화촉진제(대부분 코발트 또는 망간 스테아레이트)를 넣은 것입니다. 자외선과 열이 분자 사슬을 끊어 몇 달 안에 백이 조각나고 가루가 됩니다. 미생물이 탄소를 이산화탄소와 물로 바꾸는 것이 아니며, 생분해성을 인증하는 국제규격도 없습니다. 플라스틱 한 조각을 보이지 않는 여러 조각으로 바꿀 뿐입니다. 중국어권 시장에서는 광분해성, 산화생분해성, 에코 첨가제 백으로 판매됩니다. 파편이 토양과 수계로 들어가기 때문에 EU는 일반 PE보다 나쁜 선택으로 봅니다.",
    }),
    ("h2", {
        "zh": "2. 三個能定案的標準：EN 13432、EN 14995 與 ISO 17556",
        "en": "2. Three standards that settle the argument",
        "fr": "2. Trois normes qui tranchent le débat",
        "es": "2. Tres normas que zanjan la discusión",
        "ja": "2. 決着をつける三つの規格",
        "ko": "2. 결론을 내는 세 가지 규격",
    }),
    ("p", {
        "zh": "要看一個袋子是真可堆肥還是只會碎，靠這三個標準。EN 13432 針對包裝：在工業堆肥條件（58 °C）下 12 週內崩解率達 90%，6 個月內生物降解率達 90%，外加生態毒性測試與重金屬限值。EN 14995 把同一套判準套到塑料製品上。ISO 17556（對應 EN ISO 14855）測的是呼吸法生物降解，即實際被微生物轉化的碳量。實務上不必自己讀完標準，只要做一件事：向供應商索取證書，並核對三件事——發證機構（DIN CERTCO、TÜV OK compost、BPI 等）、證書編號是否可在機構網站查到、證書範圍是否覆蓋你的膜厚與用途。覆蓋不到，就等於沒有。",
        "en": "Whether a bag is genuinely compostable or merely fragments is settled by three standards. EN 13432 covers packaging: 90% disintegration within 12 weeks under industrial composting at 58 °C, 90% biodegradation within six months, plus ecotoxicity testing and heavy-metal limits. EN 14995 applies the same criteria to plastic products. ISO 17556, with EN ISO 14855 alongside it, measures biodegradation respirometrically, meaning the carbon actually converted by microorganisms. Practically, nobody has to read the standards: request the certificate and check three things — the issuing body (DIN CERTCO, TÜV OK compost, BPI and similar), whether the certificate number resolves on that body's site, and whether the scope covers your film gauge and application. Out of scope means no claim.",
        "fr": "Qu'un sac soit réellement compostable ou seulement fragmentable se tranche avec trois normes. L'EN 13432 vise l'emballage : 90 % de désintégration en 12 semaines en compostage industriel à 58 °C, 90 % de biodégradation en six mois, plus des essais d'écotoxicité et des limites de métaux lourds. L'EN 14995 applique les mêmes critères aux produits plastiques. L'ISO 17556, avec l'EN ISO 14855, mesure la biodégradation par respirométrie, c'est-à-dire le carbone réellement transformé. En pratique, inutile de lire les normes : demandez le certificat et vérifiez trois points — l'organisme (DIN CERTCO, TÜV OK compost, BPI et équivalents), si le numéro se résout sur son site, et si le périmètre couvre votre épaisseur et votre usage. Hors périmètre, pas d'allégation. En France, la loi AGEC n° 2020-105 et le Code de la consommation encadrent ces allégations et le Règlement (UE) 2024/825 en fixe le niveau de preuve ; l'étiquetage doit nommer la filière de tri, et la fiche technique déclare l'épaisseur en mm ainsi que le grammage en g/m².",
        "es": "Que una bolsa sea realmente compostable o solo se fragmente lo deciden tres normas. La EN 13432 cubre el envase: 90 % de desintegración en 12 semanas en compostaje industrial a 58 °C, 90 % de biodegradación en seis meses, más ecotoxicidad y límites de metales pesados. La EN 14995 aplica los mismos criterios a productos plásticos. La ISO 17556, junto con la EN ISO 14855, mide la biodegradación por respirometría, es decir el carbono realmente transformado. En la práctica no hace falta leer las normas: pida el certificado y compruebe tres cosas: el organismo emisor (DIN CERTCO, TÜV OK compost, BPI y similares), si el número se resuelve en su web y si el alcance cubre su espesor y su uso. Fuera de alcance significa sin alegación.",
        "ja": "袋が本当に堆肥化可能なのか、単に破片化するのかは三つの規格で決まります。EN 13432 は包装向けで、工業堆肥化（58 °C）で 12 週間に 90% 崩壊、6 か月で 90% 生分解、加えて生態毒性試験と重金属上限を求めます。EN 14995 は同じ基準をプラスチック製品に適用します。ISO 17556（EN ISO 14855 も同様）は呼吸量法で、微生物が実際に変換した炭素を測ります。実務では規格を読む必要はなく、証明書を求め、発行機関（DIN CERTCO、TÜV OK compost、BPI など）、番号が機関サイトで照合できるか、範囲が自社の厚さと用途を覆うかの三点を確認します。範囲外なら主張できません。",
        "ko": "백이 실제로 퇴비화 가능한지, 단순히 부서지는지의 판단은 세 가지 규격으로 갈립니다. EN 13432는 포장용으로 산업 퇴비 조건(58 °C)에서 12주 내 90% 붕괴, 6개월 내 90% 생분해, 그리고 생태독성 시험과 중금속 한도를 요구합니다. EN 14995는 같은 기준을 플라스틱 제품에 적용합니다. ISO 17556(EN ISO 14855 포함)은 호흡법으로 미생물이 실제 전환한 탄소를 측정합니다. 실무에서는 규격을 다 읽을 필요 없이 인증서를 요구하고 세 가지를 확인합니다. 발행기관(DIN CERTCO, TÜV OK compost, BPI 등), 인증번호가 기관 사이트에서 조회되는지, 범위가 자사 필름 두께와 용도를 포함하는지. 범위 밖이면 주장할 수 없습니다.",
    }),
    ("h2", {
        "zh": "3. (EU) 2024/825 對袋面印刷改了什麼",
        "en": "3. What (EU) 2024/825 changes on the bag print",
        "fr": "3. Ce que la directive (UE) 2024/825 change sur l'impression",
        "es": "3. Qué cambia la Directiva (UE) 2024/825 en la impresión",
        "ja": "3. (EU) 2024/825 が袋の印刷に何をもたらすか",
        "ko": "3. (EU) 2024/825가 백 인쇄에 바꾸는 것",
    }),
    ("p", {
        "zh": "這份指令修的是不正當商業行為指令與消費者權利指令，2026 年 3 月 27 日前完成轉化，2026 年 9 月 27 日起適用。對袋面印刷是三條硬線：一、籠統的環境宣稱（環保、綠色、友善）只有在公認的卓越環境表現下才能用；二、以碳抵換支撐的「碳中和」「氣候中和」不得作為產品層面的宣稱；三、永續性標籤必須來自第三方認證或公共機構，自己畫一個綠色圓圈不算。對供應商的實務含義很簡單：我們只印客戶批准的內容，所以要問客戶「這句的依據是什麼」，而不是替他決定。",
        "en": "The directive amends the Unfair Commercial Practices Directive and the Consumer Rights Directive; member states must transpose by 27 March 2026 and it applies from 27 September 2026. For a bag print there are three hard lines. First, generic environmental claims such as eco-friendly, green or environmentally friendly are allowed only with recognised excellent environmental performance. Second, carbon neutral or climate neutral claims resting on offsetting cannot be made for a product. Third, sustainability labels must come from a third-party certification scheme or a public authority; a green circle drawn in-house does not count. The practical consequence for a converter is simple: we print what the brand approves, so the question to the brand is what backs this sentence, not what colour to make it.",
        "fr": "La directive modifie la directive sur les pratiques commerciales déloyales et celle sur les droits des consommateurs ; transposition au plus tard le 27 mars 2026, application au 27 septembre 2026. Pour l'impression, trois lignes dures. Un : les allégations génériques (écologique, vert, respectueux) ne sont admises qu'en cas de performance environnementale reconnue comme excellente. Deux : les mentions neutre en carbone ou neutre pour le climat reposant sur la compensation sont exclues au niveau du produit. Trois : les labels de durabilité doivent venir d'un référentiel de certification tiers ou d'une autorité publique ; un rond vert dessiné en interne ne compte pas. Conséquence pratique : nous imprimons ce que la marque valide, donc la question à lui poser est ce qui soutient la phrase, pas la couleur.",
        "es": "La directiva modifica la Directiva de prácticas comerciales desleales y la de derechos de los consumidores; transposición antes del 27 de marzo de 2026 y aplicación desde el 27 de septiembre de 2026. Para la impresión hay tres líneas duras. Primera: las alegaciones genéricas (ecológico, verde, respetuoso) solo se admiten con un comportamiento ambiental reconocido como excelente. Segunda: las menciones de neutralidad en carbono o climática basadas en compensación no caben en el producto. Tercera: las etiquetas de sostenibilidad deben venir de un sistema de certificación de terceros o de una autoridad pública; un círculo verde dibujado en casa no cuenta. La consecuencia práctica: imprimimos lo que la marca aprueba, así que la pregunta es qué respalda la frase, no de qué color ponerla.",
        "ja": "この指令は不公正取引慣行指令と消費者権利指令を改正し、2026 年 3 月 27 日までに国内法化、2026 年 9 月 27 日から適用されます。袋の印刷では三つの線があります。第一に、エコ、グリーン、環境にやさしいといった包括的な主張は、公認された卓越した環境性能がある場合に限られます。第二に、オフセットに依拠したカーボンニュートラル、クライメートニュートラルは製品単位では認められません。第三に、サステナビリティ表示は第三者認証制度または公的機関に基づく必要があり、自社で描いた緑の丸は通用しません。実務的な意味は単純です。当社はブランドが承認した内容を印刷するので、問うべきは「何がその一文を支えるか」であり、色ではありません。",
        "ko": "이 지침은 불공정거래관행 지침과 소비자권리 지침을 개정하며, 2026년 3월 27일까지 국내법화하고 2026년 9월 27일부터 적용됩니다. 백 인쇄에는 세 가지 단단한 선이 있습니다. 첫째, 에코·그린·친환경 같은 포괄적 환경 주장은 공인된 탁월한 환경성과가 있을 때만 허용됩니다. 둘째, 상쇄에 기반한 탄소중립·기후중립 표시는 제품 단위에서 인정되지 않습니다. 셋째, 지속가능성 라벨은 제3자 인증제도나 공공기관에 근거해야 하며 자체 제작한 초록 원형은 효력이 없습니다. 실무적 의미는 단순합니다. 우리는 브랜드가 승인한 내용을 인쇄하므로, 물어야 할 것은 '이 문장을 무엇이 뒷받침하는가'이며 색이 아닙니다.",
    }),
    ("h2", {
        "zh": "4. 三條合規替代路線與各自代價",
        "en": "4. Three compliant routes and what each costs",
        "fr": "4. Trois voies conformes et leur coût",
        "es": "4. Tres rutas conformes y su coste",
        "ja": "4. 三つの適合ルートとそれぞれのコスト",
        "ko": "4. 세 가지 적합 경로와 각각의 비용",
    }),
    ("table", (
        [
            {"zh": "替代方案", "en": "Route", "fr": "Voie", "es": "Ruta", "ja": "ルート", "ko": "경로"},
            {"zh": "可寫的聲明", "en": "Claim that can be printed", "fr": "Allégation imprimable",
             "es": "Alegación imprimible", "ja": "書ける表示", "ko": "쓸 수 있는 표시"},
            {"zh": "需要的憑證", "en": "Evidence required", "fr": "Preuve requise",
             "es": "Prueba exigida", "ja": "必要な証拠", "ko": "필요한 증거"},
            {"zh": "代價", "en": "Cost", "fr": "Coût", "es": "Coste", "ja": "コスト", "ko": "비용"},
        ],
        [
            [
                {"zh": "再生含量 PE 袋", "en": "Recycled-content PE bag", "fr": "Sac PE à contenu recyclé",
                 "es": "Bolsa PE con contenido reciclado", "ja": "再生 PE 袋", "ko": "재생 PE 백"},
                {"zh": "「含 30% 消費後再生料」，百分比必須有分母", "en": "Made with 30% post-consumer recycled content, with the percentage tied to a stated basis",
                 "fr": "Fabriqué avec 30 % de matière recyclée post-consommation, pourcentage rattaché à une base explicite",
                 "es": "Fabricada con 30 % de material reciclado posconsumo, con el porcentaje referido a una base explícita",
                 "ja": "「消費後再生材 30% 使用」と分母を明示", "ko": "'소비 후 재생원료 30% 사용', 분모 명시"},
                {"zh": "EN 15343 產銷監管鏈或 GRS/RCS 交易證書", "en": "EN 15343 chain of custody, or a GRS or RCS transaction certificate",
                 "fr": "Chaîne de contrôle EN 15343, ou certificat de transaction GRS / RCS",
                 "es": "Cadena de custodia EN 15343, o certificado de transacción GRS / RCS",
                 "ja": "EN 15343 の流通管理、または GRS／RCS 取引証明書", "ko": "EN 15343 거래관리 또는 GRS/RCS 거래증명서"},
                {"zh": "單價上浮、供貨不穩、透明度較低", "en": "Unit price premium, tighter supply, lower film transparency",
                 "fr": "Surcoût unitaire, approvisionnement plus tendu, film moins transparent",
                 "es": "Sobrecoste unitario, suministro más tenso, película menos transparente",
                 "ja": "単価上昇、供給不安定、フィルムの透明性低下", "ko": "단가 상승, 공급 불안정, 필름 투명도 저하"},
            ],
            [
                {"zh": "認證工業可堆肥袋（PLA/ PBAT 等）", "en": "Certified industrial compostable bag", "fr": "Sac compostable industriel certifié",
                 "es": "Bolsa compostable industrial certificada", "ja": "認証工業堆肥化袋", "ko": "인증 산업 퇴비화 백"},
                {"zh": "「工業可堆肥，符合 EN 13432」，不可寫「家用可堆肥」", "en": "Industrially compostable to EN 13432, never home compostable unless separately certified",
                 "fr": "Compostable industriellement selon EN 13432, jamais « compostable à domicile » sans certification distincte",
                 "es": "Compostable industrialmente según EN 13432, nunca compostable en casa sin certificación aparte",
                 "ja": "「EN 13432 に基づく工業堆肥化可能」。家庭堆肥は別認証が必要",
                 "ko": "'EN 13432에 따른 산업 퇴비화 가능'. 가정 퇴비화는 별도 인증 필요"},
                {"zh": "證書與編號，且證書範圍含你的膜厚", "en": "Certificate and number, with the film gauge inside the scope",
                 "fr": "Certificat et numéro, épaisseur comprise dans le périmètre",
                 "es": "Certificado y número, con el espesor dentro del alcance",
                 "ja": "証明書と番号、厚さが範囲内であること", "ko": "인증서와 번호, 필름 두께가 범위에 포함"},
                {"zh": "價格明顯高於 PE；需當地有工業堆肥收運", "en": "Clearly above PE; needs industrial composting collection locally",
                 "fr": "Nettement plus cher que le PE ; exige une collecte de compostage industriel",
                 "es": "Claramente por encima del PE; exige recogida de compostaje industrial",
                 "ja": "PE より明らかに高価。工業堆肥の回収網が前提", "ko": "PE보다 확실히 비싸고 산업 퇴비 수거망이 전제"},
            ],
            [
                {"zh": "FSC 紙袋或無塗佈紙袋", "en": "FSC paper bag or uncoated paper bag", "fr": "Sac papier FSC ou non couché",
                 "es": "Bolsa de papel FSC o sin recubrimiento", "ja": "FSC 紙袋・未コート紙袋", "ko": "FSC 종이백 또는 무코팅 종이백"},
                {"zh": "「FSC 認證紙，紙類可回收」，別承諾整袋可堆肥", "en": "FSC-certified paper, recyclable as paper — never as compostable",
                 "fr": "Papier certifié FSC, recyclable en papier — jamais compostable",
                 "es": "Papel certificado FSC, reciclable como papel, nunca compostable",
                 "ja": "「FSC 認証紙・紙としてリサイクル可能」。堆肥化は書かない", "ko": "'FSC 인증지, 종이로 재활용 가능'. 퇴비화는 쓰지 않음"},
                {"zh": "FSC 產銷監管鏈（CoC）與供應商授權碼", "en": "FSC chain of custody and the supplier licence code",
                 "fr": "Chaîne de contrôle FSC et code de licence du fournisseur",
                 "es": "Cadena de custodia FSC y código de licencia del proveedor",
                 "ja": "FSC CoC と供給者のライセンスコード", "ko": "FSC CoC와 공급사 라이선스 코드"},
                {"zh": "防水與耐磨較弱，需另加塗層或內襯", "en": "Weaker water and scuff resistance; needs a coating or an insert",
                 "fr": "Résistance à l'eau et aux frottements plus faible ; couchage ou doublure nécessaire",
                 "es": "Menor resistencia al agua y al roce; requiere recubrimiento o forro",
                 "ja": "耐水・耐摩耗が弱く、コートや内装が必要", "ko": "방수·내스크래치가 약해 코팅이나 내장재 필요"},
            ],
        ],
    )),
    ("p", {
        "zh": "還有一條常被低估的路線：不印任何環境宣稱。把透氣孔、尺寸、回收指引與品牌故事做好，袋子照樣好用，而合規成本為零。對多數中小品牌，這是最划算的選擇——尤其在歐盟買家開始把「宣稱風險」寫進採購條款之後。",
        "en": "There is a fourth route that gets underestimated: print no environmental claim at all. Vent holes, size, disposal guidance and the brand story still do the work, and the compliance cost is zero. For most small and mid-sized brands this is the best value option, especially now that EU buyers are writing claim risk into purchasing terms.",
        "fr": "Il existe une quatrième voie sous-estimée : n'imprimer aucune allégation environnementale. Les trous d'aération, la taille, la consigne de tri et l'histoire de la marque font le travail, pour un coût de conformité nul. Pour la plupart des marques petites et moyennes, c'est l'option la plus rentable, d'autant que les acheteurs européens intègrent désormais le risque d'allégation dans leurs conditions d'achat.",
        "es": "Hay una cuarta ruta subestimada: no imprimir ninguna alegación ambiental. Los orificios de ventilación, la talla, la indicación de separación y la historia de la marca siguen haciendo su trabajo, con coste de cumplimiento cero. Para la mayoría de marcas pequeñas y medianas es la opción más rentable, sobre todo ahora que los compradores europeos incluyen el riesgo de alegación en sus condiciones de compra.",
        "ja": "見落とされがちな第四のルートは、環境主張を一切印刷しないことです。通気孔、サイズ、分別案内、ブランドストーリーで袋は機能し、適合コストはゼロです。多くの中小ブランドにとって最も割の良い選択で、欧州バイヤーが主張リスクを購買条件に書き込むようになった現在は特に有効です。",
        "ko": "간과되기 쉬운 네 번째 경로는 환경 주장을 전혀 인쇄하지 않는 것입니다. 통기공, 사이즈, 분리배출 안내, 브랜드 스토리로 백은 충분히 기능하고 적합 비용은 0입니다. 대부분의 중소 브랜드에 가장 합리적인 선택이며, 유럽 바이어가 주장 리스크를 구매 조건에 넣기 시작한 지금 더 유효합니다.",
    }),
    ("h2", {
        "zh": "5. 各市場的實際要求",
        "en": "5. What each market actually asks for",
        "fr": "5. Ce que chaque marché demande réellement",
        "es": "5. Lo que realmente exige cada mercado",
        "ja": "5. 各市場が実際に求めていること",
        "ko": "5. 시장별로 실제 요구하는 것",
    }),
    ("p", {
        "zh": "歐盟層面看兩件事：包裝法規 (EU) 2025/40 對可回收性與最小化的要求，以及上面那條宣稱指令。德國另需在 LUCID 註冊並按包裝重量申報，紙與塑料分開計，袋體以 g/m² 與 mm 計量後換算成公斤。中國這邊，《廣告法》第 28 條把虛假廣告的責任壓在發布方；GB/T 38082-2019 管的是真正的生物降解塑料購物袋，氧化降解袋不在其範圍內，也就拿不到那張背書。",
        "en": "At EU level two instruments matter: PPWR (EU) 2025/40 on recyclability and minimisation, and the claims directive above. Germany additionally requires LUCID registration and reporting by packaging weight, with paper and plastic counted separately and the bag measured in g/m² and mm before conversion to kilograms. The UK Plastic Packaging Tax applies per kilogram of plastic packaging with less than 30% recycled content, declared in grams and rounded to whole kilograms.",
        "fr": "En France, la loi AGEC n° 2020-105 et le Code de l'environnement encadrent la sortie du marché des emballages non recyclables, la filière REP se déclare composant par composant, et la marque Triman doit figurer sur le sac ; le Règlement (UE) 2024/825 s'y ajoute pour les allégations. Les déclarations se font au gramme, le papier en g/m², le film en μm et non en mm arrondis, et une épaisseur de 30 μm ne se déclare pas comme 50 μm.",
        "es": "En España, la Ley 7/2022 y el Real Decreto 1055/2022 fijan la responsabilidad ampliada del productor y el Impuesto especial sobre los envases de plástico no reutilizables, mientras el Reglamento (UE) 2024/825 se ocupa de las alegaciones. El peso se declara en gramos, el papel en g/m² y el film en mm, y el etiquetado debe indicar la vía de gestión del envase.",
        "ja": "日本では景品表示法の優良誤認表示と不実証広告規制が環境表示に及び、容器包装リサイクル法とプラスチック資源循環法が分別・削減を定めます。表示義務として、根拠のない「生分解性」は書けません。厚さは mm、坪量は g/m² で示し、30 μm と 50 μm は別規格として扱われます。",
        "ko": "한국은 표시광고법이 환경 표시의 입증 책임을 지우고, 자원의 절약과 재활용촉진에 관한 법률이 EPR 분담금을, 환경부 고시가 포장재 재질·구조 기준을 정합니다. 표시 의무상 근거 없는 '생분해성' 표기는 어렵습니다. 두께는 mm, 평량은 g/m²로 표기하며 30 μm와 50 μm는 별개로 취급됩니다.",
    }),
    ("h2", {
        "zh": "6. 向供應商問這五個問題",
        "en": "6. Five questions to send a supplier",
        "fr": "6. Cinq questions à envoyer à un fournisseur",
        "es": "6. Cinco preguntas para el proveedor",
        "ja": "6. 供給側に送る五つの質問",
        "ko": "6. 공급사에 보낼 다섯 가지 질문",
    }),
    ("ul", [
        {"zh": "這款袋子的材料全稱是什麼？是 PE 加促氧化劑，還是符合 EN 13432 的材料？",
         "en": "What is the material, full name? PE plus pro-oxidant, or a material certified to EN 13432?",
         "fr": "Quelle est la désignation complète du matériau ? PE plus pro-oxydant, ou matériau certifié EN 13432 ?",
         "es": "¿Cuál es la denominación completa del material? ¿PE más prooxidante o material certificado EN 13432?",
         "ja": "材料の正式名称は何か。PE＋酸化促進剤か、EN 13432 認証材か。",
         "ko": "소재의 정식 명칭은 무엇인가. PE+산화촉진제인지, EN 13432 인증 소재인지."},
        {"zh": "證書編號是多少？發證機構是哪一家？我可以在官網查嗎？",
         "en": "What is the certificate number, who issued it, and can I look it up on their site?",
         "fr": "Quel est le numéro de certificat, qui l'a délivré, et puis-je le vérifier sur son site ?",
         "es": "¿Cuál es el número de certificado, quién lo emitió y puedo consultarlo en su web?",
         "ja": "証明書番号は何番か、発行機関はどこか、機関サイトで照合できるか。",
         "ko": "인증번호는 무엇이고 발행기관은 어디이며 기관 사이트에서 조회할 수 있는가."},
        {"zh": "證書範圍包含我這個膜厚與用途嗎？（30 μm 與 50 μm 常是不同範圍）",
         "en": "Does the scope cover my film gauge and application? Thirty and fifty micron are often different scopes.",
         "fr": "Le périmètre couvre-t-il mon épaisseur et mon usage ? 30 et 50 μm relèvent souvent de périmètres distincts.",
         "es": "¿El alcance cubre mi espesor y mi uso? 30 y 50 μm suelen ser alcances distintos.",
         "ja": "範囲に当社の厚さと用途が入るか。30 μm と 50 μm は別範囲のことが多い。",
         "ko": "범위에 자사 필름 두께와 용도가 포함되는가. 30 μm와 50 μm는 다른 범위인 경우가 많다."},
        {"zh": "在我們的市場，這種袋子實際上會被送去哪一種處理設施？",
         "en": "In our market, which treatment facility would actually receive this bag?",
         "fr": "Sur notre marché, quelle filière recevrait réellement ce sac ?",
         "es": "En nuestro mercado, ¿qué planta recibiría realmente esta bolsa?",
         "ja": "当社の市場で、この袋は実際にどの処理施設に送られるのか。",
         "ko": "당사 시장에서 이 백이 실제로 어느 처리시설로 가는가."},
        {"zh": "如果我改印「再生含量 30%」，你們能提供哪一份文件支持這個數字？",
         "en": "If we switch the print to 30% recycled content, which document backs that figure?",
         "fr": "Si nous imprimons « 30 % de recyclé », quel document soutient ce chiffre ?",
         "es": "Si imprimimos «30 % reciclado», ¿qué documento respalda esa cifra?",
         "ja": "「再生材 30%」に印刷を変える場合、その数字を支える文書は何か。",
         "ko": "'재생원료 30%'로 인쇄를 바꾸면 그 수치를 뒷받침하는 문서는 무엇인가."},
    ]),
    ("callout", {
        "zh": "如果供應商回答「是的，可降解」卻給不出證書編號，那他回答的是另一個問題。這一句可以原封不動寫進採購郵件，通常一次就能篩掉不合規的報價。",
        "en": "If a supplier answers yes, it is biodegradable, without a certificate number, they have answered a different question. That sentence can go into the sourcing email as it stands, and it usually removes the non-compliant quotes in one pass.",
        "fr": "Si un fournisseur répond « oui, c'est biodégradable » sans numéro de certificat, il a répondu à une autre question. Cette phrase peut être reprise telle quelle dans le mail de sourcing et écarte en général les offres non conformes en un passage.",
        "es": "Si un proveedor responde «sí, es biodegradable» sin número de certificado, ha respondido a otra pregunta. Esa frase puede ir tal cual en el correo de compras y suele descartar las ofertas no conformes de una vez.",
        "ja": "「はい、生分解性です」と答えても証明書番号が出てこないなら、その回答は別の問いへの答えです。この一文はそのまま調達メールに使え、多くの場合それだけで不適合な見積を落とせます。",
        "ko": "'네, 생분해성입니다'라고 답하면서 인증번호를 제시하지 못하면 다른 질문에 답한 것입니다. 이 문장은 그대로 소싱 메일에 쓸 수 있고, 보통 한 번에 부적합 견적을 걸러냅니다.",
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
        {"zh": "<a href='compostable-packaging-certification-guide.html'>可堆肥包裝認證：EN 13432 與實際處置條件</a>",
         "en": "<a href='compostable-packaging-certification-guide.html'>Compostable packaging certification: EN 13432 and real disposal</a>",
         "fr": "<a href='compostable-packaging-certification-guide.html'>Certification compostable : EN 13432 et filière réelle</a>",
         "es": "<a href='compostable-packaging-certification-guide.html'>Certificación compostable: EN 13432 y tratamiento real</a>",
         "ja": "<a href='compostable-packaging-certification-guide.html'>堆肥化包装の認証：EN 13432 と実際の処理</a>",
         "ko": "<a href='compostable-packaging-certification-guide.html'>퇴비화 포장 인증: EN 13432와 실제 처리</a>"},
        {"zh": "<a href='poly-bag-eco-options.html'>環保服裝包裝袋選項：可降解、再生 PE 與 PLA 怎麼選</a>",
         "en": "<a href='poly-bag-eco-options.html'>Eco garment bag options: degradable, recycled PE or PLA</a>",
         "fr": "<a href='poly-bag-eco-options.html'>Sacs d'habillement écologiques : dégradable, PE recyclé, PLA</a>",
         "es": "<a href='poly-bag-eco-options.html'>Bolsas ecológicas: degradable, PE reciclado o PLA</a>",
         "ja": "<a href='poly-bag-eco-options.html'>環境配慮の衣料用袋：分解性・再生 PE・PLA</a>",
         "ko": "<a href='poly-bag-eco-options.html'>친환경 의류용 백: 분해성, 재생 PE, PLA</a>"},
        {"zh": "<a href='pcr-poly-bag-en-15343-recycled-content.html'>再生膠袋的再生含量怎麼證明：EN 15343 追溯</a>",
         "en": "<a href='pcr-poly-bag-en-15343-recycled-content.html'>Proving recycled content in PCR bags: EN 15343 traceability</a>",
         "fr": "<a href='pcr-poly-bag-en-15343-recycled-content.html'>Prouver le contenu recyclé : traçabilité EN 15343</a>",
         "es": "<a href='pcr-poly-bag-en-15343-recycled-content.html'>Demostrar el contenido reciclado: trazabilidad EN 15343</a>",
         "ja": "<a href='pcr-poly-bag-en-15343-recycled-content.html'>再生ポリ袋の再生含有率の証明：EN 15343</a>",
         "ko": "<a href='pcr-poly-bag-en-15343-recycled-content.html'>재생 폴리백 함량 증명: EN 15343 추적</a>"},
        {"zh": "<a href='eu-green-claims-apparel-labels.html'>歐盟綠色聲明新規：哪些說法不能再印</a>",
         "en": "<a href='eu-green-claims-apparel-labels.html'>EU green claims rules: what can no longer be printed</a>",
         "fr": "<a href='eu-green-claims-apparel-labels.html'>Allégations vertes UE : ce qui ne peut plus être imprimé</a>",
         "es": "<a href='eu-green-claims-apparel-labels.html'>Alegaciones verdes UE: qué ya no se puede imprimir</a>",
         "ja": "<a href='eu-green-claims-apparel-labels.html'>EU のグリーン主張規制：書けなくなった表現</a>",
         "ko": "<a href='eu-green-claims-apparel-labels.html'>EU 그린 클레임 규정: 더 이상 쓸 수 없는 표현</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把您手上的袋子規格與想印的那句環保文案發給我們，我們回一份對照：這句在歐盟、日本、韓國與中國分別能不能寫、需要哪份證書、以及換成合規寫法後要不要改材料。",
            "en": "Send us the bag spec and the eco line you want to print, and we return a comparison: whether that sentence works in the EU, Japan, Korea and China, which certificate has to exist, and whether the compliant wording forces a material change.",
            "fr": "Envoyez-nous la spécification du sac et la phrase écologique à imprimer : nous renvoyons un comparatif — la phrase tient-elle dans l'UE, au Japon, en Corée et en Chine, quel certificat doit exister, et le libellé conforme impose-t-il un changement de matériau.",
            "es": "Envíenos la especificación de la bolsa y la frase ecológica que quiere imprimir: devolvemos una comparativa de si esa frase vale en la UE, Japón, Corea y China, qué certificado debe existir y si el texto conforme obliga a cambiar de material.",
            "ja": "袋の仕様と印刷したい環境文言をお送りください。EU・日本・韓国・中国でその文が使えるか、必要な証明書は何か、適合表現に変えると材料変更が要るかを対照表で返します。",
            "ko": "백 사양과 인쇄하려는 환경 문구를 보내주시면 EU·일본·한국·중국에서 그 문장이 가능한지, 어떤 인증서가 필요한지, 적합 표현으로 바꾸면 소재 변경이 필요한지를 대조표로 회신합니다.",
        },
        "btn": {"zh": "索取聲明對照表", "en": "Request the claims matrix", "fr": "Demander le comparatif",
                "es": "Pedir la comparativa", "ja": "表示の対照表を依頼", "ko": "표시 대조표 요청"},
    }),
]

body2 = render(BODY2)
body2 = '  <section class="article-body">\n    <div class="container">\n\n' + body2 + "\n\n    </div>\n  </section>"

build_page("oxo-degradable-garment-bag-ban-eu", T2, D2, CAT2, H1_2, M, body2,
           "blog/oxo-degradable-garment-bag-ban-eu.html")

print("EN desc2:", len(D2["en"]), "| zh desc:", len(D2["zh"]))
