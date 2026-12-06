# -*- coding: utf-8 -*-
"""2026-12-02 08:00 每日 FAQ（环保×辅料）两篇：
 ① 热转印标的环保账（环保材料与工艺）slug=heat-transfer-label-eco-footprint
 ② 辅料边角料闭环回收（循环与减量）slug=trim-scrap-closed-loop-recycling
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


# ══════════════════════════ 文章一：热转印标的环保账 ══════════════════════════
T1 = {
    "zh": "客製熱轉印標的環保帳：載體膜、油墨與洗後去向｜TAGE",
    "en": "Custom Heat Transfer Labels: Sustainable Film and Energy Use | TAGE",
    "fr": "Étiquettes transférées à chaud : film support et énergie | TAGE",
    "es": "Etiquetas transferidas por calor: film y energía | TAGE",
    "ja": "熱転写ラベルの環境負荷：キャリアフィルムとエネルギー｜TAGE",
    "ko": "열전사 라벨의 환경 부담: 캐리어 필름과 에너지｜TAGE",
}
D1 = {
    "zh": "客製熱轉印標的環保帳：載體膜的廢料重量怎麼算、PVC 塑膠漿與水性油墨的取捨、ISO 6330 洗滌與回收端的取捨，附五市場合規對照。",
    "en": "How custom heat transfer labels affect sustainability: carrier film waste, PVC plastisol vs water-based ink, ISO 6330 wash tests and what blocks recycling.",
    "fr": "Étiquettes transférées : déchets de film support, plastisol PVC contre encre aqueuse, essai de lavage ISO 6330 et ce qui bloque ensuite le recyclage des fibres.",
    "es": "Etiquetas transferidas: residuo de film portador, plastisol de PVC frente a tinta al agua, ensayo ISO 6330 y lo que bloquea después el reciclaje de fibras.",
    "ja": "熱転写ラベルの環境負荷：キャリアフィルム廃棄量の試算、PVC プラスチゾルと水性インクの比較、ISO 6330 洗濯試験、リサイクルを妨げる要因を整理。",
    "ko": "열전사 라벨의 환경 부담: 캐리어 필름 폐기량 계산, PVC 플라스티졸과 수성 잉크 비교, ISO 6330 세탁 시험, 재활용을 막는 요인을 정리합니다.",
}
CAT1 = {
    "zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux durables",
    "es": "Materiales sostenibles", "ja": "環境配慮素材と加工", "ko": "친환경 소재와 공정",
}
H1_1 = {
    "zh": "一枚熱轉印標的環保帳：膜、油墨、洗滌與回收",
    "en": "The Environmental Ledger of One Heat Transfer Label: Film, Ink, Wash and Recycling",
    "fr": "Le bilan environnemental d'une étiquette transférée : film, encre, lavage, recyclage",
    "es": "El balance ambiental de una etiqueta transferida: film, tinta, lavado y reciclaje",
    "ja": "熱転写ラベル一枚の環境収支：フィルム、インク、洗濯、リサイクル",
    "ko": "열전사 라벨 한 장의 환경 수지: 필름, 잉크, 세탁, 재활용",
}

BODY1 = [
    ("p", {
        "zh": "熱轉印標是整件衣服上最薄的一塊輔料，也是最難收回的一塊。它先印在載體膜上，再以 150–170 °C、8–15 秒熱壓到布料上，而那張膜在衣服裝箱之前就已經進了廢料桶。這一步決定了這枚標大部分的環境表現：用哪種膜、哪種油墨、能過幾次洗滌，以及印層會不會擋住後端的纖維回收。本文講清四個槓桿、一家客製熱轉印標供應商真正拿得出的文件，以及法、西、日、韓、中五地對旁邊那張洗水標的強制要求。",
        "en": "A heat transfer label is the thinnest trim on the garment and the hardest one to take back. It is printed on a carrier film, pressed onto the fabric at 150–170 °C for 8 to 15 seconds, and that film is in the waste bin before the garment is ever packed. This single step decides most of the label's environmental profile: which film, which ink, how many washes it survives, and whether the print blocks fibre recycling later. This guide covers the four levers, the documents a custom heat transfer label supplier can actually produce, and the local duties that govern the care label printed next to it in France, Spain, Japan, Korea and China.",
        "fr": "L'étiquette transférée à chaud est l'accessoire le plus fin du vêtement et le plus difficile à reprendre. Elle est imprimée sur un film support, pressée sur le tissu à 150–170 °C pendant 8 à 15 secondes, et ce film part au rebut avant même que le vêtement soit emballé. Cette seule étape décide de l'essentiel du profil environnemental : quel film, quelle encre, combien de lavages supportés, et si l'impression bloque ensuite le recyclage des fibres. Ce guide couvre les quatre leviers, les documents qu'un fournisseur d'étiquettes transférées peut réellement remettre, et les obligations locales qui encadrent l'étiquette d'entretien voisine en France, en Espagne, au Japon, en Corée et en Chine.",
        "es": "La etiqueta transferida por calor es el complemento más fino de la prenda y el más difícil de recuperar. Se imprime sobre un film portador, se prensa sobre el tejido a 150–170 °C durante 8 a 15 segundos, y ese film va a la basura antes de que la prenda se embale. Ese solo paso decide buena parte del perfil ambiental: qué film, qué tinta, cuántos lavados resiste y si la impresión bloquea después el reciclaje de las fibras. Esta guía cubre las cuatro palancas, los documentos que un proveedor de etiquetas transferidas puede entregar de verdad y las obligaciones locales que rigen la etiqueta de cuidado vecina en Francia, España, Japón, Corea y China.",
        "ja": "熱転写ラベルは衣類で最も薄い副資材であり、最も回収しにくい部分でもあります。キャリアフィルムに印刷し、150〜170 °C・8〜15 秒で布に熱圧着しますが、そのフィルムは商品が梱包される前に廃棄されます。この一工程が、どのフィルムを使うか、どのインクか、何回の洗濯に耐えるか、そして印刷層が後の繊維リサイクルを妨げるかという環境性能の大部分を決めます。四つのレバー、熱転写ラベルの供給者が実際に出せる書類、そして隣に付く取扱表示ラベルを規律するフランス・スペイン・日本・韓国・中国の義務を整理します。",
        "ko": "열전사 라벨은 의류에서 가장 얇은 부자재이자 가장 회수하기 어려운 부분입니다. 캐리어 필름에 인쇄한 뒤 150~170 °C에서 8~15초 열압착하며, 그 필름은 옷이 포장되기 전에 폐기됩니다. 이 한 공정이 어떤 필름을 쓰는지, 어떤 잉크인지, 세탁 몇 회를 견디는지, 인쇄층이 이후 섬유 재활용을 막는지를 결정합니다. 네 가지 변수, 열전사 라벨 공급사가 실제로 제출할 수 있는 서류, 그리고 옆에 붙는 취급 표시 라벨을 규율하는 프랑스·스페인·일본·한국·중국의 의무를 정리합니다.",
    }),
    ("h2", {
        "zh": "一、載體膜：一枚標背後的第一股廢料",
        "en": "1. Carrier film: the first waste stream behind one label",
        "fr": "1. Le film support : le premier flux de déchets derrière une étiquette",
        "es": "1. El film portador: el primer flujo de residuos tras una etiqueta",
        "ja": "1. キャリアフィルム：一枚の裏にある最初の廃棄物",
        "ko": "1. 캐리어 필름: 라벨 한 장 뒤의 첫 폐기물",
    }),
    ("p", {
        "zh": "多數熱轉印標用 12–25 µm 的 PET 載體膜，單面矽油離型。它存在的唯一理由是「被印、被剝」，所以第一天就是廢料。這筆重量不難算，也值得寫進報價：膜重 = 面積 × 厚度 × 1.4 g/cm³。一枚 30 × 60 mm 的標，按 5 mm 邊距排成 40 × 70 mm，10 萬枚約需 280 m² 膜；12 µm 約 4.7 kg PET，25 µm 約 9.8 kg。乘上訂單量，膜就不再是概念問題。",
        "en": "Most heat transfer labels use PET carrier film between 12 µm and 25 µm, silicone-coated on one side. It exists only to be printed and peeled, so it is waste on day one. The mass is easy to estimate and worth a line in the quotation: film mass = area × thickness × 1.4 g/cm³. A 30 × 60 mm label imposed at 40 × 70 mm with 5 mm gutters needs about 280 m² of film per 100,000 pieces; at 12 µm that is 4.7 kg of PET, at 25 µm 9.8 kg. Multiply by the run and the film stops being a concept.",
        "fr": "La plupart des étiquettes transférées utilisent un film PET de 12 à 25 µm, siliconé sur une face. Il n'existe que pour être imprimé puis pelé : il est déchet dès le premier jour. La masse se calcule et mérite une ligne au devis : masse = surface × épaisseur × 1,4 g/cm³. Une étiquette de 30 × 60 mm imposée en 40 × 70 mm avec 5 mm de marge demande environ 280 m² de film pour 100 000 pièces ; à 12 µm cela fait 4,7 kg de PET, à 25 µm 9,8 kg. Multiplié par le volume, le film cesse d'être un concept.",
        "es": "Casi todas las etiquetas transferidas usan film PET de 12 a 25 µm, siliconado por una cara. Solo existe para ser impreso y despegado, así que es residuo desde el primer día. La masa se calcula fácil y merece una línea en el presupuesto: masa = superficie × espesor × 1,4 g/cm³. Una etiqueta de 30 × 60 mm impuesta en 40 × 70 mm con 5 mm de margen exige unos 280 m² de film por 100.000 unidades; a 12 µm son 4,7 kg de PET, a 25 µm 9,8 kg. Multiplicado por el volumen, el film deja de ser un concepto.",
        "ja": "多くの熱転写ラベルは 12〜25 µm の PET キャリアフィルムを片面シリコーン離型で使います。印刷して剥がすためだけに存在するので、初日から廃棄物です。重量は簡単に試算でき、見積に一行入れる価値があります。フィルム重量 = 面積 × 厚さ × 1.4 g/cm³。30 × 60 mm のラベルを 5 mm の間隔で 40 × 70 mm に面付けすると、10 万枚で約 280 m²。12 µm なら PET 約 4.7 kg、25 µm なら約 9.8 kg です。発注量を掛ければ、フィルムは概念ではなく数字になります。",
        "ko": "대부분의 열전사 라벨은 12~25 µm PET 캐리어 필름을 한쪽 실리콘 이형 처리로 사용합니다. 인쇄하고 떼기 위해서만 존재하므로 첫날부터 폐기물입니다. 무게는 간단히 계산되며 견적서에 한 줄 넣을 가치가 있습니다. 필름 무게 = 면적 × 두께 × 1.4 g/cm³. 30 × 60 mm 라벨을 5 mm 간격으로 40 × 70 mm에 배열하면 10만 장에 약 280 m²가 필요합니다. 12 µm면 PET 약 4.7 kg, 25 µm면 약 9.8 kg입니다. 발주량을 곱하면 필름은 개념이 아니라 숫자가 됩니다.",
    }),
    ("h2", {
        "zh": "二、膜的選擇：剝離方式、紙載體與回收通道",
        "en": "2. Film choice: peel type, paper carriers and take-back",
        "fr": "2. Choix du film : type de pelage, support papier et reprise",
        "es": "2. Elección del film: tipo de despegue, soporte de papel y retorno",
        "ja": "2. フィルムの選択：剥離方式、紙キャリア、回収ルート",
        "ko": "2. 필름 선택: 박리 방식, 종이 캐리어, 회수 경로",
    }),
    ("p", {
        "zh": "熱剝膜便宜、速度快；冷剝膜能吃更細的層次，但循環時間要放慢。兩者在實務上都不會被回收，因為矽油層與殘墨把牠們擋在多數薄膜回收流之外。真正能減廢的有兩條：設計允許時改用紙載體；或與能承接乾淨 PET 邊料的加工商做膜回收。比價之前先把這三種情況問清楚——最便宜的膜，通常就是沒有任何回收通道的那一種。",
        "en": "Hot-peel film is cheaper and faster; cold-peel film holds finer detail but needs slower cycles. Neither is recycled in practice, because the silicone layer and residual ink put them outside most film recovery streams. Two routes actually reduce the waste: switch to a paper carrier where the design allows it, or set up film take-back with a converter that can route clean PET trim to a regranulator. Ask which of the three situations applies before comparing prices, because the cheapest film is usually the one with no take-back at all.",
        "fr": "Le film à pelage à chaud est moins cher et plus rapide ; le pelage à froid offre un détail plus fin mais impose des cycles plus lents. Ni l'un ni l'autre n'est recyclé en pratique : la couche silicone et l'encre résiduelle les excluent de la plupart des filières de récupération. Deux voies réduisent réellement le déchet : passer à un support papier lorsque la conception le permet, ou organiser la reprise du film avec un façonnier capable d'envoyer les chutes PET propres vers un régranulateur. Demandez laquelle des trois situations s'applique avant de comparer les prix : le film le moins cher est souvent celui qui n'a aucune reprise.",
        "es": "El film de despegue en caliente es más barato y rápido; el de despegue en frío da más detalle pero exige ciclos más lentos. Ninguno se recicla en la práctica: la capa de silicona y la tinta residual los dejan fuera de casi todos los flujos de recuperación. Dos vías sí reducen el residuo: pasar a soporte de papel cuando el diseño lo permite, u organizar la retirada del film con un transformador que pueda enviar el recorte PET limpio a un regranulador. Pregunte cuál de las tres situaciones aplica antes de comparar precios: el film más barato suele ser el que no tiene retirada alguna.",
        "ja": "ホットピールフィルムは安く速い。コールドピールは細部に強いがサイクルを遅くする必要があります。実際にはどちらも再資源化されません。シリコーン層と残インクが、多くのフィルム回収ルートから外してしまうからです。廃棄を本当に減らす道は二つ。設計が許せば紙キャリアに替えること、そして清浄な PET 端材を再生ペレット工場へ回せる加工者とフィルム回収を組むことです。価格比較の前に、この三つのどれに当たるかを確認してください。最も安いフィルムは、たいてい回収ルートが無いフィルムです。",
        "ko": "핫필 필름은 저렴하고 빠르며, 콜드필은 세밀한 표현에 강하지만 사이클이 느립니다. 실무에서 둘 다 재활용되지 않습니다. 실리콘 층과 잔류 잉크가 대부분의 필름 회수 경로에서 배제시키기 때문입니다. 폐기물을 실제로 줄이는 길은 두 가지입니다. 설계가 허용하면 종이 캐리어로 바꾸거나, 깨끗한 PET 단면을 재생 펠릿 공장으로 보낼 수 있는 가공사와 필름 회수를 구성하는 것입니다. 가격 비교 전에 세 경우 중 어디에 해당하는지 확인하십시오. 가장 싼 필름은 대개 회수 경로가 없는 필름입니다.",
    }),
    ("h2", {
        "zh": "三、油墨：PVC 塑膠漿正在退場",
        "en": "3. Ink: PVC plastisol is leaving the room",
        "fr": "3. Encres : le plastisol PVC quitte la scène",
        "es": "3. Tintas: el plastisol de PVC está saliendo",
        "ja": "3. インク：PVC プラスチゾルは退場しつつある",
        "ko": "3. 잉크: PVC 플라스티졸은 퇴장 중",
    }),
    ("p", {
        "zh": "塑膠漿是 PVC 樹脂加增塑劑，在深色布上能給出不透光、可拉伸的印層，但它同時背上兩項法規風險：REACH 附件 XVII 限制多種鄰苯二甲酸酯（含 DEHP、DBP、BBP、DIBP），而 PVC 本身就是歐盟包裝與紡織規則持續往外推的材質。測試方法現成且不貴：鄰苯二甲酸酯按 EN 15777，化學符合性對照 ZDHC MRSL——這也是多數歐盟品牌現在寫進供應商守則的那一份。水性壓克力、矽膠與 TPU 油墨可以繞開 PVC 問題；在深色底上它們需要白底，多一道印刷與烘乾能耗，所以替代不是免費的，通常讓標的成本增加 5–15%，報價時要照實反映。",
        "en": "Plastisol is PVC resin plus plasticiser. On dark fabric it gives an opaque, stretchy print, and it carries two regulatory exposures at once: REACH Annex XVII restricts several phthalates, including DEHP, DBP, BBP and DIBP, and PVC itself is the material that European packaging and textile rules keep pushing out. Test methods exist and are cheap: phthalates to EN 15777, chemical conformance against the ZDHC MRSL, which is what most EU brands now write into their supplier code. Water-based acrylic, silicone and TPU inks avoid the PVC question altogether; on dark grounds they need a white underbase, which adds a print station and drying energy. The substitution is not free: it typically adds 5 to 15 percent to the label cost and should be quoted as such.",
        "fr": "Le plastisol est une résine PVC additionnée de plastifiant. Sur tissu foncé, il donne une impression opaque et extensible, mais cumule deux expositions réglementaires : l'annexe XVII de REACH restreint plusieurs phtalates, dont le DEHP, le DBP, le BBP et le DIBP, et le PVC lui-même est le matériau que les règles européennes d'emballage et de textile poussent dehors. Les méthodes d'essai existent et coûtent peu : phtalates selon EN 15777, conformité chimique au regard de la ZDHC MRSL, que la plupart des marques européennes inscrivent désormais dans leur code fournisseur. Les encres acryliques aqueuses, silicone et TPU évitent entièrement la question du PVC ; sur fond foncé, elles exigent une sous-couche blanche, donc une station d'impression et du séchage en plus. Le remplacement n'est pas gratuit : il ajoute souvent 5 à 15 % au coût de l'étiquette et doit être chiffré ainsi.",
        "es": "El plastisol es resina de PVC con plastificante. Sobre tejido oscuro da una impresión opaca y elástica, pero acumula dos exposiciones normativas: el anexo XVII de REACH restringe varios ftalatos, entre ellos DEHP, DBP, BBP y DIBP, y el propio PVC es el material que las normas europeas de envases y textil están empujando fuera. Los métodos de ensayo existen y son baratos: ftalatos según EN 15777 y conformidad química frente al ZDHC MRSL, que es lo que casi todas las marcas europeas incluyen ya en su código de proveedores. Las tintas acrílicas al agua, de silicona y de TPU evitan del todo la cuestión del PVC; sobre fondo oscuro necesitan una base blanca, es decir, otra estación de impresión y secado. El cambio no es gratis: suele sumar entre un 5 y un 15 % al coste de la etiqueta y debe cotizarse así.",
        "ja": "プラスチゾルは PVC 樹脂に可塑剤を加えたもので、濃色地に不透明で伸びる印刷を与えますが、二つの規制リスクを同時に負います。REACH 附属書 XVII は DEHP・DBP・BBP・DIBP などのフタル酸エステルを制限しており、PVC 自体が EU の包装・繊維ルールで押し出されている素材です。試験方法は既にあり高価ではありません。フタル酸エステルは EN 15777、化学適合性は ZDHC MRSL で確認します。これは多くの EU ブランドが現在サプライヤーコードに書き込んでいる基準です。水性アクリル、シリコーン、TPU インクは PVC の問題を避けられますが、濃色地では白下地が必要で、印刷工程と乾燥エネルギーが増えます。置き換えは無償ではなく、通常ラベルコストを 5〜15% 押し上げるため、その前提で見積もるべきです。",
        "ko": "플라스티졸은 PVC 수지에 가소제를 더한 것입니다. 어두운 원단에서 불투명하고 신축성 있는 인쇄를 주지만 두 가지 규제 노출을 동시에 안습니다. REACH 부속서 XVII는 DEHP, DBP, BBP, DIBP 등 프탈레이트를 제한하고, PVC 자체가 EU 포장·섬유 규정에서 밀려나는 소재입니다. 시험 방법은 이미 있고 비싸지 않습니다. 프탈레이트는 EN 15777, 화학 적합성은 ZDHC MRSL로 확인하며, 이는 대부분의 EU 브랜드가 현재 공급사 행동규범에 넣는 기준입니다. 수성 아크릴, 실리콘, TPU 잉크는 PVC 문제를 피하지만 어두운 바탕에서는 백색 하지가 필요해 인쇄 스테이션과 건조 에너지가 늘어납니다. 대체는 무료가 아니며 보통 라벨 원가를 5~15% 올리므로 그 전제로 견적해야 합니다.",
    }),
    ("h2", {
        "zh": "四、耐用性才是最大的環保變量",
        "en": "4. Durability is the biggest environmental variable",
        "fr": "4. La durabilité est la première variable environnementale",
        "es": "4. La durabilidad es la mayor variable ambiental",
        "ja": "4. 耐久性こそ最大の環境変数",
        "ko": "4. 내구성이 가장 큰 환경 변수",
    }),
    ("p", {
        "zh": "洗到第十次就掉的標，最後變成一張退貨單、一件補發、一趟二次運輸——代價遠高於任何選膜方案省下的碳。兩份測試能定這件事：ISO 6330 規定家用洗滌程序，ISO 105-C06 規定耐洗色牢度，按服裝標示的洗滌次數跑。把洗水標做成熱轉印，還順帶省掉一道縫標、縫線與針孔損傷，對輕薄針織是實質收益；但前提是印層能撐過與衣服同樣的次數。",
        "en": "A label that fails at the tenth wash turns into a return, a replacement and a second shipment — far more carbon than any film choice saves. Two tests settle it: ISO 6330 for the domestic washing procedure, and ISO 105-C06 for colour fastness to laundering, run to the number of cycles the garment is rated for. Printing the care label as a heat transfer also removes a sewn label, its thread and the needle marks underneath, a real gain on lightweight knits; it only holds if the print survives the same cycles as the garment.",
        "fr": "Une étiquette qui lâche au dixième lavage devient un retour, un remplacement et un second transport : bien plus de carbone que n'en économise n'importe quel choix de film. Deux essais tranchent : l'ISO 6330 pour le programme de lavage domestique, et l'ISO 105-C06 pour la solidité des couleurs au lavage, menés jusqu'au nombre de cycles annoncé pour le vêtement. Imprimer l'étiquette d'entretien en transfert supprime aussi une étiquette cousue, son fil et les marques d'aiguille : un gain réel sur les mailles légères, à condition que l'impression tienne le même nombre de cycles que le vêtement.",
        "es": "Una etiqueta que se cae al décimo lavado se convierte en una devolución, un reemplazo y un segundo envío: mucho más carbono del que ahorra cualquier elección de film. Dos ensayos lo deciden: ISO 6330 para el procedimiento de lavado doméstico e ISO 105-C06 para la solidez del color al lavado, ejecutados al número de ciclos declarado para la prenda. Imprimir la etiqueta de cuidado por transferencia elimina además una etiqueta cosida, su hilo y las marcas de aguja: una ganancia real en tejidos ligeros, siempre que la impresión aguante los mismos ciclos que la prenda.",
        "ja": "十回目の洗濯で剥がれるラベルは、返品・補修品・再輸送になります。どのフィルムを選ぶよりも大きな炭素コストです。決めるのは二つの試験です。ISO 6330 は家庭洗濯の手順、ISO 105-C06 は洗濯に対する染色堅ろう度で、衣類が表示する回数まで実施します。取扱表示を熱転写にすると、縫い付けたラベル、糸、針穴の損傷も省けます。薄手のニットでは実利がありますが、印層が衣類と同じ回数に耐えることが条件です。",
        "ko": "열 번째 세탁에서 떨어지는 라벨은 반품, 재발송, 두 번째 운송이 됩니다. 어떤 필름을 고르든 그보다 탄소 비용이 큽니다. 두 가지 시험이 이를 결정합니다. ISO 6330은 가정 세탁 절차, ISO 105-C06은 세탁 견뢰도이며 의류가 표시한 횟수까지 진행합니다. 취급 표시를 열전사로 만들면 봉제 라벨, 봉사, 바늘 자국 손상도 줄어듭니다. 얇은 니트에서는 실질 이익이지만 인쇄층이 의류와 같은 횟수를 견뎌야 합니다.",
    }),
    ("h2", {
        "zh": "五、洗後去向：印層為什麼會拖累回收",
        "en": "5. After the wash: why a print can block recycling",
        "fr": "5. Après le lavage : pourquoi une impression bloque le recyclage",
        "es": "5. Después del lavado: por qué una impresión bloquea el reciclaje",
        "ja": "5. 洗濯後の行方：印刷層がリサイクルを妨げる理由",
        "ko": "5. 세탁 후 행방: 인쇄층이 재활용을 막는 이유",
    }),
    ("p", {
        "zh": "纖維到纖維的回收按成分分選，分不出來的就丟。棉 T 恤上的 PVC 塑膠漿印層、聚酯刷毛上的矽膠貼片，在機械分選線上就是污染。方向已經很清楚，即使 ESPR 的紡織品細則還沒落地：條例 (EU) 2024/1781 建立了框架，耐久性與可回收性資訊是明確的優先項。邊界要記住——PPWR 即條例 (EU) 2025/40，管的是包裝，不是衣服上的那張標；做 EPR 申報時，別把洗水標算成包裝。",
        "en": "Fibre-to-fibre recycling sorts by composition and rejects what it cannot identify. A PVC plastisol print on a cotton tee, or a silicone patch on a polyester fleece, becomes contamination on a mechanical line. The direction is clear even before the ESPR textile rules land: Regulation (EU) 2024/1781 sets the framework, and durability plus recyclability information is the stated priority. Mind the boundary — PPWR, Regulation (EU) 2025/40, covers packaging, not the label on the garment, so do not count a care label as packaging in your EPR reporting.",
        "fr": "Le recyclage fibre à fibre trie par composition et rejette ce qu'il ne sait pas identifier. Une impression de plastisol PVC sur un t-shirt coton, ou une pastille silicone sur une polaire polyester, devient une contamination sur une ligne mécanique. La direction est claire avant même les textes d'application de l'ESPR : le règlement (UE) 2024/1781 pose le cadre, et l'information sur la durabilité et la recyclabilité en est la priorité annoncée. Attention à la frontière : le PPWR, règlement (UE) 2025/40, couvre les emballages, pas l'étiquette du vêtement ; ne comptez donc pas une étiquette d'entretien comme emballage dans votre déclaration de REP.",
        "es": "El reciclaje fibra a fibra clasifica por composición y rechaza lo que no identifica. Una impresión de plastisol de PVC sobre una camiseta de algodón, o una pastilla de silicona sobre un forro polar de poliéster, se convierte en contaminación en una línea mecánica. La dirección es clara incluso antes de que lleguen los actos de ejecución del ESPR: el Reglamento (UE) 2024/1781 fija el marco y la información sobre durabilidad y reciclabilidad es la prioridad declarada. Ojo con el límite: el PPWR, Reglamento (UE) 2025/40, cubre envases, no la etiqueta de la prenda; no cuente una etiqueta de cuidado como envase en su declaración de responsabilidad ampliada.",
        "ja": "繊維から繊維へのリサイクルは組成で選別し、判別できないものは弾きます。綿 T シャツの PVC プラスチゾル印刷や、ポリエステルフリースのシリコーン捺染は、機械選別ラインではコンタミになります。ESPR の繊維施行規則を待つまでもなく方向は明確です。(EU) 2024/1781 が枠組みを定め、耐久性と再資源化情報が優先事項とされています。境界に注意してください。PPWR こと (EU) 2025/40 は包装の規則であり、衣類のラベルは対象外です。EPR 申告で取扱表示ラベルを包装として計上しないでください。",
        "ko": "섬유 대 섬유 재활용은 조성으로 선별하고 식별할 수 없는 것은 배제합니다. 면 티셔츠의 PVC 플라스티졸 인쇄나 폴리에스터 플리스의 실리콘 전사는 기계 선별 라인에서 오염물이 됩니다. ESPR 섬유 시행규칙을 기다릴 것 없이 방향은 분명합니다. (EU) 2024/1781이 틀을 정하고 내구성과 재활용 정보가 우선 항목으로 제시되어 있습니다. 경계에 유의하십시오. PPWR, 즉 (EU) 2025/40은 포장 규정이며 의류 라벨은 대상이 아닙니다. EPR 신고에서 취급 표시 라벨을 포장으로 계산하지 마십시오.",
    }),
    ("h2", {
        "zh": "六、五個市場各自要什麼",
        "en": "6. What each of the five markets actually requires",
        "fr": "6. Ce que chacun des cinq marchés exige réellement",
        "es": "6. Qué exige realmente cada uno de los cinco mercados",
        "ja": "6. 五つの市場がそれぞれ求めるもの",
        "ko": "6. 다섯 시장이 각각 요구하는 것",
    }),
    ("table", (
        [
            {"zh": "市場", "en": "Market", "fr": "Marché", "es": "Mercado", "ja": "市場", "ko": "시장"},
            {"zh": "最要緊的法源", "en": "Most binding source", "fr": "Source la plus contraignante",
             "es": "Fuente más exigente", "ja": "最も重要な根拠法", "ko": "가장 중요한 근거 법"},
            {"zh": "印前要核的義務", "en": "To check before press", "fr": "À vérifier avant impression",
             "es": "Qué comprobar antes de imprimir", "ja": "入稿前に確認する義務", "ko": "인쇄 전 확인할 의무"},
        ],
        [
            [
                {"zh": "法國", "en": "France", "fr": "France", "es": "Francia", "ja": "フランス", "ko": "프랑스"},
                {"zh": "AGEC 法（n° 2020-105）、消費法典、2022-748 號法令",
                 "en": "loi AGEC n° 2020-105, Code de la consommation, décret n° 2022-748",
                 "fr": "loi AGEC n° 2020-105, Code de la consommation, décret n° 2022-748",
                 "es": "Ley AGEC n° 2020-105, Code de la consommation, décreto n° 2022-748",
                 "ja": "AGEC 法（n° 2020-105）、消費法典、デクレ n° 2022-748",
                 "ko": "AGEC법(n° 2020-105), 소비법전, 데크레 n° 2022-748"},
                {"zh": "纖維成分、洗護與分類資訊；綠色聲稱逐句可證",
                 "en": "fibre composition, care and sorting information; each green claim substantiated",
                 "fr": "composition, entretien et information de tri ; chaque allégation verte étayée",
                 "es": "composición, cuidado e información de clasificación; cada alegación verde sustentada",
                 "ja": "繊維組成・取扱・分別情報、環境表示は一つずつ根拠を示す",
                 "ko": "섬유 조성, 취급, 분리배출 정보, 환경 표시는 문장별 근거 제시"},
            ],
            [
                {"zh": "西班牙", "en": "Spain", "fr": "Espagne", "es": "España", "ja": "スペイン", "ko": "스페인"},
                {"zh": "Ley 7/2022、Real Decreto 1055/2022",
                 "en": "Ley 7/2022, Real Decreto 1055/2022",
                 "fr": "Ley 7/2022, Real Decreto 1055/2022",
                 "es": "Ley 7/2022, Real Decreto 1055/2022",
                 "ja": "Ley 7/2022、Real Decreto 1055/2022",
                 "ko": "Ley 7/2022, Real Decreto 1055/2022"},
                {"zh": "成分與尺碼標示，talla 36–48；包裝另有登記與標識",
                 "en": "composition and size labelling, sizes 36–48; packaging adds registration and marking",
                 "fr": "composition et taille 36–48 ; l'emballage ajoute enregistrement et marquage",
                 "es": "etiquetado de composición y talla 36–48; el envase añade registro y marcado",
                 "ja": "組成表示とサイズ 36〜48、包装は登録と表示が追加",
                 "ko": "조성 표시와 36~48 사이즈, 포장은 등록과 표시 추가"},
            ],
            [
                {"zh": "日本", "en": "Japan", "fr": "Japon", "es": "Japón", "ja": "日本", "ko": "일본"},
                {"zh": "家庭用品品質表示法、景品表示法",
                 "en": "Household Goods Quality Labelling Act, Act against Unjustifiable Premiums and Misleading Representations",
                 "fr": "loi sur l'étiquetage de la qualité des biens de consommation, loi contre les représentations trompeuses",
                 "es": "ley de etiquetado de calidad de bienes de consumo y ley contra las representaciones engañosas",
                 "ja": "家庭用品品質表示法、景品表示法",
                 "ko": "가정용품품질표시법, 경품표시법"},
                {"zh": "混用率、洗濯表示（JIS L 0001）、原産国；坪量以 g/m² 計",
                 "en": "blend ratio, care symbols to JIS L 0001, origin; grammage in g/m²",
                 "fr": "taux de mélange, symboles d'entretien JIS L 0001, origine ; grammage en g/m²",
                 "es": "proporción de mezcla, símbolos de cuidado JIS L 0001, origen; gramaje en g/m²",
                 "ja": "混用率・洗濯表示（JIS L 0001）・原産国、坪量は g/m²",
                 "ko": "혼용률, 세탁 표시(JIS L 0001), 원산지, 평량 g/m²"},
            ],
            [
                {"zh": "韓國", "en": "Korea", "fr": "Corée", "es": "Corea", "ja": "韓国", "ko": "한국"},
                {"zh": "表示廣告法、電器用品及生活用品安全管理法",
                 "en": "Act on Fair Labelling and Advertising, Electrical Appliances and Consumer Products Safety Control Act",
                 "fr": "loi sur l'étiquetage et la publicité, loi sur la sécurité des appareils et produits de consommation",
                 "es": "ley de etiquetado y publicidad y ley de seguridad de aparatos y productos de consumo",
                 "ja": "表示広告法、電気用品及び生活用品安全管理法",
                 "ko": "표시광고법, 전기용품 및 생활용품 안전관리법"},
                {"zh": "混用率、取扱表示、原産地；厚度以 mm 計",
                 "en": "blend ratio, care instructions, origin; thickness in mm",
                 "fr": "taux de mélange, instructions d'entretien, origine ; épaisseur en mm",
                 "es": "proporción de mezcla, instrucciones de cuidado, origen; espesor en mm",
                 "ja": "混用率・取扱表示・原産地、厚さは mm",
                 "ko": "혼용률, 취급 표시, 원산지, 두께 mm"},
            ],
            [
                {"zh": "中國", "en": "China", "fr": "Chine", "es": "China", "ja": "中国", "ko": "중국"},
                {"zh": "廣告法第 28 條、GB/T 24021",
                 "en": "Advertising Law Article 28, GB/T 24021",
                 "fr": "loi sur la publicité, article 28 ; GB/T 24021",
                 "es": "ley de publicidad, artículo 28; GB/T 24021",
                 "ja": "広告法第 28 条、GB/T 24021",
                 "ko": "광고법 제28조, GB/T 24021"},
                {"zh": "成分、號型、洗護符號依 GB/T 8685；環保聲明不得無依據",
                 "en": "composition, size designation, care symbols to GB/T 8685; no unsubstantiated green claim",
                 "fr": "composition, taille, symboles d'entretien GB/T 8685 ; aucune allégation verte sans preuve",
                 "es": "composición, tallaje, símbolos de cuidado GB/T 8685; ninguna alegación verde sin prueba",
                 "ja": "組成・号型・取扱記号（GB/T 8685）、根拠のない環境表示は不可",
                 "ko": "조성, 호수, 취급 기호(GB/T 8685), 근거 없는 환경 표시 불가"},
            ],
        ],
    )),
    ("h2", {
        "zh": "七、寫進 RFQ 的六個問題",
        "en": "7. Six questions to put in the RFQ",
        "fr": "7. Six questions à inscrire dans l'appel d'offres",
        "es": "7. Seis preguntas para incluir en la solicitud",
        "ja": "7. RFQ に入れる六つの質問",
        "ko": "7. RFQ에 넣을 여섯 가지 질문",
    }),
    ("ul", [
        {"zh": "載體膜：材質、厚度（µm）、是否提供膜回收？每千枚的膜重是多少？",
         "en": "Carrier film: material, thickness in µm, is take-back offered, and what is the film mass per 1,000 labels?",
         "fr": "Film support : matériau, épaisseur en µm, reprise proposée, et quelle masse de film pour 1 000 étiquettes ?",
         "es": "Film portador: material, espesor en µm, ¿hay retirada?, y ¿qué masa de film por 1.000 etiquetas?",
         "ja": "キャリアフィルム：材質、厚さ（µm）、回収の有無、1,000 枚あたりのフィルム重量はいくらか。",
         "ko": "캐리어 필름: 재질, 두께(µm), 회수 제공 여부, 1,000장당 필름 무게는 얼마인가?"},
        {"zh": "油墨體系：是否含 PVC？能否出具 ZDHC MRSL 符合聲明與 EN 15777 鄰苯二甲酸酯報告？",
         "en": "Ink system: PVC-free or not, and can you issue a ZDHC MRSL statement plus an EN 15777 phthalate report?",
         "fr": "Système d'encre : sans PVC ou non, et pouvez-vous fournir une déclaration ZDHC MRSL et un rapport de phtalates EN 15777 ?",
         "es": "Sistema de tinta: ¿sin PVC?, ¿puede emitir una declaración ZDHC MRSL y un informe de ftalatos EN 15777?",
         "ja": "インク体系：PVC を含むか。ZDHC MRSL 適合宣言と EN 15777 のフタル酸エステル報告書を出せるか。",
         "ko": "잉크 체계: PVC 포함 여부, ZDHC MRSL 적합 선언과 EN 15777 프탈레이트 성적서를 제출할 수 있는가?"},
        {"zh": "洗滌：標示幾次？ISO 6330 洗滌程序與 ISO 105-C06 色牢度報告是否齊全？",
         "en": "Wash performance: how many cycles are claimed, and are the ISO 6330 wash and ISO 105-C06 fastness reports complete?",
         "fr": "Tenue au lavage : combien de cycles annoncés, et les rapports ISO 6330 et ISO 105-C06 sont-ils complets ?",
         "es": "Lavado: ¿cuántos ciclos declara y están completos los informes ISO 6330 e ISO 105-C06?",
         "ja": "洗濯性能：何回を表示するか。ISO 6330 の洗濯手順と ISO 105-C06 の堅ろう度報告書は揃っているか。",
         "ko": "세탁 성능: 몇 회를 표시하는지, ISO 6330 세탁 절차와 ISO 105-C06 견뢰도 성적서가 완비되었는가?"},
        {"zh": "印層成分：能否為回收端出具「不含 PVC／矽膠」的成分聲明？",
         "en": "Print composition: can you declare PVC-free or silicone-free for the recycler?",
         "fr": "Composition de l'impression : pouvez-vous déclarer l'absence de PVC ou de silicone pour le recycleur ?",
         "es": "Composición de la impresión: ¿puede declarar ausencia de PVC o de silicona para el reciclador?",
         "ja": "印層組成：リサイクル事業者向けに PVC 不使用・シリコーン不使用の宣言ができるか。",
         "ko": "인쇄층 조성: 재활용 업체용으로 PVC 미사용 또는 실리콘 미사용 선언이 가능한가?"},
        {"zh": "再生含量：膜的再生比例與依據（GRS 交易憑證或 ISO 14021 自我聲明）？",
         "en": "Recycled content: the film's percentage and its basis — GRS transaction certificate or ISO 14021 self-declaration?",
         "fr": "Contenu recyclé : le pourcentage du film et sa base — certificat de transaction GRS ou auto-déclaration ISO 14021 ?",
         "es": "Contenido reciclado: el porcentaje del film y su base, ¿certificado de transacción GRS o autodeclaración ISO 14021?",
         "ja": "再生含有率：フィルムの比率と根拠（GRS 取引証明書か ISO 14021 自己宣言か）。",
         "ko": "재생 함량: 필름의 비율과 근거(GRS 거래 인증서 또는 ISO 14021 자기 선언)는 무엇인가?"},
        {"zh": "打樣與量產是否同一來源的膜與油墨？換料要提前多久通知？",
         "en": "Same film and ink source for sample and bulk? How much notice before any substitution?",
         "fr": "Même source de film et d'encre pour l'échantillon et la série ? Quel préavis avant toute substitution ?",
         "es": "¿Mismo origen de film y tinta en muestra y serie? ¿Con cuánta antelación se avisa cualquier sustitución?",
         "ja": "サンプルと量産で同じフィルム・インクの供給元か。変更時の事前通知は何日前か。",
         "ko": "샘플과 양산이 같은 필름·잉크 공급원인가? 변경 시 사전 통보 기간은 얼마인가?"},
    ]),
    ("callout", {
        "zh": "最便宜的環保答案，通常不是換一種新材料，而是三件小事：更薄的膜、能過 30 次洗的無 PVC 油墨、以及一條能收走邊料的通道。成本只動幾個百分點，卻能消掉客戶大部分的質疑。",
        "en": "The cheapest sustainable answer is rarely a new material. It is three small changes: a thinner film, a PVC-free ink that still passes 30 washes, and a route that takes the trim back. A few percent of cost, and most of the objection disappears.",
        "fr": "La réponse durable la moins chère est rarement un nouveau matériau. Ce sont trois petits changements : un film plus fin, une encre sans PVC qui tient encore 30 lavages, et une filière qui reprend les chutes. Quelques pour cent de coût, et l'essentiel de l'objection disparaît.",
        "es": "La respuesta sostenible más barata casi nunca es un material nuevo. Son tres cambios pequeños: un film más fino, una tinta sin PVC que aún aguante 30 lavados y una vía que retire el recorte. Unos puntos porcentuales de coste y desaparece la mayor parte de la objeción.",
        "ja": "最も安価な環境対策は、新しい素材ではなく小さな三つの変更であることが多いのです。薄いフィルム、30 回洗濯に耐える PVC フリーインク、端材を引き取るルート。数パーセントのコストで、反対意見の大半は消えます。",
        "ko": "가장 저렴한 친환경 답은 새 소재가 아니라 작은 세 가지 변화인 경우가 많습니다. 더 얇은 필름, 30회 세탁을 견디는 PVC 프리 잉크, 단면을 회수하는 경로입니다. 몇 퍼센트의 원가로 반대 의견 대부분이 사라집니다.",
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
        {"zh": "<a href='zdhc-mrsl-apparel-trims-guide.html'>ZDHC MRSL 對輔料化學品的實際要求</a>",
         "en": "<a href='zdhc-mrsl-apparel-trims-guide.html'>What the ZDHC MRSL actually requires from trim chemicals</a>",
         "fr": "<a href='zdhc-mrsl-apparel-trims-guide.html'>Ce que la ZDHC MRSL exige des produits chimiques</a>",
         "es": "<a href='zdhc-mrsl-apparel-trims-guide.html'>Qué exige la ZDHC MRSL a los químicos de complementos</a>",
         "ja": "<a href='zdhc-mrsl-apparel-trims-guide.html'>ZDHC MRSL が副資材薬剤に求めるもの</a>",
         "ko": "<a href='zdhc-mrsl-apparel-trims-guide.html'>ZDHC MRSL이 부자재 화학물에 요구하는 것</a>"},
        {"zh": "<a href='sustainable-wash-care-labels-guide.html'>環保洗水標怎麼選：材質與印製</a>",
         "en": "<a href='sustainable-wash-care-labels-guide.html'>Choosing a sustainable care label: material and printing</a>",
         "fr": "<a href='sustainable-wash-care-labels-guide.html'>Choisir une étiquette d'entretien durable</a>",
         "es": "<a href='sustainable-wash-care-labels-guide.html'>Elegir una etiqueta de cuidado sostenible</a>",
         "ja": "<a href='sustainable-wash-care-labels-guide.html'>環境配慮の取扱表示ラベルの選び方</a>",
         "ko": "<a href='sustainable-wash-care-labels-guide.html'>친환경 취급 표시 라벨 선택</a>"},
        {"zh": "<a href='synthetic-trims-microplastic-shedding-guide.html'>合成輔料的微塑料脫落</a>",
         "en": "<a href='synthetic-trims-microplastic-shedding-guide.html'>Microplastic shedding from synthetic trims</a>",
         "fr": "<a href='synthetic-trims-microplastic-shedding-guide.html'>Microplastiques issus des accessoires synthétiques</a>",
         "es": "<a href='synthetic-trims-microplastic-shedding-guide.html'>Microplásticos de complementos sintéticos</a>",
         "ja": "<a href='synthetic-trims-microplastic-shedding-guide.html'>合成副資材からのマイクロプラスチック</a>",
         "ko": "<a href='synthetic-trims-microplastic-shedding-guide.html'>합성 부자재의 미세플라스틱</a>"},
        {"zh": "<a href='tagless-label-guide.html'>無感標與熱轉印：標籤數量怎麼減</a>",
         "en": "<a href='tagless-label-guide.html'>Tagless labels and heat transfer: cutting the label count</a>",
         "fr": "<a href='tagless-label-guide.html'>Étiquettes sans couture et transfert : réduire le nombre</a>",
         "es": "<a href='tagless-label-guide.html'>Etiquetas sin costura y transferencia: reducir el número</a>",
         "ja": "<a href='tagless-label-guide.html'>タグレスと熱転写：ラベル点数を減らす</a>",
         "ko": "<a href='tagless-label-guide.html'>태그리스와 열전사: 라벨 수 줄이기</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把您要用的布種、洗滌次數與目標市場發給我們，我們回一份可行方案：選哪種膜與油墨、膜廢料大概多少、要備哪些報告。",
            "en": "Send the fabric, the wash cycles you need and the target markets, and we return a workable plan: which film and ink, roughly how much film waste, and which reports must exist.",
            "fr": "Envoyez le tissu, le nombre de lavages requis et les marchés visés : nous renvoyons un plan — quel film et quelle encre, quelle quantité de chutes de film, et quels rapports doivent exister.",
            "es": "Envíe el tejido, los ciclos de lavado necesarios y los mercados destino: devolvemos un plan con qué film y tinta, cuánto residuo de film y qué informes deben existir.",
            "ja": "使用する生地、必要な洗濯回数、対象市場をお送りください。どのフィルムとインクか、フィルム廃棄量の目安、必要な報告書を実行案として返します。",
            "ko": "사용할 원단, 필요한 세탁 횟수, 대상 시장을 보내주시면 어떤 필름과 잉크인지, 필름 폐기량 규모, 필요한 성적서를 실행안으로 회신합니다.",
        },
        "btn": {"zh": "索取熱轉印方案", "en": "Request a heat transfer plan", "fr": "Demander un plan transfert",
                "es": "Pedir un plan de transferencia", "ja": "熱転写の実行案を依頼", "ko": "열전사 실행안 요청"},
    }),
]

# ══════════════════════════ 文章二：辅料边角料闭环 ══════════════════════════
T2 = {
    "zh": "輔料邊角料的閉環：廢邊、紙邊與膜邊去哪了｜TAGE",
    "en": "Trim Scrap Recycling: Closed Loop for Custom Label Waste | TAGE",
    "fr": "Chutes d'accessoires : boucler la boucle des déchets de labels | TAGE",
    "es": "Recortes de complementos: cerrar el ciclo de residuos de etiquetas | TAGE",
    "ja": "副資材の端材リサイクル：織ラベル・紙・フィルム端材の行方｜TAGE",
    "ko": "부자재 단면 재활용: 직조 라벨·종이·필름 단면의 행방｜TAGE",
}
D2 = {
    "zh": "織唛廢邊、紙袋模切邊、膠袋膜邊與緞帶短頭各自的正確去向，EN 643 分級、GRS 消費前料的算法，以及 ESG 稽核會要的五份記錄。",
    "en": "Woven label selvage, paper trim and poly bag offcuts: where each one goes, EN 643 grades, GRS pre-consumer rules and the five records an audit demands.",
    "fr": "Où vont les lisières de labels tissés, les chutes de papier et de film : grades EN 643, règles GRS de pré-consommation et les cinq pièces exigées en audit.",
    "es": "A dónde van los orillos de etiquetas tejidas y los recortes de papel y film: grados EN 643, reglas GRS de preconsumo y los cinco registros de auditoría.",
    "ja": "織ラベルの耳、紙の断裁端材、ポリ袋のフィルム端材の行き先。EN 643 の区分、GRS の消費前材料の扱い、ESG 監査が求める五つの記録を整理します。",
    "ko": "직조 라벨 귀단, 종이 재단 단면, 비닐봉지 필름 단면의 올바른 행방. EN 643 등급, GRS 소비 전 재생 원료 규칙, ESG 감사가 요구하는 다섯 가지 기록을 정리합니다.",
}
CAT2 = {
    "zh": "循環與減量", "en": "Circularity &amp; Reduction", "fr": "Circularité et réduction",
    "es": "Circularidad y reducción", "ja": "循環と削減", "ko": "순환과 감량",
}
H1_2 = {
    "zh": "從廢邊到再生料：輔料廠的邊角料閉環怎麼做",
    "en": "From Selvage to Recyclate: Closing the Loop on Trim Scrap",
    "fr": "De la lisière au recyclat : boucler la boucle des chutes d'accessoires",
    "es": "Del orillo al reciclado: cerrar el ciclo de los recortes de complementos",
    "ja": "耳端材から再生原料へ：副資材工場の端材ループの作り方",
    "ko": "귀단에서 재생 원료로: 부자재 공장의 단면 순환 만들기",
}

BODY2 = [
    ("p", {
        "zh": "每一張輔料訂單其實產出兩樣東西：出貨的輔料，和沒出貨的邊角料。織唛的織邊與裁邊、紙袋模切的紙邊、膠袋擠出與封切的膜邊、緞帶分條的短頭，全部屬於消費前廢料。買家在下重複訂單之前就會問這些料去哪了；答案不只關乎環保，也關乎商業——因為消費前再生料在 GRS 與 ISO 14021 的聲稱裡算法不同，而紙與膜兩條流的去向差得很遠。本文把四條流、分級標準、聲稱機制與稽核要的五份記錄講清楚。",
        "en": "Every trim order produces two things: the trims that ship and the scrap that does not. Woven label selvage and edge trim, paper margins from die-cutting, film trim from bag extrusion and sealing, ribbon offcuts from slitting — all of it is pre-consumer material, and buyers now ask where it goes before they place a repeat order. The answer is commercial as well as environmental: pre-consumer recyclate counts differently in GRS and ISO 14021 claims, and the paper and film streams have very different recovery routes. This guide sets out the four streams, the grading standards, the claim mechanics and the five records an ESG auditor will ask for.",
        "fr": "Chaque commande d'accessoires produit deux choses : les accessoires expédiés et les chutes qui ne le sont pas. Lisières et bords de coupe des labels tissés, marges de papier à la découpe, chutes de film à l'extrusion et au soudage des sachets, chutes de ruban au refendage : tout cela est de la matière pré-consommateur, et les acheteurs demandent désormais où elle va avant de passer une commande de réassort. La réponse est commerciale autant qu'environnementale : le recyclat pré-consommateur ne se compte pas de la même façon dans une allégation GRS ou ISO 14021, et les filières papier et film n'ont rien à voir. Ce guide présente les quatre flux, les normes de classement, la mécanique des allégations et les cinq pièces qu'un auditeur ESG réclamera.",
        "es": "Cada pedido de complementos produce dos cosas: los complementos que se envían y los recortes que no. Orillos y bordes de corte de las etiquetas tejidas, márgenes de papel en el troquelado, recortes de film en la extrusión y sellado de bolsas, despuntes de cinta en el corte: todo es material preconsumo, y los compradores ya preguntan a dónde va antes de repetir pedido. La respuesta es comercial además de ambiental: el reciclado preconsumo se computa de forma distinta en una alegación GRS o ISO 14021, y las vías del papel y del film no se parecen. Esta guía expone los cuatro flujos, las normas de clasificación, la mecánica de las alegaciones y los cinco registros que pedirá un auditor ESG.",
        "ja": "副資材の注文は常に二つを生みます。出荷される副資材と、されない端材です。織ラベルの耳と裁断端、紙袋の抜き加工で出る紙の余白、ポリ袋の押出とシールで出るフィルム端、スリットで出るリボンの端。すべて消費前材料であり、バイヤーは再発注の前にその行き先を尋ねます。答えは環境面だけでなく商業面でも重要です。消費前再生材は GRS と ISO 14021 の表示で算定が異なり、紙とフィルムでは回収ルートがまったく違うからです。本稿では四つの流れ、等級の基準、表示の仕組み、ESG 監査が求める五つの記録を整理します。",
        "ko": "부자재 주문은 항상 두 가지를 만듭니다. 출하되는 부자재와 출하되지 않는 단면입니다. 직조 라벨의 귀단과 재단 단면, 종이백 타발에서 나오는 종이 여백, 비닐봉지 압출·실링에서 나오는 필름 단면, 슬리팅 리본 자투리. 모두 소비 전 재생 원료이며, 바이어는 재발주 전에 그 행방을 묻습니다. 답은 환경뿐 아니라 상업적으로도 중요합니다. 소비 전 재생 원료는 GRS와 ISO 14021 표시에서 계산이 다르고, 종이와 필름은 회수 경로가 전혀 다르기 때문입니다. 이 글은 네 가지 흐름, 등급 기준, 표시 구조, ESG 감사가 요구하는 다섯 가지 기록을 정리합니다.",
    }),
    ("h2", {
        "zh": "一、邊角料從哪來：四條流的經驗損耗",
        "en": "1. Where the scrap comes from: four streams and their typical losses",
        "fr": "1. D'où viennent les chutes : quatre flux et leurs pertes typiques",
        "es": "1. De dónde vienen los recortes: cuatro flujos y sus pérdidas típicas",
        "ja": "1. 端材はどこから出るか：四つの流れと典型損耗",
        "ko": "1. 단면은 어디서 나오는가: 네 흐름과 일반 손실률",
    }),
    ("p", {
        "zh": "四條流主導一家輔料廠。織唛在織造與裁切階段，常以布邊與邊條損耗 4–10% 的坯布門幅；紙袋模切按排版邊距與型腔損耗 5–12% 的張面；膠袋在擠出與封切以邊條形式損耗 2–6%；緞帶分條損耗 1–4%。這些是操作經驗區間，不是標準值——要向供應商問每張訂單的實際數字，因為它隨排版、幅寬與訂單寬度浮動。記帳單位也要統一：紙與織唛按 g/m²、膜按 µm 與 mm、緞帶按 mm 寬與 g/m、廢料按 kg 乾重。",
        "en": "Four streams dominate a trims factory. Weaving and cutting a woven label typically loses 4 to 10 percent of the greige width to selvage and edge trim; die-cutting a paper bag loses 5 to 12 percent of the sheet to margins and cavity; extruding and sealing a poly bag loses 2 to 6 percent as edge trim; slitting ribbon loses 1 to 4 percent. These are operating ranges, not standard values — ask for the actual figure per order, because it moves with nesting, web width and order width. Keep the units consistent too: paper and woven labels in g/m², film in µm and mm, ribbon by width in mm and mass in g/m, scrap in kg dry weight.",
        "fr": "Quatre flux dominent une usine d'accessoires. Le tissage et la coupe d'un label tissé perdent couramment 4 à 10 % de la laize en lisières et bords ; la découpe d'un sac papier perd 5 à 12 % de la feuille en marges et évidements ; l'extrusion et le soudage d'un sachet poly perdent 2 à 6 % en chutes de bord ; le refendage du ruban perd 1 à 4 %. Ce sont des plages d'exploitation, pas des valeurs normatives : demandez le chiffre réel par commande, car il varie avec l'imposition, la laize et la largeur commandée. Gardez aussi des unités cohérentes : papier et labels tissés en g/m², film en µm et mm, ruban en largeur mm et masse g/m, chutes en kg de matière sèche.",
        "es": "Cuatro flujos dominan una fábrica de complementos. Tejer y cortar una etiqueta tejida pierde habitualmente entre un 4 y un 10 % del ancho del tejido crudo en orillos y bordes; el troquelado de una bolsa de papel pierde entre un 5 y un 12 % de la hoja en márgenes y huecos; la extrusión y el sellado de una bolsa de polietileno pierden entre un 2 y un 6 % en recortes de borde; el corte de cinta pierde entre un 1 y un 4 %. Son rangos de operación, no valores normativos: pida la cifra real por pedido, porque varía con la imposición, el ancho de bobina y el ancho pedido. Mantenga también unidades coherentes: papel y etiquetas tejidas en g/m², film en µm y mm, cinta por ancho en mm y masa en g/m, recortes en kg de peso seco.",
        "ja": "副資材工場では四つの流れが支配的です。織ラベルの製織と裁断では、耳と端で生機の幅の 4〜10% を失うのが一般的です。紙袋の抜き加工は、余白と型でシートの 5〜12% を失います。ポリ袋の押出とシールは端材として 2〜6%、リボンのスリットは 1〜4% です。これらは操業上の目安であり規格値ではありません。面付け、原反幅、注文幅で変わるため、注文ごとの実数を尋ねてください。単位も統一します。紙と織ラベルは g/m²、フィルムは µm と mm、リボンは幅 mm と質量 g/m、端材は乾燥重量の kg です。",
        "ko": "부자재 공장은 네 가지 흐름이 지배합니다. 직조 라벨의 제직과 재단은 귀단과 단면으로 생지 폭의 4~10%를 잃는 것이 일반적입니다. 종이백 타발은 여백과 형으로 시트의 5~12%를 잃습니다. 비닐봉지 압출과 실링은 단면으로 2~6%, 리본 슬리팅은 1~4%입니다. 이는 운영상 범위이며 규격값이 아닙니다. 배열, 원단 폭, 주문 폭에 따라 달라지므로 주문별 실수를 물어보십시오. 단위도 통일합니다. 종이와 직조 라벨은 g/m², 필름은 µm와 mm, 리본은 폭 mm와 질량 g/m, 단면은 건조 중량 kg입니다.",
    }),
    ("h2", {
        "zh": "二、四條流，四種正確去向",
        "en": "2. Four streams, four correct destinations",
        "fr": "2. Quatre flux, quatre destinations correctes",
        "es": "2. Cuatro flujos, cuatro destinos correctos",
        "ja": "2. 四つの流れ、四つの正しい行き先",
        "ko": "2. 네 흐름, 네 가지 올바른 행선지",
    }),
    ("table", (
        [
            {"zh": "廢料", "en": "Stream", "fr": "Flux", "es": "Flujo", "ja": "端材", "ko": "단면"},
            {"zh": "分級或標準", "en": "Grade or standard", "fr": "Classe ou norme", "es": "Grado o norma", "ja": "等級・規格", "ko": "등급 또는 규격"},
            {"zh": "可行去向", "en": "Workable destination", "fr": "Destination possible", "es": "Destino viable", "ja": "可能な行き先", "ko": "가능한 행선지"},
            {"zh": "不要做", "en": "What not to do", "fr": "À ne pas faire", "es": "Qué no hacer", "ja": "やってはいけないこと", "ko": "하지 말 것"},
        ],
        [
            [
                {"zh": "紙邊與模切邊", "en": "Paper trim and die-cut margins", "fr": "Chutes de papier et marges de découpe",
                 "es": "Recortes de papel y márgenes de troquel", "ja": "紙の端材と抜き余白", "ko": "종이 단면과 타발 여백"},
                {"zh": "EN 643 分級", "en": "EN 643 grading", "fr": "Classement EN 643", "es": "Clasificación EN 643",
                 "ja": "EN 643 の等級", "ko": "EN 643 등급"},
                {"zh": "回漿再造，計為消費前再生纖維", "en": "Repulping, counted as pre-consumer recycled fibre",
                 "fr": "Repulpation, comptée comme fibre recyclée pré-consommation",
                 "es": "Repulpado, computado como fibra reciclada preconsumo",
                 "ja": "パルプ化して再生、消費前再生繊維として計上", "ko": "재펄프화, 소비 전 재생 섬유로 계산"},
                {"zh": "不要與 PE 淋膜紙、覆膜紙混裝", "en": "never mixed with PE-coated or laminated paper",
                 "fr": "jamais mélanger avec du papier pelliculé PE ou contrecollé",
                 "es": "no mezclar con papel estucado con PE o laminado",
                 "ja": "PE ラミネート紙や貼合紙と混ぜない", "ko": "PE 라미네이트지나 합지와 섞지 않음"},
            ],
            [
                {"zh": "織唛廢邊", "en": "Woven label selvage", "fr": "Lisières de labels tissés",
                 "es": "Orillos de etiquetas tejidas", "ja": "織ラベルの耳", "ko": "직조 라벨 귀단"},
                {"zh": "ISO 1833 纖維定量", "en": "ISO 1833 fibre analysis", "fr": "Analyse des fibres ISO 1833",
                 "es": "Análisis de fibras ISO 1833", "ja": "ISO 1833 の繊維混用率試験", "ko": "ISO 1833 섬유 정량"},
                {"zh": "按成分分開：聚酯可造粒、棉可回紡", "en": "Sorted by fibre: polyester to regranulation, cotton to re-spinning",
                 "fr": "Trié par fibre : polyester vers la régranulation, coton vers la refilature",
                 "es": "Separado por fibra: poliéster a regranulación, algodón a rehilado",
                 "ja": "繊維別に分ける。ポリエステルは再生ペレット、綿は再紡績", "ko": "섬유별 분리: 폴리에스터는 재생 펠릿, 면은 재방적"},
                {"zh": "成分不明的混紡不要當單一料賣", "en": "unidentified blends sold as a single grade",
                 "fr": "vendre un mélange non identifié comme une matière unique",
                 "es": "vender mezclas no identificadas como material único",
                 "ja": "組成不明の混紡を単一素材として売らない", "ko": "조성 불명 혼방을 단일 소재로 판매하지 않음"},
            ],
            [
                {"zh": "膠袋膜邊", "en": "Poly bag film trim", "fr": "Chutes de film de sachets",
                 "es": "Recortes de film de bolsas", "ja": "ポリ袋のフィルム端材", "ko": "비닐봉지 필름 단면"},
                {"zh": "廠內回用或造粒", "en": "In-house reuse or regranulation", "fr": "Réemploi interne ou régranulation",
                 "es": "Reutilización interna o regranulación", "ja": "社内再用または再生ペレット化", "ko": "사내 재사용 또는 재생 펠릿화"},
                {"zh": "潔淨 PE 邊料可在線回用", "en": "clean PE trim can go back into the line",
                 "fr": "les chutes PE propres peuvent retourner en ligne",
                 "es": "el recorte de PE limpio puede volver a la línea",
                 "ja": "清浄な PE 端材はラインに戻せる", "ko": "깨끗한 PE 단면은 라인에 재투입 가능"},
                {"zh": "印刷面、複合膜不要混入", "en": "printed or laminated film mixed in",
                 "fr": "mélanger du film imprimé ou complexé",
                 "es": "mezclar film impreso o laminado",
                 "ja": "印刷面や複合フィルムを混ぜない", "ko": "인쇄면이나 복합 필름을 섞지 않음"},
            ],
            [
                {"zh": "緞帶短頭", "en": "Ribbon offcuts", "fr": "Chutes de ruban", "es": "Despuntes de cinta",
                 "ja": "リボンの端切れ", "ko": "리본 자투리"},
                {"zh": "材質分選", "en": "Material sorting", "fr": "Tri par matière", "es": "Separación por material",
                 "ja": "材質選別", "ko": "소재 선별"},
                {"zh": "PET、尼龍可外售給再生造粒", "en": "PET and nylon can be sold to a regranulator",
                 "fr": "le PET et le nylon se vendent à un régranulateur",
                 "es": "el PET y el nailon pueden venderse a un regranulador",
                 "ja": "PET・ナイロンは再生ペレット工場へ売却", "ko": "PET, 나일론은 재생 펠릿 공장에 판매"},
                {"zh": "帶塗層、燙金的不要混", "en": "coated or foil-stamped ribbon mixed in",
                 "fr": "mélanger du ruban enduit ou marqué à chaud",
                 "es": "mezclar cinta con recubrimiento o estampado",
                 "ja": "コーティングや箔押しのリボンを混ぜない", "ko": "코팅이나 박 인쇄 리본을 섞지 않음"},
            ],
        ],
    )),
    ("h2", {
        "zh": "三、再生含量怎麼算才站得住",
        "en": "3. How a recycled-content claim holds up",
        "fr": "3. Comment une allégation de contenu recyclé tient",
        "es": "3. Cómo se sostiene una alegación de contenido reciclado",
        "ja": "3. 再生含有率の表示が通用する条件",
        "ko": "3. 재생 함량 표시가 통하는 조건",
    }),
    ("p", {
        "zh": "兩個定義決定一切。消費前料是生產過程的廢料、從未到消費者手上；消費後料是用過之後回收的料。ISO 14021 要求再生含量聲稱必須說明是哪一種，並對一個明確分母給百分比——是整個產品，還是只有紙。GRS 更嚴：認證產品至少含 20% 再生材料，且每批要有交易憑證（TC）能追溯到再生商。若聲稱建立在質量平衡上，就要在文件裡寫明，因為質量平衡的數字不能在同一句話裡當成物理含量來表述。",
        "en": "Two definitions decide everything. Pre-consumer material is manufacturing waste that never reached a consumer; post-consumer material is collected after use. ISO 14021 requires a recycled-content claim to say which of the two applies and to give the percentage against a defined basis — the whole product, or only the paper. GRS goes further: a certified product must contain at least 20 percent recycled material, and every batch needs a transaction certificate that traces back to the recycler. If the claim rests on mass balance, say so in the document, because a mass-balance figure cannot be presented as physical content in the same sentence.",
        "fr": "Deux définitions décident de tout. La matière pré-consommation est un déchet de production qui n'a jamais atteint un consommateur ; la matière post-consommation est collectée après usage. L'ISO 14021 exige qu'une allégation de contenu recyclé précise laquelle des deux s'applique et donne le pourcentage sur une base définie — le produit entier, ou seulement le papier. La GRS va plus loin : un produit certifié doit contenir au moins 20 % de matière recyclée, et chaque lot doit avoir un certificat de transaction remontant jusqu'au recycleur. Si l'allégation repose sur un bilan massique, il faut l'écrire, car un chiffre de bilan massique ne peut pas être présenté comme un contenu physique dans la même phrase.",
        "es": "Dos definiciones lo deciden todo. El material preconsumo es residuo de fabricación que nunca llegó a un consumidor; el posconsumo se recoge después del uso. ISO 14021 exige que una alegación de contenido reciclado diga cuál de los dos aplica y dé el porcentaje sobre una base definida: el producto entero o solo el papel. GRS va más lejos: un producto certificado debe contener al menos un 20 % de material reciclado y cada lote necesita un certificado de transacción que remonte hasta el reciclador. Si la alegación se apoya en balance de masas, hay que decirlo por escrito, porque una cifra de balance de masas no puede presentarse como contenido físico en la misma frase.",
        "ja": "二つの定義がすべてを決めます。消費前材料は製造過程の廃棄物で、消費者に届いていないもの。消費後材料は使用後に回収されたものです。ISO 14021 は、再生含有率の表示にどちらかを明記し、明確な分母に対する百分比を示すことを求めます。製品全体か、紙だけかです。GRS はさらに厳しく、認証製品は再生材料を 20% 以上含み、ロットごとに再生事業者まで遡れる取引証明書が必要です。マスバランスに基づく表示なら、そう明記してください。マスバランスの数値を同じ文で物理的な含有量として述べることはできません。",
        "ko": "두 가지 정의가 모든 것을 결정합니다. 소비 전 재생 원료는 제조 과정의 폐기물로 소비자에게 도달하지 않은 것이고, 소비 후 재생 원료는 사용 후 회수된 것입니다. ISO 14021은 재생 함량 표시에 둘 중 어느 것인지 밝히고 명확한 분모 대비 백분율을 제시하도록 요구합니다. 제품 전체인지, 종이만인지입니다. GRS는 더 엄격해 인증 제품은 재생 원료를 20% 이상 포함해야 하고, 로트마다 재생 업체까지 추적되는 거래 인증서가 필요합니다. 질량수지에 근거한 표시라면 문서에 명시하십시오. 질량수지 수치를 같은 문장에서 물리적 함량으로 말할 수는 없습니다.",
    }),
    ("h2", {
        "zh": "四、ESG 稽核會要的五份記錄",
        "en": "4. Five records an ESG auditor will ask for",
        "fr": "4. Cinq pièces qu'un auditeur ESG réclamera",
        "es": "4. Cinco registros que pedirá un auditor ESG",
        "ja": "4. ESG 監査が求める五つの記録",
        "ko": "4. ESG 감사가 요구하는 다섯 가지 기록",
    }),
    ("ul", [
        {"zh": "廢料台賬：按料別、重量、含水率與日期，含水率按 ISO 638 以乾重計——這是廢紙計價的基準。",
         "en": "A scrap register by stream, weight, moisture and date; moisture measured to ISO 638 on a dry-weight basis, which is how waste paper is priced.",
         "fr": "Un registre des chutes par flux, poids, humidité et date ; humidité mesurée selon ISO 638 sur base sèche, car c'est ainsi que le papier se paie.",
         "es": "Un registro de recortes por flujo, peso, humedad y fecha; humedad medida según ISO 638 sobre peso seco, que es como se paga el papel.",
         "ja": "端材台帳：流れ別・重量・含水率・日付。含水率は ISO 638 で乾燥基準で測ります。これが古紙の取引基準です。",
         "ko": "단면 대장: 흐름별, 중량, 함수율, 날짜. 함수율은 ISO 638에 따라 건조 중량 기준으로 측정하며, 이것이 폐지 거래 기준입니다."},
        {"zh": "轉移聯單與回收商資質：誰在什麼時候拉走多少公斤，有沒有處理資質。",
         "en": "Transfer notes and the recycler's permits: who took how many kilograms, when, and with what licence.",
         "fr": "Bordereaux de suivi et autorisations du repreneur : qui a enlevé combien de kilos, quand, et sous quel agrément.",
         "es": "Documentos de traslado y autorizaciones del gestor: quién retiró cuántos kilos, cuándo y con qué permiso.",
         "ja": "マニフェストと回収事業者の許可：誰がいつ何 kg を引き取ったか、処理許可の有無。",
         "ko": "이동 명세서와 재활용 업체 허가: 누가 언제 몇 kg을 반출했고 어떤 허가를 가졌는지."},
        {"zh": "再生料採購發票與批次號：買回來的那批再生料，與賣出去的廢料能不能對上。",
         "en": "Purchase invoices and batch numbers for the recyclate: does what you bought match what you sold as scrap?",
         "fr": "Factures d'achat et numéros de lot du recyclat : ce qui a été acheté correspond-il à ce qui a été vendu en chute ?",
         "es": "Facturas de compra y números de lote del reciclado: ¿lo comprado cuadra con lo vendido como recorte?",
         "ja": "再生原料の購入請求書とロット番号：買った再生原料と売った端材が対応するか。",
         "ko": "재생 원료 구매 인보이스와 로트 번호: 구매한 재생 원료와 판매한 단면이 맞아떨어지는가."},
        {"zh": "GRS 交易憑證或第三方驗證報告：不是一張標誌圖，而是帶編號、帶有效期的文件。",
         "en": "The GRS transaction certificate or third-party verification report: a numbered, dated document, not a logo file.",
         "fr": "Le certificat de transaction GRS ou le rapport de vérification tiers : un document numéroté et daté, pas un fichier de logo.",
         "es": "El certificado de transacción GRS o el informe de verificación externa: un documento numerado y fechado, no un archivo de logotipo.",
         "ja": "GRS 取引証明書または第三者検証報告書：番号と有効期限のある文書で、ロゴ画像ではありません。",
         "ko": "GRS 거래 인증서 또는 제3자 검증 성적서: 번호와 유효기간이 있는 문서이며 로고 이미지가 아닙니다."},
        {"zh": "追溯鏈：客戶訂單號 → 生產批次 → 用掉的再生料批次，三段要能連起來。",
         "en": "The traceability chain: customer order, production batch, recyclate batch — the three links must connect.",
         "fr": "La chaîne de traçabilité : commande client, lot de production, lot de recyclat — les trois maillons doivent se relier.",
         "es": "La cadena de trazabilidad: pedido del cliente, lote de producción, lote de reciclado; los tres eslabones deben unirse.",
         "ja": "トレーサビリティ：客先注文番号 → 生産ロット → 使用した再生原料ロット。三つがつながること。",
         "ko": "추적 체계: 고객 주문번호 → 생산 로트 → 사용한 재생 원료 로트. 세 고리가 연결되어야 합니다."},
    ]),
    ("h2", {
        "zh": "五、客戶為什麼現在就問：三條法規在後面推",
        "en": "5. Why buyers ask now: three rules pushing from behind",
        "fr": "5. Pourquoi les acheteurs demandent maintenant : trois règles en arrière-plan",
        "es": "5. Por qué preguntan ahora: tres normas empujando por detrás",
        "ja": "5. なぜ今バイヤーが聞くのか：背後の三つの規制",
        "ko": "5. 바이어가 지금 묻는 이유: 뒤에서 미는 세 가지 규제",
    }),
    ("p", {
        "zh": "PPWR 條例 (EU) 2025/40 第 7 條自 2030 年起為塑料包裝設分階段再生含量下限。經指令 (EU) 2018/851 修訂的廢棄物框架指令，自 2025 年 1 月 1 日起要求成員國單獨收集紡織品——這讓纖維身分成為分選問題，而不是行銷問題。西班牙以 Ley 7/2022 與 Real Decreto 1055/2022 加上生產者登記與包裝標識；法國另有 AGEC 法（n° 2020-105）與 2022-748 號法令規定的消費者環境資訊；日本走資源有效利用促進法，並以家庭用品品質表示法要求標上混用率與投入廢料桶的成分一致；韓國以資源節約與再生促進法搭配表示廣告法；中國以固廢法框定生產者責任，GB/T 24021 管自我環境聲明。",
        "en": "PPWR, Regulation (EU) 2025/40, sets phased recycled-content floors for plastic packaging from 2030 under Article 7. The Waste Framework Directive, as amended by Directive (EU) 2018/851, has required separate textile collection in member states since 1 January 2025, which turns fibre identity into a sorting problem rather than a marketing one. Spain adds producer registration and packaging marking under Ley 7/2022 and Real Decreto 1055/2022; France adds consumer environmental information under loi AGEC n° 2020-105 and décret n° 2022-748. Japan works through its resource-efficiency act, and the Household Goods Quality Labelling Act requires the blend ratio on the label to match what goes into the scrap bin. Korea pairs its resource recycling act with the labelling and advertising act; China frames producer responsibility in the Solid Waste Law and governs self-declared recycled content under GB/T 24021.",
        "fr": "Le PPWR, règlement (UE) 2025/40, fixe à son article 7 des seuils progressifs de contenu recyclé pour les emballages plastiques à partir de 2030. La directive-cadre sur les déchets, modifiée par la directive (UE) 2018/851, impose depuis le 1er janvier 2025 la collecte séparée des textiles aux États membres, ce qui transforme l'identité des fibres en problème de tri plutôt qu'en argument marketing. L'Espagne ajoute l'enregistrement des producteurs et le marquage des emballages via la Ley 7/2022 et le Real Decreto 1055/2022 ; la France ajoute l'information environnementale du consommateur par la loi AGEC n° 2020-105 et le décret n° 2022-748. Le Japon passe par sa loi sur l'utilisation efficace des ressources, et la loi sur l'étiquetage de la qualité des biens de consommation exige que le taux de mélange indiqué corresponde à ce qui part au bac. La Corée associe sa loi sur le recyclage à la loi sur l'étiquetage et la publicité ; la Chine encadre la responsabilité du producteur par sa loi sur les déchets solides et l'auto-déclaration par GB/T 24021.",
        "es": "El PPWR, Reglamento (UE) 2025/40, fija en su artículo 7 umbrales progresivos de contenido reciclado para envases plásticos desde 2030. La directiva marco de residuos, modificada por la Directiva (UE) 2018/851, exige desde el 1 de enero de 2025 la recogida separada de textiles en los Estados miembros, lo que convierte la identidad de la fibra en un problema de clasificación y no de marketing. España añade registro de productores y marcado de envases con la Ley 7/2022 y el Real Decreto 1055/2022; Francia añade información ambiental al consumidor con la Ley AGEC n° 2020-105 y el decreto n° 2022-748. Japón actúa mediante su ley de uso eficiente de recursos, y la ley de etiquetado de calidad de bienes de consumo exige que la proporción de mezcla del etiquetado coincida con lo que entra al contenedor. Corea combina su ley de reciclaje con la ley de etiquetado y publicidad; China encuadra la responsabilidad del productor en la ley de residuos sólidos y la autodeclaración en GB/T 24021.",
        "ja": "PPWR こと規則 (EU) 2025/40 は第 7 条で、2030 年以降のプラスチック包装に段階的な再生含有率の下限を定めています。指令 (EU) 2018/851 で改正された廃棄物枠組み指令は、2025 年 1 月 1 日以降、加盟国に繊維の分別回収を求めます。これにより繊維の正体は、マーケティングではなく選別の問題になりました。スペインは Ley 7/2022 と Real Decreto 1055/2022 で生産者登録と包装表示を追加し、フランスは AGEC 法（n° 2020-105）とデクレ n° 2022-748 で消費者への環境情報を追加します。日本は資源有効利用促進法を用い、家庭用品品質表示法により、表示上の混用率が実際に端材箱に入る組成と一致することを求めます。韓国は資源節約・再生促進法と表示広告法を組み合わせ、中国は固形廃棄物法で生産者責任を定め、GB/T 24021 で自己環境宣言を規律します。",
        "ko": "PPWR, 즉 (EU) 2025/40은 제7조에서 2030년부터 플라스틱 포장에 단계적 재생 함량 하한을 정합니다. 지침 (EU) 2018/851로 개정된 폐기물 기본지침은 2025년 1월 1일부터 회원국에 섬유 분리수거를 요구하며, 이로써 섬유 정체성은 마케팅이 아니라 선별 문제가 되었습니다. 스페인은 Ley 7/2022와 Real Decreto 1055/2022로 생산자 등록과 포장 표시를 더하고, 프랑스는 AGEC법(n° 2020-105)과 데크레 n° 2022-748로 소비자 환경 정보를 더합니다. 일본은 자원 유효 이용 촉진법을 쓰고, 가정용품품질표시법으로 표시된 혼용률이 실제 단면통에 들어가는 조성과 일치하도록 요구합니다. 한국은 자원 절약·재생 촉진법과 표시광고법을 함께 적용하고, 중국은 고형폐기물법으로 생산자 책임을 정하며 GB/T 24021로 자기 환경선언을 규율합니다.",
    }),
    ("h2", {
        "zh": "六、成本由什麼決定（不報價）",
        "en": "6. What drives the cost (no price list)",
        "fr": "6. Ce qui détermine le coût (sans prix)",
        "es": "6. Qué determina el coste (sin precios)",
        "ja": "6. コストを決める要因（価格は示しません）",
        "ko": "6. 원가를 결정하는 요인(가격은 제시하지 않음)",
    }),
    ("p", {
        "zh": "這裡沒有單一價格。四個變量決定：分選純度（混雜膜的價格只有潔淨 PE 的一小部分）、含水率（廢紙按乾重計價，濕包就少收）、運輸半徑（廢料每噸價值低，運距主導成本）、再生聚合物行情（按季波動）。唯一值得先要的數字是每張訂單的邊角料率，其餘都從它推出來。對品牌而言，真正的收益也不在賣廢料的收入，而在兩處：再生料帶來的差異化報價空間，以及客戶 ESG 稽核時不用臨時補文件。",
        "en": "None of this has a single price. Four variables decide it: sorting purity, because mixed film is worth a fraction of clean PE; moisture, because waste paper is bought on dry weight and a wet bale earns less; transport radius, because scrap has low value per tonne so distance dominates; and the recycled polymer market, which moves quarter to quarter. The one number worth asking for first is the scrap rate per order; everything else follows. For a brand, the real return is not the income from selling scrap but two things: pricing headroom from recycled content, and not having to assemble documents at the last minute during an ESG audit.",
        "fr": "Rien de tout cela n'a de prix unique. Quatre variables décident : la pureté du tri, car un film mélangé ne vaut qu'une fraction du PE propre ; l'humidité, car le papier se paie sur matière sèche et une balle humide rapporte moins ; le rayon de transport, car une chute vaut peu à la tonne et la distance domine ; et le marché des polymères recyclés, qui bouge d'un trimestre à l'autre. Le seul chiffre à demander d'abord est le taux de chutes par commande ; le reste en découle. Pour une marque, le vrai retour n'est pas le revenu de la vente des chutes mais deux choses : une marge de manœuvre tarifaire liée au contenu recyclé, et l'absence de documents à monter en urgence lors d'un audit ESG.",
        "es": "Nada de esto tiene un precio único. Cuatro variables lo deciden: la pureza de la separación, porque el film mezclado vale una fracción del PE limpio; la humedad, porque el papel se compra sobre peso seco y una bala húmeda rinde menos; el radio de transporte, porque el recorte vale poco por tonelada y la distancia manda; y el mercado de polímeros reciclados, que se mueve cada trimestre. La única cifra que conviene pedir primero es la tasa de recortes por pedido; el resto se deduce. Para una marca, el retorno real no es el ingreso por vender recortes sino dos cosas: margen de precio por el contenido reciclado y no tener que reunir documentos a última hora en una auditoría ESG.",
        "ja": "ここに単一の価格はありません。決めるのは四つの変数です。選別純度（混ざったフィルムは清浄な PE の数分の一の価値）、含水率（古紙は乾燥重量で取引され、濡れたベールは安くなる）、輸送半径（端材はトン当たりの価値が低く距離が支配する）、そして再生ポリマー市況（四半期ごとに動く）。まず尋ねる価値がある数字は注文ごとの端材率で、他はそこから導けます。ブランドにとって本当の見返りは端材の売却収入ではなく二つです。再生含有による価格余地と、ESG 監査の直前に書類をかき集めずに済むことです。",
        "ko": "여기에는 단일 가격이 없습니다. 네 변수가 결정합니다. 선별 순도(혼합 필름은 깨끗한 PE의 몇 분의 일 가치), 함수율(폐지는 건조 중량으로 거래되어 젖은 베일은 값이 낮음), 운송 반경(단면은 톤당 가치가 낮아 거리가 지배), 그리고 재생 폴리머 시세(분기별 변동)입니다. 먼저 물어볼 가치가 있는 숫자는 주문별 단면률이며 나머지는 거기서 나옵니다. 브랜드에게 실제 이익은 단면 판매 수입이 아니라 두 가지입니다. 재생 함량이 주는 가격 여지와, ESG 감사 직전에 서류를 급히 모으지 않아도 되는 것입니다.",
    }),
    ("h2", {
        "zh": "七、寫進 RFQ 的五個問題",
        "en": "7. Five questions to put in the RFQ",
        "fr": "7. Cinq questions à inscrire dans l'appel d'offres",
        "es": "7. Cinco preguntas para incluir en la solicitud",
        "ja": "7. RFQ に入れる五つの質問",
        "ko": "7. RFQ에 넣을 다섯 가지 질문",
    }),
    ("ul", [
        {"zh": "每張訂單的邊角料率是多少？按哪個重量基準算？",
         "en": "What is the scrap rate per order, and on which weight basis is it calculated?",
         "fr": "Quel est le taux de chutes par commande, et sur quelle base de poids est-il calculé ?",
         "es": "¿Cuál es la tasa de recortes por pedido y sobre qué base de peso se calcula?",
         "ja": "注文ごとの端材率はいくらか。どの重量基準で算定しているか。",
         "ko": "주문별 단면률은 얼마이며 어떤 중량 기준으로 계산하는가?"},
        {"zh": "四條流是否分開存放與記錄？混裝一次就報廢一整批。",
         "en": "Are the four streams stored and recorded separately? One mixed bale downgrades the whole lot.",
         "fr": "Les quatre flux sont-ils stockés et enregistrés séparément ? Une balle mélangée dégrade tout le lot.",
         "es": "¿Se almacenan y registran por separado los cuatro flujos? Una bala mezclada degrada todo el lote.",
         "ja": "四つの流れを別々に保管・記録しているか。一度混ぜるとロット全体の等級が下がります。",
         "ko": "네 흐름을 분리 보관·기록하는가? 한 번 섞으면 로트 전체 등급이 떨어집니다."},
        {"zh": "再生料是否有 GRS 交易憑證或第三方驗證報告？編號與有效期是多少？",
         "en": "Does the recyclate carry a GRS transaction certificate or third-party verification? What are the number and expiry?",
         "fr": "Le recyclat a-t-il un certificat de transaction GRS ou une vérification tierce ? Numéro et validité ?",
         "es": "¿El reciclado tiene certificado de transacción GRS o verificación externa? ¿Número y vigencia?",
         "ja": "再生原料に GRS 取引証明書または第三者検証はあるか。番号と有効期限は。",
         "ko": "재생 원료에 GRS 거래 인증서나 제3자 검증이 있는가? 번호와 유효기간은?"},
        {"zh": "再生含量聲明是按消費前還是消費後計？分母是整個產品還是單一材料？",
         "en": "Is the recycled-content claim pre-consumer or post-consumer, and is the denominator the whole product or one material?",
         "fr": "L'allégation de contenu recyclé est-elle pré ou post-consommation, et le dénominateur est-il le produit entier ou un seul matériau ?",
         "es": "¿La alegación de contenido reciclado es preconsumo o posconsumo, y el denominador es el producto entero o un solo material?",
         "ja": "再生含有率の表示は消費前か消費後か。分母は製品全体か単一素材か。",
         "ko": "재생 함량 표시는 소비 전인지 소비 후인지, 분모는 제품 전체인지 단일 소재인지?"},
        {"zh": "換回收商或換再生料來源會不會提前通知？能否提供轉移聯單？",
         "en": "Will a change of recycler or recyclate source be notified in advance, and can transfer notes be provided?",
         "fr": "Un changement de repreneur ou de source de recyclat sera-t-il notifié d'avance, et les bordereaux peuvent-ils être fournis ?",
         "es": "¿Se avisará con antelación un cambio de gestor o de fuente de reciclado, y pueden facilitarse los documentos de traslado?",
         "ja": "回収事業者や再生原料の供給元を変える場合、事前通知はあるか。マニフェストは提供できるか。",
         "ko": "재활용 업체나 재생 원료 공급원을 바꿀 때 사전 통보가 있는가? 이동 명세서를 제공할 수 있는가?"},
    ]),
    ("callout", {
        "zh": "客戶問「你們的廢料怎麼處理」時，最好的回答不是形容詞，而是三個數字：邊角料率、分選純度、再生料的交易憑證編號。有這三個，永續問題就變成了成本問題——而成本是可以談的。",
        "en": "When a buyer asks what happens to your scrap, the best answer is not an adjective but three numbers: the scrap rate, the sorting purity and the transaction certificate number of the recyclate. With those three, a sustainability question becomes a costing question — and costing can be negotiated.",
        "fr": "Quand un acheteur demande ce que deviennent vos chutes, la meilleure réponse n'est pas un adjectif mais trois chiffres : le taux de chutes, la pureté du tri et le numéro de certificat de transaction du recyclat. Avec ces trois, la question environnementale devient une question de coût — et un coût se négocie.",
        "es": "Cuando un comprador pregunta qué pasa con sus recortes, la mejor respuesta no es un adjetivo sino tres cifras: la tasa de recortes, la pureza de la separación y el número de certificado de transacción del reciclado. Con esas tres, la pregunta ambiental se vuelve una pregunta de coste, y un coste se negocia.",
        "ja": "「端材はどう処理しているのか」と聞かれたとき、最良の答えは形容詞ではなく三つの数字です。端材率、選別純度、再生原料の取引証明書番号。この三つがあれば、環境の問いはコストの問いになり、コストは交渉できます。",
        "ko": "'단면을 어떻게 처리하느냐'는 질문에 가장 좋은 답은 형용사가 아니라 세 숫자입니다. 단면률, 선별 순도, 재생 원료의 거래 인증서 번호. 이 세 가지가 있으면 환경 질문이 원가 질문이 되고, 원가는 협상할 수 있습니다.",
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
        {"zh": "<a href='recycled-content-claims-trims-grs-rcs.html'>再生含量聲稱：GRS 與 RCS 怎麼用</a>",
         "en": "<a href='recycled-content-claims-trims-grs-rcs.html'>Recycled content claims: how GRS and RCS work</a>",
         "fr": "<a href='recycled-content-claims-trims-grs-rcs.html'>Allégations de contenu recyclé : GRS et RCS</a>",
         "es": "<a href='recycled-content-claims-trims-grs-rcs.html'>Alegaciones de contenido reciclado: GRS y RCS</a>",
         "ja": "<a href='recycled-content-claims-trims-grs-rcs.html'>再生含有率の表示：GRS と RCS の使い方</a>",
         "ko": "<a href='recycled-content-claims-trims-grs-rcs.html'>재생 함량 표시: GRS와 RCS 활용</a>"},
        {"zh": "<a href='mono-material-poly-bag-recyclability-design.html'>單一材質膠袋：可回收設計怎麼做</a>",
         "en": "<a href='mono-material-poly-bag-recyclability-design.html'>Mono-material poly bags: designing for recyclability</a>",
         "fr": "<a href='mono-material-poly-bag-recyclability-design.html'>Sachets monomatériau : concevoir pour le recyclage</a>",
         "es": "<a href='mono-material-poly-bag-recyclability-design.html'>Bolsas monomaterial: diseñar para reciclar</a>",
         "ja": "<a href='mono-material-poly-bag-recyclability-design.html'>単一素材ポリ袋：リサイクル可能な設計</a>",
         "ko": "<a href='mono-material-poly-bag-recyclability-design.html'>단일 소재 비닐봉지: 재활용 설계</a>"},
        {"zh": "<a href='apparel-packaging-recyclability-guide.html'>服裝包裝的可回收性：從分選端倒推</a>",
         "en": "<a href='apparel-packaging-recyclability-guide.html'>Apparel packaging recyclability, read from the sorting line</a>",
         "fr": "<a href='apparel-packaging-recyclability-guide.html'>Recyclabilité des emballages, vue depuis le centre de tri</a>",
         "es": "<a href='apparel-packaging-recyclability-guide.html'>Reciclabilidad de envases, vista desde la planta de selección</a>",
         "ja": "<a href='apparel-packaging-recyclability-guide.html'>衣料包装の再資源化性を選別工程から考える</a>",
         "ko": "<a href='apparel-packaging-recyclability-guide.html'>의류 포장 재활용성, 선별 공정에서 보기</a>"},
        {"zh": "<a href='trim-scrap-destruction-certificate-guide.html'>輔料餘料銷毀證明：品牌要的那份文件</a>",
         "en": "<a href='trim-scrap-destruction-certificate-guide.html'>Scrap destruction certificates: the document brands ask for</a>",
         "fr": "<a href='trim-scrap-destruction-certificate-guide.html'>Certificats de destruction des chutes</a>",
         "es": "<a href='trim-scrap-destruction-certificate-guide.html'>Certificados de destrucción de recortes</a>",
         "ja": "<a href='trim-scrap-destruction-certificate-guide.html'>端材の破棄証明書：ブランドが求める書類</a>",
         "ko": "<a href='trim-scrap-destruction-certificate-guide.html'>단면 폐기 증명서: 브랜드가 요구하는 서류</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把您的料別組合與年用量發給我們，我們回一份廢料去向方案：哪條流能回用、哪條要外售、聲明該怎麼寫才站得住。",
            "en": "Send your material mix and annual volume, and we return a scrap-routing plan: which stream can be reused, which must be sold, and how the claim should be worded to hold.",
            "fr": "Envoyez votre mix de matières et vos volumes annuels : nous renvoyons un plan d'orientation des chutes — quel flux réutiliser, lequel vendre, et comment formuler l'allégation pour qu'elle tienne.",
            "es": "Envíe su mezcla de materiales y el volumen anual: devolvemos un plan de destino de recortes, qué flujo reutilizar, cuál vender y cómo redactar la alegación para que se sostenga.",
            "ja": "素材の組み合わせと年間使用量をお送りください。どの流れを再用し、どれを売却し、表示をどう書けば通用するかの端材処理案を返します。",
            "ko": "소재 조합과 연간 사용량을 보내주시면 어떤 흐름을 재사용하고 어떤 것을 판매하며 표시를 어떻게 써야 통하는지 단면 처리안을 회신합니다.",
        },
        "btn": {"zh": "索取廢料去向方案", "en": "Request a scrap routing plan", "fr": "Demander un plan de valorisation",
                "es": "Pedir un plan de valorización", "ja": "端材処理案を依頼", "ko": "단면 처리안 요청"},
    }),
]

for body, slug, T, D, CAT, H1 in [
    (BODY1, "heat-transfer-label-eco-footprint", T1, D1, CAT1, H1_1),
    (BODY2, "trim-scrap-closed-loop-recycling", T2, D2, CAT2, H1_2),
]:
    html = render(body)
    html = '  <section class="article-body">\n    <div class="container">\n\n' + html + "\n\n    </div>\n  </section>"
    build_page(slug, T, D, CAT, H1, M, html, "blog/%s.html" % slug)
    print("  EN desc len:", len(D["en"]), "| FR:", len(D["fr"]), "| ES:", len(D["es"]))
