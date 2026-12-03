# -*- coding: utf-8 -*-
"""2026-12-03 20:00 每日 FAQ（环保×辅料）两篇
A) 环保材料与工艺：蔗渣（bagasse）纸吊牌——无木纤维的规格与声明
   slug = bagasse-paper-hang-tags-guide
B) 认证与碳：海洋塑料（OBP）认证衣袋——追溯链、膜强度与声明
   slug = ocean-bound-plastic-garment-bags-guide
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


# ============================================================
# A. 蔗渣紙吊牌
# ============================================================

TA = {
    "zh": "蔗渣紙吊牌：無木纖維的客製吊牌怎麼定規格與聲明 | TAGE",
    "en": "Custom Bagasse Paper Hang Tags: Tree-Free Apparel Packaging | TAGE",
    "fr": "Étiquettes en papier de bagasse : personnalisation et allégations | TAGE",
    "es": "Etiquetas de papel de bagazo: personalización y alegaciones | TAGE",
    "ja": "バガス紙の吊り札：ツリーフリーの規格と表示の作り方｜TAGE",
    "ko": "버개스 종이 행택: 트리프리 소재 규격과 표시 | TAGE",
}
DA = {
    "zh": "蔗渣紙吊牌的規格指南：克重、撕裂與摺疊怎麼補，無木與可堆肥聲明在 EN 13432 與歐盟 2024/825 下的邊界，以及各市場的標示要求。",
    "en": "Bagasse paper hang tags: basis weight, tear and folding, plus the line between tree-free and compostable claims under EN 13432 and EU 2024/825, custom orders.",
    "fr": "Étiquettes en bagasse : grammage, déchirure et pliage, et la frontière entre « sans bois » et « compostable » selon EN 13432 et l'UE 2024/825.",
    "es": "Etiquetas de bagazo: gramaje, desgarro y plegado, y el límite entre «sin madera» y «compostable» según EN 13432 y la UE 2024/825.",
    "ja": "バガス紙の吊り札：坪量・引裂・折りの補い方と、EN 13432・EU 2024/825 におけるツリーフリー表示と堆肥化表示の境界。",
    "ko": "버개스 종이 행택: 평량·인열·접힘 보정과 EN 13432·EU 2024/825 기준의 트리프리·퇴비화 표시 경계.",
}
CA = {"zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux durables",
      "es": "Materiales sostenibles", "ja": "環境配慮素材と加工", "ko": "친환경 소재와 공정"}
HA = {
    "zh": "蔗渣紙吊牌：短纖維怎麼改變克重、摺疊與環保聲明",
    "en": "Bagasse Paper Hang Tags: How Short Fibre Changes Basis Weight, Folding and Claims",
    "fr": "Étiquettes en bagasse : ce que la fibre courte change au grammage et aux allégations",
    "es": "Etiquetas de bagazo: cómo la fibra corta cambia el gramaje y las alegaciones",
    "ja": "バガス紙の吊り札：短繊維が坪量・折り・環境表示をどう変えるか",
    "ko": "버개스 종이 행택: 짧은 섬유가 평량·접힘·환경 표시를 바꾸는 방식",
}

BODYA = [
    ("p", {
        "zh": "蔗渣是甘蔗榨汁後剩下的東西：一種短而偏白的纖維，長期被糖廠燒掉或低價值利用。壓成紙板後，它讓服裝品牌拿到完全不含木纖維的吊牌，這也是「無木（tree-free）」在歐美採購辦公室變成採購條件的原因。工程上的問題不是蔗渣能不能用，而是短纖維在哪裡改變了規格：克重、撕裂、摺疊與印刷。",
        "en": "Bagasse is what is left after sugarcane is crushed for juice: a short, pale fibre that mills burned or sold cheaply for decades. Pressed into paperboard it gives apparel brands a hang tag with no wood fibre at all, which is why tree-free became a buying criterion in European and North American sourcing offices. The engineering question is not whether bagasse works, but where its shorter fibre changes the specification: basis weight, tear strength, folding and print.",
        "fr": "La bagasse est ce qui reste après le broyage de la canne à sucre : une fibre courte et claire, longtemps brûlée ou vendue à bas prix par les sucreries. Pressée en carton, elle offre aux marques une étiquette sans aucune fibre de bois — d'où le critère « tree-free » dans les bureaux d'achat européens et nord-américains. La question technique n'est pas de savoir si la bagasse fonctionne, mais où sa fibre courte modifie la spécification : grammage, résistance à la déchirure, pliage et impression.",
        "es": "El bagazo es lo que queda tras moler la caña para obtener jugo: una fibra corta y clara que los ingenios quemaron o vendieron barato durante décadas. Prensada en cartón, da a las marcas una etiqueta sin fibra de madera, y por eso el criterio «tree-free» entró en las oficinas de compras europeas y norteamericanas. La pregunta técnica no es si el bagazo funciona, sino dónde su fibra corta cambia la especificación: gramaje, resistencia al desgarro, plegado e impresión.",
        "ja": "バガスとは、サトウキビを搾汁した後に残る繊維です。短く淡色で、長らく糖廠で焼却されるか安値で処理されてきました。板紙にすると木質繊維をまったく含まない吊り札になり、欧米の購買部門で「ツリーフリー」が調達条件になった理由もここにあります。技術的な論点はバガスが使えるかどうかではなく、短い繊維がどこで仕様を変えるかです。坪量、引裂強さ、折り、印刷です。",
        "ko": "버개스는 사탕수수를 착즙한 뒤 남는 섬유입니다. 짧고 밝은 색이며, 오랫동안 제당 공장에서 태우거나 저가로 처리했습니다. 판지로 압착하면 목재 섬유가 전혀 없는 행택이 되어, 유럽과 북미 구매팀이 '트리프리(tree-free)'를 구매 조건으로 삼는 이유가 됩니다. 기술적 쟁점은 버개스가 되느냐가 아니라, 짧은 섬유가 어디서 규격을 바꾸느냐입니다. 평량, 인열 강도, 접힘, 인쇄입니다.",
    }),
    ("h2", {
        "zh": "一、蔗渣紙到底是什麼",
        "en": "1. What sugarcane bagasse paper actually is",
        "fr": "1. Ce qu'est réellement le papier de bagasse",
        "es": "1. Qué es realmente el papel de bagazo",
        "ja": "1. バガス紙とは何か",
        "ko": "1. 버개스 종이가 실제로 무엇인가",
    }),
    ("p", {
        "zh": "蔗渣纖維來自甘蔗莖的髓部。除髓與化學製漿後漂白到約 78–85% ISO 白度，接近木漿但通常偏暖。真正的差別在纖維長度：蔗渣約 1.1–1.7 mm，針葉木硫酸鹽漿是 2–4 mm。纖維短意味著紙面更緻密平滑、細字與條碼印刷表現好，但同克重下撕裂與抗張較低。供應商很少賣 100% 蔗渣，常與再生漿或 FSC 原生漿混抄，混抄比例會改變規格表上的每一項數據——所以「含蔗渣」不等於「全蔗渣」。",
        "en": "Bagasse fibre comes from the pith of the cane stalk. After depithing and chemical pulping it is bleached to roughly 78 to 85 percent ISO brightness, close to wood pulp but usually a warmer shade. Fibre length is the real difference: about 1.1 to 1.7 mm for bagasse against 2 to 4 mm for softwood kraft. Shorter fibre gives a denser, smoother sheet that prints fine type and barcodes well, but lower tear and tensile strength at the same grammage. Suppliers rarely sell 100 percent bagasse; blends with recycled or FSC virgin pulp are common, and the blend ratio changes every number on the data sheet, so containing bagasse is not the same as being all bagasse.",
        "fr": "La fibre de bagasse provient de la moelle de la tige. Après défibrage et cuisson chimique, elle est blanchie autour de 78 à 85 % ISO, proche du bois mais souvent d'un ton plus chaud. La longueur de fibre fait la différence : environ 1,1 à 1,7 mm pour la bagasse, contre 2 à 4 mm pour un kraft de résineux. Une fibre plus courte donne une feuille plus dense et plus lisse, qui imprime bien les petites lettres et les codes-barres, mais résiste moins à la déchirure et à la traction à grammage égal. On vend rarement 100 % bagasse : les mélanges avec du recyclé ou du FSC vierge sont courants, et le ratio modifie chaque valeur de la fiche technique. Contenir de la bagasse n'est donc pas être tout bagasse.",
        "es": "La fibra de bagazo procede de la médula del tallo. Tras el despulpado y la cocción química se blanquea a un 78–85 % ISO, cercano a la madera pero de tono más cálido. La diferencia real es la longitud de fibra: 1,1–1,7 mm en el bagazo frente a 2–4 mm en el kraft de conífera. Una fibra más corta da una hoja más densa y lisa, que imprime bien letra pequeña y códigos de barras, pero con menor resistencia al desgarro y a la tracción para el mismo gramaje. Rara vez se vende bagazo al 100 %: las mezclas con reciclado o FSC virgen son habituales y la proporción cambia cada dato de la ficha técnica; contener bagazo no es ser todo bagazo.",
        "ja": "バガス繊維は茎の髄部から採れます。除髄と化学パルプ化のあと約 78〜85% ISO に漂白され、木材パルプに近いものの一般に暖色寄りです。決定的な違いは繊維長で、バガスは約 1.1〜1.7 mm、針葉樹クラフトは 2〜4 mm です。短い繊維は紙面を緻密で平滑にし、細かい文字やバーコードの印刷に強い一方、同坪量では引裂・引張が低くなります。100% バガスで売られることは少なく、再生パルプや FSC バージンパルプとの混抄が一般的で、配合率が仕様書の数値を変えます。バガスを含むことと、すべてバガスであることは違います。",
        "ko": "버개스 섬유는 줄기 속 심에서 나옵니다. 심 제거와 화학 펄프화 후 약 78~85% ISO로 표백되며, 목재 펄프에 가깝지만 대체로 따뜻한 색조입니다. 실제 차이는 섬유 길이로, 버개스는 약 1.1~1.7 mm, 침엽수 크라프트는 2~4 mm입니다. 짧은 섬유는 지면을 더 치밀하고 매끄럽게 해 작은 글자와 바코드 인쇄에 유리하지만, 같은 평량에서는 인열과 인장 강도가 낮습니다. 100% 버개스로 판매되는 경우는 드물고 재생 펄프나 FSC 버진 펄프와 혼초하는 것이 일반적이며, 배합 비율이 사양서의 모든 수치를 바꿉니다. 버개스가 들어 있다는 것과 전부 버개스라는 것은 다릅니다.",
    }),
    ("h2", {
        "zh": "二、規格在哪裡變：克重、摺疊與印刷",
        "en": "2. Where the specification changes: g/m², folding and print",
        "fr": "2. Là où la spécification change : g/m², pliage et impression",
        "es": "2. Dónde cambia la especificación: g/m², plegado e impresión",
        "ja": "2. 仕様が変わる場所：坪量・折り・印刷",
        "ko": "2. 규격이 바뀌는 지점: 평량·접힘·인쇄",
    }),
    ("p", {
        "zh": "對吊牌而言，後果是可預期的。300 g/m² 的蔗渣紙板在挺度上大約只等於 250–280 g/m² 的木漿白卡，所以要在零售陳列上立得住的吊牌，通常指定 320–350 g/m²。摺疊耐久度在打孔處最關鍵：短纖維較早開裂，加補強圈或把孔距放大 2 mm 有幫助。印刷不是問題，膠印、柔印、燙金都能做，但未塗布蔗渣吃墨，顏色目標要在實際量產紙樣上簽，不要在塗布白卡上簽。向紙廠索取抗張指數、撕裂指數、Cobb 值與白度的出廠檢驗報告，比看樣本冊可靠。",
        "en": "For a hang tag the consequences are predictable. At 300 g/m² a bagasse board behaves in stiffness closer to a 250 to 280 g/m² woodfree board, so tags that must stand up in a retail display are usually specified at 320 to 350 g/m². Folding endurance matters at the eyelet: short fibre cracks earlier, so a reinforced eyelet or a hole pitch 2 mm wider helps. Printing is not the problem, since offset, flexo and foil all work, but uncoated bagasse drinks ink, so approve colour targets on the actual production stock rather than on coated woodfree. Ask the mill for tensile index, tear index, Cobb value and brightness on its certificate; that beats a swatch book.",
        "fr": "Pour une étiquette, les conséquences sont prévisibles. À 300 g/m², un carton de bagasse se comporte en rigidité comme un 250 à 280 g/m² de couché blanc : les étiquettes qui doivent tenir debout en linéaire sont donc généralement spécifiées à 320–350 g/m². Le pliage compte surtout à l'œillet : la fibre courte fissure plus tôt, d'où un œillet renforcé ou un entraxe élargi de 2 mm. L'impression ne pose pas de problème — offset, flexo et dorure fonctionnent — mais la bagasse non couchée boit l'encre : validez les couleurs sur le papier de production réel, pas sur un couché. Demandez à l'usine les indices de traction et de déchirure, le Cobb et la blancheur sur certificat.",
        "es": "En una etiqueta las consecuencias son previsibles. A 300 g/m², un cartón de bagazo se comporta en rigidez como un estucado de 250–280 g/m², así que las etiquetas que deben mantenerse de pie en el lineal suelen especificarse a 320–350 g/m². El plegado importa sobre todo en el ojal: la fibra corta fisura antes, de modo que un ojal reforzado o 2 mm más de distancia entre taladros ayuda. La impresión no es el problema —ófset, flexo y estampado funcionan—, pero el bagazo sin estucar bebe tinta: apruebe el color sobre el papel real de producción, no sobre un estucado. Pida al fabricante los índices de tracción y desgarro, el Cobb y la blancura en certificado.",
        "ja": "吊り札では影響は予測できます。300 g/m² のバガス板紙は剛性でいえば 250〜280 g/m² の上質カードに近いため、店頭で自立させる吊り札は通常 320〜350 g/m² を指定します。折り耐久は鳩目部分で効いてきます。短繊維は早期に亀裂が入るので、補強鳩目や 2 mm 広い穴ピッチが有効です。印刷は問題ではなく、オフセット・フレキソ・箔押しが使えますが、未塗工のバガスはインキを吸うため、色は実生産紙で承認してください。引張指数・引裂指数・コブ値・白色度は、見本帳より紙廠の検査証明で確認するほうが確実です。",
        "ko": "행택에서는 결과가 예측 가능합니다. 300 g/m² 버개스 판지는 강성 기준으로 250~280 g/m² 백상지에 가까워, 매장 진열대에서 서야 하는 행택은 보통 320~350 g/m²로 지정합니다. 접힘 내구성은 구멍(아일릿)에서 중요합니다. 짧은 섬유는 더 빨리 갈라지므로 보강 아일릿이나 2 mm 넓은 구멍 간격이 도움이 됩니다. 인쇄는 문제가 아니며 옵셋·플렉소·박 모두 가능하지만, 코팅하지 않은 버개스는 잉크를 많이 먹으므로 색 승인은 실제 생산 용지에서 해야 합니다. 인장 지수·인열 지수·콥값·백색도는 샘플북보다 제지 공장 성적서로 확인하는 편이 정확합니다.",
    }),
    ("h2", {
        "zh": "三、四種吊牌材料怎麼比",
        "en": "3. Comparing four hang tag materials",
        "fr": "3. Comparer quatre matériaux d'étiquette",
        "es": "3. Comparar cuatro materiales de etiqueta",
        "ja": "3. 吊り札素材4種の比較",
        "ko": "3. 행택 소재 네 가지 비교",
    }),
    ("table", (
        [
            {"zh": "材料", "en": "Material", "fr": "Matériau", "es": "Material", "ja": "素材", "ko": "소재"},
            {"zh": "纖維來源", "en": "Fibre source", "fr": "Source de fibre", "es": "Origen de fibra", "ja": "繊維の由来", "ko": "섬유 원료"},
            {"zh": "吊牌常用克重", "en": "Typical tag weight", "fr": "Grammage courant", "es": "Gramaje habitual", "ja": "一般的な坪量", "ko": "일반 평량"},
            {"zh": "站得住的聲明", "en": "Defensible claim", "fr": "Allégation défendable", "es": "Alegación defendible", "ja": "説明できる表示", "ko": "입증 가능한 표시"},
        ],
        [
            [{"zh": "蔗渣紙板", "en": "Bagasse board", "fr": "Carton de bagasse", "es": "Cartón de bagazo", "ja": "バガス板紙", "ko": "버개스 판지"},
             {"zh": "甘蔗渣（農業殘餘）", "en": "Sugarcane residue", "fr": "Résidu de canne", "es": "Residuo de caña", "ja": "サトウキビ残渣", "ko": "사탕수수 잔재"},
             {"zh": "300–350 g/m²", "en": "300–350 g/m²", "fr": "300–350 g/m²", "es": "300–350 g/m²", "ja": "300〜350 g/m²", "ko": "300~350 g/m²"},
             {"zh": "無木纖維、農業殘餘", "en": "Tree-free, agricultural residue", "fr": "Sans bois, résidu agricole", "es": "Sin madera, residuo agrícola", "ja": "ツリーフリー、農業残渣", "ko": "목재 무함유, 농업 잔재"}],
            [{"zh": "100% 再生紙板", "en": "100% recycled board", "fr": "Carton 100 % recyclé", "es": "Cartón 100 % reciclado", "ja": "100%再生板紙", "ko": "100% 재생 판지"},
             {"zh": "消費後廢紙", "en": "Post-consumer waste", "fr": "Déchets post-consommation", "es": "Residuo posconsumo", "ja": "使用済み古紙", "ko": "사용 후 폐지"},
             {"zh": "300–400 g/m²", "en": "300–400 g/m²", "fr": "300–400 g/m²", "es": "300–400 g/m²", "ja": "300〜400 g/m²", "ko": "300~400 g/m²"},
             {"zh": "100% 再生，須有 EN 15343 追溯", "en": "100% recycled, with EN 15343 traceability", "fr": "100 % recyclé, traçabilité EN 15343", "es": "100 % reciclado, trazabilidad EN 15343", "ja": "100%再生、EN 15343 の追跡", "ko": "100% 재생, EN 15343 추적"}],
            [{"zh": "FSC 原生紙板", "en": "FSC virgin board", "fr": "Carton vierge FSC", "es": "Cartón virgen FSC", "ja": "FSCバージン板紙", "ko": "FSC 버진 판지"},
             {"zh": "認證林場", "en": "Certified forest", "fr": "Forêt certifiée", "es": "Bosque certificado", "ja": "認証林", "ko": "인증 산림"},
             {"zh": "250–400 g/m²", "en": "250–400 g/m²", "fr": "250–400 g/m²", "es": "250–400 g/m²", "ja": "250〜400 g/m²", "ko": "250~400 g/m²"},
             {"zh": "FSC 100% 或 FSC Mix，須授權碼", "en": "FSC 100% or FSC Mix, with licence code", "fr": "FSC 100 % ou Mix, avec code de licence", "es": "FSC 100 % o Mix, con código de licencia", "ja": "FSC 100%またはMix、ライセンスコード付き", "ko": "FSC 100% 또는 Mix, 라이선스 코드 포함"}],
            [{"zh": "石頭紙", "en": "Stone paper", "fr": "Papier de pierre", "es": "Papel de piedra", "ja": "ストーンペーパー", "ko": "스톤 페이퍼"},
             {"zh": "碳酸鈣 + HDPE", "en": "Calcium carbonate + HDPE", "fr": "Carbonate de calcium + PEHD", "es": "Carbonato cálcico + HDPE", "ja": "炭酸カルシウム＋HDPE", "ko": "탄산칼슘+HDPE"},
             {"zh": "120–250 g/m²", "en": "120–250 g/m²", "fr": "120–250 g/m²", "es": "120–250 g/m²", "ja": "120〜250 g/m²", "ko": "120~250 g/m²"},
             {"zh": "無木，但不可進紙類回收", "en": "Tree-free, but not paper-recyclable", "fr": "Sans bois, non recyclable en papier", "es": "Sin madera, no reciclable como papel", "ja": "ツリーフリーだが紙リサイクル不可", "ko": "목재 무함유이나 종이 재활용 불가"}],
        ],
    )),
    ("h2", {
        "zh": "四、無木是材料事實，可堆肥是法律聲明",
        "en": "4. Tree-free is a material fact; compostable is a legal claim",
        "fr": "4. « Sans bois » est un fait, « compostable » une allégation réglementée",
        "es": "4. «Sin madera» es un hecho; «compostable» es una alegación regulada",
        "ja": "4. ツリーフリーは素材の事実、堆肥化は法規制下の表示",
        "ko": "4. 트리프리는 소재 사실, 퇴비화는 규제되는 표시",
    }),
    ("p", {
        "zh": "「無木」描述纖維來源，只要能證明紙漿產地就站得住。「可堆肥」則是有測試標準支撐的聲明：歐盟 EN 13432 要求崩解、六個月內生物降解率超過 90%、生態毒性與重金屬限值，且必須由認證機構對成品發證，包含油墨、光油與打孔圈。表面貼 PE 膜、或裝塑膠孔的蔗渣吊牌，不論紙板是什麼都不能算可堆肥。依歐盟《消費者賦能指令》(EU) 2024/825，自 2026 年 9 月 27 日起沒有公認卓越表現的泛稱環保聲明被禁止，所以「環保吊牌」不能再印；要寫材質與具體性質，並保留能核驗的證明。",
        "en": "Tree-free describes the fibre source and is defensible as soon as you can show where the pulp came from. Compostable is a claim with a test standard behind it: EN 13432 requires disintegration, biodegradation above 90 percent within six months, ecotoxicity and heavy-metal limits, and a certification body must certify the finished item, including ink, varnish and eyelet. A bagasse tag with a PE film or a plastic eyelet is not compostable, whatever the board is. Under the EU Empowering Consumers Directive (EU) 2024/825, generic environmental claims without recognised excellent performance are prohibited from 27 September 2026, so eco-friendly tag can no longer be printed; name the material and the property, and keep the evidence that supports it.",
        "fr": "« Sans bois » décrit l'origine de la fibre et se défend dès que vous prouvez celle de la pâte. « Compostable » repose sur une norme d'essai : EN 13432 exige la désintégration, une biodégradation supérieure à 90 % en six mois, l'écotoxicité et des limites en métaux lourds, et un organisme doit certifier le produit fini, encre, vernis et œillet compris. Une étiquette en bagasse pelliculée PE ou munie d'un œillet plastique n'est pas compostable, quel que soit le carton. Avec la directive (UE) 2024/825, les allégations génériques sans performance reconnue sont interdites à partir du 27 septembre 2026 : « étiquette écologique » ne peut plus être imprimé ; nommez la matière et la propriété, et gardez les preuves.",
        "es": "«Sin madera» describe el origen de la fibra y se defiende en cuanto se demuestra de dónde viene la pasta. «Compostable» es una alegación con norma de ensayo: EN 13432 exige desintegración, biodegradación superior al 90 % en seis meses, ecotoxicidad y límites de metales pesados, y un organismo debe certificar el producto acabado, incluidos tinta, barniz y ojal. Una etiqueta de bagazo con film PE u ojal plástico no es compostable, sea cual sea el cartón. Con la Directiva (UE) 2024/825, las alegaciones genéricas sin excelencia reconocida se prohíben desde el 27 de septiembre de 2026: «etiqueta ecológica» ya no se puede imprimir; hay que nombrar el material y la propiedad, y guardar la prueba.",
        "ja": "ツリーフリーは繊維の由来を述べるもので、パルプの出所を示せれば説明できます。堆肥化は試験規格を伴う表示です。EN 13432 は崩壊性、6か月以内の生分解率 90% 超、生態毒性、重金属限値を求め、インキ・ニス・鳩目を含む完成品について認証機関の証明が必要です。PE ラミネートやプラ製鳩目を付けたバガス吊り札は、板紙が何であれ堆肥化できません。EU 消費者エンパワーメント指令 (EU) 2024/825 により、2026年9月27日から、認められた卓越性能のない一般的な環境表示は禁止されます。「エコな吊り札」は印刷できず、素材と性質を明示し、根拠を保管する必要があります。",
        "ko": "트리프리는 섬유 원료를 설명하는 말이며, 펄프 산지를 입증할 수 있으면 방어됩니다. 퇴비화는 시험 규격이 뒷받침되는 표시입니다. EN 13432는 붕괴성, 6개월 내 90% 초과 생분해율, 생태독성, 중금속 한도를 요구하고, 잉크·바니시·아일릿을 포함한 완제품에 대해 인증기관의 증명이 필요합니다. PE 라미네이트나 플라스틱 아일릿을 붙인 버개스 행택은 판지가 무엇이든 퇴비화할 수 없습니다. EU 소비자 권한 강화 지침 (EU) 2024/825에 따라 2026년 9월 27일부터 인정된 우수 성능이 없는 일반적 환경 표시는 금지되므로 '친환경 행택'은 인쇄할 수 없고, 소재와 특성을 명시하고 근거를 보관해야 합니다.",
    }),
    ("callout", {
        "zh": "先定一個數字：克重。挺度、摺疊、打孔、成本，全都由它推出來。",
        "en": "Settle one number first: grammage. Stiffness, folding, eyelet and cost all follow from it.",
        "fr": "Fixez d'abord un chiffre : le grammage. Rigidité, pliage, œillet et coût en découlent.",
        "es": "Fijemos primero un número: el gramaje. Rigidez, plegado, ojal y coste se derivan de él.",
        "ja": "まず決める数字は坪量です。剛性、折り、鳩目、コストはすべてそこから決まります。",
        "ko": "먼저 정할 숫자는 평량입니다. 강성, 접힘, 아일릿, 비용이 모두 여기서 나옵니다.",
    }),
    ("h2", {
        "zh": "五、零售端會遇到的當地標示與廢棄規則",
        "en": "5. Local labelling and disposal rules you will meet at retail",
        "fr": "5. Marquage local et fin de vie rencontrés en magasin",
        "es": "5. Etiquetado local y fin de vida que encontrará en tienda",
        "ja": "5. 店頭で問われる現地の表示と廃棄ルール",
        "ko": "5. 유통 현장에서 마주치는 현지 표시와 폐기 규칙",
    }),
    ("p", {
        "zh": "法國：loi AGEC n° 2020-105 與 décret n° 2022-748 要求向消費者提供環境資訊，Triman 分類標誌屬於包裝，應印在袋子上而非吊牌。西班牙：Ley 7/2022 與 Real Decreto 1055/2022 規範包裝與其標示。日本：容器包装リサイクル法管包裝，家庭用品品質表示法要求洗標標示纖維混用率，紙吊牌不能取代洗標。韓國：자원의 절약과 재활용촉진에 관한 법률 規定 EPR 義務，표시광고법 管聲明措辭。共同點是：吊牌承載行銷聲明，洗標承載強制資訊，兩者不能互相替代。",
        "en": "France: loi AGEC n° 2020-105 and décret n° 2022-748 require environmental information for consumers, while the Triman sorting mark belongs to packaging, so it goes on the bag and not the tag. Spain: Ley 7/2022 and Real Decreto 1055/2022 govern packaging and its marking. Japan: the Containers and Packaging Recycling Law covers packaging, and the Household Goods Quality Labelling Act requires fibre composition as a percentage on the care label, which a paper tag cannot replace. Korea: the Act on Saving Resources and Promoting Recycling sets EPR obligations, and the Fair Labelling and Advertising Act governs wording. The common rule is that the tag carries the marketing claim and the care label carries the mandatory information.",
        "fr": "France : la loi AGEC n° 2020-105 et le décret n° 2022-748 imposent une information environnementale au consommateur ; le logo Triman relève de l'emballage, donc du sac et non de l'étiquette. Espagne : la Ley 7/2022 et le Real Decreto 1055/2022 régissent les emballages et leur marquage. Japon : la loi sur le recyclage des emballages et des conteneurs vise l'emballage et la loi sur l'étiquetage de la qualité des articles ménagers impose la composition en pourcentage sur l'étiquette d'entretien, qu'une étiquette papier ne remplace pas. Corée : la loi sur l'économie des ressources et la promotion du recyclage fixe les obligations REP et la loi sur l'étiquetage et la publicité encadre la formulation. Règle commune : l'étiquette porte l'allégation marketing, l'étiquette d'entretien porte l'information obligatoire.",
        "es": "Francia: la loi AGEC n° 2020-105 y el décret n° 2022-748 exigen información ambiental al consumidor, y el logotipo Triman pertenece al envase, así que va en la bolsa y no en la etiqueta. España: la Ley 7/2022 y el Real Decreto 1055/2022 regulan los envases y su marcado. Japón: la ley de reciclaje de envases y contenedores cubre el envase y la ley de etiquetado de calidad de artículos de uso doméstico exige la composición porcentual en la etiqueta de cuidado, que una etiqueta de papel no sustituye. Corea: la ley de ahorro de recursos y fomento del reciclaje fija las obligaciones EPR y la ley de etiquetado y publicidad regula la redacción. Regla común: la etiqueta lleva la alegación comercial y la etiqueta de cuidado la información obligatoria.",
        "ja": "フランス：loi AGEC n° 2020-105 と décret n° 2022-748 が消費者への環境情報を求め、Triman は包装に属するため袋に付け、吊り札には付けません。スペイン：Ley 7/2022 と Real Decreto 1055/2022 が包装と表示を定めます。日本：容器包装リサイクル法は包装を対象とし、家庭用品品質表示法は洗濯表示に繊維の混用率を求めます。紙の吊り札では代替できません。韓国：자원의 절약과 재활용촉진에 관한 법률 が EPR 義務を定め、표시광고법 が表現を規制します。共通するのは、吊り札は販促表示、洗濯表示は義務情報という役割分担です。",
        "ko": "프랑스: loi AGEC n° 2020-105와 décret n° 2022-748이 소비자 환경 정보를 요구하며, Triman 표시는 포장에 속하므로 봉투에 표기하고 행택에는 표기하지 않습니다. 스페인: Ley 7/2022와 Real Decreto 1055/2022가 포장과 표시를 규율합니다. 일본: 容器包装リサイクル法은 포장을 대상으로 하고, 家庭用品品質表示法은 취급 표시에 섬유 혼용률을 요구하며 종이 행택으로 대체할 수 없습니다. 한국: 자원의 절약과 재활용촉진에 관한 법률이 EPR 의무를 정하고 표시광고법이 표현을 규제합니다. 공통 원칙은 행택은 판촉 표시, 취급 표시는 의무 정보라는 역할 분담입니다.",
    }),
    ("h2", {
        "zh": "六、採購單上該寫什麼",
        "en": "6. What to write into the purchase order",
        "fr": "6. Ce qu'il faut inscrire au bon de commande",
        "es": "6. Qué debe figurar en el pedido",
        "ja": "6. 発注書に書くべき項目",
        "ko": "6. 발주서에 적어야 할 항목",
    }),
    ("ul", [
        {"zh": "克重與公差：標 320 g/m²、允許 ±5%，並註明量測方法",
         "en": "Basis weight and tolerance: specify 320 g/m² with plus or minus 5 percent, and name the test method",
         "fr": "Grammage et tolérance : 320 g/m² à plus ou moins 5 %, avec la méthode d'essai",
         "es": "Gramaje y tolerancia: 320 g/m² con más o menos 5 %, con el método de ensayo",
         "ja": "坪量と公差：320 g/m²、±5%、試験方法も明記",
         "ko": "평량과 공차: 320 g/m², ±5%, 시험 방법 명시"},
        {"zh": "紙漿配比：蔗渣／再生／FSC 各佔多少，附紙廠證明",
         "en": "Pulp blend: how much bagasse, recycled or FSC pulp, with a mill certificate",
         "fr": "Mélange de pâtes : part de bagasse, de recyclé et de FSC, certificat usine à l'appui",
         "es": "Mezcla de pastas: proporción de bagazo, reciclado y FSC, con certificado del fabricante",
         "ja": "パルプ配合：バガス・再生・FSC の比率と紙廠証明",
         "ko": "펄프 배합: 버개스·재생·FSC 비율과 제지 공장 증명"},
        {"zh": "強度下限：抗張指數、撕裂指數與摺疊次數，抽樣標準要寫",
         "en": "Minimum strength: tensile index, tear index and fold count, with the sampling standard",
         "fr": "Résistance minimale : indices de traction et de déchirure, nombre de plis, avec la norme d'échantillonnage",
         "es": "Resistencia mínima: índices de tracción y desgarro, número de pliegues y norma de muestreo",
         "ja": "強度の下限：引張指数・引裂指数・折り回数と抜取規格",
         "ko": "강도 하한: 인장 지수·인열 지수·접힘 횟수와 샘플링 규격"},
        {"zh": "表面處理：是否貼膜、上何種光油，可堆肥聲明時必須寫「無 PE 膜」",
         "en": "Surface treatment: lamination or varnish type; if a compostable claim is made, state PE-free",
         "fr": "Finition : pelliculage ou vernis ; en cas d'allégation compostable, préciser « sans PE »",
         "es": "Acabado: laminado o barniz; si hay alegación compostable, indicar «sin PE»",
         "ja": "表面加工：ラミネートやニスの種類。堆肥化表示時は PE 不使用を明記",
         "ko": "표면 처리: 라미네이트·바니시 종류, 퇴비화 표시 시 PE 무사용 명기"},
        {"zh": "打孔件：紙孔、棉繩或補強圈，並確認其材質可否一起堆肥",
         "en": "Attachment: paper eyelet, cotton string or reinforced ring, and whether it composts with the tag",
         "fr": "Attache : œillet papier, ficelle coton ou anneau renforcé, et sa compostabilité avec l'étiquette",
         "es": "Sujeción: ojal de papel, cordón de algodón o anilla reforzada, y si composta con la etiqueta",
         "ja": "取付具：紙鳩目・綿紐・補強リングと、吊り札と一緒に堆肥化できるか",
         "ko": "부착구: 종이 아일릿·면 끈·보강 링과 행택과 함께 퇴비화 가능 여부"},
        {"zh": "聲明文字先審後印：把要印在吊牌上的整句寫進採購單，避免工廠自行加字",
         "en": "Approve claim wording before print: put the exact sentence in the order so the printer cannot add words",
         "fr": "Valider la formulation avant impression : inscrire la phrase exacte au bon de commande",
         "es": "Aprobar el texto antes de imprimir: incluir la frase exacta en el pedido",
         "ja": "表示文は印刷前に承認：正確な文言を発注書に入れ、現場判断で足させない",
         "ko": "표시 문구는 인쇄 전 승인: 정확한 문장을 발주서에 넣어 현장 임의 추가를 막기"},
    ]),
    ("h2", {
        "zh": "相關文章",
        "en": "Related reading",
        "fr": "Articles liés",
        "es": "Artículos relacionados",
        "ja": "関連記事",
        "ko": "관련 글",
    }),
    ("ul", [
        {"zh": "<a href='index.html'>輔料 FAQ：全部文章</a>",
         "en": "<a href='index.html'>Trims FAQ: all articles</a>",
         "fr": "<a href='index.html'>FAQ accessoires : tous les articles</a>",
         "es": "<a href='index.html'>FAQ de complementos: todos los artículos</a>",
         "ja": "<a href='index.html'>副資材FAQ：全記事</a>",
         "ko": "<a href='index.html'>부자재 FAQ: 전체 글</a>"},
        {"zh": "<a href='recycled-paper-packaging.html'>再生紙環保包裝：吊牌、紙袋與包裝盒怎麼選</a>",
         "en": "<a href='recycled-paper-packaging.html'>Recycled paper packaging: tags, bags and boxes</a>",
         "fr": "<a href='recycled-paper-packaging.html'>Emballages en papier recyclé : étiquettes, sacs, boîtes</a>",
         "es": "<a href='recycled-paper-packaging.html'>Envases de papel reciclado: etiquetas, bolsas y cajas</a>",
         "ja": "<a href='recycled-paper-packaging.html'>再生紙パッケージ：吊り札・袋・箱の選び方</a>",
         "ko": "<a href='recycled-paper-packaging.html'>재생지 포장: 행택·봉투·상자 선택</a>"},
        {"zh": "<a href='compostable-packaging-certification-guide.html'>可堆肥認證指南：EN 13432、OK compost 與聲明邊界</a>",
         "en": "<a href='compostable-packaging-certification-guide.html'>Compostable certification: EN 13432 and claim limits</a>",
         "fr": "<a href='compostable-packaging-certification-guide.html'>Certification compostable : EN 13432 et limites d'allégation</a>",
         "es": "<a href='compostable-packaging-certification-guide.html'>Certificación compostable: EN 13432 y límites de alegación</a>",
         "ja": "<a href='compostable-packaging-certification-guide.html'>堆肥化認証：EN 13432 と表示の限界</a>",
         "ko": "<a href='compostable-packaging-certification-guide.html'>퇴비화 인증: EN 13432와 표시 한계</a>"},
        {"zh": "<a href='fsc-certified-hang-tags.html'>FSC 認證吊牌：紙張來源、監管鏈與聲明寫法</a>",
         "en": "<a href='fsc-certified-hang-tags.html'>FSC certified hang tags: paper source and chain of custody</a>",
         "fr": "<a href='fsc-certified-hang-tags.html'>Étiquettes FSC : origine du papier et chaîne de contrôle</a>",
         "es": "<a href='fsc-certified-hang-tags.html'>Etiquetas FSC: origen del papel y cadena de custodia</a>",
         "ja": "<a href='fsc-certified-hang-tags.html'>FSC認証の吊り札：紙の出所と監管チェーン</a>",
         "ko": "<a href='fsc-certified-hang-tags.html'>FSC 인증 행택: 용지 원산지와 관리 체인</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把您的吊牌尺寸、目標克重、打孔方式與目標市場發給我們，我們回一份蔗渣紙規格建議：該用幾克、要不要補強、能寫哪一種環保聲明，以及需要向紙廠索取哪幾份檢驗報告。",
            "en": "Send your tag size, target grammage, attachment type and destination market, and we return a bagasse specification: which weight to run, whether reinforcement is needed, which environmental claim you can defend, and which mill test reports to request.",
            "fr": "Envoyez la taille, le grammage visé, le type d'attache et le marché de destination : nous renvoyons une spécification bagasse — grammage, renfort éventuel, allégation défendable et rapports d'essai à demander.",
            "es": "Envíe tamaño, gramaje objetivo, tipo de sujeción y mercado destino: devolvemos una especificación de bagazo —gramaje, refuerzo, alegación defendible y ensayos que pedir—.",
            "ja": "吊り札の寸法、目標坪量、取付方法、仕向市場をお送りください。バガスの仕様案として、坪量、補強の要否、説明できる環境表示、紙廠に求める試験証明を返します。",
            "ko": "행택 크기, 목표 평량, 부착 방식, 목적지 시장을 보내주시면 버개스 사양 제안을 회신합니다. 평량, 보강 필요 여부, 입증 가능한 환경 표시, 제지 공장에 요구할 시험 성적서를 정리합니다.",
        },
        "btn": {"zh": "索取蔗渣紙規格建議", "en": "Request a bagasse specification", "fr": "Demander une spécification bagasse",
                "es": "Pedir una especificación de bagazo", "ja": "バガス仕様の提案を依頼", "ko": "버개스 사양 제안 요청"},
    }),
]

# ============================================================
# B. 海洋塑料（OBP）衣袋
# ============================================================

TB = {
    "zh": "海洋塑料衣袋：OBP 認證、追溯鏈與聲明怎麼寫 | TAGE",
    "en": "Custom Ocean-Bound Plastic Garment Bags: OBP Certified Supplier | TAGE",
    "fr": "Sacs vestes en plastique océanique : certification OBP et preuves | TAGE",
    "es": "Bolsas de prenda con plástico oceánico: certificación OBP y pruebas | TAGE",
    "ja": "海洋プラスチックの衣料袋：OBP認証と表示の作り方｜TAGE",
    "ko": "해양 플라스틱 의류 봉투: OBP 인증과 표시 방법 | TAGE",
}
DB = {
    "zh": "海洋塑料（OBP）衣袋的採購指南：50 公里與 200 公尺的來源定義、交易證書鏈、回收膜強度與厚度補償，以及 ISO 14021 與歐盟 2024/825 下的聲明寫法。",
    "en": "Ocean-bound plastic garment bags: 50 km and 200 m source rules, transaction certificate chain, film strength and claim wording under ISO 14021 and EU 2024/825.",
    "fr": "Sacs vestes en plastique océanique : définitions 50 km et 200 m, chaîne de certificats, résistance du film et allégations selon ISO 14021 et l'UE 2024/825.",
    "es": "Bolsas de prenda con plástico oceánico: definiciones de 50 km y 200 m, cadena de certificados, resistencia del film y alegaciones según ISO 14021 y la UE 2024/825.",
    "ja": "海洋プラスチックの衣料袋：50km・200m の定義、取引証明の連鎖、フィルム強度と ISO 14021・EU 2024/825 に沿う表示。",
    "ko": "해양 플라스틱 의류 봉투: 50km·200m 정의, 거래 증명 체인, 필름 강도와 ISO 14021·EU 2024/825 표시 기준.",
}
CB = {"zh": "認證與碳", "en": "Certification and Carbon", "fr": "Certification et carbone",
      "es": "Certificación y carbono", "ja": "認証と炭素", "ko": "인증과 탄소"}
HB = {
    "zh": "海洋塑料衣袋：從海灘到倉庫，這條追溯鏈要怎麼證明",
    "en": "Ocean-Bound Plastic Garment Bags: Proving the Chain from Shoreline to Warehouse",
    "fr": "Sacs en plastique océanique : prouver la chaîne du rivage à l'entrepôt",
    "es": "Bolsas de plástico oceánico: demostrar la cadena de la costa al almacén",
    "ja": "海洋プラスチックの衣料袋：海岸から倉庫までの連鎖をどう証明するか",
    "ko": "해양 플라스틱 의류 봉투: 해안에서 창고까지의 체인 증명",
}

BODYB = [
    ("p", {
        "zh": "海洋塑料（ocean-bound plastic）是永續包裝裡最不光鮮、也最容易被誇大的材料。這個類別之所以存在，是因為有一部分塑膠廢棄物產生在海岸線約 50 公里內或河川集水區，管理不善時最容易流入海洋。用這些回收料做衣袋，等於為收集行為創造需求；難處在於證明從東南亞的海灘或河岸，到你倉庫裡那只袋子的整條鏈。",
        "en": "Ocean-bound plastic is the least glamorous material in sustainable packaging and one of the easiest to overclaim. The category exists because a share of plastic waste is generated within about 50 km of a coastline or in river catchments, where mismanagement most easily ends in the sea. Buying garment bags made from that collected material creates demand for collection; the hard part is proving the chain from a beach or riverbank in Southeast Asia to the bag in your warehouse.",
        "fr": "Le plastique océanique est le matériau le moins glamour de l'emballage durable, et l'un des plus faciles à surinterpréter. La catégorie existe parce qu'une part des déchets plastiques est générée à moins de 50 km d'une côte ou dans des bassins fluviaux, là où une mauvaise gestion finit le plus souvent en mer. Acheter des sacs vestes fabriqués avec cette matière collectée crée une demande ; le difficile est de prouver la chaîne entre une plage ou une berge d'Asie du Sud-Est et le sac dans votre entrepôt.",
        "es": "El plástico oceánico es el material menos glamuroso del envase sostenible y uno de los más fáciles de sobreafirmar. La categoría existe porque parte de los residuos plásticos se genera a menos de 50 km de la costa o en cuencas fluviales, donde la mala gestión acaba con más facilidad en el mar. Comprar bolsas de prenda con ese material recogido crea demanda de recogida; lo difícil es demostrar la cadena entre una playa o ribera del sudeste asiático y la bolsa en su almacén.",
        "ja": "海洋プラスチックは、サステナブル包装のなかで最も地味で、最も誇張されやすい素材です。この区分が存在するのは、プラスチックごみの一部が海岸線から約 50 km 以内や河川流域で発生し、不適正管理が海に流出しやすいからです。回収材で衣料袋を作ることは回収需要を生みますが、東南アジアの浜辺や河岸から倉庫の袋までの連鎖を証明するのが難所です。",
        "ko": "해양 플라스틱은 지속가능 포장에서 가장 화려하지 않고, 가장 과장되기 쉬운 소재입니다. 이 범주가 존재하는 이유는 플라스틱 폐기물 일부가 해안선 약 50km 이내나 하천 유역에서 발생해, 관리 부실 시 바다로 흘러가기 쉽기 때문입니다. 회수재로 의류 봉투를 만들면 수거 수요가 생기지만, 동남아 해변이나 강변에서 창고의 봉투까지 체인을 증명하는 것이 어렵습니다.",
    }),
    ("h2", {
        "zh": "一、OBP 認證到底涵蓋什麼",
        "en": "1. What the OBP certification actually covers",
        "fr": "1. Ce que couvre réellement la certification OBP",
        "es": "1. Qué cubre realmente la certificación OBP",
        "ja": "1. OBP認証が実際にカバーする範囲",
        "ko": "1. OBP 인증이 실제로 포괄하는 범위",
    }),
    ("p", {
        "zh": "OBP 認證計畫由 Zero Plastic Oceans 主導、Control Union 擔任認證機構，把來源分成三類：水路塑料（從河川與水道收集）、海岸塑料（高潮線 200 公尺內）、潛在海洋塑料（海岸 50 公里內且無正式垃圾收集）。宣稱 OBP 的供應商必須同時持有營運範圍證書（scope certificate）與每一批貨的交易證書（transaction certificate）。採購最常寫錯的就是這兩個距離定義——寫成「海裡撈的」，審核時一定被退回。",
        "en": "The OBP Certification Programme, led by Zero Plastic Oceans with Control Union as certification body, splits sources into three: waterway plastic collected from rivers and waterways, shoreline plastic within 200 m of the high tide line, and potential ocean-bound plastic within 50 km of a coast where no formal waste collection exists. A supplier claiming OBP must hold both a scope certificate for its operation and a transaction certificate for each shipment. The two distances are where purchase specifications most often go wrong: writing collected from the sea gets rejected at audit.",
        "fr": "Le programme OBP, porté par Zero Plastic Oceans avec Control Union comme organisme certificateur, distingue trois sources : plastique de voie d'eau collecté dans les rivières, plastique de rivage à moins de 200 m de la laisse de haute mer, et plastique potentiellement océanique à moins de 50 km d'une côte sans collecte formelle. Un fournisseur qui revendique l'OBP doit détenir un certificat de périmètre pour son site et un certificat de transaction par expédition. Les deux distances sont la source d'erreur la plus fréquente : écrire « ramassé en mer » est refusé en audit.",
        "es": "El programa OBP, liderado por Zero Plastic Oceans con Control Union como entidad certificadora, distingue tres fuentes: plástico de vías fluviales recogido en ríos, plástico de ribera a menos de 200 m de la línea de pleamar y plástico potencialmente oceánico a menos de 50 km de una costa sin recogida formal. Un proveedor que alega OBP debe tener certificado de alcance para su planta y certificado de transacción por envío. Las dos distancias son el error más frecuente: escribir «recogido en el mar» se rechaza en auditoría.",
        "ja": "OBP認証プログラムは Zero Plastic Oceans が主導し、Control Union が認証機関です。由来は三つに分かれます。河川・水路から回収した水路プラスチック、満潮線から 200 m 以内の海岸プラスチック、正式なごみ収集のない海岸から 50 km 以内の潜在的海洋プラスチックです。OBP を表示する供給者は、事業範囲の証明（スコープ証明）と出荷ごとの取引証明（TC）の両方が必要です。購買仕様で最も多い誤りはこの二つの距離で、「海から拾った」と書くと監査で否認されます。",
        "ko": "OBP 인증 프로그램은 Zero Plastic Oceans가 주도하고 Control Union이 인증기관이며, 원료를 세 가지로 나눕니다. 하천·수로에서 수거한 수로 플라스틱, 만조선 200m 이내 해안 플라스틱, 공식 수거 체계가 없는 해안 50km 이내 잠재적 해양 플라스틱입니다. OBP를 표시하는 공급자는 사업 범위 증명(scope certificate)과 선적별 거래 증명(transaction certificate)을 모두 보유해야 합니다. 구매 사양에서 가장 흔한 오류가 이 두 거리이며, '바다에서 건졌다'고 쓰면 심사에서 반려됩니다.",
    }),
    ("h2", {
        "zh": "二、追溯鏈：收集、聚集、再生、製袋",
        "en": "2. Chain of custody: collection, aggregation, recycling, conversion",
        "fr": "2. Chaîne de contrôle : collecte, agrégation, recyclage, conversion",
        "es": "2. Cadena de custodia: recogida, agregación, reciclaje, conversión",
        "ja": "2. 流通管理：回収・集荷・再資源化・製袋",
        "ko": "2. 관리 체인: 수거·집하·재활용·제조",
    }),
    ("p", {
        "zh": "這條鏈比一般 PCR 訂單多幾環。收集者按公斤計酬，聚集商打包並記錄來源，再生廠清洗造粒，最後由製袋廠吹膜。每一次轉手都要有一張交易證書，且要能追溯到上一張；質量平衡（mass balance）允許在文件化比例下與常規樹脂混合，物理隔離則讓批次更乾淨，但成本更高、可取得量更少。衣袋實務上 OBP 含量多落在 30–80%，其餘用原生 LDPE 保住封口強度——含量寫 100% 卻拿不出膜的檢驗，是最常見的破口。",
        "en": "The chain has more links than a normal PCR order. Collectors are paid per kilogram, aggregators bale and record origin, recyclers wash and pelletise, and the bag maker extrudes film. Every transfer needs a transaction certificate that references the previous one; mass balance allows OBP to be mixed with conventional resin in a documented ratio, while physical segregation keeps a batch cleaner but costs more and limits volume. In garment bags the OBP content usually lands between 30 and 80 percent, with virgin LDPE protecting seal strength, and claiming 100 percent without a film test report is the most common gap.",
        "fr": "La chaîne compte plus de maillons qu'une commande PCR classique. Les collecteurs sont payés au kilo, les agrégateurs mettent en balles et enregistrent l'origine, les recycleurs lavent et granulents, le fabricant extrude le film. Chaque transfert exige un certificat de transaction référençant le précédent ; le bilan massique autorise un mélange documenté avec de la résine conventionnelle, la ségrégation physique garde un lot plus propre mais coûte plus cher et limite les volumes. Pour les sacs vestes, la teneur OBP se situe souvent entre 30 et 80 %, le PEHD vierge protégeant la soudure ; annoncer 100 % sans rapport d'essai est la faille la plus fréquente.",
        "es": "La cadena tiene más eslabones que un pedido PCR normal. Los recolectores cobran por kilo, los agregadores enfardan y registran el origen, los recicladores lavan y peletizan y el fabricante extruye el film. Cada transferencia necesita un certificado de transacción que referencie el anterior; el balance de masas permite mezclar con resina convencional en proporción documentada, mientras la segregación física mantiene el lote más limpio pero cuesta más y limita el volumen. En bolsas de prenda el contenido OBP suele quedar entre 30 y 80 %, con LDPE virgen protegiendo la soldadura; alegar 100 % sin informe de ensayo es el fallo más común.",
        "ja": "この連鎖は通常の PCR 発注より環が多くなります。回収者は kg 単位で支払われ、集荷業者が梱包して由来を記録し、再資源化業者が洗浄・ペレット化し、製袋工場がフィルムを押し出します。受け渡しごとに前の証明を参照する取引証明が必要です。マスバランスは文書化した比率で常用樹脂と混合でき、物理的分別はロットを清潔に保つ代わりにコスト高と量の制約を伴います。衣料袋では OBP 含有率はおおむね 30〜80% で、残りはバージン LDPE が封止強度を支えます。100% と表示してフィルム試験証明がないのが最も多い穴です。",
        "ko": "이 체인은 일반 PCR 주문보다 고리가 많습니다. 수거자는 kg당 보수를 받고, 집하업체가 베일로 묶어 원산지를 기록하며, 재활용업체가 세척·펠릿화하고, 봉투 제조사가 필름을 압출합니다. 모든 이전 단계마다 이전 증명을 참조하는 거래 증명이 필요합니다. 매스밸런스는 문서화된 비율로 일반 수지와 혼합할 수 있고, 물리적 분리는 로트를 깨끗하게 유지하지만 비용이 높고 물량이 제한됩니다. 의류 봉투의 OBP 함량은 보통 30~80%이며 나머지는 버진 LDPE가 밀봉 강도를 지킵니다. 100%라고 표시하면서 필름 시험 성적서가 없는 것이 가장 흔한 허점입니다.",
    }),
    ("h2", {
        "zh": "三、四種衣袋方案怎麼比",
        "en": "3. Comparing four garment bag options",
        "fr": "3. Comparer quatre options de sac veste",
        "es": "3. Comparar cuatro opciones de bolsa de prenda",
        "ja": "3. 衣料袋4案の比較",
        "ko": "3. 의류 봉투 네 가지 비교",
    }),
    ("table", (
        [
            {"zh": "方案", "en": "Option", "fr": "Option", "es": "Opción", "ja": "選択肢", "ko": "방식"},
            {"zh": "再生／OBP 含量", "en": "Recycled or OBP content", "fr": "Teneur recyclée ou OBP", "es": "Contenido reciclado u OBP", "ja": "再生素材・OBP含有率", "ko": "재생·OBP 함량"},
            {"zh": "成本指數", "en": "Cost index", "fr": "Indice de coût", "es": "Índice de coste", "ja": "コスト指数", "ko": "비용 지수"},
            {"zh": "文件與可寫聲明", "en": "Documents and claim", "fr": "Documents et allégation", "es": "Documentos y alegación", "ja": "書類と表示", "ko": "서류와 표시"},
        ],
        [
            [{"zh": "OBP LDPE 衣袋", "en": "OBP LDPE garment bag", "fr": "Sac veste PEHD OBP", "es": "Bolsa de prenda LDPE OBP", "ja": "OBP LDPE 衣料袋", "ko": "OBP LDPE 의류 봉투"},
             {"zh": "30–80%", "en": "30–80%", "fr": "30–80 %", "es": "30–80 %", "ja": "30〜80%", "ko": "30~80%"},
             {"zh": "1.15–1.35 倍", "en": "1.15–1.35 times", "fr": "1,15–1,35 fois", "es": "1,15–1,35 veces", "ja": "1.15〜1.35倍", "ko": "1.15~1.35배"},
             {"zh": "範圍證書＋每批 TC；寫「含 X% 海洋塑料」", "en": "Scope certificate plus TC per lot; write made with X% ocean-bound plastic", "fr": "Certificat de périmètre et TC par lot ; « contient X % de plastique océanique »", "es": "Certificado de alcance y TC por lote; «contiene X % de plástico oceánico»", "ja": "スコープ証明＋ロット別TC。「海洋プラスチックX%使用」", "ko": "범위 증명+로트별 TC. '해양 플라스틱 X% 사용' 표기"}],
            [{"zh": "PCR LDPE 衣袋", "en": "PCR LDPE garment bag", "fr": "Sac veste PEHD PCR", "es": "Bolsa de prenda LDPE PCR", "ja": "PCR LDPE 衣料袋", "ko": "PCR LDPE 의류 봉투"},
             {"zh": "30–100%", "en": "30–100%", "fr": "30–100 %", "es": "30–100 %", "ja": "30〜100%", "ko": "30~100%"},
             {"zh": "1.05–1.25 倍", "en": "1.05–1.25 times", "fr": "1,05–1,25 fois", "es": "1,05–1,25 veces", "ja": "1.05〜1.25倍", "ko": "1.05~1.25배"},
             {"zh": "EN 15343 追溯；寫「含 X% 消費後再生料」", "en": "EN 15343 traceability; write X% post-consumer recycled content", "fr": "Traçabilité EN 15343 ; « X % de recyclé post-consommation »", "es": "Trazabilidad EN 15343; «X % de reciclado posconsumo»", "ja": "EN 15343 追跡。「使用後再生材X%」", "ko": "EN 15343 추적. '사용 후 재생원료 X%' 표기"}],
            [{"zh": "原生 LDPE 衣袋", "en": "Virgin LDPE bag", "fr": "Sac PEHD vierge", "es": "Bolsa LDPE virgen", "ja": "バージン LDPE 袋", "ko": "버진 LDPE 봉투"},
             {"zh": "0", "en": "0", "fr": "0", "es": "0", "ja": "0", "ko": "0"},
             {"zh": "1.00", "en": "1.00", "fr": "1,00", "es": "1,00", "ja": "1.00", "ko": "1.00"},
             {"zh": "無；不可寫再生含量", "en": "None; no recycled claim", "fr": "Aucun ; pas d'allégation recyclée", "es": "Ninguno; sin alegación reciclada", "ja": "なし。再生表示は不可", "ko": "없음. 재생 표시 불가"}],
            [{"zh": "紙質衣袋", "en": "Paper garment bag", "fr": "Sac veste papier", "es": "Bolsa de prenda de papel", "ja": "紙製衣料袋", "ko": "종이 의류 봉투"},
             {"zh": "不適用", "en": "Not applicable", "fr": "Sans objet", "es": "No aplica", "ja": "該当なし", "ko": "해당 없음"},
             {"zh": "1.2–1.6 倍", "en": "1.2–1.6 times", "fr": "1,2–1,6 fois", "es": "1,2–1,6 veces", "ja": "1.2〜1.6倍", "ko": "1.2~1.6배"},
             {"zh": "FSC 或再生證明；寫「紙質、無塑」", "en": "FSC or recycled certificate; write paper-based, plastic-free", "fr": "Certificat FSC ou recyclé ; « papier, sans plastique »", "es": "Certificado FSC o reciclado; «papel, sin plástico»", "ja": "FSCまたは再生証明。「紙製・脱プラ」", "ko": "FSC 또는 재생 증명. '종이, 플라스틱 무함유' 표기"}],
        ],
    )),
    ("h2", {
        "zh": "四、技術底線：厚度、強度與封口",
        "en": "4. Technical limits: thickness, strength and seals",
        "fr": "4. Limites techniques : épaisseur, résistance et soudures",
        "es": "4. Límites técnicos: espesor, resistencia y soldadura",
        "ja": "4. 技術的な下限：厚さ・強度・シール",
        "ko": "4. 기술 하한: 두께·강도·밀봉",
    }),
    ("p", {
        "zh": "再生與海洋塑料 LDPE 帶著原生樹脂沒有的凝膠顆粒與吸濕歷史。實務上袋子會做到 35–60 μm，而不是 25–30 μm，以保住落鏢衝擊與封口強度，封口參數也要重設：封刀溫度提高 2–5 °C、延長停留時間是常見做法。測試按 ASTM D882 測拉伸、ASTM D1709 測落鏢、ASTM D1922 測撕裂、ASTM F88 測封口強度，厚度公差控在 ±10% 以內。一只在電商退貨途中破掉的袋子，會把整批的環保效益一次抵銷。",
        "en": "Recycled and ocean-bound LDPE carries gel particles and a moisture history that virgin resin does not. In practice bags run at 35 to 60 μm instead of 25 to 30 μm to hold dart impact and seal strength, and sealing parameters are reset: a jaw temperature 2 to 5 °C higher and a longer dwell are common. Test to ASTM D882 for tensile, ASTM D1709 for dart impact, ASTM D1922 for tear and ASTM F88 for seal strength, and keep thickness tolerance within plus or minus 10 percent. A bag that splits during an e-commerce return cancels the environmental benefit of the whole lot.",
        "fr": "Le PEHD recyclé ou océanique porte des particules de gel et un historique d'humidité que la résine vierge n'a pas. Pour un sac de 30 × 40 cm, on part d'une épaisseur de 40 μm, soit environ 37 g/m², plutôt que de 25–30 μm pour tenir la résistance au choc et la soudure, et les paramètres de soudure sont revus : mâchoire 2 à 5 °C plus chaude et temps de maintien allongé. Testez selon ASTM D882 (traction), ASTM D1709 (choc), ASTM D1922 (déchirure) et ASTM F88 (soudure), avec une tolérance d'épaisseur de plus ou moins 10 %. Un sac qui se déchire au retour e-commerce annule le bénéfice environnemental du lot.",
        "es": "El LDPE reciclado y oceánico arrastra partículas de gel e historial de humedad que la resina virgen no tiene. Para una bolsa de 30 × 40 cm se parte de un espesor de 40 μm, unos 37 g/m², en lugar de 25–30 μm para mantener el impacto y la soldadura, y los parámetros de sellado se reajustan: mordaza 2 a 5 °C más caliente y mayor tiempo de permanencia. Ensaye según ASTM D882 (tracción), ASTM D1709 (impacto), ASTM D1922 (desgarro) y ASTM F88 (soldadura), con tolerancia de espesor de más o menos 10 %. Una bolsa que se rompe en una devolución de e-commerce anula el beneficio ambiental del lote.",
        "ja": "再生・海洋プラスチック LDPE は、バージン樹脂にはないゲル粒子と吸湿履歴を持ちます。実際にはダート衝撃とシール強度を保つため、25〜30 μm ではなく 35〜60 μm で製袋し、シール条件も再設定します。シールバー温度を 2〜5 °C 上げ、保持時間を延ばすのが一般的です。試験は ASTM D882（引張）、ASTM D1709（ダート）、ASTM D1922（引裂）、ASTM F88（シール強度）で行い、厚さ公差は ±10% 以内に保ちます。EC 返品の途中で破れた袋は、ロット全体の環境効果を一度で打ち消します。",
        "ko": "재생·해양 플라스틱 LDPE는 버진 수지에 없는 겔 입자와 흡습 이력을 가집니다. 실제로는 다트 충격과 밀봉 강도를 유지하려고 25~30 μm 대신 35~60 μm로 제조하며, 실링 조건도 다시 설정합니다. 실링 바 온도를 2~5 °C 높이고 유지 시간을 늘리는 것이 일반적입니다. 시험은 ASTM D882(인장), ASTM D1709(다트), ASTM D1922(인열), ASTM F88(밀봉 강도)로 하고 두께 공차는 ±10% 이내로 관리합니다. 이커머스 반품 과정에서 터진 봉투 하나가 로트 전체의 환경 효과를 상쇄합니다.",
    }),
    ("h2", {
        "zh": "五、聲明：什麼能印，什麼必須有證書",
        "en": "5. Claims: what you can print and what needs a certificate",
        "fr": "5. Allégations : ce qui s'imprime et ce qui exige un certificat",
        "es": "5. Alegaciones: qué se puede imprimir y qué exige certificado",
        "ja": "5. 表示：印刷できること、証明が必要なこと",
        "ko": "5. 표시: 인쇄 가능한 것과 증명이 필요한 것",
    }),
    ("p", {
        "zh": "OBP 是採購來源的陳述，不是可回收性陳述。在含量 50% 的袋子上印「100% 海洋塑料」，在美國違反 FTC 綠色指南（16 CFR Part 260），在歐盟則違反自 2026 年 9 月 27 日起適用的《消費者賦能指令》(EU) 2024/825，後者禁止沒有公認卓越表現的泛稱聲明。ISO 14021 要求再生含量必須寫明並可查證。安全寫法是：「Made with 50% ocean-bound plastic, certified under the OBP Certification Programme, transaction certificate no. XXXX」。法國 loi AGEC n° 2020-105 與 décret n° 2022-748 要求環境資訊可取得，西班牙 Ley 7/2022 要求包裝標示；聲明文字要納入圖稿版本管制，否則每次重印都會漂移。",
        "en": "OBP is a sourcing statement, not a recyclability statement. Printing 100% ocean plastic on a 50 percent bag is a false claim under the FTC Green Guides, 16 CFR Part 260, in the United States, and under the EU Empowering Consumers Directive (EU) 2024/825, which bans generic claims without recognised excellent performance from 27 September 2026. ISO 14021 requires recycled content to be specified and substantiated. Safe wording: made with 50% ocean-bound plastic, certified under the OBP Certification Programme, transaction certificate no. XXXX. In France, loi AGEC n° 2020-105 and décret n° 2022-748 require the environmental information to be available; in Spain, Ley 7/2022 requires packaging marking. Keep the wording under artwork version control so it cannot drift between reprints.",
        "fr": "L'OBP est une déclaration d'approvisionnement, pas de recyclabilité. Imprimer « 100 % plastique océanique » sur un sac à 50 % constitue une allégation fausse au regard des FTC Green Guides (16 CFR Part 260) aux États-Unis et de la directive (UE) 2024/825, qui interdit les allégations génériques sans performance reconnue à partir du 27 septembre 2026. ISO 14021 exige une teneur précisée et étayée. Formulation sûre : « Made with 50% ocean-bound plastic, certified under the OBP Certification Programme, transaction certificate no. XXXX ». En France, la loi AGEC n° 2020-105 et le décret n° 2022-748 imposent une information disponible ; en Espagne, la Ley 7/2022 impose le marquage. Gardez la phrase sous contrôle de version pour éviter toute dérive.",
        "es": "OBP es una declaración de abastecimiento, no de reciclabilidad. Imprimir «100 % plástico oceánico» en una bolsa al 50 % es una alegación falsa según las FTC Green Guides (16 CFR Part 260) en EE. UU. y la Directiva (UE) 2024/825, que prohíbe las alegaciones genéricas sin excelencia reconocida desde el 27 de septiembre de 2026. ISO 14021 exige precisar y justificar el contenido. Redacción segura: «Made with 50% ocean-bound plastic, certified under the OBP Certification Programme, transaction certificate no. XXXX». En Francia, la loi AGEC n° 2020-105 y el décret n° 2022-748 exigen información disponible; en España, la Ley 7/2022 exige el etiquetado del envase. Mantenga el texto bajo control de versiones.",
        "ja": "OBP は調達の説明であり、リサイクル性の説明ではありません。含有率 50% の袋に「100% 海洋プラスチック」と印刷すれば、米国では FTC グリーンガイド（16 CFR Part 260）、日本では景品表示法、EU では 2026年9月27日から適用される指令 (EU) 2024/825 に反します。同指令は認められた卓越性能のない一般表示を禁じます。ISO 14021 は再生含有率の明示と根拠を求めます。安全な表現は「Made with 50% ocean-bound plastic, certified under the OBP Certification Programme, transaction certificate no. XXXX」です。フランスの loi AGEC n° 2020-105 と décret n° 2022-748 は環境情報の提供を、スペインの Ley 7/2022 は包装表示を求めます。文言は版管理し、増刷ごとに揺れないようにします。",
        "ko": "OBP는 조달 설명이지 재활용성 설명이 아닙니다. 함량 50% 봉투에 '100% 해양 플라스틱'을 인쇄하면 미국 FTC 그린 가이드(16 CFR Part 260), 한국 표시광고법, 2026년 9월 27일부터 적용되는 EU 지침 (EU) 2024/825에 위배됩니다. ISO 14021은 재생 함량을 명시하고 입증하도록 요구합니다. 안전한 문구는 'Made with 50% ocean-bound plastic, certified under the OBP Certification Programme, transaction certificate no. XXXX'입니다. 프랑스 loi AGEC n° 2020-105와 décret n° 2022-748은 환경 정보 제공을, 스페인 Ley 7/2022는 포장 표시를 요구합니다. 문구는 도안 버전 관리로 묶어 재인쇄 때 흔들리지 않게 해야 합니다.",
    }),
    ("h2", {
        "zh": "六、成本、起訂量與該問供應商的問題",
        "en": "6. Cost, MOQ and the questions to ask a supplier",
        "fr": "6. Coût, minimum de commande et questions à poser",
        "es": "6. Coste, pedido mínimo y preguntas al proveedor",
        "ja": "6. コスト・MOQ・供給者に聞くべきこと",
        "ko": "6. 비용·MOQ·공급사에 물어야 할 것",
    }),
    ("ul", [
        {"zh": "屬於哪一類來源：水路、海岸 200 公尺內，還是海岸 50 公里內？",
         "en": "Which source category: waterway, shoreline within 200 m, or within 50 km of a coast?",
         "fr": "Quelle catégorie : voie d'eau, rivage à 200 m, ou 50 km d'une côte ?",
         "es": "¿Qué categoría: vía fluvial, ribera a 200 m o 50 km de costa?",
         "ja": "由来はどこか。水路、海岸 200 m 以内、海岸 50 km 以内のどれか。",
         "ko": "원료 범주는 무엇인가. 수로, 해안 200m 이내, 해안 50km 이내 중 어디인가."},
        {"zh": "範圍證書編號與有效期，以及本批的交易證書（公斤數要對得上訂單）",
         "en": "Scope certificate number and validity, plus this shipment's transaction certificate with kilograms matching the order",
         "fr": "Numéro et validité du certificat de périmètre, et le certificat de transaction de l'expédition, kilos alignés sur la commande",
         "es": "Número y validez del certificado de alcance, y el certificado de transacción del envío con kilos que cuadren con el pedido",
         "ja": "スコープ証明の番号と有効期限、出荷分の取引証明（kg が発注と一致すること）",
         "ko": "범위 증명 번호와 유효기간, 선적분 거래 증명(kg이 발주와 일치하는지)"},
        {"zh": "成品膜裡的實際含量，由哪家實驗室、用什麼方法驗證",
         "en": "The actual content in the finished film, and which laboratory verified it with which method",
         "fr": "La teneur réelle dans le film fini, et quel laboratoire l'a vérifiée par quelle méthode",
         "es": "El contenido real en el film acabado y qué laboratorio lo verificó con qué método",
         "ja": "完成フィルム中の実含有率と、検証した試験所・方法",
         "ko": "완성 필름의 실제 함량과 검증한 시험소·방법"},
        {"zh": "厚度、落鏢與封口強度的測試報告，是否為本批膜",
         "en": "Thickness, dart impact and seal strength reports, and whether they belong to this film lot",
         "fr": "Rapports épaisseur, choc et soudure : concernent-ils bien ce lot de film ?",
         "es": "Informes de espesor, impacto y soldadura: ¿corresponden a este lote de film?",
         "ja": "厚さ・ダート・シール強度の報告が、このフィルムロットのものか",
         "ko": "두께·다트·밀봉 강도 성적서가 이 필름 로트의 것인지"},
        {"zh": "目的地市場的廢棄路徑：這只袋子在當地有沒有回收流，還是只能焚化",
         "en": "End-of-life in the destination market: is there a recycling stream, or only incineration?",
         "fr": "Fin de vie sur le marché visé : filière de recyclage ou seulement incinération ?",
         "es": "Fin de vida en el mercado destino: ¿hay flujo de reciclaje o solo incineración?",
         "ja": "仕向市場での廃棄経路。リサイクル流があるか、焼却しかないか。",
         "ko": "목적지 시장의 폐기 경로. 재활용 흐름이 있는지, 소각뿐인지."},
    ]),
    ("h2", {
        "zh": "相關文章",
        "en": "Related reading",
        "fr": "Articles liés",
        "es": "Artículos relacionados",
        "ja": "関連記事",
        "ko": "관련 글",
    }),
    ("ul", [
        {"zh": "<a href='index.html'>輔料 FAQ：全部文章</a>",
         "en": "<a href='index.html'>Trims FAQ: all articles</a>",
         "fr": "<a href='index.html'>FAQ accessoires : tous les articles</a>",
         "es": "<a href='index.html'>FAQ de complementos: todos los artículos</a>",
         "ja": "<a href='index.html'>副資材FAQ：全記事</a>",
         "ko": "<a href='index.html'>부자재 FAQ: 전체 글</a>"},
        {"zh": "<a href='pcr-poly-bag-en-15343-recycled-content.html'>PCR 膠袋與 EN 15343：再生含量怎麼驗</a>",
         "en": "<a href='pcr-poly-bag-en-15343-recycled-content.html'>PCR poly bags and EN 15343 verification</a>",
         "fr": "<a href='pcr-poly-bag-en-15343-recycled-content.html'>Sacs PCR et vérification EN 15343</a>",
         "es": "<a href='pcr-poly-bag-en-15343-recycled-content.html'>Bolsas PCR y verificación EN 15343</a>",
         "ja": "<a href='pcr-poly-bag-en-15343-recycled-content.html'>PCR袋とEN 15343の検証</a>",
         "ko": "<a href='pcr-poly-bag-en-15343-recycled-content.html'>PCR 봉투와 EN 15343 검증</a>"},
        {"zh": "<a href='poly-bag-eco-options.html'>膠袋的環保選項：材質、厚度與回收</a>",
         "en": "<a href='poly-bag-eco-options.html'>Eco options for poly bags: material, thickness, recycling</a>",
         "fr": "<a href='poly-bag-eco-options.html'>Options écologiques pour sacs plastique</a>",
         "es": "<a href='poly-bag-eco-options.html'>Opciones ecológicas para bolsas plásticas</a>",
         "ja": "<a href='poly-bag-eco-options.html'>ポリ袋の環境配慮オプション</a>",
         "ko": "<a href='poly-bag-eco-options.html'>비닐봉투 친환경 옵션</a>"},
        {"zh": "<a href='eu-green-claims-apparel-labels.html'>歐盟綠色聲明新規：2026 年 9 月起哪些話不能印</a>",
         "en": "<a href='eu-green-claims-apparel-labels.html'>EU green claims: what cannot be printed from September 2026</a>",
         "fr": "<a href='eu-green-claims-apparel-labels.html'>Allégations vertes UE : ce qui ne s'imprime plus en 2026</a>",
         "es": "<a href='eu-green-claims-apparel-labels.html'>Alegaciones verdes UE: qué no se imprime desde 2026</a>",
         "ja": "<a href='eu-green-claims-apparel-labels.html'>EU環境表示規制：2026年9月から印刷できない表現</a>",
         "ko": "<a href='eu-green-claims-apparel-labels.html'>EU 환경 표시 규제: 2026년 9월부터 인쇄 불가 문구</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把您的衣袋尺寸（毫米）、厚度、目標再生含量與目的地市場發給我們，我們回一份方案：可選哪一類 OBP 來源、含量與厚度怎麼配、封口要不要重設，以及出貨時該收到哪幾張證書。",
            "en": "Send your bag dimensions in millimetres, thickness, target recycled content and destination market, and we return an option sheet: which OBP source category is available, how content and thickness pair, whether seals need resetting, and which certificates must arrive with the shipment.",
            "fr": "Envoyez les dimensions en millimètres, l'épaisseur, la teneur visée et le marché : nous renvoyons une fiche d'options — catégorie OBP disponible, couple teneur/épaisseur, réglage des soudures et certificats à recevoir.",
            "es": "Envíe dimensiones en milímetros, espesor, contenido objetivo y mercado: devolvemos una ficha de opciones —categoría OBP disponible, combinación contenido/espesor, ajuste de soldadura y certificados a recibir—.",
            "ja": "袋の寸法（mm）、厚さ、目標含有率、仕向市場をお送りください。OBP 由来の区分、含有率と厚さの組み合わせ、シール条件の再設定、入荷時に必要な証明を整理して返します。",
            "ko": "봉투 치수(mm), 두께, 목표 재생 함량, 목적지 시장을 보내주시면 선택안을 회신합니다. 가능한 OBP 원료 범주, 함량과 두께 조합, 실링 재설정 필요 여부, 입고 시 받아야 할 증명서를 정리합니다.",
        },
        "btn": {"zh": "索取 OBP 衣袋方案", "en": "Request an OBP bag option sheet", "fr": "Demander une fiche d'options OBP",
                "es": "Pedir una ficha de opciones OBP", "ja": "OBP袋の提案を依頼", "ko": "OBP 봉투 제안 요청"},
    }),
]


def emit(slug, title, desc, cat, h1, body):
    html = render(body)
    html = '  <section class="article-body">\n    <div class="container">\n\n' + html + "\n\n    </div>\n  </section>"
    build_page(slug, title, desc, cat, h1, M, html, "blog/%s.html" % slug)
    print("  EN title len:", len(title["en"]), "| EN desc len:", len(desc["en"]))


emit("bagasse-paper-hang-tags-guide", TA, DA, CA, HA, BODYA)
emit("ocean-bound-plastic-garment-bags-guide", TB, DB, CB, HB, BODYB)
