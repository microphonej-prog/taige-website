# -*- coding: utf-8 -*-
"""2026-12-04 14:00 每日 FAQ（环保×辅料）第二篇：
② 再生紙吊牌的「白」：亮度、螢光增白劑與印刷補白
slug=recycled-hang-tag-brightness-oba
英文主稿 → zh/fr/es/ja/ko 从英文翻译。de/pt 已下线，不生成。
"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
TEMPLATE = "blog/espr-unsold-stock-destruction-ban-trims.html"
OLD_TITLE_ZH = "歐盟 2026 年起禁止銷毀未售服裝：吊牌與包裝供應商要準備什麼｜TAGE"
OLD_SLUG = "espr-unsold-stock-destruction-ban-trims"

M = {
    "zh": "泰閣包裝 · 更新於 2026年12月4日",
    "en": "By TAGE Packaging · Updated December 4, 2026",
    "fr": "Par TAGE Packaging · Mis à jour le 4 décembre 2026",
    "es": "Por TAGE Packaging · Actualizado el 4 de diciembre de 2026",
    "ja": "泰閣包装 · 2026年12月4日更新",
    "ko": "TAGE 패키징 · 2026년 12월 4일 업데이트",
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
    "zh": "再生紙吊牌為什麼看起來灰：亮度、螢光增白劑與補白｜TAGE",
    "en": "Why Recycled Hang Tags Look Grey: Brightness, Optical Brighteners and Custom White Ink | TAGE",
    "fr": "Pourquoi les étiquettes en papier recyclé paraissent grises : brillance, azurants et blanc d'apprêt | TAGE",
    "es": "Por qué las etiquetas de papel reciclado se ven grises: brillo, abrillantadores y blanco de fondo | TAGE",
    "ja": "再生紙の吊り札が灰色に見える理由：白色度・蛍光増白剤・下地白｜TAGE",
    "ko": "재생지 행택이 회색으로 보이는 이유: 백색도·형광증백제·백색 베이스 | TAGE",
}
D1 = {
    "zh": "再生紙吊牌的亮度通常比原生塗佈紙低 5–12 個 ISO 點。怎麼用 ISO 2470 讀數、螢光增白劑與打底白把「灰」變成「暖白」。",
    "en": "Recycled hang tag board reads 5 to 12 ISO points below virgin stock. How ISO 2470 readings, optical brighteners and a white base turn grey into warm white.",
    "fr": "Un carton recyclé se situe souvent 5 à 12 points ISO sous un papier couché vierge. Comment lire l'ISO 2470, gérer les azurants et le blanc d'apprêt pour passer du gris au blanc chaud.",
    "es": "El cartón reciclado suele quedar 5 a 12 puntos ISO por debajo del papel estucado virgen. Cómo usar la lectura ISO 2470, los abrillantadores y el blanco de fondo para pasar del gris al blanco cálido.",
    "ja": "再生紙の吊り札用板紙は、バージン塗工紙より ISO で 5〜12 点低いのが普通です。ISO 2470 の読み方、蛍光増白剤、下地白で「灰色」を「温白」に変える方法を整理します。",
    "ko": "재생지 행택용 판지는 버진 도공지보다 ISO 기준 5~12 포인트 낮은 것이 보통입니다. ISO 2470 판독, 형광증백제, 백색 베이스로 회색을 따뜻한 흰색으로 바꾸는 방법을 정리합니다.",
}
CAT2 = {
    "zh": "環保材料與工藝", "en": "Materials and Processes", "fr": "Matériaux et procédés",
    "es": "Materiales y procesos", "ja": "素材と加工", "ko": "소재와 공정",
}
H1_2 = {
    "zh": "再生紙吊牌的「白」是怎麼來的：亮度、螢光增白劑與補白",
    "en": "Where the Whiteness of a Recycled Hang Tag Comes From",
    "fr": "D'où vient le blanc d'une étiquette en papier recyclé",
    "es": "De dónde viene el blanco de una etiqueta de papel reciclado",
    "ja": "再生紙の吊り札の「白」はどこから来るのか",
    "ko": "재생지 행택의 '흰색'은 어디서 오는가",
}

BODY2 = [
    ("p", {
        "zh": "買家收到再生紙吊牌的樣品，第一句話常是「怎麼灰灰的」。這不是印刷廠偷料，而是纖維本身的物理結果：經過一次以上使用的纖維較短、雜質較多，藍光反射率天生就低。實務上再生板紙的 ISO 亮度常見落在 78 到 85 之間，原生塗佈白卡可以到 92 以上。這 7 到 14 個點的差距，在暖色燈下、放在純白襯衫旁邊時，看起來會被放大。本文說明亮度數字怎麼讀、螢光增白劑為什麼會被品牌禁用清單點名，以及印刷端有哪些補白手段，代價各是多少。",
        "en": "The first reaction to a recycled hang tag sample is usually 'why does it look grey'. That is not a cutting of corners at the printer; it is the fibre. Recycled pulp has shorter fibres and more residual contamination, and it reflects less blue light. In practice recycled board reads roughly 78 to 85 ISO brightness while virgin coated white card reaches 92 or above. That 7 to 14 point gap is amplified under warm shop lighting and next to a pure white shirt. This guide covers how to read the numbers, why optical brighteners get flagged on brand restricted lists, and what the printer can do to compensate — with the cost of each option.",
        "fr": "La première réaction devant un échantillon d'étiquette en papier recyclé est souvent « pourquoi ce gris ». Ce n'est pas une économie de l'imprimeur, c'est la fibre : une pâte recyclée a des fibres plus courtes et plus d'impuretés, et réfléchit moins la lumière bleue. En pratique, un carton recyclé se situe autour de 78 à 85 de brillance ISO, un carte blanche couchée vierge atteint 92 et plus. Cet écart de 7 à 14 points s'amplifie sous un éclairage chaud et à côté d'une chemise blanche. Ce guide explique comment lire les chiffres, pourquoi les azurants optiques figurent sur les listes de substances restreintes des marques, et ce que l'imprimeur peut faire pour compenser, avec le coût de chaque option.",
        "es": "La primera reacción ante una muestra de etiqueta de papel reciclado suele ser «por qué se ve gris». No es un ahorro de la imprenta, es la fibra: la pasta reciclada tiene fibras más cortas y más impurezas y refleja menos luz azul. En la práctica, el cartón reciclado se sitúa entre 78 y 85 de brillo ISO, mientras un cartulina blanca estucada virgen llega a 92 o más. Esa diferencia de 7 a 14 puntos se amplifica con luz cálida y junto a una camisa blanca. Esta guía explica cómo leer las cifras, por qué los abrillantadores ópticos aparecen en las listas de sustancias restringidas de las marcas y qué puede hacer el impresor para compensar, con el coste de cada opción.",
        "ja": "再生紙の吊り札サンプルを見た最初の一言は、たいてい「なぜ灰色なのか」です。印刷会社が手を抜いているのではなく、繊維の問題です。再生パルプは繊維が短く夾雑物が多く、青い光の反射が本質的に少なくなります。実務では再生板紙の ISO 白色度はおおむね 78〜85、バージンの塗工白板紙は 92 以上です。この 7〜14 点の差は、暖色照明の下や真っ白なシャツの隣で拡大して見えます。本稿では数値の読み方、蛍光増白剤がブランドの制限物質リストで指摘される理由、印刷側の補白手段とそのコストを整理します。",
        "ko": "재생지 행택 샘플을 받은 첫 반응은 대개 '왜 회색이지'입니다. 인쇄사가 원가를 줄인 것이 아니라 섬유 때문입니다. 재생 펄프는 섬유가 짧고 잔류 이물이 많아 청색광 반사가 본래 적습니다. 실무에서 재생 판지의 ISO 백색도는 대략 78~85, 버진 도공 백판지는 92 이상입니다. 이 7~14 포인트 차이는 따뜻한 조명 아래, 순백 셔츠 옆에서 더 크게 보입니다. 이 글은 수치를 읽는 법, 형광증백제가 브랜드 제한물질 목록에 오르는 이유, 인쇄 측의 백색 보정 수단과 각 비용을 정리합니다.",
    }),
    ("h2", {
        "zh": "一、亮度不是白度：兩個儀器讀數與一個切 UV 的動作",
        "en": "1. Brightness is not whiteness: two readings and one UV-cut",
        "fr": "1. La brillance n'est pas la blancheur : deux lectures et un filtre UV",
        "es": "1. El brillo no es la blancura: dos lecturas y un filtro UV",
        "ja": "1. 白色度は「白さ」ではない：二つの測定値と UV カット",
        "ko": "1. 백색도는 '하얀 정도'가 아니다: 두 판독값과 UV 컷",
    }),
    ("p", {
        "zh": "紙廠報的「亮度」是 ISO 2470 的藍光反射率，以 457 奈米波長、D65 光源測得，數值越高越偏藍白。它只反映藍光這一段，不反映偏黃或偏紅，所以還需要 ISO 5631 的 CIELAB 數值：L* 是明度，b* 正值偏黃，負值偏藍。一張亮度 84、b* 為 +3 的再生紙，和一張亮度 84、b* 為 -1 的紙，肉眼感受差很多——前者就是買家說的「灰」。再補一個動作：同一張紙用含 UV 與切 UV 兩種條件各測一次 ISO 2470，兩個讀數的差就是螢光增白劑的貢獻。這個差值大於約 2 點，就代表這張紙的「白」有相當部分靠增白劑撐著，見光久了會回黃。",
        "en": "The brightness a mill quotes is ISO 2470 blue reflectance, measured at 457 nanometres under D65, so a higher number means a bluer white. It only describes the blue end of the spectrum and says nothing about yellow or red cast, which is why you also want ISO 5631 CIELAB values: L* for lightness, b* positive for yellow and negative for blue. A recycled sheet at 84 brightness with b* of +3 and another at 84 with b* of -1 look very different to the eye — the first is what the buyer calls grey. Then add one measurement: run ISO 2470 twice on the same sheet, once with UV included and once with a UV-cut filter. The gap between the two readings is the optical brightener's contribution. If that gap exceeds roughly 2 points, a good part of the whiteness is being held up by the brightener, and it will drift back towards yellow with light exposure.",
        "fr": "La brillance annoncée par la papeterie est la réflectance bleue ISO 2470, mesurée à 457 nanomètres sous D65 : plus le chiffre est élevé, plus le blanc tire vers le bleu. Elle ne décrit que l'extrémité bleue du spectre et ne dit rien d'une dominante jaune ou rouge, d'où l'intérêt des valeurs CIELAB ISO 5631 : L* pour la clarté, b* positif pour le jaune, négatif pour le bleu. Une feuille recyclée à 84 de brillance avec b* +3 et une autre à 84 avec b* -1 ne se ressemblent pas à l'œil : la première est ce que l'acheteur appelle gris. Ajoutez une mesure : deux lectures ISO 2470 sur la même feuille, l'une avec UV, l'autre avec filtre coupe-UV. L'écart correspond à la contribution de l'azurant optique. Au-delà d'environ 2 points, une bonne part du blanc tient à l'azurant, et la feuille jaunira à la lumière.",
        "es": "El brillo que declara la fábrica es la reflectancia azul ISO 2470, medida a 457 nanómetros bajo D65: cuanto más alto, más azulado el blanco. Solo describe el extremo azul del espectro y no dice nada de un tono amarillo o rojo, de ahí que convenga pedir también los valores CIELAB ISO 5631: L* para la luminosidad, b* positivo para amarillo y negativo para azul. Una hoja reciclada de 84 de brillo con b* +3 y otra de 84 con b* -1 no se parecen a la vista: la primera es la que el comprador llama gris. Añada una medición: dos lecturas ISO 2470 en la misma hoja, una con UV y otra con filtro que corte el UV. La diferencia es la contribución del abrillantador óptico. Si supera unos 2 puntos, buena parte del blanco depende del abrillantador y la hoja amarilleará con la luz.",
        "ja": "製紙会社が示す「白色度」は ISO 2470 の青色反射率で、457 ナノメートル、D65 光源で測ります。数値が高いほど青白い白です。スペクトルの青側だけを見ており、黄ばみや赤みは分からないため、ISO 5631 の CIELAB 値も必要です。L* は明度、b* は正で黄、負で青です。白色度 84・b* +3 の再生紙と、84・b* -1 の紙は目に全く違って見え、前者が買い手の言う「灰色」です。さらにもう一つ、同じ紙を UV あり／UV カットの二条件で ISO 2470 測定してください。二つの差が蛍光増白剤の寄与です。差がおおよそ 2 点を超えるなら、白さの相当部分を増白剤が支えており、光で黄ばみに戻ります。",
        "ko": "제지사가 제시하는 '백색도'는 ISO 2470 청색 반사율로, 457나노미터 D65 광원에서 측정합니다. 숫자가 높을수록 푸른 흰색입니다. 스펙트럼의 청색 영역만 보므로 누런 기나 붉은 기는 알 수 없고, 그래서 ISO 5631 CIELAB 값도 필요합니다. L*는 명도, b*는 양수면 노랑, 음수면 파랑입니다. 백색도 84에 b* +3인 재생지와 84에 b* -1인 종이는 눈에 전혀 다르게 보이며, 전자가 구매자가 말하는 '회색'입니다. 한 가지를 더 하십시오. 같은 종이를 UV 포함과 UV 컷 두 조건으로 ISO 2470 측정하면 두 값의 차이가 형광증백제 기여분입니다. 차이가 대략 2포인트를 넘으면 흰색의 상당 부분을 증백제가 지탱하는 것이고, 빛을 받으면 누렇게 돌아갑니다.",
    }),
    ("h2", {
        "zh": "二、螢光增白劑：合法，但常被品牌清單點名",
        "en": "2. Optical brighteners: legal, but frequently restricted",
        "fr": "2. Azurants optiques : légaux, souvent restreints",
        "es": "2. Abrillantadores ópticos: legales, pero a menudo restringidos",
        "ja": "2. 蛍光増白剤：合法だが、しばしば制限される",
        "ko": "2. 형광증백제: 합법이지만 자주 제한된다",
    }),
    ("p", {
        "zh": "螢光增白劑（OBA，多為二苯乙烯衍生物）的作用是把 400 奈米以下的紫外光吸收後，以 430 到 450 奈米的藍光重新放出，補掉紙的黃，看起來就白。它在歐盟並非 REACH 禁用物質，但品牌端的化學品清單與紡織化學品管理體系（ZDHC MRSL 這類整合清單所代表的方向）常把這類助劑列為需申報或限制的項目，原因不是急性毒性，而是遷移與環境持久性。實務結論：當客戶要求「無螢光增白」時，不要只問紙廠「有沒有加」，而要索取「切 UV 的亮度讀數」與助劑聲明，兩者對得上才算數。反過來，若客戶只要求「看起來白」，用增白劑是成本最低的路，但要在打樣確認書上寫明「含光學增白劑，長期光照可能回黃」，避免日後爭議。",
        "en": "Optical brighteners, mostly stilbene derivatives, absorb ultraviolet light below 400 nanometres and re-emit it as blue light around 430 to 450 nanometres, cancelling the paper's yellow cast. They are not banned under REACH, but brand chemical lists and textile chemical management schemes — the direction represented by consolidated lists such as the ZDHC MRSL — often require them to be declared or restricted, not because of acute toxicity but because of migration and environmental persistence. The practical conclusion: when a customer asks for 'no optical brightener', do not just ask the mill whether they added it; ask for the UV-cut brightness reading plus an auxiliary declaration, and check that the two agree. Conversely, if the client only wants the tag to look white, brightener is the cheapest route, but state it in the sample approval: contains optical brightener, may yellow under prolonged light exposure.",
        "fr": "Les azurants optiques, surtout des dérivés du stilbène, absorbent l'ultraviolet sous 400 nanomètres et le réémettent en bleu vers 430 à 450 nanomètres, ce qui annule la dominante jaune. Ils ne sont pas interdits par REACH, mais les listes chimiques des marques et les systèmes de gestion des produits chimiques textiles — la direction que représentent les listes consolidées du type ZDHC MRSL — demandent souvent de les déclarer ou de les restreindre, non pour toxicité aiguë mais pour migration et persistance environnementale. Conclusion pratique : quand un client exige « sans azurant », ne demandez pas seulement à la papeterie si elle en a ajouté ; exigez la lecture de brillance avec filtre coupe-UV et une déclaration des auxiliaires, et vérifiez la cohérence. À l'inverse, si le client veut seulement que l'étiquette paraisse blanche, l'azurant est la voie la moins chère, mais inscrivez-le sur le bon d'approbation : contient un azurant optique, jaunissement possible sous exposition prolongée.",
        "es": "Los abrillantadores ópticos, en su mayoría derivados del estilbeno, absorben ultravioleta por debajo de 400 nanómetros y lo reemiten como azul en torno a 430-450 nanómetros, cancelando el tono amarillo. No están prohibidos por REACH, pero las listas químicas de las marcas y los sistemas de gestión química textil —la dirección que representan listas consolidadas como la ZDHC MRSL— suelen exigir declararlos o restringirlos, no por toxicidad aguda sino por migración y persistencia ambiental. Conclusión práctica: si el cliente pide «sin abrillantador», no pregunte solo a la fábrica si lo añadió; pida la lectura de brillo con filtro UV y una declaración de auxiliares, y compruebe que coincidan. Al contrario, si solo quiere que la etiqueta parezca blanca, el abrillantador es la vía más barata, pero déjelo escrito en la aprobación de muestra: contiene abrillantador óptico, puede amarillear con exposición prolongada.",
        "ja": "蛍光増白剤（OBA、多くはスチルベン誘導体）は 400 ナノメートル以下の紫外線を吸収し、430〜450 ナノメートルの青として再放出して紙の黄ばみを打ち消します。REACH で禁止された物質ではありませんが、ブランドの化学物質リストや繊維化学品管理の枠組み（ZDHC MRSL のような統合リストが示す方向）では、申告や制限の対象になることが多いです。理由は急性毒性ではなく、移行と環境残留性です。実務的な結論として、客先が「蛍光増白剤なし」を求めたら、製紙会社に「入れたか」と聞くだけでなく、UV カットでの白色度測定値と助剤の宣言を求め、両者が一致するか確認します。逆に「白く見えればよい」なら増白剤が最も安い手段ですが、サンプル承認書に「光学増白剤を含む、長期の光曝露で黄変の可能性」と明記します。",
        "ko": "형광증백제(OBA, 대부분 스틸벤 유도체)는 400나노미터 이하 자외선을 흡수해 430~450나노미터 청색으로 다시 내보내 종이의 누런 기를 상쇄합니다. REACH에서 금지된 물질은 아니지만, 브랜드 화학물질 목록과 섬유 화학물질 관리 체계(ZDHC MRSL 같은 통합 목록이 대표하는 방향)에서는 신고 또는 제한 대상으로 두는 경우가 많습니다. 이유는 급성 독성이 아니라 이행과 환경 잔류성입니다. 실무 결론은 이렇습니다. 고객이 '형광증백제 없음'을 요구하면 제지사에 '넣었는지'만 묻지 말고, UV 컷 백색도 판독값과 조제 선언을 요구해 두 값이 맞는지 확인하십시오. 반대로 '하얗게만 보이면 된다'면 증백제가 가장 저렴한 길이지만, 샘플 승인서에 '광학 증백제 함유, 장기 광노출 시 황변 가능'이라고 적어 두어야 합니다.",
    }),
    ("h2", {
        "zh": "三、印刷端的三種補白，與各自的回收代價",
        "en": "3. Three ways to add white at the press, and what each costs in recycling",
        "fr": "3. Trois façons d'ajouter du blanc, et leur coût en recyclage",
        "es": "3. Tres formas de añadir blanco y su coste en reciclaje",
        "ja": "3. 印刷側の三つの補白と、それぞれのリサイクル代价",
        "ko": "3. 인쇄 측 백색 보정 세 가지와 각각의 재활용 비용",
    }),
    ("ul", [
        {"zh": "打底白（opaque white base）：先用高遮蓋白墨整面打底再印彩色，白度最接近樣品，代價是油墨量約增加一倍，而且滿版白底在脫墨測試（INGEDE Method 11 這類評估）上會拉低分數，回漿時白墨碎片容易變成可見斑點。",
         "en": "An opaque white base: flood the sheet with high-hiding white, then print colour over it. It gets closest to the approved sample, but it roughly doubles ink laydown, and a full-surface white base lowers the score in deinkability assessment of the INGEDE Method 11 type — white ink fragments tend to survive repulping as visible specks.",
         "fr": "Un blanc d'apprêt opaque : encrer toute la surface en blanc très couvrant, puis imprimer la couleur. C'est le plus proche du specimen approuvé, mais la charge d'encre double à peu près, et un blanc à fond perdu fait chuter la note de désencrabilité au sens de la méthode INGEDE 11 : des fragments de blanc ressortent en taches visibles après remise en pâte.",
         "es": "Blanco de fondo opaco: imprimir toda la superficie con blanco de alto cubrimiento y luego el color. Es lo más cercano a la muestra aprobada, pero casi duplica la carga de tinta, y un blanco a sangre baja la nota de desentintado del tipo INGEDE Method 11: los fragmentos de blanco sobreviven al repulpado como motas visibles.",
         "ja": "下地白（高隠蔽の白インキで全面を塗ってから色を刷る）。承認サンプルに最も近づきますが、インキ量がほぼ倍になり、ベタ白の下地は INGEDE Method 11 のような脱墨性評価の点数を下げます。離解後に白インキ片が斑点として残りやすいためです。",
         "ko": "백색 베이스(고차폐 백색 잉크로 전면을 깔고 색을 인쇄). 승인 샘플에 가장 가깝지만 잉크 사용량이 거의 두 배가 되고, 전면 백색 베이스는 INGEDE Method 11 같은 탈묵성 평가 점수를 떨어뜨립니다. 해리 후 백색 잉크 조각이 반점으로 남기 쉽습니다."},
        {"zh": "專白（spot white）：只在圖案或文字背後局部打白，油墨量增加有限，脫墨負擔小，是多數品牌視覺與可回收性之間最平衡的做法。",
         "en": "Spot white: lay white only behind the logo or the text block. Ink use rises modestly, the deinking load stays low, and for most brands this is the best balance between look and recyclability.",
         "fr": "Blanc en réserve : n'encrer en blanc que derrière le logo ou le bloc de texte. La consommation d'encre augmente modérément, la charge de désencrage reste faible, et c'est pour la plupart des marques le meilleur compromis entre rendu et recyclabilité.",
         "es": "Blanco en reserva: imprimir blanco solo detrás del logotipo o del bloque de texto. La tinta sube moderadamente, la carga de desentintado sigue baja, y para la mayoría de marcas es el mejor equilibrio entre aspecto y reciclabilidad.",
         "ja": "スポット白。ロゴや文字ブロックの背後だけに白を置きます。インキ量の増加は控えめで脱墨負荷も小さく、多くのブランドにとって見た目とリサイクル性の最良のバランスです。",
         "ko": "스팟 화이트. 로고나 텍스트 블록 뒤에만 백색을 깝니다. 잉크 증가가 완만하고 탈묵 부담이 작아, 대부분 브랜드에서 외관과 재활용성의 균형이 가장 좋습니다."},
        {"zh": "不補白，改設計：把再生紙的暖色調當成設計語言，用深墨、燙金或壓凹做對比。零油墨成本、零回收代價，但需要品牌方接受「自然色」而不是「純白」。",
         "en": "No white at all — design around it: treat the warm tone of recycled stock as the design language and build contrast with dense ink, foil or an emboss. Zero ink cost, zero recycling penalty, but the brand has to accept 'natural' instead of 'pure white'.",
         "fr": "Pas de blanc du tout — composer avec : faire du ton chaud du papier recyclé un parti pris et chercher le contraste par l'encre dense, le foil ou le gaufrage. Coût d'encre nul, aucune pénalité de recyclage, mais la marque doit accepter le « naturel » plutôt que le « blanc pur ».",
         "es": "Sin blanco: convertir el tono cálido del papel reciclado en lenguaje de diseño y buscar contraste con tinta densa, foil o relieve. Cero coste de tinta, cero penalización de reciclaje, pero la marca debe aceptar el «natural» en lugar del «blanco puro».",
         "ja": "白を足さず、設計で解決する。再生紙の暖色をデザイン言語として扱い、濃いインキ、箔、エンボスでコントラストを作ります。インキ代もリサイクル負荷もゼロですが、ブランドが「純白」ではなく「自然色」を受け入れる必要があります。",
         "ko": "백색을 넣지 않고 설계로 해결합니다. 재생지의 따뜻한 색을 디자인 언어로 삼고 진한 잉크, 박, 엠보스로 대비를 만듭니다. 잉크비와 재활용 부담이 모두 0이지만, 브랜드가 '순백' 대신 '내추럴'을 받아들여야 합니다."},
    ]),
    ("h2", {
        "zh": "四、選料對照表：白度、鬆厚度與成本方向",
        "en": "4. Stock selection: whiteness, bulk and cost direction",
        "fr": "4. Choix du support : blancheur, main et sens du coût",
        "es": "4. Elección del soporte: blancura, volumen y coste",
        "ja": "4. 用紙選定：白色度・嵩高さ・コストの方向",
        "ko": "4. 용지 선택: 백색도·벌키·비용 방향",
    }),
    ("table", (
        [
            {"zh": "紙種", "en": "Stock", "fr": "Support", "es": "Soporte", "ja": "用紙", "ko": "용지"},
            {"zh": "ISO 亮度（典型）", "en": "ISO brightness (typical)", "fr": "Brillance ISO (typique)", "es": "Brillo ISO (típico)", "ja": "ISO 白色度（典型）", "ko": "ISO 백색도(통상)"},
            {"zh": "鬆厚度與剛度", "en": "Bulk and stiffness", "fr": "Main et rigidité", "es": "Volumen y rigidez", "ja": "嵩と剛度", "ko": "벌키와 강성"},
            {"zh": "適合什麼", "en": "Best for", "fr": "Pour quoi", "es": "Para qué", "ja": "向く用途", "ko": "적합한 용도"},
        ],
        [
            [
                {"zh": "未漂再生板（牛皮色）", "en": "Unbleached recycled board", "fr": "Carton recyclé non blanchi", "es": "Cartón reciclado sin blanquear", "ja": "未晒再生板紙", "ko": "미표백 재생 판지"},
                {"zh": "約 25–35", "en": "about 25–35", "fr": "environ 25–35", "es": "unos 25–35", "ja": "約 25〜35", "ko": "약 25~35"},
                {"zh": "鬆厚度高，同一克重下最挺", "en": "High bulk, stiffest at equal weight", "fr": "Main élevée, le plus rigide à grammage égal", "es": "Volumen alto, el más rígido a igual gramaje", "ja": "嵩が高く、同坪量で最も腰が強い", "ko": "벌키가 높아 같은 평량에서 가장 뻣뻣함"},
                {"zh": "自然風、復古品牌、可省補白", "en": "Natural look, heritage brands, no white needed", "fr": "Style naturel, marques patrimoniales, sans blanc", "es": "Estilo natural, marcas clásicas, sin blanco", "ja": "ナチュラル系、老舗ブランド、白不要", "ko": "내추럴, 헤리티지 브랜드, 백색 불필요"},
            ],
            [
                {"zh": "漂白再生塗佈白卡", "en": "Bleached recycled coated white card", "fr": "Carte blanche couchée recyclée", "es": "Cartulina blanca estucada reciclada", "ja": "晒し再生塗工白板紙", "ko": "표백 재생 도공 백판지"},
                {"zh": "約 80–88", "en": "about 80–88", "fr": "environ 80–88", "es": "unos 80–88", "ja": "約 80〜88", "ko": "약 80~88"},
                {"zh": "鬆厚度中等，需升克重補剛度", "en": "Medium bulk, add grammage for stiffness", "fr": "Main moyenne, augmenter le grammage", "es": "Volumen medio, subir gramaje", "ja": "嵩は中程度、坪量で補う", "ko": "벌키 중간, 평량으로 보강"},
                {"zh": "再生含量聲稱＋品牌視覺", "en": "Recycled claim with brand visuals", "fr": "Allégation recyclée et identité visuelle", "es": "Alegación reciclada y visual de marca", "ja": "再生率表示とブランド表現", "ko": "재생 함량 표시와 브랜드 비주얼"},
            ],
            [
                {"zh": "原生 FSC 塗佈白卡", "en": "Virgin FSC coated white card", "fr": "Carte blanche couchée FSC vierge", "es": "Cartulina blanca estucada FSC virgen", "ja": "バージン FSC 塗工白板紙", "ko": "버진 FSC 도공 백판지"},
                {"zh": "約 92–96", "en": "about 92–96", "fr": "environ 92–96", "es": "unos 92–96", "ja": "約 92〜96", "ko": "약 92~96"},
                {"zh": "最挺、白度最高", "en": "Stiffest, whitest", "fr": "Le plus rigide et le plus blanc", "es": "El más rígido y blanco", "ja": "最も腰が強く白い", "ko": "가장 뻣뻣하고 흰색"},
                {"zh": "高單價款、需要純白對色", "en": "Premium lines needing pure white", "fr": "Gammes premium exigeant un blanc pur", "es": "Líneas premium que exigen blanco puro", "ja": "純白が必要な高級品番", "ko": "순백이 필요한 프리미엄 라인"},
            ],
            [
                {"zh": "竹漿／農業廢棄物紙", "en": "Bamboo or agricultural residue paper", "fr": "Papier bambou ou résidus agricoles", "es": "Papel de bambú o residuos agrícolas", "ja": "竹パルプ・農業残渣紙", "ko": "대나무·농업 부산물 종이"},
                {"zh": "約 70–80", "en": "about 70–80", "fr": "environ 70–80", "es": "unos 70–80", "ja": "約 70〜80", "ko": "약 70~80"},
                {"zh": "鬆厚度變異大，先試模切", "en": "Variable bulk — trial the die-cut first", "fr": "Main variable — tester la découpe d'abord", "es": "Volumen variable: probar el troquel antes", "ja": "嵩のばらつき大、まず抜き型試験", "ko": "벌키 편차 큼, 금형 시험 먼저"},
                {"zh": "故事性強、深色印刷較穩", "en": "Strong story, safer with dark print", "fr": "Fort récit, plus sûr en impression foncée", "es": "Buen relato, más seguro con tinta oscura", "ja": "物語性が強く、濃色印刷が無難", "ko": "스토리 강점, 진한 인쇄가 안정적"},
            ],
        ]
    )),
    ("h2", {
        "zh": "五、各市場的標示與法規接口",
        "en": "5. Where local rules touch the tag",
        "fr": "5. Où les règles locales touchent l'étiquette",
        "es": "5. Dónde tocan las normas locales",
        "ja": "5. 各国規制と吊り札の接点",
        "ko": "5. 각국 규정과 행택의 접점",
    }),
    ("p", {
        "zh": "歐盟的包裝與包裝廢棄物條例（règlement (UE) 2025/40，PPWR）把可回收性與再生含量變成設計要求，紙質吊牌若與塑膠吊粒、PE 覆膜黏在一起，2030 年前後的評級會被拉低，這是選料時就該算進去的成本。法國 AGEC 之下，分類標誌與 étiquetage 要求把材質與處置方式寫清楚，fiche produit 上也要能對上。西班牙的 RD 1055/2022 管包裝標示與重量申報，含塑膠的吊粒要單獨列。日本方面，吊牌本身多屬「容器包裝」之外的印刷物，但《容器包装リサイクル法》的再商品化義務落在包裝袋上；吊牌若附洗水標，仍受《家庭用品品質表示法》與 JIS L 0001 洗濯表示規範，用紙克重一律以 g/m² 溝通。韓國依《자원의 절약과 재활용촉진에 관한 법률》要求包裝材質與結構的減量評估，環保字樣受《표시광고법》約束。中國這邊，亮度檢測走 GB/T 7974，纖維成分與洗護標示依 GB 5296.4。",
        "en": "Europe's packaging and packaging waste regulation, PPWR (EU) 2025/40, turns recyclability and recycled content into design requirements: a paper tag bonded to a plastic barb and a PE laminate will be graded down towards 2030, and that is a cost to price at the stock-selection stage. Under France's AGEC, the Triman sorting mark and the labelling duty require material and disposal to be stated clearly, and the product sheet has to match. Spain's RD 1055/2022 governs packaging marking and weight declaration, with plastic barbs declared separately. In Japan a hang tag is usually printed matter rather than container packaging, so the recycling obligation under the Containers and Packaging Recycling Act falls on the bag; a tag carrying care symbols still answers to the Household Goods Quality Labelling Act and JIS L 0001, and paper weight is discussed in g/m². Korea's Act on the Promotion of Saving and Recycling of Resources requires reduction assessment of packaging material and structure, while environmental wording falls under the fair labelling and advertising act. In China, brightness is tested to GB/T 7974 and fibre content plus care labelling follow GB 5296.4.",
        "fr": "Le règlement européen sur les emballages (PPWR, règlement (UE) 2025/40) transforme recyclabilité et contenu recyclé en exigences de conception : une étiquette papier collée à un clip plastique et complexée PE sera dégradée à l'horizon 2030, et c'est un coût à intégrer au choix du support. Sous AGEC, la signalétique Triman et l'obligation d'étiquetage imposent d'indiquer matière et filière, et la fiche produit doit être cohérente. Le RD 1055/2022 espagnol encadre le marquage des emballages et la déclaration de poids, les clips plastiques étant déclarés à part. Au Japon, une étiquette est généralement un imprimé et non un emballage : l'obligation de recyclage de la loi sur le recyclage des contenants pèse sur le sac ; une étiquette portant des symboles d'entretien relève de la loi sur l'étiquetage des biens de consommation et de JIS L 0001, le grammage s'exprimant en g/m². En Corée, la loi sur l'économie et le recyclage des ressources impose une évaluation de réduction des matériaux et structures, les mentions environnementales relevant de la loi sur la publicité. En Chine, la brillance se mesure selon GB/T 7974 et la composition suit GB 5296.4.",
        "es": "El reglamento europeo de envases (PPWR, Reglamento (UE) 2025/40) convierte reciclabilidad y contenido reciclado en requisitos de diseño: una etiqueta de papel pegada a un precinto plástico y laminada con PE perderá nota hacia 2030, y ese es un coste a incluir al elegir soporte. Bajo AGEC, la señalización Triman y la obligación de etiquetado exigen indicar material y vía de gestión, y la ficha de producto debe coincidir. El RD 1055/2022 español regula el marcado de envases y la declaración de peso, con los precintos plásticos declarados aparte. En Japón la etiqueta suele ser impreso y no envase, por lo que la obligación de reciclaje recae en la bolsa; una etiqueta con símbolos de cuidado sigue sujeta a la ley de etiquetado de bienes de consumo y a JIS L 0001, y el gramaje se expresa en g/m². En Corea, la ley de ahorro y reciclaje de recursos exige evaluación de reducción de materiales y estructuras, y las menciones ambientales se rigen por la ley de publicidad. En China, el brillo se mide según GB/T 7974 y la composición sigue GB 5296.4.",
        "ja": "EU の包装規則（PPWR、Regulation (EU) 2025/40）はリサイクル性と再生含有率を設計要件に変えます。紙の吊り札をプラスチックのタグピンや PE ラミネートと貼り合わせたままにすると、2030 年前後に評価が下がり、これは用紙選定の段階で織り込むべきコストです。フランスの AGEC では Triman 表示と étiquetage（表示義務）が素材と処理経路の明記を求め、fiche produit も整合させる必要があります。スペインの RD 1055/2022 は包装表示と重量申告を定め、プラ製タグピンは別建てで申告します。日本では吊り札は通常「容器包装」ではなく印刷物で、再商品化義務は袋側に掛かります。ただし洗濯表示を伴う吊り札は家庭用品品質表示法と JIS L 0001 の対象で、坪量は g/m² でやり取りします。韓国は資源の節約と再生利用促進に関する法律が資材・構造の減量評価を求め、環境文言は 표시광고법 の対象です。中国では白色度を GB/T 7974 で測り、繊維組成と取扱表示は GB 5296.4 に従います。",
        "ko": "EU 포장 규정(PPWR, Regulation (EU) 2025/40)은 재활용성과 재생 함량을 설계 요건으로 바꿉니다. 종이 행택을 플라스틱 태그핀, PE 라미네이트와 붙여 두면 2030년 전후 평가가 낮아지며, 이는 용지 선택 단계에서 계산해야 할 비용입니다. 프랑스 AGEC에서는 Triman 분리배출 표시와 étiquetage(표시 의무)가 재질과 처리 경로를 명확히 적도록 하고 fiche produit도 일치해야 합니다. 스페인 RD 1055/2022는 포장 표시와 중량 신고를 규율하며 플라스틱 태그핀은 별도로 신고합니다. 일본에서 행택은 보통 용기포장이 아니라 인쇄물이므로 재상품화 의무는 봉투에 걸립니다. 다만 취급 표시가 붙는 행택은 家庭用品品質表示法과 JIS L 0001의 대상이고, 평량은 g/m²로 소통합니다. 한국은 자원의 절약과 재활용촉진에 관한 법률이 자재·구조의 감량 평가를 요구하고, 환경 문구는 표시광고법의 적용을 받습니다. 중국은 백색도를 GB/T 7974로 측정하고 섬유 조성과 취급 표시는 GB 5296.4를 따릅니다.",
    }),
    ("callout", {
        "zh": "「100% 再生紙」只有在整張紙的纖維都是消費後回收时才成立，塗佈層、黏合劑與增白劑不算纖維，但仍要在 FSC 或回收聲明裡說明來源。若用 FSC Mix Credit，吊牌上只能寫 FSC 規定的字樣與授權碼，不能自己改成「100% FSC」。兩個字樣都不要憑印象寫，照供應商提供的授權文字抄。",
        "en": "'100% recycled paper' holds only when every fibre is post-consumer recovered; coatings, binders and brighteners are not fibre but still have to be described in the FSC or recycled claim. With FSC Mix Credit you may print only the wording and licence code FSC specifies — you cannot rewrite it as '100% FSC'. Copy the authorised wording from your supplier rather than typing it from memory.",
        "fr": "« 100 % papier recyclé » ne tient que si toutes les fibres sont post-consommation ; couchage, liants et azurants ne sont pas des fibres mais doivent être décrits dans l'allégation FSC ou recyclée. En FSC Mix Credit, vous n'imprimez que la formulation et le code de licence prévus par FSC — pas de réécriture en « 100 % FSC ». Recopiez le texte autorisé fourni par le fournisseur.",
        "es": "«100 % papel reciclado» solo se sostiene si todas las fibras son posconsumo; el estucado, los ligantes y los abrillantadores no son fibra pero deben describirse en la alegación FSC o de reciclado. Con FSC Mix Credit solo puede imprimirse la fórmula y el código de licencia que FSC especifica: no se reescribe como «100 % FSC». Copie el texto autorizado del proveedor.",
        "ja": "「100% 再生紙」は、繊維がすべてポストコンシューマー由来のときだけ成立します。塗工層、バインダー、増白剤は繊維ではありませんが、FSC や再生表示の中で説明が必要です。FSC Mix Credit の場合、印刷できるのは FSC が定める文言とライセンスコードだけで、「100% FSC」に書き換えてはいけません。記憶で書かず、供給者が提供する認可文言をそのまま使ってください。",
        "ko": "'100% 재생지'는 섬유 전부가 소비 후 회수 재생일 때만 성립합니다. 도공층, 바인더, 증백제는 섬유가 아니지만 FSC 또는 재생 표시에서 설명해야 합니다. FSC Mix Credit이면 FSC가 정한 문구와 라이선스 코드만 인쇄할 수 있고 '100% FSC'로 바꿔 쓸 수 없습니다. 기억으로 쓰지 말고 공급사가 제공한 승인 문구를 그대로 쓰십시오.",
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
        {"zh": "<a href='fsc-certified-hang-tags.html'>FSC 認證吊牌：CoC 鏈與授權碼怎麼用</a>",
         "en": "<a href='fsc-certified-hang-tags.html'>FSC certified hang tags: the CoC chain and licence code</a>",
         "fr": "<a href='fsc-certified-hang-tags.html'>Étiquettes FSC : chaîne CoC et code de licence</a>",
         "es": "<a href='fsc-certified-hang-tags.html'>Etiquetas FSC: cadena CoC y código de licencia</a>",
         "ja": "<a href='fsc-certified-hang-tags.html'>FSC 認証吊り札：CoC の連鎖とライセンスコード</a>",
         "ko": "<a href='fsc-certified-hang-tags.html'>FSC 인증 행택: CoC 사슬과 라이선스 코드</a>"},
        {"zh": "<a href='hang-tag-paper-types.html'>吊牌紙種全覽：從塗佈白卡到再生板</a>",
         "en": "<a href='hang-tag-paper-types.html'>Hang tag paper types: coated card to recycled board</a>",
         "fr": "<a href='hang-tag-paper-types.html'>Papiers d'étiquettes : du couché au carton recyclé</a>",
         "es": "<a href='hang-tag-paper-types.html'>Papeles para etiquetas: del estucado al cartón reciclado</a>",
         "ja": "<a href='hang-tag-paper-types.html'>吊り札の用紙一覧：塗工白板紙から再生板紙まで</a>",
         "ko": "<a href='hang-tag-paper-types.html'>행택 용지 총람: 도공 백판지부터 재생 판지까지</a>"},
        {"zh": "<a href='recyclable-hang-tags-deinking-guide.html'>可回收吊牌：脫墨測試與回漿表現</a>",
         "en": "<a href='recyclable-hang-tags-deinking-guide.html'>Recyclable hang tags: deinking tests and repulp performance</a>",
         "fr": "<a href='recyclable-hang-tags-deinking-guide.html'>Étiquettes recyclables : désencrage et mise en pâte</a>",
         "es": "<a href='recyclable-hang-tags-deinking-guide.html'>Etiquetas reciclables: desentintado y repulpado</a>",
         "ja": "<a href='recyclable-hang-tags-deinking-guide.html'>リサイクル可能な吊り札：脱墨試験と離解性</a>",
         "ko": "<a href='recyclable-hang-tags-deinking-guide.html'>재활용 가능 행택: 탈묵 시험과 해리성</a>"},
        {"zh": "<a href='zdhc-mrsl-apparel-trims-guide.html'>ZDHC MRSL 與輔料化學品管理</a>",
         "en": "<a href='zdhc-mrsl-apparel-trims-guide.html'>ZDHC MRSL and trim chemical management</a>",
         "fr": "<a href='zdhc-mrsl-apparel-trims-guide.html'>ZDHC MRSL et gestion chimique des accessoires</a>",
         "es": "<a href='zdhc-mrsl-apparel-trims-guide.html'>ZDHC MRSL y gestión química de complementos</a>",
         "ja": "<a href='zdhc-mrsl-apparel-trims-guide.html'>ZDHC MRSL と副資材の化学物質管理</a>",
         "ko": "<a href='zdhc-mrsl-apparel-trims-guide.html'>ZDHC MRSL과 부자재 화학물질 관리</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把您的品牌色樣、紙種偏好與目標市場發給我們，我們回一份選料建議：在這個價位上能拿到多少亮度、需不需要打底白、以及要附哪些聲明與授權文字。",
            "en": "Send your brand colour target, paper preference and destination market, and we return a stock recommendation: how much brightness is achievable at that price point, whether a white base is needed, and which declarations and licensed wording to attach.",
            "fr": "Envoyez votre cible couleur, votre support préféré et le marché visé : nous renvoyons une recommandation de papier — quelle brillance est atteignable à ce prix, faut-il un blanc d'apprêt, et quelles déclarations et mentions sous licence joindre.",
            "es": "Envíe su color objetivo, el soporte preferido y el mercado destino: devolvemos una recomendación de papel, qué brillo es alcanzable a ese precio, si hace falta blanco de fondo y qué declaraciones y textos con licencia adjuntar.",
            "ja": "ブランドの目標色、用紙のご希望、仕向市場をお送りください。用紙提案を返します。その価格帯で出せる白色度、下地白の要否、添付すべき宣言と認可文言をまとめます。",
            "ko": "브랜드 목표 색상, 선호 용지, 목적지 시장을 보내주시면 용지 제안을 회신합니다. 그 가격대에서 확보 가능한 백색도, 백색 베이스 필요 여부, 첨부할 선언과 승인 문구를 정리합니다.",
        },
        "btn": {"zh": "索取選料建議", "en": "Request a stock recommendation", "fr": "Demander une recommandation papier",
                "es": "Pedir una recomendación de papel", "ja": "用紙提案を依頼", "ko": "용지 제안 요청"},
    }),
]

slug = "recycled-hang-tag-brightness-oba"
html = render(BODY2)
html = '  <section class="article-body">\n    <div class="container">\n\n' + html + "\n\n    </div>\n  </section>"
build_page(slug, T1, D1, CAT2, H1_2, M, html, "blog/%s.html" % slug)
print("  EN title len:", len(T1["en"]), "| EN desc len:", len(D1["en"]))
