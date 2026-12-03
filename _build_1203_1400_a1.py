# -*- coding: utf-8 -*-
"""2026-12-03 14:00 每日 FAQ（环保×辅料）第一篇
主题池：1) 环保材料与工艺
100% 再生纸袋的强度账：纤维变短后克重与提手怎么补（再生纸袋 + 材料与工艺）
slug = recycled-paper-bag-strength-basis-weight
英文主稿 → zh/fr/es/ja/ko 从英文翻译。de/pt 已下线，不生成。
"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
TEMPLATE = "blog/cbam-metal-trims-carbon-data.html"
OLD_TITLE_ZH = "CBAM 與金屬輔料：鋼製鈕扣、鉚釘與氣眼的碳數據怎麼給"
OLD_SLUG = "cbam-metal-trims-carbon-data"

M = {
    "zh": "泰閣包裝 · 更新於 2026年12月3日",
    "en": "By TAGE Packaging · Updated December 3, 2026",
    "fr": "Par TAGE Packaging · Mis à jour le 3 décembre 2026",
    "es": "Por TAGE Packaging · Actualizado el 3 de diciembre de 2026",
    "ja": "泰閣包装 · 2026年12月3日更新",
    "ko": "TAGE 패키징 · 2026년 12월 3일 업데이트",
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


T1 = {
    "zh": "100% 再生紙袋：纖維變短後，克重與提手要補多少｜TAGE",
    "en": "Sustainable Custom Paper Bags: 100% Recycled Fibre and Strength | TAGE",
    "fr": "Sacs papier 100 % recyclé : fibre courte, grammage et poignées | TAGE",
    "es": "Bolsas de papel 100 % reciclado: fibra corta, gramaje y asas | TAGE",
    "ja": "100%再生紙の紙袋：短くなった繊維を坪量と手提げで補う｜TAGE",
    "ko": "100% 재생 종이 쇼핑백: 짧아진 섬유를 평량과 손잡이로 보정하기 | TAGE",
}
D1 = {
    "zh": "再生纖維更短、抗張更低：100% 再生紙袋該加多少克重、提手怎麼補強、印前要哪三項測試，以及各市場的聲稱與標示口徑。",
    "en": "A 100% recycled paper bag loses strength as fibres shorten. How much g/m² to add, how to reinforce the handle, and which tests to run before printing.",
    "fr": "Une poche 100 % recyclée perd de la résistance quand la fibre raccourcit : grammage à ajouter, poignée à renforcer et essais avant impression.",
    "es": "Una bolsa 100 % reciclada pierde resistencia al acortarse la fibra: cuánto gramaje añadir, cómo reforzar el asa y qué ensayar antes de imprimir.",
    "ja": "100%再生紙は繊維が短く強度が落ちます。坪量をどれだけ足すか、手提げをどう補強するか、印刷前に行う試験と各市場の表示を整理します。",
    "ko": "100% 재생 종이는 섬유가 짧아 강도가 떨어집니다. 평량을 얼마나 더할지, 손잡이를 어떻게 보강할지, 인쇄 전 시험과 시장별 표시를 정리합니다.",
}
CAT1 = {
    "zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux durables",
    "es": "Materiales sostenibles", "ja": "環境配慮素材と加工", "ko": "친환경 소재와 공정",
}
H1_1 = {
    "zh": "100% 再生紙袋的強度帳：纖維、克重與提手",
    "en": "The Strength Ledger of a 100% Recycled Paper Bag: Fibre, Basis Weight and Handle",
    "fr": "Le compte de résistance d'une poche 100 % recyclée : fibre, grammage, poignée",
    "es": "La cuenta de resistencia de una bolsa 100 % reciclada: fibra, gramaje y asa",
    "ja": "100%再生紙袋の強度設計：繊維・坪量・手提げ",
    "ko": "100% 재생 종이 쇼핑백의 강도 설계: 섬유·평량·손잡이",
}

BODY1 = [
    ("p", {
        "zh": "你要 100% 再生紙袋，紙廠回 140 g/m²，而不是上一季用的 120 g/m²，採購立刻問：同樣一隻袋子，為什麼再生版更貴。答案在纖維長度。再生漿至少被切碎、乾燥過一次，纖維更短更硬，同樣一克紙能承擔的拉力更小。這不代表再生料是將就，而是規格要重寫：克重要補、提手要改、印前要多做一項撕裂測試。這篇把三件事拆開講，並給出各市場會問的標示與聲稱口徑。",
        "en": "You ask for a 100% recycled paper bag, the mill quotes 140 g/m² instead of the 120 g/m² you ran last season, and purchasing asks why the recycled version costs more for the same bag. The answer is fibre length. Recycled pulp has been cut and dried at least once, so its fibres are shorter and stiffer, and each gram of paper carries less pull. That does not make recycled stock a compromise; it makes the specification different. Basis weight has to go up, the handle has to change, and a tear test belongs in the pre-print checklist. Here is how the three fit together, plus what each market will ask you to print.",
        "fr": "Vous demandez une poche 100 % recyclée, le moulin répond 140 g/m² au lieu des 120 g/m² de la saison passée, et les achats demandent pourquoi la version recyclée coûte plus cher à poche identique. La réponse tient à la longueur de fibre. La pâte recyclée a déjà été coupée et séchée au moins une fois : les fibres sont plus courtes et plus raides, et chaque gramme de papier reprend moins de traction. Ce n'est pas un compromis, c'est une spécification différente : il faut monter le grammage, revoir la poignée et glisser un essai de déchirure dans la liste avant impression. Voici comment les trois s'articulent, avec ce que chaque marché exigera d'imprimer.",
        "es": "Pides una bolsa 100 % reciclada, el molino responde 140 g/m² en lugar de los 120 g/m² de la temporada pasada, y compras pregunta por qué la versión reciclada cuesta más con la misma bolsa. La respuesta es la longitud de fibra. La pasta reciclada ya se cortó y secó al menos una vez, así que las fibras son más cortas y rígidas y cada gramo de papel aguanta menos tracción. No es un compromiso: es otra especificación. Hay que subir el gramaje, cambiar el asa y meter un ensayo de desgarro en la lista previa a imprimir. Así encajan las tres cosas, con lo que cada mercado pedirá imprimir.",
        "ja": "100%再生の紙袋を頼むと、前季の 120 g/m² ではなく 140 g/m² で見積もられ、同じ袋なのに再生版が高い理由を問われます。答えは繊維長です。再生パルプは少なくとも一度は裁断と乾燥を経ているため、繊維が短く剛くなり、1 グラムあたりの引張りに耐える力が落ちます。再生材が妥協というわけではなく、仕様が変わるということです。坪量を上げ、手提げを見直し、印刷前の確認表に引裂試験を加える。この三つをどう組み合わせるか、市場ごとの表示要求と合わせて整理します。",
        "ko": "100% 재생 종이 쇼핑백을 요청했더니 지난 시즌 120 g/m² 대신 140 g/m² 로 견적이 오고, 같은 봉투인데 왜 재생 버전이 더 비싼지 묻습니다. 답은 섬유 길이입니다. 재생 펄프는 최소 한 번 절단과 건조를 거쳐 섬유가 짧고 뻣뻣해져 1그램당 견디는 인장력이 줄어듭니다. 재생 소재가 타협이라는 뜻이 아니라 사양이 달라진다는 뜻입니다. 평량을 올리고, 손잡이를 바꾸고, 인쇄 전 점검표에 인열 시험을 넣어야 합니다. 이 세 가지를 어떻게 맞물리는지, 시장별 표시 요구와 함께 정리합니다.",
    }),
    ("h2", {
        "zh": "一、再生的纖維為什麼要換一套規格",
        "en": "1. Why recycled fibre needs a different specification",
        "fr": "1. Pourquoi la fibre recyclée appelle une autre spécification",
        "es": "1. Por qué la fibra reciclada exige otra especificación",
        "ja": "1. 再生繊維に別の仕様が必要な理由",
        "ko": "1. 재생 섬유에 다른 사양이 필요한 이유",
    }),
    ("p", {
        "zh": "每回收一次，纖維就被切短一次，纖維壁也會塌陷變硬，紙廠把這個過程叫角質化。短而硬的纖維照樣能結合，但排成更緻密的紙頁，伸長率更低——也就是拉到斷裂前幾乎沒有預警。在紙袋上，這件事表現為袋面摸起來很挺，卻在提手貼片或折線處突然齊口裂開，而不是先被拉長。解法不是拒用再生漿，而是照你實際拿到的紙頁寫規格：克重略高、提手能把力分散、撕裂測試要涵蓋折線。以我們的生產經驗，同一等級、同一克重下，再生含量從三成走到 100%，抗張強度大約低 10% 到 20%；差距取決於紙廠與混入長纖維原生漿的比例，所以這個數字是起點，不是定律，要用實測確認。",
        "en": "Each recycling loop shortens the cellulose fibre and stiffens its wall, a change mills call hornification. Short, stiff fibres still bond, but they pack into a denser sheet with less elongation, so the paper reaches breaking point with almost no warning. In a carrier bag that shows up as a panel that feels firm and then splits cleanly at a handle patch or a crease instead of stretching first. The answer is not to reject recycled pulp but to write the specification for the sheet you actually receive: slightly higher basis weight, a handle that spreads load, and a tear test that covers the folds. In our production experience the same grade at the same g/m² runs roughly 10 to 20 percent lower in tensile strength as recycled content moves from 30 percent to 100; the spread depends on the mill and on how much long-fibre virgin pulp is blended in, so treat it as a starting point to be measured rather than a rule.",
        "fr": "Chaque boucle de recyclage raccourcit la fibre de cellulose et raidit sa paroi, ce que les papetiers appellent la hornification. Des fibres courtes et raides se lient encore, mais forment une feuille plus dense et moins allongée : le papier casse presque sans prévenir. Sur une poche, cela se traduit par un panneau qui paraît rigide puis se fend net au niveau du renfort de poignée ou d'un pli, au lieu de s'allonger. La réponse n'est pas de refuser la pâte recyclée mais d'écrire la spécification pour la feuille réellement reçue : grammage un peu plus élevé, poignée qui répartit la charge, essai de déchirure couvrant les plis. Dans notre expérience de production, à grade et grammage identiques, la résistance à la traction baisse d'environ 10 à 20 % quand le contenu recyclé passe de 30 à 100 % ; l'écart dépend du moulin et de la part de fibre vierge longue, donc c'est un point de départ à mesurer, pas une règle.",
        "es": "Cada ciclo de reciclaje acorta la fibra de celulosa y endurece su pared, un cambio que los fabricantes llaman hornificación. Las fibras cortas y rígidas aún se unen, pero forman una hoja más densa y con menos alargamiento: el papel rompe casi sin avisar. En una bolsa eso se ve como un panel que parece firme y luego se rasga de golpe en el refuerzo del asa o en un pliegue, en vez de estirarse. La respuesta no es rechazar la pasta reciclada sino escribir la especificación para la hoja que se recibe: gramaje algo mayor, un asa que reparta la carga y un ensayo de desgarro que cubra los pliegues. En nuestra experiencia de producción, a igual grado y gramaje, la resistencia a la tracción baja del orden del 10 al 20 % cuando el contenido reciclado pasa del 30 al 100 %; el margen depende del molino y de cuánta fibra virgen larga se mezcle, así que es un punto de partida a medir, no una regla.",
        "ja": "再生を重ねるたびにセルロース繊維は短くなり、繊維壁が固くなる（製紙業で角質化と呼ばれます）。短く硬い繊維も結合しますが、より緻密で伸びの小さい紙になり、破断の直前まで予兆が出ません。紙袋では、しっかり見える面が手提げの補強部や折り目で突然まっすぐ裂ける形で現れます。再生パルプを避けるのではなく、実際に届く紙に合わせて仕様を書くのが答えです。坪量を少し上げ、荷重を分散する手提げにし、折り目を含む引裂試験を入れます。当社の生産経験では、同グレード・同坪量で再生率を 30% から 100% にすると引張強度はおよそ 10〜20% 低下します。差は工場と長繊維バージンパルプの配合で変わるため、これは測定すべき出発点であって定律ではありません。",
        "ko": "재활용을 거듭할수록 셀룰로스 섬유는 짧아지고 섬유벽은 단단해집니다(제지업계에서 각질화라 부릅니다). 짧고 뻣뻣한 섬유도 결합하지만 더 치밀하고 연신이 작은 종이가 되어 파단 직전까지 예고가 없습니다. 쇼핑백에서는 단단해 보이던 면이 손잡이 보강부나 접힌 선에서 갑자기 곧게 찢어지는 형태로 나타납니다. 재생 펄프를 배제하는 것이 아니라 실제로 받는 종이에 맞춰 사양을 쓰는 것이 답입니다. 평량을 조금 올리고, 하중을 분산하는 손잡이를 쓰고, 접힌 선을 포함한 인열 시험을 넣습니다. 당사 생산 경험상 같은 등급·같은 평량에서 재생 함량을 30%에서 100%로 올리면 인장강도는 대략 10~20% 낮아집니다. 차이는 제지공장과 장섬유 신규 펄프 배합에 따라 달라지므로 측정해야 할 출발점이지 정설은 아닙니다.",
    }),
    ("h2", {
        "zh": "二、克重要加多少：加在什麼位置，加到哪裡該停",
        "en": "2. Basis weight: how much to add, and where to stop",
        "fr": "2. Grammage : combien ajouter, et où s'arrêter",
        "es": "2. Gramaje: cuánto añadir y dónde parar",
        "ja": "2. 坪量はどれだけ足すか、どこで止めるか",
        "ko": "2. 평량은 얼마나 더하고 어디서 멈추는가",
    }),
    ("p", {
        "zh": "克重是最便宜的槓桿，也最常被用過頭。加 10 到 20 g/m²，多數再生袋能把掉下來的抗張補回來；加 40 g/m²，用的纖維比原生版還多，環保帳已經倒扣，運費也跟著漲。下面這張表是我們的起步建議，實際仍要用抗張與載重測試確認——尤其袋寬超過 30 cm、或承重超過 4 kg 的規格。",
        "en": "Basis weight is the cheapest lever and the one most often over-used. Adding 10 to 20 g/m² recovers most of the lost tensile in a recycled bag; adding 40 g/m² uses more fibre than the virgin version ever did, which turns the environmental ledger negative and raises freight. The table below is our starting recommendation, but confirm it against tensile and carry-load tests, especially above 30 cm in width or 4 kg in load.",
        "fr": "Le grammage est le levier le moins cher, et le plus souvent surutilisé. Ajouter 10 à 20 g/m² récupère l'essentiel de la traction perdue ; ajouter 40 g/m² consomme plus de fibre que la version vierge, ce qui inverse le bilan environnemental et alourdit le fret. Le tableau ci-dessous est notre recommandation de départ, à confirmer par des essais de traction et de charge portée, surtout au-delà de 30 cm de large ou 4 kg.",
        "es": "El gramaje es la palanca más barata y la que más se sobredimensiona. Añadir de 10 a 20 g/m² recupera casi toda la tracción perdida; añadir 40 g/m² usa más fibra que la versión virgen, lo que invierte el balance ambiental y encarece el flete. La tabla es nuestra recomendación de partida, a confirmar con ensayos de tracción y de carga, sobre todo por encima de 30 cm de ancho o 4 kg.",
        "ja": "坪量は最も安価な調整弁であり、最も過剰に使われる項目でもあります。10〜20 g/m² 足せば失った引張強度の大半は戻ります。40 g/m² 足すとバージン版より多くの繊維を使うことになり、環境収支が逆転し、運賃も上がります。下表は当社の出発点の推奨で、幅 30 cm 超や耐荷重 4 kg 超では引張試験と載荷試験で必ず確認してください。",
        "ko": "평량은 가장 저렴한 조정 수단이자 가장 자주 과하게 쓰이는 항목입니다. 10~20 g/m² 를 더하면 잃은 인장강도의 대부분이 돌아옵니다. 40 g/m² 를 더하면 신규 펄프 버전보다 섬유를 더 쓰게 되어 환경 수지가 역전되고 운임도 오릅니다. 아래 표는 당사의 출발 권장치이며, 폭 30 cm 초과나 하중 4 kg 초과에서는 인장시험과 하중시험으로 반드시 확인해야 합니다.",
    }),
    ("table", (
        [
            {"zh": "袋型與用途", "en": "Bag type and use", "fr": "Type de poche et usage", "es": "Tipo de bolsa y uso", "ja": "袋の種類と用途", "ko": "봉투 유형과 용도"},
            {"zh": "起步建議（100% 再生）", "en": "Starting spec (100% recycled)", "fr": "Spécification de départ (100 % recyclé)", "es": "Especificación de partida (100 % reciclado)", "ja": "出発点の仕様（100%再生）", "ko": "출발 사양(100% 재생)"},
            {"zh": "理由", "en": "Why", "fr": "Pourquoi", "es": "Por qué", "ja": "理由", "ko": "이유"},
        ],
        [
            [{"zh": "小袋 18×22 cm，裝飾品／配件", "en": "Small bag 18×22 cm, accessories", "fr": "Petite poche 18×22 cm, accessoires", "es": "Bolsa pequeña 18×22 cm, accesorios", "ja": "小型袋 18×22 cm、小物・アクセサリー", "ko": "소형 봉투 18×22 cm, 액세서리"},
             {"zh": "120 g/m²", "en": "120 g/m²", "fr": "120 g/m²", "es": "120 g/m²", "ja": "120 g/m²", "ko": "120 g/m²"},
             {"zh": "提手孔撕裂是唯一的高風險點", "en": "The handle hole is the only real risk", "fr": "Le trou de poignée est le seul vrai risque", "es": "El ojo del asa es el único riesgo real", "ja": "手提げ穴の引裂だけが実リスク", "ko": "손잡이 구멍 인열이 유일한 실질 위험"}],
            [{"zh": "服裝中袋 25×35 cm，承重 2 kg", "en": "Mid-size apparel bag 25×35 cm, 2 kg", "fr": "Poche vêtement 25×35 cm, 2 kg", "es": "Bolsa de prenda 25×35 cm, 2 kg", "ja": "衣料用中袋 25×35 cm、2 kg", "ko": "의류 중형 봉투 25×35 cm, 2 kg"},
             {"zh": "140 g/m² + 60 mm 提手貼片", "en": "140 g/m² with a 60 mm handle patch", "fr": "140 g/m² avec renfort de poignée de 60 mm", "es": "140 g/m² con refuerzo de asa de 60 mm", "ja": "140 g/m² ＋ 60 mm の手提げ補強", "ko": "140 g/m² + 60 mm 손잡이 보강"},
             {"zh": "袋面在折線處先疲勞，不是中央", "en": "Panels fatigue at the fold, not in the middle", "fr": "Le panneau fatigue au pli, pas au centre", "es": "El panel fatiga en el pliegue, no en el centro", "ja": "面は中央ではなく折り目で疲労する", "ko": "면은 중앙이 아니라 접힌 선에서 피로해짐"}],
            [{"zh": "大袋 32×45 cm，承重 4 kg", "en": "Large bag 32×45 cm, 4 kg", "fr": "Grande poche 32×45 cm, 4 kg", "es": "Bolsa grande 32×45 cm, 4 kg", "ja": "大型袋 32×45 cm、4 kg", "ko": "대형 봉투 32×45 cm, 4 kg"},
             {"zh": "180 g/m² + 加寬底貼", "en": "180 g/m² with a wider bottom patch", "fr": "180 g/m² avec fond renforcé plus large", "es": "180 g/m² con fondo reforzado más ancho", "ja": "180 g/m² ＋ 広い底補強", "ko": "180 g/m² + 넓은 바닥 보강"},
             {"zh": "底部貼合是第二失效點", "en": "The glued bottom is the second failure point", "fr": "Le fond collé est le second point de rupture", "es": "El fondo encolado es el segundo punto de fallo", "ja": "底の接着が第二の破損点", "ko": "바닥 접착이 두 번째 파손점"}],
            [{"zh": "禮品袋，紙繩提手", "en": "Gift bag with paper rope handle", "fr": "Sac cadeau, poignée corde papier", "es": "Bolsa de regalo con asa de cordel", "ja": "ギフト袋、紙紐手提げ", "ko": "선물 봉투, 종이 끈 손잡이"},
             {"zh": "200 g/m²，孔位距邊 ≥ 25 mm", "en": "200 g/m², hole at least 25 mm from the edge", "fr": "200 g/m², trou à 25 mm du bord minimum", "es": "200 g/m², ojo a 25 mm del borde como mínimo", "ja": "200 g/m²、穴は端から 25 mm 以上", "ko": "200 g/m², 구멍은 가장자리에서 25 mm 이상"},
             {"zh": "繩孔離邊太近會沿邊撕開", "en": "A rope hole too close to the edge tears along it", "fr": "Un trou trop près du bord déchire le long du bord", "es": "Un ojo demasiado cerca del borde rasga por el borde", "ja": "穴が端に近いと縁に沿って裂ける", "ko": "구멍이 가장자리에 가까우면 모서리를 따라 찢어짐"}],
        ],
    )),
    ("h2", {
        "zh": "三、真正決定生死的不是袋面，是提手",
        "en": "3. The handle decides survival, not the panel",
        "fr": "3. La poignée décide de la survie, pas le panneau",
        "es": "3. El asa decide la supervivencia, no el panel",
        "ja": "3. 生死を分けるのは面ではなく手提げ",
        "ko": "3. 생사를 가르는 것은 면이 아니라 손잡이",
    }),
    ("p", {
        "zh": "紙袋幾乎不會在袋面中央破，而是斷在繩孔、貼片邊緣、或壓過兩次的頂部折邊。再生紙伸長率低，這三個位置的應力集中更明顯，所以提手設計要為它讓路：貼片加寬到 60 mm 以上、頂部折邊壓一道加強線、繩孔離邊至少 25 mm。驗收用兩項自訂測試：一是靜載 1.5 倍額定重量吊 24 小時，二是滿載從 80 cm 高度跌落三次，看貼片有沒有起翹、繩孔有沒有延伸裂口。這兩項是我們自己的驗收協議，不是公開發布的行業標準，報告上要照實寫清楚，客戶才不會拿去當第三方證明。",
        "en": "A paper carrier bag almost never fails across the middle of a panel; it breaks at the rope hole, at the edge of the patch, or along a top fold that has been creased twice. Recycled sheet has less elongation, so stress concentrates harder at those three points, and the handle has to give way to them: a patch of at least 60 mm, an extra score line along the top fold, and rope holes at least 25 mm from the edge. We accept on two internal tests: a static load of 1.5 times the rated weight held for 24 hours, and a full-load drop from 80 cm three times, checking whether the patch lifts and whether the hole propagates a tear. Both are our own acceptance protocol rather than a published industry standard, and the report should say so, or the buyer will treat it as third-party proof.",
        "fr": "Une poche papier ne se rompt presque jamais au milieu d'un panneau : elle casse au trou de corde, au bord du renfort, ou le long d'un pli supérieur plié deux fois. La feuille recyclée s'allonge moins, donc les contraintes se concentrent davantage à ces trois endroits, et la poignée doit leur laisser de la place : renfort d'au moins 60 mm, pli supérieur rainuré une fois de plus, trous à 25 mm du bord minimum. Nous réceptionnons sur deux essais internes : charge statique de 1,5 fois le poids nominal pendant 24 heures, et chute à pleine charge depuis 80 cm trois fois, en vérifiant si le renfort se décolle et si le trou propage une déchirure. Ce sont nos propres critères de réception, pas une norme publiée, et le rapport doit le mentionner, sinon l'acheteur le prendra pour une preuve tierce.",
        "es": "Una bolsa de papel casi nunca rompe por el centro del panel: rompe en el ojo del cordel, en el borde del refuerzo o en un pliegue superior doblado dos veces. La hoja reciclada se alarga menos, así que la tensión se concentra más en esos tres puntos y el asa debe cederles espacio: refuerzo de al menos 60 mm, un pliegue superior con hendido extra y ojos a 25 mm del borde como mínimo. Nosotros aceptamos con dos ensayos internos: carga estática de 1,5 veces el peso nominal durante 24 horas, y caída a plena carga desde 80 cm tres veces, comprobando si el refuerzo se despega y si el ojo propaga el desgarro. Son criterios propios de recepción, no una norma publicada, y el informe debe decirlo, o el comprador lo tomará como prueba de terceros.",
        "ja": "紙袋は面の中央ではほとんど破れず、紐穴、補強の縁、二度折った上端の折り返しで切れます。再生紙は伸びが小さいため、この三か所に応力が集中しやすく、手提げ側で逃がす必要があります。補強は 60 mm 以上、上端の折り返しには追加の筋押し、紐穴は端から 25 mm 以上。当社の受入は二つの社内試験です。定格重量の 1.5 倍で 24 時間の静的載荷、満載で 80 cm からの三回落下。補強の浮きと穴からの亀裂進展を見ます。これは公開規格ではなく当社の受入基準である旨を報告書に明記します。さもないと購買側が第三者証明と誤解します。",
        "ko": "종이 쇼핑백은 면 중앙에서 거의 파손되지 않고 끈 구멍, 보강 가장자리, 두 번 접힌 상단 접힘선에서 끊어집니다. 재생지는 연신이 작아 이 세 곳에 응력이 더 집중되므로 손잡이 쪽에서 풀어야 합니다. 보강은 60 mm 이상, 상단 접힘선에는 추가 눌림선, 끈 구멍은 가장자리에서 25 mm 이상. 당사는 두 가지 사내 시험으로 입고 판정합니다. 정격 중량의 1.5배로 24시간 정하중, 만재 상태 80 cm 세 번 낙하. 보강 들뜸과 구멍에서의 균열 진행을 봅니다. 공개 규격이 아니라 당사 입고 기준임을 성적서에 명시합니다. 그렇지 않으면 구매측이 제3자 증명으로 오해합니다.",
    }),
    ("h2", {
        "zh": "四、「100% 再生」可以印什麼、不可以印什麼",
        "en": "4. What a 100% recycled claim may and may not say",
        "fr": "4. Ce qu'une allégation 100 % recyclé peut dire, ou non",
        "es": "4. Qué puede decir y qué no una alegación 100 % reciclado",
        "ja": "4. 「100%再生」で書けること、書けないこと",
        "ko": "4. '100% 재생'으로 쓸 수 있는 것과 없는 것",
    }),
    ("p", {
        "zh": "ISO 14021 是自我環境聲明的規則：聲明必須具體、可證實、有界定條件。「100% 再生」印在袋上，就要說清楚指的是消費後廢料、消費前廢料，或兩者合計，而且印出來的數字要對得上那批紙捲背後的交易憑證（TC），不是業務在郵件裡的保證。EN 13430 是包裝可材料回收的要求標準，寫「可回收」時可以引用它作為依據。歐盟《包裝與包裝廢棄物條例》PPWR（Regulation (EU) 2025/40）把可回收性從一句聲明變成設計義務，所以帶 PE 開窗或覆膜貼片的袋子，在文件上就比素面袋弱一級。FSC Recycled 與 FSC Mix 的標籤要靠證書範圍與交易憑證核對，別憑印象寫比例。",
        "en": "ISO 14021 sets the rules for self-declared environmental claims: a claim must be specific, substantiated and qualified. A 100% recycled statement printed on a bag therefore has to define the input — post-consumer waste, pre-consumer waste, or both combined — and the printed number must match the transaction certificate behind that reel, not the assurance in a sales email. EN 13430 is the packaging standard for recoverability by material recycling, and it is what you cite when the bag says recyclable. The EU Packaging and Packaging Waste Regulation, PPWR (Regulation (EU) 2025/40), moves recyclability from a claim to a design obligation, so a bag with a PE window or a laminated patch is a weaker document than a plain one. The FSC Recycled and FSC Mix labels must be checked against the certificate scope and the transaction certificate; do not write a percentage from memory.",
        "fr": "ISO 14021 fixe les règles des allégations environnementales auto-déclarées : une allégation doit être précise, étayée et qualifiée. Un « 100 % recyclé » imprimé sur une poche doit donc définir l'intrant — déchets post-consommation, pré-consommation, ou les deux — et le chiffre imprimé doit correspondre au certificat de transaction de la bobine, pas à l'assurance d'un e-mail commercial. EN 13430 est la norme des emballages valorisables par recyclage matière : c'est elle que l'on cite pour le mot recyclable. Le règlement (UE) 2025/40 (PPWR) transforme la recyclabilité en obligation de conception, si bien qu'une poche à fenêtre PE ou à renfort contrecollé est un dossier plus faible qu'une poche unie. Les labels FSC Recycled et FSC Mix se vérifient sur la portée du certificat et le certificat de transaction ; ne recopiez pas un pourcentage de mémoire.",
        "es": "ISO 14021 fija las reglas de las alegaciones ambientales autodeclaradas: deben ser específicas, sustentadas y matizadas. Un «100 % reciclado» impreso en una bolsa tiene que definir el insumo —residuo posconsumo, preconsumo o ambos— y la cifra impresa debe coincidir con el certificado de transacción de esa bobina, no con la promesa de un correo comercial. EN 13430 es la norma de envases valorizables por reciclado material y es la que se cita al escribir reciclable. El Reglamento (UE) 2025/40 (PPWR) convierte la reciclabilidad en obligación de diseño, así que una bolsa con ventana de PE o refuerzo laminado es un expediente más débil que una lisa. Las etiquetas FSC Recycled y FSC Mix se verifican contra el alcance del certificado y el certificado de transacción; no copie un porcentaje de memoria.",
        "ja": "ISO 14021 は自己環境宣言の規則です。宣言は具体的で、裏付けがあり、条件を明示する必要があります。袋に「100%再生」と刷るなら、消費後廃棄物か消費前か、両方の合計かを定義し、印刷した数値はその巻取りの取引証明（TC）と一致させます。営業メールの口約束では通りません。EN 13430 は材料リサイクル可能な包装の要求事項で、「リサイクル可能」と書くときの根拠になります。EU の包装・包装廃棄物規則 PPWR（Regulation (EU) 2025/40）はリサイクル性を表示から設計義務へ移すため、PE 窓やラミネート補強のある袋は無地の袋より書類上弱くなります。FSC Recycled と FSC Mix の表示は証明書の範囲と取引証明で確認し、比率を記憶で書かないこと。",
        "ko": "ISO 14021은 자기 환경 선언의 규칙입니다. 선언은 구체적이고 입증 가능하며 조건을 명시해야 합니다. 봉투에 '100% 재생'을 인쇄하려면 소비 후 폐기물인지, 소비 전인지, 둘의 합계인지 정의하고, 인쇄한 수치는 그 롤의 거래증명(TC)과 일치해야 합니다. 영업 메일의 약속으로는 부족합니다. EN 13430은 재질 재활용 가능 포장 요건 규격으로 '재활용 가능' 표기의 근거가 됩니다. EU 포장·포장폐기물 규정 PPWR(Regulation (EU) 2025/40)은 재활용성을 표시에서 설계 의무로 옮기므로 PE 창이나 라미네이트 보강이 있는 봉투는 무지 봉투보다 서류상 약합니다. FSC Recycled와 FSC Mix 표시는 인증 범위와 거래증명으로 확인하고 비율을 기억으로 쓰지 마십시오.",
    }),
    ("h2", {
        "zh": "五、印在再生紙上，也別把回收路徑印死",
        "en": "5. Printing on recycled stock without closing the recycling route",
        "fr": "5. Imprimer sur recyclé sans fermer la filière",
        "es": "5. Imprimir sobre reciclado sin cerrar la vía de reciclaje",
        "ja": "5. 再生紙に印刷するとき、回収経路を塞がない",
        "ko": "5. 재생지에 인쇄하면서 회수 경로를 막지 않기",
    }),
    ("p", {
        "zh": "再生牛卡吸墨多、大面積實地容易發花，批次之間的白度與色相也更飄。兩條實務規則：大墨位避開折線，油墨與塗層選能回漿的體系。水性與植物基油墨的脫墨表現比 UV 固化體系好預測，厚重金屬墨會在回漿紙頁上留下斑點。最該避免的是 PE 覆膜與薄膜開窗——那是「看起來可回收」的紙袋在紙廠被整批退掉最常見的原因。若客戶堅持要開窗，改用紙質開窗或鏤空，並把可回收聲明改成「紙質部分可回收」，別讓整袋背著一個做不到的承諾。",
        "en": "Recycled kraft drinks ink, mottles under large solids, and varies more in whiteness and hue between reels. Two practical rules: keep heavy coverage off the folds, and choose inks and coatings that repulp. Water-based and vegetable-oil inks deink more predictably than UV-cured systems, and heavy metallic inks leave specks in the repulped sheet. What to avoid above all is PE lamination and film windows: they are the most common reason a paper bag that looks recyclable is rejected in a whole batch at the mill. If the brand insists on a window, use a paper window or a die-cut opening, and change the claim to the paper part is recyclable rather than carry a promise the bag cannot keep.",
        "fr": "Le kraft recyclé boit l'encre, marbre sous les grands aplats et varie davantage en blancheur et en teinte d'une bobine à l'autre. Deux règles : éviter les gros aplats sur les plis, et choisir encres et vernis repulpables. Les encres aqueuses et végétales se désencrent plus prévisiblement que les systèmes UV, et les encres métalliques lourdes laissent des points dans la pâte. À éviter surtout : le pelliculage PE et les fenêtres film, première cause de refus d'un lot entier en papeterie pour une poche qui paraissait recyclable. Si la marque tient à une fenêtre, passez à une fenêtre papier ou une découpe, et limitez l'allégation à la partie papier.",
        "es": "El kraft reciclado bebe tinta, motea bajo grandes sólidos y varía más de blanco y tono entre bobinas. Dos reglas: evitar grandes coberturas sobre los pliegues y elegir tintas y barnices repulpables. Las tintas al agua y vegetales se desentintan de forma más predecible que los sistemas UV, y las metálicas pesadas dejan motas en la pasta. Lo que hay que evitar sobre todo es el laminado PE y las ventanas de film: son la causa más frecuente de rechazo de un lote completo en fábrica para una bolsa que parecía reciclable. Si la marca insiste en ventana, use ventana de papel o troquelado y limite la alegación a la parte de papel.",
        "ja": "再生クラフトはインキを吸い、大きなベタ面ではムラが出て、ロット間の白色度と色相も振れます。実務ルールは二つ。ベタ面を折り目に置かない、インキとコートは離解しやすい系を選ぶ。水系と植物油系は UV 硬化系より脱墨の再現性が高く、金属インキは離解後の紙に斑点を残します。最も避けるべきは PE ラミネートとフィルム窓で、リサイクル可能に見える紙袋が製紙工場でロットごと拒否される最大の原因です。窓が必要なら紙窓か抜き加工にし、表示は「紙部分はリサイクル可能」に限定します。袋が守れない約束を背負わせないことです。",
        "ko": "재생 크라프트는 잉크를 많이 먹고 큰 솔리드 면에서 얼룩이 지며 롤마다 백색도와 색상 편차가 큽니다. 실무 규칙 두 가지. 큰 잉크 면을 접힌 선에 두지 말고, 잉크와 코팅은 해리가 잘 되는 계를 고릅니다. 수성·식물유계는 UV 경화계보다 탈묵 재현성이 높고, 금속 잉크는 해리 후 종이에 반점을 남깁니다. 가장 피해야 할 것은 PE 라미네이트와 필름 창으로, 재활용 가능해 보이는 종이 봉투가 제지공장에서 로트 전체 반품되는 가장 흔한 원인입니다. 창이 필요하면 종이 창이나 타공으로 바꾸고, 표시는 '종이 부분 재활용 가능'으로 한정하십시오. 봉투가 지킬 수 없는 약속을 지우지 마십시오.",
    }),
    ("h2", {
        "zh": "六、各市場會問什麼：法規、標示與計量口徑",
        "en": "6. What each market asks: regulation, labelling and units",
        "fr": "6. Ce que chaque marché demande : réglementation, étiquetage, unités",
        "es": "6. Qué pide cada mercado: normativa, etiquetado y unidades",
        "ja": "6. 市場ごとの要求：規制・表示・単位",
        "ko": "6. 시장별 요구: 규제·표시·단위",
    }),
    ("p", {
        "zh": "歐盟：PPWR（Regulation (EU) 2025/40）管可回收設計，EN 13430 給「可回收」的技術依據，ISO 14021 管文字怎麼寫。法國：《反浪費與循環經濟法》（loi AGEC n° 2020-105）要求包裝標示 Triman 分選標誌與材質資訊，其 100% 可回收包裝目標已經改變品牌能接受的規格。西班牙：Ley 7/2022 與 Real Decreto 1055/2022 定生產者責任與標示義務，Ley 7/2022 第 68 條對不可重複使用包裝中的非再生塑料按 0.45 歐元／公斤徵稅——這是西班牙買家往紙袋靠的直接原因之一。日本：容器包裝回收法把回收義務壓给大量使用事業者，袋上任何「可回收」「環保」字樣受景品表示法約束，須有合理依據。韓國：包裝的分類排放標示是《資源節約與回收促進法》下的法定義務，誇大的環境表述受 표시광고법（標示廣告法）管。中國：GB/T 37422 給綠色包裝評價方法，GB/T 31268 給限制過度包裝通則，可當內部設計清單。計量一律用 g/m² 與 cm，別在同一張規格書上混用 gsm 與 g/m²。",
        "en": "EU: PPWR (Regulation (EU) 2025/40) governs design for recycling, EN 13430 gives the technical basis for the word recyclable, and ISO 14021 governs the wording. France: the anti-waste and circular economy law (loi AGEC n° 2020-105) requires the Triman sorting mark and material information on packaging, and its 100 percent recyclable packaging target has already changed what brands will accept. Spain: Ley 7/2022 and Real Decreto 1055/2022 set producer responsibility and marking duties, and article 68 of Ley 7/2022 taxes non-recycled plastic in non-reusable packaging at 0.45 euro per kilogram, one direct reason Spanish buyers lean toward paper. Japan: the Containers and Packaging Recycling Law puts the take-back duty on large-volume users, and any recyclable or eco wording on the bag must be substantiated under the Act against Unjustifiable Premiums and Misleading Representations (景品表示法). Korea: the separate-discharge mark on packaging is a legal duty under the Act on the Promotion of Saving and Recycling of Resources, and overstated environmental wording falls under the Act on Fair Labelling and Advertising. China: GB/T 37422 gives the evaluation method for green packaging and GB/T 31268 the general rules on excessive packaging, both usable as an internal design checklist. Units stay g/m² and cm; do not mix gsm and g/m² on one specification sheet.",
        "fr": "UE : le PPWR (règlement (UE) 2025/40) régit l'écoconception, EN 13430 fournit la base technique du mot recyclable et ISO 14021 encadre la formulation. France : la loi AGEC n° 2020-105 impose la marque Triman et l'information sur les matériaux, et son objectif de 100 % d'emballages recyclables a déjà changé ce que les marques acceptent. Espagne : la Ley 7/2022 et le Real Decreto 1055/2022 fixent la responsabilité du producteur et le marquage, et l'article 68 de la Ley 7/2022 taxe le plastique non recyclé des emballages non réutilisables à 0,45 euro le kilo, l'une des raisons pour lesquelles les acheteurs espagnols poussent le papier. Japon : la loi sur le recyclage des emballages confie la reprise aux gros utilisateurs, et toute mention recyclable ou écologique doit être justifiée au titre de la loi contre les primes injustifiables et les représentations trompeuses. Corée : la marque de tri sélectif est une obligation légale au titre de la loi sur l'économie et le recyclage des ressources, et les formulations excessives relèvent de la loi sur l'étiquetage et la publicité équitables. Chine : GB/T 37422 donne la méthode d'évaluation de l'emballage vert et GB/T 31268 les règles générales sur l'emballage excessif. Unités : g/m² et cm, sans mélanger gsm et g/m² sur une même fiche.",
        "es": "UE: el PPWR (Reglamento (UE) 2025/40) rige el diseño para el reciclado, EN 13430 da la base técnica de la palabra reciclable e ISO 14021 ordena la redacción. España: la Ley 7/2022 y el Real Decreto 1055/2022 fijan la responsabilidad del productor y el marcado, y el artículo 68 de la Ley 7/2022 grava el plástico no reciclado de envases no reutilizables con 0,45 euros por kilo, una razón directa por la que los compradores españoles empujan el papel. Francia: la loi AGEC n° 2020-105 exige la marca Triman y la información de materiales, y su objetivo de 100 % de envases reciclables ya cambió lo que las marcas aceptan. Japón: la ley de reciclaje de envases asigna la recogida a los grandes usuarios, y cualquier mención reciclable o ecológica debe justificarse ante la ley contra primas injustificables y representaciones engañosas. Corea: la marca de vertido separado es obligación legal de la ley de ahorro y reciclaje de recursos, y las expresiones exageradas caen bajo la ley de etiquetado y publicidad justos. China: GB/T 37422 da el método de evaluación del envase verde y GB/T 31268 las reglas generales sobre envase excesivo. Unidades: g/m² y cm, sin mezclar gsm y g/m² en una misma ficha.",
        "ja": "EU：PPWR（Regulation (EU) 2025/40）がリサイクル設計を、EN 13430 が「リサイクル可能」の技術的根拠を、ISO 14021 が文言の規則を担います。フランス：循環経済・廃棄物削減法（loi AGEC n° 2020-105）は Triman 分別表示と材質情報を義務づけ、包装の 100% リサイクル可能という目標がブランドの許容仕様を変えました。スペイン：Ley 7/2022 と Real Decreto 1055/2022 が生産者責任と表示義務を定め、Ley 7/2022 第 68 条は再使用不可の包装に含まれる非再生プラスチックに 1 キロ 0.45 ユーロを課税します。これがスペイン buyer が紙へ寄る直接の理由の一つです。日本：容器包装リサイクル法は大量使用事業者に回収義務を課し、袋の「リサイクル可能」「エコ」表記は景品表示法上、合理的根拠が必要です。韓国：分別排出表示は資源節約・リサイクル促進法上の義務で、誇大な環境表現は表示広告法の対象です。中国：GB/T 37422 はグリーン包装の評価方法、GB/T 31268 は過剰包装の通則で、社内設計チェックに使えます。単位は g/m² と cm に統一し、gsm と g/m² を同じ仕様書で混在させないこと。",
        "ko": "EU: PPWR(Regulation (EU) 2025/40)이 재활용 설계를, EN 13430이 '재활용 가능'의 기술 근거를, ISO 14021이 문구 규칙을 담당합니다. 프랑스: 자원순환·폐기물감축법(loi AGEC n° 2020-105)은 Triman 분리배출 표시와 재질 정보를 의무화하며, 포장 100% 재활용 목표가 브랜드의 허용 사양을 바꿨습니다. 스페인: Ley 7/2022와 Real Decreto 1055/2022가 생산자 책임과 표시 의무를 정하고, Ley 7/2022 제68조는 재사용 불가 포장의 비재생 플라스틱에 킬로그램당 0.45유로를 부과합니다. 스페인 바이어가 종이로 기우는 직접 이유 중 하나입니다. 일본: 용기포장 재활용법은 대량 사용 사업자에게 회수 의무를 지우고, 봉투의 '재활용 가능'·'에코' 표기는 景品表示法상 합리적 근거가 필요합니다. 한국: 분리배출 표시는 자원의 절약과 재활용촉진에 관한 법률상 의무이며, 과장된 환경 표현은 표시광고법 대상입니다. 중국: GB/T 37422는 그린 포장 평가 방법, GB/T 31268은 과대포장 통칙으로 사내 설계 점검에 쓸 수 있습니다. 단위는 g/m² 와 cm 로 통일하고 같은 사양서에 gsm과 g/m²를 섞지 마십시오.",
    }),
    ("h2", {
        "zh": "七、印前四項自檢",
        "en": "7. Four checks before you print",
        "fr": "7. Quatre vérifications avant impression",
        "es": "7. Cuatro comprobaciones antes de imprimir",
        "ja": "7. 印刷前の四つの確認",
        "ko": "7. 인쇄 전 네 가지 점검",
    }),
    ("callout", {
        "zh": "① 克重與袋型對得上嗎：袋寬超過 30 cm 或承重超過 4 kg，就要往上一檔走，不要沿用上季數字。② 抗張與撕裂測了嗎：按 ISO 1924-2 做抗張、按 ISO 1974 做撕裂，測試件要包含折線，並記下含水率（ISO 287 的方法可作參考）；紙太乾會讓數據虛高。③ 提手能不能分散力：貼片 60 mm、孔距邊 25 mm、頂部多一道壓線，三項缺一，靜載測試一定會在這裡先掛。④ 文件對得上嗎：transaction certificate 上的再生比例、證書範圍與袋上印的字，三者必須一致；對不上就把數字降級成「含再生材料」，別硬寫 100%。",
        "en": "① Does the basis weight match the bag: above 30 cm width or 4 kg load, step up a grade rather than reuse last season's number. ② Have you run tensile and tear: ISO 1924-2 for tensile and ISO 1974 for tear, with the folds included in the test piece, and note the moisture content (ISO 287 gives the method); a very dry sheet reports falsely high strength. ③ Can the handle spread the load: a 60 mm patch, holes 25 mm from the edge and an extra score along the top, all three — miss one and the static test will fail there first. ④ Do the documents match: the recycled percentage on the transaction certificate, the certificate scope and the words printed on the bag must agree; if they do not, downgrade the wording to contains recycled material instead of forcing 100 percent.",
        "fr": "① Le grammage correspond-il à la poche : au-delà de 30 cm de large ou 4 kg, montez d'un grade au lieu de reprendre le chiffre de la saison passée. ② Traction et déchirure ont-elles été mesurées : ISO 1924-2 pour la traction, ISO 1974 pour la déchirure, plis inclus dans l'éprouvette, avec la teneur en humidité notée (ISO 287 en donne la méthode) ; une feuille trop sèche affiche une résistance faussement élevée. ③ La poignée répartit-elle la charge : renfort de 60 mm, trous à 25 mm du bord, pli supérieur rainuré — les trois, sinon l'essai statique échouera d'abord là. ④ Les documents concordent-ils : pourcentage du certificat de transaction, portée du certificat et texte imprimé doivent s'accorder ; sinon, passez à « contient des matières recyclées » plutôt que de forcer 100 %.",
        "es": "① ¿El gramaje corresponde a la bolsa: por encima de 30 cm de ancho o 4 kg, suba un grado en vez de repetir la cifra de la temporada pasada. ② ¿Se midieron tracción y desgarro: ISO 1924-2 para tracción e ISO 1974 para desgarro, con los pliegues en la probeta y la humedad anotada (ISO 287 da el método); una hoja muy seca informa una resistencia falsamente alta. ③ ¿El asa reparte la carga: refuerzo de 60 mm, ojos a 25 mm del borde y pliegue superior con hendido extra, los tres; si falta uno, el ensayo estático fallará ahí primero. ④ ¿Cuadran los documentos: el porcentaje del certificado de transacción, el alcance del certificado y el texto impreso deben coincidir; si no, baje la fórmula a contiene material reciclado en vez de forzar el 100 %.",
        "ja": "① 坪量は袋に合っていますか。幅 30 cm 超または 4 kg 超なら、前季の数字を流用せず一段上げます。② 引張と引裂を測りましたか。引張は ISO 1924-2、引裂は ISO 1974、試験片に折り目を含め、含水率を記録します（方法は ISO 287 を参考）。乾きすぎた紙は強度を高く見せます。③ 手提げは荷重を分散できますか。補強 60 mm、穴は端から 25 mm、上端に追加の筋押し。三つそろわなければ静的試験はまずそこで落ちます。④ 書類は一致していますか。取引証明の再生比率、証明書の範囲、袋の印刷文言の三者が一致すること。合わない場合は「再生材料を含む」に下げ、100% を無理に書かないこと。",
        "ko": "① 평량이 봉투에 맞습니까. 폭 30 cm 초과 또는 4 kg 초과면 지난 시즌 수치를 그대로 쓰지 말고 한 등급 올립니다. ② 인장과 인열을 측정했습니까. 인장은 ISO 1924-2, 인열은 ISO 1974, 시험편에 접힌 선을 포함하고 함수율을 기록합니다(방법은 ISO 287 참조). 너무 건조한 종이는 강도를 높게 보이게 합니다. ③ 손잡이가 하중을 분산합니까. 보강 60 mm, 구멍은 가장자리에서 25 mm, 상단 추가 눌림선. 세 가지가 다 있어야 정하중 시험에서 먼저 버팁니다. ④ 서류가 일치합니까. 거래증명의 재생 비율, 인증 범위, 봉투 인쇄 문구가 같아야 합니다. 맞지 않으면 '재생 소재 포함'으로 낮추고 100%를 억지로 쓰지 마십시오.",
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
        {"zh": "<a href='recycled-paper-packaging.html'>再生紙環保包裝：吊牌、紙袋與包裝盒怎麼選</a>",
         "en": "<a href='recycled-paper-packaging.html'>Recycled paper packaging: tags, bags and boxes</a>",
         "fr": "<a href='recycled-paper-packaging.html'>Emballages en papier recyclé : étiquettes, sacs, boîtes</a>",
         "es": "<a href='recycled-paper-packaging.html'>Envases de papel reciclado: etiquetas, bolsas y cajas</a>",
         "ja": "<a href='recycled-paper-packaging.html'>再生紙の包装：吊り札・紙袋・箱の選び方</a>",
         "ko": "<a href='recycled-paper-packaging.html'>재생지 포장: 행택·봉투·박스 선택</a>"},
        {"zh": "<a href='paper-bag-cost-guide.html'>紙袋報價：克重、印刷與數量怎麼算</a>",
         "en": "<a href='paper-bag-cost-guide.html'>How paper bag quotes are built</a>",
         "fr": "<a href='paper-bag-cost-guide.html'>Comment se construit un devis de sac papier</a>",
         "es": "<a href='paper-bag-cost-guide.html'>Cómo se construye el precio de una bolsa de papel</a>",
         "ja": "<a href='paper-bag-cost-guide.html'>紙袋見積の内訳</a>",
         "ko": "<a href='paper-bag-cost-guide.html'>종이 봉투 견적의 구조</a>"},
        {"zh": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>PE 淋膜與水性塗層紙袋：可回收性差在哪</a>",
         "en": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>PE-coated vs water-based coated paper bags</a>",
         "fr": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>Sacs pelliculés PE ou vernis aqueux</a>",
         "es": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>Bolsas con PE frente a barniz acuoso</a>",
         "ja": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>PE ラミと水系コートの紙袋</a>",
         "ko": "<a href='pe-coated-vs-water-based-coated-paper-bags.html'>PE 라미 vs 수성 코팅 종이 봉투</a>"},
        {"zh": "<a href='apparel-packaging-recyclability-guide.html'>服裝包裝的可回收性：從結構開始改</a>",
         "en": "<a href='apparel-packaging-recyclability-guide.html'>Packaging recyclability for apparel: start with structure</a>",
         "fr": "<a href='apparel-packaging-recyclability-guide.html'>Recyclabilité des emballages textiles : la structure d'abord</a>",
         "es": "<a href='apparel-packaging-recyclability-guide.html'>Reciclabilidad del envase textil: empezar por la estructura</a>",
         "ja": "<a href='apparel-packaging-recyclability-guide.html'>アパレル包装のリサイクル性：構造から</a>",
         "ko": "<a href='apparel-packaging-recyclability-guide.html'>의류 포장 재활용성: 구조부터</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把您的紙袋尺寸、承重與目標市場發給我們，我們回一份 100% 再生規格建議：克重從哪一檔起、提手要不要加貼片、印前該補哪幾項測試，以及對應市場的標示與聲稱可以怎麼寫。",
            "en": "Send your bag dimensions, load and destination market, and we return a 100 percent recycled specification: which basis weight to start from, whether the handle needs a patch, which pre-print tests to add, and how the claim may be worded in that market.",
            "fr": "Envoyez les dimensions, la charge et le marché visé : nous renvoyons une spécification 100 % recyclé — grammage de départ, renfort de poignée, essais à ajouter et formulation admise sur ce marché.",
            "es": "Envíe dimensiones, carga y mercado destino: devolvemos una especificación 100 % reciclado, con gramaje de partida, refuerzo de asa, ensayos a añadir y la redacción admitida en ese mercado.",
            "ja": "袋の寸法、耐荷重、仕向市場をお送りください。100%再生の仕様案として、起点の坪量、手提げ補強の要否、追加すべき試験、その市場で通る表示文言を返します。",
            "ko": "봉투 치수, 하중, 목적지 시장을 보내주시면 100% 재생 사양 제안을 회신합니다. 시작 평량, 손잡이 보강 필요 여부, 추가할 시험, 해당 시장에서 통하는 표시 문구를 정리합니다.",
        },
        "btn": {"zh": "索取 100% 再生紙袋規格建議", "en": "Request a 100% recycled bag spec", "fr": "Demander une spécification 100 % recyclé",
                "es": "Pedir una especificación 100 % reciclado", "ja": "100%再生袋の仕様提案を依頼", "ko": "100% 재생 봉투 사양 제안 요청"},
    }),
]

slug = "recycled-paper-bag-strength-basis-weight"
html = render(BODY1)
html = '  <section class="article-body">\n    <div class="container">\n\n' + html + "\n\n    </div>\n  </section>"
build_page(slug, T1, D1, CAT1, H1_1, M, html, "blog/%s.html" % slug)
print("  EN title len:", len(T1["en"]), "| EN desc len:", len(D1["en"]))
