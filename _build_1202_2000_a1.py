# -*- coding: utf-8 -*-
"""2026-12-02 20:00 每日 FAQ（环保×辅料）第一篇：
① NIR 可分选性：黑胶袋与黑吊牌为什么在分选线上消失（循环与减量）
slug=nir-sortable-garment-bag-hang-tag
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


T1 = {
    "zh": "近紅外可分選的包裝：黑膠袋與黑吊牌為什麼在分選線上消失｜TAGE",
    "en": "Custom NIR-Sortable Garment Bags and Recyclable Hang Tag Design | TAGE",
    "fr": "Sacs et étiquettes détectables en NIR : concevoir pour le recyclage | TAGE",
    "es": "Bolsas y etiquetas detectables por NIR: diseño para el reciclaje | TAGE",
    "ja": "NIR選別対応の包装：黒いポリ袋と黒い吊り札が選別ラインで消える理由｜TAGE",
    "ko": "NIR 선별 가능한 포장: 검은 비닐봉투와 검은 행택이 선별 라인에서 사라지는 이유 | TAGE",
}
D1 = {
    "zh": "可回收性常在分選線上失效：碳黑膠袋與重墨吊牌吸收近紅外光，被吹進殘渣。怎麼在材質、油墨與吊粒上指定可分選規格，並拿到能驗的報告。",
    "en": "Recyclability often fails at the sorting line: carbon black bags and heavy-ink tags absorb near-infrared light and drop into residue. What to specify and test.",
    "fr": "Le recyclage échoue souvent au tri : sacs en noir de carbone et étiquettes très encrées absorbent le proche infrarouge. Ce qu'il faut spécifier et tester.",
    "es": "El reciclaje suele fallar en el triaje: bolsas con negro de carbono y etiquetas muy entintadas absorben el infrarrojo cercano. Qué especificar y ensayar.",
    "ja": "リサイクルは選別ラインで失われがちです。カーボンブラックの袋と濃印刷の吊り札は近赤外光を吸収し、残渣に落ちます。仕様と試験の決め方を整理します。",
    "ko": "재활용은 선별 라인에서 자주 실패합니다. 카본블랙 비닐봉투와 잉크가 많은 행택은 근적외선을 흡수해 잔재로 떨어집니다. 무엇을 규정하고 시험할지 정리합니다.",
}
CAT1 = {
    "zh": "循環與減量", "en": "Circularity and Reduction", "fr": "Circularité et réduction",
    "es": "Circularidad y reducción", "ja": "循環と削減", "ko": "순환과 감축",
}
H1_1 = {
    "zh": "為什麼黑膠袋與黑吊牌回收不了：近紅外分選的設計規則",
    "en": "Why Black Garment Bags and Hang Tags Get Sorted Out: A Near-Infrared Design Guide",
    "fr": "Pourquoi les sacs et étiquettes noirs sont écartés au tri : le guide proche infrarouge",
    "es": "Por qué las bolsas y etiquetas negras se descartan en el triaje: guía de infrarrojo cercano",
    "ja": "黒いポリ袋と黒い吊り札が選別されない理由：近赤外選別の設計ルール",
    "ko": "검은 비닐봉투와 검은 행택이 선별되지 않는 이유: 근적외선 선별 설계 규칙",
}

BODY1 = [
    ("p", {
        "zh": "再生含量、FSC 紙、可回收聲稱，最後都要過同一道關卡：分選線。近紅外（NIR）分選機以每小時數十噸的速度掃過傳送帶，用大約 900 到 1700 奈米的光判斷每件物品是什麼材質，再由氣嘴吹進對應料槽。碳黑顏料幾乎吸收整個近紅外波段，於是黑膠袋、大面積黑底的吊牌、黑色衣架在機器眼裡等於沒有訊號，直接落進殘渣。這不是回收端不夠努力，而是設計端沒有給機器留下可讀的訊號。",
        "en": "Recycled content, FSC paper and recyclable claims all pass through the same gate: the sorting line. A near-infrared (NIR) sorter scans the belt at tens of tonnes an hour, identifying each item by how it reflects light between roughly 900 and 1700 nanometres, then air jets divert it into the right bunker. Carbon black absorbs almost the whole NIR band, so a black garment bag, a hang tag with heavy black coverage or a black hanger reads as no signal and drops into residue. That is not the recycling sector failing; it is a design that gave the machine nothing to read.",
        "fr": "Contenu recyclé, papier FSC, allégations de recyclabilité : tout passe par la même porte, la ligne de tri. Un trieur proche infrarouge (NIR) balaie le tapis à plusieurs dizaines de tonnes par heure, identifie chaque objet par la façon dont il réfléchit la lumière entre 900 et 1700 nanomètres environ, puis des jets d'air le dévient vers la bonne case. Le noir de carbone absorbe presque toute cette bande : un sac noir, une étiquette à fort encrage noir ou un cintre noir ne renvoient aucun signal et tombent dans les refus. Ce n'est pas un manque d'effort du recyclage, c'est un design qui n'a rien laissé à lire à la machine.",
        "es": "Contenido reciclado, papel FSC y alegaciones de reciclabilidad pasan todos por la misma puerta: la línea de triaje. Un separador de infrarrojo cercano (NIR) recorre la cinta a decenas de toneladas por hora, identifica cada objeto por cómo refleja la luz entre unos 900 y 1700 nanómetros y unos chorros de aire lo desvían a la tolva correcta. El negro de carbono absorbe casi toda esa banda: una bolsa negra, una etiqueta con mucho entintado negro o una percha negra no devuelven señal y caen en el rechazo. No es falta de esfuerzo del reciclaje, es un diseño que no le dio nada que leer a la máquina.",
        "ja": "再生含有率、FSC 紙、リサイクル可能の表示は、最後に同じ関門を通ります。選別ラインです。近赤外（NIR）選別機は毎時数十トンの速度でベルトを走査し、おおよそ 900〜1700 ナノメートルの光の反射で素材を判定し、エアジェットで所定のホッパーへ吹き分けます。カーボンブラックはこの帯域をほぼ全域吸収するため、黒いポリ袋、黒ベタ印刷の吊り札、黒いハンガーは「信号なし」と判定され、残渣に落ちます。リサイクル側の努力不足ではなく、機械に読める信号を残していない設計の問題です。",
        "ko": "재생 함량, FSC 종이, 재활용 가능 표시는 마지막에 같은 관문을 지납니다. 선별 라인입니다. 근적외선(NIR) 선별기는 시간당 수십 톤 속도로 벨트를 훑으며 약 900~1700나노미터 빛의 반사로 소재를 판별하고, 에어젯으로 해당 호퍼에 불어 넣습니다. 카본블랙은 이 대역을 거의 전부 흡수하므로 검은 비닐봉투, 검정 바탕이 넓은 행택, 검은 옷걸이는 '신호 없음'으로 판정되어 잔재로 떨어집니다. 재활용 업계의 노력 부족이 아니라, 기계가 읽을 신호를 남기지 않은 설계의 문제입니다.",
    }),
    ("h2", {
        "zh": "一、分選線看的是光譜，不是顏色",
        "en": "1. The sorting line reads spectra, not colour",
        "fr": "1. La ligne de tri lit un spectre, pas une couleur",
        "es": "1. La línea de triaje lee espectros, no colores",
        "ja": "1. 選別ラインが見ているのは色ではなくスペクトル",
        "ko": "1. 선별 라인이 보는 것은 색이 아니라 스펙트럼",
    }),
    ("p", {
        "zh": "一台 NIR 分選機的核心是一組光譜儀與資料庫：PE、PP、PET、PS、紙與多層複合膜在特定波長上有各自的吸收特徵，機器比對後在毫秒內決定吹或不吹。這意味著三件事直接影響你的輔料能不能被回收：材質是否單一、尺寸是否大於篩孔、以及表面顏料是否讓光譜變形。薄膜類（衣袋、快遞袋）本來就被篩網與風選先挑掉一部分，若再加上碳黑，等於主動放棄包裝這一整條回收路徑。",
        "en": "An NIR sorter is a set of spectrometers plus a library: PE, PP, PET, PS, paper and multilayer laminates each have absorption features at particular wavelengths, and the machine decides in milliseconds whether to fire. Three things therefore decide whether your trim is recoverable at all: whether the material is mono-material, whether the item is larger than the screen apertures, and whether the surface pigment distorts the spectrum. Film items such as garment bags and mailers already lose a share to screens and air classification; adding carbon black abandons the packaging route entirely.",
        "fr": "Un trieur NIR, c'est un ensemble de spectromètres et une bibliothèque : PE, PP, PET, PS, papier et complexes multicouches ont chacun des bandes d'absorption propres, et la machine décide en millisecondes de souffler ou non. Trois éléments déterminent donc la récupérabilité d'un accessoire : le caractère monomatériau, la taille supérieure aux mailles, et l'effet du pigment de surface sur le spectre. Les films — sacs vestes, pochettes d'expédition — perdent déjà une part au crible et à la classification pneumatique ; ajouter du noir de carbone abandonne purement et simplement la filière emballage.",
        "es": "Un separador NIR es un conjunto de espectrómetros y una biblioteca: PE, PP, PET, PS, papel y laminados multicapa tienen bandas de absorción propias y la máquina decide en milisegundos si sopla o no. Tres factores deciden si un complemento es recuperable: que el material sea monomaterial, que la pieza supere la luz de malla y que el pigmento superficial no deforme el espectro. Las películas —bolsas de prenda, sobres de envío— ya pierden una parte en el cribado y la clasificación por aire; añadir negro de carbono abandona del todo la vía de envases.",
        "ja": "NIR 選別機の実体は分光器とライブラリです。PE、PP、PET、PS、紙、多層ラミネートはそれぞれ固有の吸収帯を持ち、機械はミリ秒で吹き分けを決めます。つまり副資材が回収可能かどうかは三つで決まります。単一素材か、篩の目より大きいか、表面の顔料がスペクトルを歪めていないか。衣袋や宅配袋のようなフィルムは、篩と風選の時点ですでに一部が落ちます。そこにカーボンブラックを加えると、包装の回収経路を自ら放棄することになります。",
        "ko": "NIR 선별기의 실체는 분광기와 라이브러리입니다. PE, PP, PET, PS, 종이, 다층 라미네이트는 각각 고유한 흡수대를 가지며 기계는 밀리초 단위로 분사 여부를 결정합니다. 즉 부자재의 회수 가능성은 세 가지로 갈립니다. 단일 소재인지, 체 눈보다 큰지, 표면 안료가 스펙트럼을 왜곡하는지. 의류 비닐봉투나 택배 봉투 같은 필름은 체와 풍력 선별에서 이미 일부가 떨어집니다. 여기에 카본블랙을 더하면 포장 회수 경로를 스스로 포기하는 셈입니다.",
    }),
    ("h2", {
        "zh": "二、碳黑在近紅外裡幾乎等於隱形",
        "en": "2. Carbon black is nearly invisible in the near-infrared",
        "fr": "2. Le noir de carbone est presque invisible dans le proche infrarouge",
        "es": "2. El negro de carbono es casi invisible en el infrarrojo cercano",
        "ja": "2. カーボンブラックは近赤外ではほぼ「見えない」",
        "ko": "2. 카본블랙은 근적외선에서 거의 보이지 않는다",
    }),
    ("p", {
        "zh": "碳黑不是「黑色染料」，而是奈米級碳粒子，它的吸收曲線平坦地覆蓋可見光到近紅外，所以任何波長打上去都被吃掉。白色與本色的 PE、PP 會把光反射回來，機器讀得到；有機顏料調出的黑（市場上叫 NIR 可辨識黑、非碳黑黑）在近紅外有反射窗口，能被讀到。代價是三件事：色相偏藍或偏綠、不同批次的色差更大、單價高出一個檔次且供應商有限。要點是——「NIR 黑」只解決「被讀到」，不解決「這家回收廠收不收薄膜」。",
        "en": "Carbon black is not a dye but a nano-scale carbon particle whose absorption curve runs flat from visible into the near-infrared, so light at any of those wavelengths is simply swallowed. Natural and white PE or PP reflect and can be read; blacks built on organic pigments, sold as NIR-detectable or non-carbon black, keep a reflection window in the NIR and can be read. The price is three things: a blue or green cast, wider lot-to-lot colour variation, and a higher unit cost with fewer suppliers. The point is that NIR black solves being read, not whether that particular plant accepts film at all.",
        "fr": "Le noir de carbone n'est pas un colorant mais une particule de carbone nanométrique dont la courbe d'absorption reste plate du visible au proche infrarouge : toute longueur d'onde de cette plage est absorbée. Le PE ou le PP naturel ou blanc réfléchit et reste lisible ; les noirs à pigments organiques, vendus comme détectables NIR ou non-carbone, conservent une fenêtre de réflexion et sont lisibles. Le prix à payer : une teinte bleutée ou verdâtre, une variabilité inter-lots plus large, et un coût unitaire supérieur avec moins de fournisseurs. L'essentiel : le noir NIR règle la lisibilité, pas l'acceptation des films par l'usine de recyclage.",
        "es": "El negro de carbono no es un colorante sino una partícula de carbono nanométrica cuya curva de absorción es plana desde el visible hasta el infrarrojo cercano, de modo que absorbe cualquier longitud de onda de esa banda. El PE o PP natural o blanco refleja y se puede leer; los negros de pigmentos orgánicos, vendidos como detectables por NIR o libres de carbono, conservan una ventana de reflexión y se leen. El precio son tres cosas: un tono azulado o verdoso, mayor variación de color entre lotes y un coste unitario más alto con menos proveedores. La clave: el negro NIR resuelve que te lean, no que esa planta acepte film.",
        "ja": "カーボンブラックは染料ではなくナノサイズの炭素粒子で、吸収曲線が可視から近赤外まで平坦に続くため、どの波長も吸われます。白や本色の PE・PP は光を反射し、機械に読めます。有機顔料で調色した黒（NIR 検知対応黒、非カーボン黒として売られています）は近赤外に反射の窓があり、読み取れます。代償は三つです。青み・緑みが出る、ロット間の色差が大きい、単価が一段高く供給元が限られる。要点は、NIR 黒は「読まれる」ことを解決するだけで、「その工場がフィルムを受け入れるか」は解決しないということです。",
        "ko": "카본블랙은 염료가 아니라 나노 크기 탄소 입자이며, 흡수 곡선이 가시광에서 근적외선까지 평평하게 이어져 어느 파장이든 흡수됩니다. 흰색이나 본색 PE·PP는 빛을 반사해 기계가 읽습니다. 유기 안료로 만든 검정(NIR 검지 가능 흑, 비카본 흑으로 판매)은 근적외선에 반사 창이 있어 읽힙니다. 대가는 세 가지입니다. 푸른기나 녹색기가 돌고, 로트 간 색차가 크며, 단가가 한 단계 높고 공급처가 적습니다. 핵심은 NIR 흑이 '읽히는 것'만 해결하고, '그 공장이 필름을 받는지'는 해결하지 않는다는 점입니다.",
    }),
    ("h2", {
        "zh": "三、哪些輔料真的會被吹進殘渣",
        "en": "3. Which trims actually get blown into residue",
        "fr": "3. Quels accessoires finissent réellement dans les refus",
        "es": "3. Qué complementos acaban de verdad en el rechazo",
        "ja": "3. 実際に残渣へ吹き飛ばされる副資材はどれか",
        "ko": "3. 실제로 잔재로 불려 가는 부자재는 무엇인가",
    }),
    ("table", (
        [
            {"zh": "輔料", "en": "Trim", "fr": "Accessoire", "es": "Complemento", "ja": "副資材", "ko": "부자재"},
            {"zh": "分選風險", "en": "Sorting risk", "fr": "Risque au tri", "es": "Riesgo en triaje", "ja": "選別リスク", "ko": "선별 위험"},
            {"zh": "可行做法", "en": "Practical fix", "fr": "Solution pratique", "es": "Solución práctica", "ja": "現実的な対策", "ko": "현실적 대응"},
        ],
        [
            [{"zh": "黑色 PE 衣袋（30–50 μm）", "en": "Black PE garment bag (30–50 μm)", "fr": "Sacs veste PE noirs (30–50 μm)", "es": "Bolsa de prenda de PE negra (30–50 μm)", "ja": "黒い PE 衣袋（30〜50 μm）", "ko": "검은 PE 의류 비닐봉투(30~50 μm)"},
             {"zh": "高：碳黑加薄膜，雙重失分", "en": "High: carbon black plus film", "fr": "Élevé : noir de carbone et film", "es": "Alto: negro de carbono y film", "ja": "高：カーボン黒＋フィルムの二重減点", "ko": "높음: 카본블랙+필름 이중 감점"},
             {"zh": "改 NIR 黑母粒、半透明或白色；能改紙就改紙", "en": "Switch to NIR black masterbatch, translucent or white; move to paper where possible", "fr": "Passer au masterbatch NIR, translucide ou blanc ; migrer vers le papier si possible", "es": "Pasar a masterbatch NIR, translúcido o blanco; migrar a papel si se puede", "ja": "NIR 黒マスターバッチ、半透明、白色へ。可能なら紙へ", "ko": "NIR 흑 마스터배치, 반투명 또는 흰색으로. 가능하면 종이로"}],
            [{"zh": "黑底重墨吊牌（PE 覆膜）", "en": "Heavy black hang tag with PE lamination", "fr": "Étiquette noire très encrée avec pelliculage PE", "es": "Etiqueta negra muy entintada con laminado PE", "ja": "黒ベタ＋PE ラミの吊り札", "ko": "검정 바탕+PE 라미네이트 행택"},
             {"zh": "中：紙訊號被覆膜與墨層壓低", "en": "Medium: paper signal suppressed by film and ink", "fr": "Moyen : signal papier atténué par le film et l'encre", "es": "Medio: la señal del papel queda atenuada por el film y la tinta", "ja": "中：紙の信号がラミとインキで減衰", "ko": "중간: 종이 신호가 라미와 잉크로 약화"},
             {"zh": "去覆膜、改水性光油；黑底改局部黑", "en": "Drop the lamination, use water-based varnish, reserve black for accents", "fr": "Supprimer le pelliculage, vernis aqueux, noir en accents seulement", "es": "Quitar el laminado, barniz acuoso, negro solo en acentos", "ja": "ラミを外し水系ニスへ。黒ベタは部分的に", "ko": "라미네이트 제거, 수성 바니시, 검정은 부분 사용"}],
            [{"zh": "黑色衣架（PS/PP）", "en": "Black hanger (PS or PP)", "fr": "Cintre noir (PS ou PP)", "es": "Percha negra (PS o PP)", "ja": "黒いハンガー（PS/PP）", "ko": "검은 옷걸이(PS/PP)"},
             {"zh": "高：硬質但不可讀也進不了料槽", "en": "High: rigid but unreadable, so never diverted", "fr": "Élevé : rigide mais illisible, donc jamais dévié", "es": "Alto: rígido pero ilegible, nunca desviado", "ja": "高：硬質でも読めず、吹き分けられない", "ko": "높음: 경질이나 읽히지 않아 분리되지 않음"},
             {"zh": "NIR 黑或本色素料；優先做回收料牌號", "en": "NIR black or natural resin; specify recycled grades first", "fr": "Noir NIR ou résine naturelle ; privilégier les grades recyclés", "es": "Negro NIR o resina natural; priorizar grados reciclados", "ja": "NIR 黒か本色樹脂。再生グレードを優先", "ko": "NIR 흑 또는 본색 수지. 재생 등급 우선"}],
            [{"zh": "織嘜、洗水標", "en": "Woven and care labels", "fr": "Étiquettes tissées et d'entretien", "es": "Etiquetas tejidas y de cuidado", "ja": "織りネーム・洗濯表示", "ko": "직조 라벨·취급 표시"},
             {"zh": "低：尺寸小，隨衣物進紡織流", "en": "Low: small, follows the garment into textile streams", "fr": "Faible : petits, suivent le vêtement vers la filière textile", "es": "Bajo: pequeños, siguen la prenda hacia la vía textil", "ja": "低：小さく、衣類と一緒に繊維側へ", "ko": "낮음: 작아 의류와 함께 섬유 흐름으로"},
             {"zh": "仍要單一材質；避免混紡標與硬質商標釘", "en": "Keep it mono-material; avoid blended tapes and rigid tag pins", "fr": "Rester monomatériau ; éviter les rubans mélangés et attaches rigides", "es": "Mantener monomaterial; evitar cintas mezcladas y grapas rígidas", "ja": "単一素材を維持。混紡テープや硬質タグピンを避ける", "ko": "단일 소재 유지. 혼방 테이프와 경질 태그핀 회피"}],
            [{"zh": "金屬吊粒、氣眼", "en": "Metal tag pins and eyelets", "fr": "Attaches et œillets métalliques", "es": "Precintos y ojetes metálicos", "ja": "金属タグピン・ハトメ", "ko": "금속 태그핀·아일릿"},
             {"zh": "中：與紙不分離就讓整張吊牌判廢", "en": "Medium: if not separated, the whole tag is downcycled", "fr": "Moyen : sans séparation, toute l'étiquette est déclassée", "es": "Medio: sin separación, toda la etiqueta se degrada", "ja": "中：分離しないと吊り札全体が低級化", "ko": "중간: 분리되지 않으면 행택 전체가 저급화"},
             {"zh": "紙繩加紙夾；或設計成可徒手撕離", "en": "Paper string with a paper clip; or design a hand-tear release", "fr": "Ficelle papier avec clip papier ; ou une découpe détachable à la main", "es": "Cordel de papel con clip de papel; o un precinto desgarrable a mano", "ja": "紙紐＋紙クリップ。手で切り離せる構造も可", "ko": "종이 끈+종이 클립. 손으로 뜯는 구조도 가능"}],
        ],
    )),
    ("h2", {
        "zh": "四、把可回收寫進吊牌的結構，而不是寫在文案裡",
        "en": "4. Build recyclability into the tag, not into the copy",
        "fr": "4. Inscrire la recyclabilité dans la structure, pas dans le texte",
        "es": "4. Poner la reciclabilidad en la estructura, no en el texto",
        "ja": "4. リサイクル性はコピーではなく構造に埋め込む",
        "ko": "4. 재활용성은 문구가 아니라 구조에 넣는다",
    }),
    ("ul", [
        {"zh": "單一材質優先：紙吊牌就用紙與水性塗層，不要 PE 覆膜、不要 PVC 開窗、不要鋁箔。複合結構的「可回收」在分選線上通常不成立。",
         "en": "Mono-material first: a paper tag should be paper plus a water-based coating, with no PE lamination, no PVC window and no aluminium foil. A laminate's recyclable claim rarely survives the sorting line.",
         "fr": "Monomatériau d'abord : une étiquette papier reste papier plus un vernis aqueux, sans pelliculage PE, sans fenêtre PVC, sans aluminium. Une allégation de recyclabilité sur complexe résiste rarement au tri.",
         "es": "Primero monomaterial: una etiqueta de papel debe ser papel más barniz acuoso, sin laminado PE, sin ventana de PVC y sin aluminio. La alegación de reciclable en un laminado rara vez sobrevive al triaje.",
         "ja": "まず単一素材。紙の吊り札は紙＋水系コートとし、PE ラミ、PVC 窓、アルミ箔を避けます。複合構成の「リサイクル可能」は選別ラインでほぼ成立しません。",
         "ko": "먼저 단일 소재. 종이 행택은 종이+수성 코팅이어야 하며 PE 라미네이트, PVC 창, 알루미늄 포일을 피합니다. 복합 구성의 '재활용 가능'은 선별 라인에서 거의 성립하지 않습니다."},
        {"zh": "克重與厚度落在可處理區間：吊牌常用 300–350 g/m²，這個區間的分選與回漿都沒問題；把 350 降到 300 g/m² 還能省紙，但別為了減重降到 200 g/m² 以下，太薄會在傳送帶上被當粉塵與細屑。",
         "en": "Keep the basis weight in a processable band: hang tags usually sit at 300 to 350 g/m², which sorts and repulps fine. Dropping 350 to 300 g/m² saves paper, but do not go below 200 g/m² for weight reduction, because thin stock is screened out as fines.",
         "fr": "Rester dans une plage traitable : une étiquette se situe souvent entre 300 et 350 g/m², ce qui se trie et se désencre correctement. Passer de 350 à 300 g/m² économise du papier, mais ne descendez pas sous 200 g/m² au nom de l'allègement : le grammage trop faible part en fines au crible.",
         "es": "Mantener la gramatura en un rango procesable: una etiqueta suele estar entre 300 y 350 g/m², que se tria y se repulpa bien. Bajar de 350 a 300 g/m² ahorra papel, pero no baje de 200 g/m² por aligerar: el papel fino se pierde como finos en el cribado.",
         "ja": "坪量は処理可能な帯に収めます。吊り札は通常 300〜350 g/m² で、選別も離解も問題ありません。350 から 300 g/m² への減量は紙の節約になりますが、200 g/m² 未満まで下げると篩で微細物として落ちます。",
         "ko": "평량은 처리 가능한 구간에 두십시오. 행택은 보통 300~350 g/m²이며 선별과 해리 모두 문제없습니다. 350에서 300 g/m²로 낮추면 종이가 절약되지만, 감량을 위해 200 g/m² 아래로 내리면 체에서 미세물로 걸러집니다."},
        {"zh": "油墨與光油選低氣味、可脫墨的體系：大豆或水性體系對脫墨較友善；UV 固化墨與厚重金屬墨在回漿時會留下斑點。要的是 INGEDE 方法測試的脫墨評估，不是「環保油墨」四個字。",
         "en": "Choose inks and varnishes that deink: vegetable or water-based systems are friendlier, while UV-cured and heavy metallic inks leave specks in the repulped sheet. What you want is a deinking assessment to INGEDE methods, not the phrase eco ink.",
         "fr": "Choisir des encres et vernis désencrables : les systèmes végétaux ou aqueux sont plus favorables, tandis que les UV et les encres métalliques lourdes laissent des points dans la pâte. Demandez une évaluation de désencrage selon les méthodes INGEDE, pas le mot « encre verte ».",
         "es": "Elija tintas y barnices desentintables: los sistemas vegetales o acuosos son más favorables, mientras que las tintas UV y las metálicas pesadas dejan motas en la pasta. Pida una evaluación de desentintado según métodos INGEDE, no la expresión tinta ecológica.",
         "ja": "インキとニスは脱墨しやすい系を選びます。植物系や水系は有利で、UV 硬化インキや金属インキは離解後に斑点を残します。「環境インキ」という言葉ではなく、INGEDE 法による脱墨評価を求めてください。",
         "ko": "잉크와 바니시는 탈묵이 잘 되는 계를 고르십시오. 식물계나 수성은 유리하고, UV 경화 잉크와 금속 잉크는 해리 후 반점을 남깁니다. '친환경 잉크'라는 말이 아니라 INGEDE 방법에 따른 탈묵 평가를 요구하십시오."},
        {"zh": "吊粒與附件要能徒手分離：紙繩加紙夾是最穩的解；塑料子彈頭吊粒在紙廠屬於雜質，會被整批退。",
         "en": "Make the attachment separable by hand: paper string with a paper clip is the safest answer. A plastic barb is a contaminant at a paper mill and can reject a whole load.",
         "fr": "Rendre l'attache séparable à la main : ficelle papier et clip papier sont la solution la plus sûre. Une attache plastique est un contaminant en papeterie et peut faire refuser un lot entier.",
         "es": "Haga el precinto separable a mano: cordel y clip de papel es la opción más segura. Un precinto plástico es un contaminante en papeleras y puede rechazar un lote completo.",
         "ja": "取付具は手で分離できる構造に。紙紐＋紙クリップが最も安全です。プラスチックのタグピンは製紙工場では異物扱いで、ロット全体が返品になり得ます。",
         "ko": "부착구는 손으로 분리되게 하십시오. 종이 끈+종이 클립이 가장 안전합니다. 플라스틱 태그핀은 제지 공장에서 이물로 취급되어 로트 전체가 반품될 수 있습니다."},
    ]),
    ("h2", {
        "zh": "五、怎麼驗：拿報告，不要拿承諾",
        "en": "5. How to verify: ask for a report, not a promise",
        "fr": "5. Comment vérifier : un rapport, pas une promesse",
        "es": "5. Cómo verificar: un informe, no una promesa",
        "ja": "5. 検証の方法：約束ではなく報告書を取る",
        "ko": "5. 검증 방법: 약속이 아니라 성적서를 받는다",
    }),
    ("p", {
        "zh": "可分選性沒有單一的「通過/不通過」證書，能拿到的是三層文件。第一層是設計準則符合性：RecyClass 的可回收設計指南與 APR 設計指南都按品類給出「可回收 / 有條件 / 不可回收」的判定，供應商可以據此出具符合性聲明。第二層是材料層面的標準：ISO 15270 給塑料廢棄物回收的通則，EN 13430 給包裝材料回收的要求，引用它們是為了把「可回收」變成可審核的條款。第三層才是實驗數據：要求供應商提供 900–1700 奈米波段的反射光譜圖或第三方分選測試報告，並註明測試機構、樣品厚度與顏色。三層缺一層，「可回收」就只是形容詞。",
        "en": "Sortability has no single pass or fail certificate. What you can obtain comes in three layers. The first is design-guideline conformity: the RecyClass design for recycling guidelines and the APR design guide each give a recyclable, conditional or not-recyclable verdict by category, and a supplier can issue a conformity statement against them. The second is the standards layer: ISO 15270 sets general guidelines for plastics waste recovery and EN 13430 sets requirements for packaging recoverable by material recycling, which turn recyclable into an auditable clause. The third is actual data: ask for a reflectance spectrum across 900 to 1700 nanometres, or a third-party sorting test report naming the laboratory, the sample thickness and the colour. Without all three, recyclable is only an adjective.",
        "fr": "La triabilité n'a pas de certificat unique conforme ou non conforme. Ce que vous pouvez obtenir se joue en trois couches. D'abord la conformité aux guides de conception : les lignes directrices RecyClass et l'APR Design Guide donnent un verdict recyclable, sous condition ou non recyclable par catégorie, et un fournisseur peut émettre une déclaration de conformité. Ensuite les normes : ISO 15270 fixe les lignes directrices générales de valorisation des déchets plastiques et EN 13430 les exigences pour les emballages valorisables par recyclage matière, ce qui transforme « recyclable » en clause auditable. Enfin les données : demandez un spectre de réflexion entre 900 et 1700 nanomètres, ou un rapport d'essai de tri tiers nommant le laboratoire, l'épaisseur et la couleur. Sans les trois, « recyclable » n'est qu'un adjectif.",
        "es": "La separabilidad no tiene un certificado único de apto o no apto. Lo que se puede obtener tiene tres capas. La primera es la conformidad con guías de diseño: las guías RecyClass y la APR Design Guide dan un veredicto reciclable, condicional o no reciclable por categoría, y el proveedor puede emitir una declaración de conformidad. La segunda es la capa de normas: ISO 15270 fija las directrices generales de valorización de residuos plásticos y EN 13430 los requisitos de envases valorizables por reciclado material, lo que convierte reciclable en una cláusula auditable. La tercera son los datos: pida un espectro de reflectancia entre 900 y 1700 nanómetros o un informe de ensayo de triaje de terceros que indique laboratorio, espesor y color. Sin las tres, reciclable es solo un adjetivo.",
        "ja": "選別性には「合格・不合格」の単一証明書はありません。入手できるのは三層の書類です。第一層は設計ガイドラインへの適合で、RecyClass の設計ガイドラインと APR Design Guide が品目ごとに「リサイクル可・条件付き・不可」を判定し、供給者は適合宣言を出せます。第二層は規格で、ISO 15270 はプラスチック廃棄物の回収に関する一般指針、EN 13430 は材料リサイクル可能な包装の要求事項を示し、「リサイクル可能」を監査可能な条項に変えます。第三層が実データで、900〜1700 ナノメートルの反射スペクトル、または試験機関・厚さ・色を明記した第三者選別試験報告書を求めてください。三層が揃わなければ「リサイクル可能」は形容詞にすぎません。",
        "ko": "선별성에는 단일 합격·불합격 증명서가 없습니다. 받을 수 있는 것은 세 층의 서류입니다. 첫째는 설계 지침 적합성으로, RecyClass 설계 지침과 APR Design Guide가 품목별로 '재활용 가능·조건부·불가'를 판정하며 공급자는 적합 선언을 발급할 수 있습니다. 둘째는 규격층으로, ISO 15270은 플라스틱 폐기물 회수 일반 지침을, EN 13430은 재질 재활용 가능 포장의 요건을 제시해 '재활용 가능'을 감사 가능한 조항으로 바꿉니다. 셋째가 실데이터로, 900~1700나노미터 반사 스펙트럼 또는 시험기관·두께·색을 명시한 제3자 선별 시험 성적서를 요구하십시오. 세 층이 다 없으면 '재활용 가능'은 형용사일 뿐입니다.",
    }),
    ("h2", {
        "zh": "六、各市場的要求與標示口徑",
        "en": "6. What each market requires, and what to print",
        "fr": "6. Ce que chaque marché exige, et ce qu'il faut imprimer",
        "es": "6. Qué exige cada mercado y qué imprimir",
        "ja": "6. 市場ごとの要求と表示の書き方",
        "ko": "6. 시장별 요구 사항과 표시 문구",
    }),
    ("p", {
        "zh": "歐盟：包裝與包裝廢棄物條例 PPWR（Regulation (EU) 2025/40）把可回收性寫成設計義務，並要求包裝在投放市場時滿足可回收設計標準，成員國的生產者責任費率也會按可回收等級調節——同一隻袋子設計不同，EPR 費率就不同。法國：《反浪費與循環經濟法》（loi AGEC n° 2020-105）要求包裝標示 Triman 分選標誌與材質說明，紙袋與吊牌屬於包裝或印刷品時都在範圍內。西班牙：Ley 7/2022 與 Real Decreto 1055/2022 把包裝生產者責任與標示義務具體化，袋類要進統一分選體系。日本：塑料資源循環促進法（令和3年法律第60号）要求特定塑料使用者減少一次性塑料並採用可分選設計，環境聲稱受景品表示法約束。韓國：包裝材料的 분리배출 표시（分類排放標示）是法定義務，誇大環保表述受 표시광고법 管。中國：再生塑料按 GB/T 40006 系列分級，包裝企業的回收料使用與可回收設計參照《廢塑料綜合利用行業規範條件》與相關 GB/T 標準。",
        "en": "EU: the Packaging and Packaging Waste Regulation, PPWR (Regulation (EU) 2025/40), turns recyclability into a design obligation and requires packaging placed on the market to meet design-for-recycling criteria, while member-state producer responsibility fees are modulated by recyclability grade, so the same bag designed differently carries a different EPR fee. France: the anti-waste and circular economy law (loi AGEC n° 2020-105) requires the Triman sorting mark and material information on packaging, which covers paper bags and printed items within packaging scope. Spain: Ley 7/2022 and Real Decreto 1055/2022 set out producer responsibility and marking duties, and bags must feed the unified sorting system. Japan: the Act on Promotion of Resource Circulation for Plastics (Act No. 60 of 2021) obliges designated plastic users to reduce single-use plastic and adopt sortable design, while environmental claims fall under the Act against Unjustifiable Premiums and Misleading Representations. Korea: the separate-discharge mark on packaging material is a legal duty, and overstated environmental wording is governed by the Act on Fair Labelling and Advertising. China: recycled plastics are graded under the GB/T 40006 series, and recyclability design references the Normative Conditions for the Comprehensive Utilisation of Waste Plastics together with the relevant GB/T standards.",
        "fr": "UE : le règlement sur les emballages et déchets d'emballages PPWR (règlement (UE) 2025/40) fait de la recyclabilité une obligation de conception et exige que les emballages mis sur le marché respectent des critères d'écoconception, les contributions de responsabilité élargie du producteur étant modulées selon la classe de recyclabilité : à sac identique mais conception différente, redevance différente. France : la loi AGEC n° 2020-105 impose le marquage Triman et l'information sur les matériaux, ce qui couvre les sacs papier et les imprimés entrant dans le champ des emballages. Espagne : la Ley 7/2022 et le Real Decreto 1055/2022 fixent la responsabilité du producteur et l'étiquetage, les sacs devant rejoindre la filière de tri unifiée. Japon : la loi sur la promotion de la circulation des ressources plastiques (loi n° 60 de 2021) impose aux utilisateurs désignés de réduire le plastique à usage unique et d'adopter une conception triable ; les allégations environnementales relèvent de la loi contre les primes injustifiables et les représentations trompeuses. Corée : la mention de tri sélectif sur les emballages est une obligation légale et les formulations environnementales exagérées relèvent de la loi sur l'étiquetage et la publicité équitables. Chine : les plastiques recyclés sont classés par la série GB/T 40006 et la conception pour le recyclage se réfère aux conditions normatives d'utilisation globale des déchets plastiques.",
        "es": "UE: el Reglamento sobre envases y residuos de envases PPWR (Reglamento (UE) 2025/40) convierte la reciclabilidad en obligación de diseño y exige que los envases comercializados cumplan criterios de diseño para el reciclado, con tasas de responsabilidad ampliada del productor moduladas por clase de reciclabilidad: la misma bolsa con otro diseño paga otra tasa. Francia: la ley AGEC n° 2020-105 exige la marca Triman y la información de materiales, lo que cubre bolsas de papel e impresos dentro del ámbito de envases. España: la Ley 7/2022 y el Real Decreto 1055/2022 concretan la responsabilidad del productor y el etiquetado, y las bolsas deben entrar en el sistema de triaje unificado. Japón: la ley de promoción de la circulación de recursos plásticos (ley n° 60 de 2021) obliga a los usuarios designados a reducir el plástico de un solo uso y adoptar diseño separable, y las alegaciones ambientales se rigen por la ley contra primas injustificables y representaciones engañosas. Corea: la marca de vertido separado en el material de envase es obligación legal y las expresiones ambientales exageradas se rigen por la ley de etiquetado y publicidad justos. China: los plásticos reciclados se clasifican por la serie GB/T 40006 y el diseño para reciclaje se apoya en las condiciones normativas de utilización integral de residuos plásticos.",
        "ja": "EU：包装・包装廃棄物規則 PPWR（Regulation (EU) 2025/40）はリサイクル性を設計義務とし、市場に出す包装にリサイクル設計基準を求めます。加盟国の生産者責任料率もリサイクル性の等級で変動するため、同じ袋でも設計が違えば EPR 料率が変わります。フランス：循環経済・廃棄物削減法（loi AGEC n° 2020-105）は Triman 分別表示と材質情報を義務づけ、包装の範囲に入る紙袋や印刷物も対象です。スペイン：Ley 7/2022 と Real Decreto 1055/2022 が生産者責任と表示義務を具体化し、袋は統一分別回収に載せる必要があります。日本：プラスチックに係る資源循環の促進等に関する法律（令和3年法律第60号）は特定プラスチック使用事業者にワンウェイ削減と選別可能な設計を求め、環境表示は景品表示法の規制を受けます。韓国：包装材の分別排出表示は法的義務で、誇大な環境表現は表示広告法の対象です。中国：再生プラスチックは GB/T 40006 シリーズで格付けされ、リサイクル設計は廃プラスチック総合利用行業規範条件と関連 GB/T 規格を参照します。",
        "ko": "EU: 포장 및 포장폐기물 규정 PPWR(Regulation (EU) 2025/40)은 재활용성을 설계 의무로 규정하고 시장에 출시되는 포장에 재활용 설계 기준을 요구합니다. 회원국 생산자책임 요율도 재활용 등급에 따라 달라져, 같은 봉투라도 설계가 다르면 EPR 요율이 달라집니다. 프랑스: 자원순환·폐기물감축법(loi AGEC n° 2020-105)은 Triman 분리배출 표시와 재질 정보를 의무화하며, 포장 범위에 드는 종이봉투와 인쇄물도 대상입니다. 스페인: Ley 7/2022와 Real Decreto 1055/2022가 생산자 책임과 표시 의무를 구체화하며 봉투는 통합 분리배출 체계로 가야 합니다. 일본: 플라스틱 자원순환 촉진법(令和3年法律第60号)은 특정 플라스틱 사용사업자에게 일회용 감축과 선별 가능한 설계를 요구하고, 환경 표시는 景品表示法의 규제를 받습니다. 한국: 포장재 분리배출 표시 의무가 법정 의무이며, 과장된 환경 표현은 표시광고법 대상입니다. 중국: 재생 플라스틱은 GB/T 40006 시리즈로 등급화되고, 재활용 설계는 폐플라스틱 종합이용 업종 규범 조건과 관련 GB/T 규격을 참조합니다.",
    }),
    ("callout", {
        "zh": "最能省錢的一步不是換材料，是減墨。把吊牌從滿版黑改成 60% 局部黑、去掉 PE 覆膜、把塑料吊粒換成紙繩紙夾，三件事都不加成本，卻同時改善分選讀取、脫墨與回漿。真正需要加錢的只有 NIR 黑母粒與回收料衣架——那兩項要先確認你的客戶市場有沒有對應的回收流，否則買了可讀性也無處可去。",
        "en": "The cheapest move is not a new material but less ink. Take the tag from full-bleed black to 60 percent spot black, drop the PE lamination and swap the plastic barb for paper string and a paper clip: none of that adds cost, and all three improve NIR reading, deinking and repulping. The only items that genuinely cost more are NIR black masterbatch and recycled-content hangers, and those should wait until you have confirmed a recycling stream exists in the destination market, or you are buying legibility with nowhere to go.",
        "fr": "Le geste le moins coûteux n'est pas un nouveau matériau mais moins d'encre. Passer d'un noir à fond perdu à 60 % de noir en réserve, supprimer le pelliculage PE, remplacer l'attache plastique par ficelle et clip papier : aucun surcoût, et les trois améliorent la lecture NIR, le désencrage et la mise en pâte. Seuls le masterbatch noir NIR et les cintres en recyclé coûtent réellement plus cher, et ils attendront la confirmation d'une filière de recyclage sur le marché de destination.",
        "es": "Lo más barato no es un material nuevo sino menos tinta. Pasar la etiqueta de negro a sangre a un 60 % de negro en zonas, quitar el laminado PE y cambiar el precinto plástico por cordel y clip de papel: nada de eso encarece, y las tres mejoran la lectura NIR, el desentintado y la repulpabilidad. Solo el masterbatch negro NIR y las perchas con reciclado cuestan más, y conviene esperar a confirmar que existe flujo de reciclaje en el mercado destino.",
        "ja": "最も安上がりなのは素材替えではなくインキを減らすことです。吊り札をベタ黒から 60% の部分黒にし、PE ラミを外し、プラ製タグピンを紙紐と紙クリップに替える。どれもコスト増なしで、NIR の読み取り、脱墨、離解が同時に改善します。本当にコストが上がるのは NIR 黒マスターバッチと再生材ハンガーだけで、こちらは仕向国に受け入れ先があると確認してからです。",
        "ko": "가장 저렴한 방법은 소재 교체가 아니라 잉크 줄이기입니다. 행택을 전면 검정에서 60% 부분 검정으로 바꾸고, PE 라미네이트를 없애고, 플라스틱 태그핀을 종이 끈과 종이 클립으로 바꾸십시오. 셋 다 비용이 늘지 않으면서 NIR 판독, 탈묵, 해리를 동시에 개선합니다. 실제로 비용이 오르는 것은 NIR 흑 마스터배치와 재생 소재 옷걸이뿐이며, 이는 목적지 시장에 회수 흐름이 있는지 확인한 뒤에 결정할 일입니다.",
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
        {"zh": "<a href='apparel-packaging-recyclability-guide.html'>服裝包裝的可回收性：從結構開始改</a>",
         "en": "<a href='apparel-packaging-recyclability-guide.html'>Packaging recyclability for apparel: start with structure</a>",
         "fr": "<a href='apparel-packaging-recyclability-guide.html'>Recyclabilité des emballages textiles : commencer par la structure</a>",
         "es": "<a href='apparel-packaging-recyclability-guide.html'>Reciclabilidad del envase textil: empezar por la estructura</a>",
         "ja": "<a href='apparel-packaging-recyclability-guide.html'>アパレル包装のリサイクル性：構造から変える</a>",
         "ko": "<a href='apparel-packaging-recyclability-guide.html'>의류 포장 재활용성: 구조부터 바꾸기</a>"},
        {"zh": "<a href='mono-material-poly-bag-recyclability-design.html'>單一材質膠袋：可回收設計的五個開關</a>",
         "en": "<a href='mono-material-poly-bag-recyclability-design.html'>Mono-material poly bags: five design switches</a>",
         "fr": "<a href='mono-material-poly-bag-recyclability-design.html'>Sacs monomatériau : cinq leviers de conception</a>",
         "es": "<a href='mono-material-poly-bag-recyclability-design.html'>Bolsas monomaterial: cinco palancas de diseño</a>",
         "ja": "<a href='mono-material-poly-bag-recyclability-design.html'>単一素材ポリ袋：設計の五つのスイッチ</a>",
         "ko": "<a href='mono-material-poly-bag-recyclability-design.html'>단일 소재 비닐봉투: 설계 다섯 가지 스위치</a>"},
        {"zh": "<a href='recyclable-hang-tags-deinking-guide.html'>可回收吊牌：脫墨測試與回漿表現</a>",
         "en": "<a href='recyclable-hang-tags-deinking-guide.html'>Recyclable hang tags: deinking tests and repulp performance</a>",
         "fr": "<a href='recyclable-hang-tags-deinking-guide.html'>Étiquettes recyclables : désencrage et mise en pâte</a>",
         "es": "<a href='recyclable-hang-tags-deinking-guide.html'>Etiquetas reciclables: desentintado y repulpado</a>",
         "ja": "<a href='recyclable-hang-tags-deinking-guide.html'>リサイクル可能な吊り札：脱墨試験と離解性</a>",
         "ko": "<a href='recyclable-hang-tags-deinking-guide.html'>재활용 가능 행택: 탈묵 시험과 해리성</a>"},
        {"zh": "<a href='plastic-free-hang-tag-attachment-guide.html'>無塑吊牌掛法：紙繩、棉繩與可拆結構</a>",
         "en": "<a href='plastic-free-hang-tag-attachment-guide.html'>Plastic-free hang tag attachment: paper, cotton and tear-off designs</a>",
         "fr": "<a href='plastic-free-hang-tag-attachment-guide.html'>Attache sans plastique : papier, coton, détachable</a>",
         "es": "<a href='plastic-free-hang-tag-attachment-guide.html'>Sujeción sin plástico: papel, algodón y desgarrable</a>",
         "ja": "<a href='plastic-free-hang-tag-attachment-guide.html'>脱プラの吊り札取付：紙紐・綿紐・切り離し構造</a>",
         "ko": "<a href='plastic-free-hang-tag-attachment-guide.html'>탈플라스틱 행택 부착: 종이 끈·면 끈·분리 구조</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把您的衣袋厚度、吊牌克重與目標市場發給我們，我們回一份可分選規格建議：哪些項目必須改材質、哪些只要減墨或換吊粒、以及每一項應該向供應商索取什麼測試文件。",
            "en": "Send your bag thickness, tag basis weight and destination market, and we return a sortability specification: what must change material, what only needs less ink or a different attachment, and which test document to request for each.",
            "fr": "Envoyez l'épaisseur de vos sacs, le grammage de vos étiquettes et le marché visé : nous renvoyons une spécification de triabilité — ce qui doit changer de matière, ce qui demande seulement moins d'encre ou une autre attache, et quel document exiger.",
            "es": "Envíe el espesor de sus bolsas, la gramatura de sus etiquetas y el mercado destino: devolvemos una especificación de separabilidad, qué debe cambiar de material, qué solo requiere menos tinta u otra sujeción y qué documento pedir.",
            "ja": "袋の厚さ、吊り札の坪量、仕向市場をお送りください。選別性の仕様案を返します。素材を変えるべき項目、インキや取付具だけで足りる項目、そして各項目で取るべき試験書類を整理します。",
            "ko": "봉투 두께, 행택 평량, 목적지 시장을 보내주시면 선별성 사양 제안을 회신합니다. 소재를 바꿔야 할 항목, 잉크나 부착구만 바꾸면 되는 항목, 각 항목에서 요구할 시험 서류를 정리합니다.",
        },
        "btn": {"zh": "索取可分選規格建議", "en": "Request a sortability specification", "fr": "Demander une spécification de triabilité",
                "es": "Pedir una especificación de separabilidad", "ja": "選別性仕様の提案を依頼", "ko": "선별성 사양 제안 요청"},
    }),
]

slug = "nir-sortable-garment-bag-hang-tag"
html = render(BODY1)
html = '  <section class="article-body">\n    <div class="container">\n\n' + html + "\n\n    </div>\n  </section>"
build_page(slug, T1, D1, CAT1, H1_1, M, html, "blog/%s.html" % slug)
print("  EN title len:", len(T1["en"]), "| EN desc len:", len(D1["en"]))
