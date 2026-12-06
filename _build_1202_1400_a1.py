# -*- coding: utf-8 -*-
"""2026-12-02 14:00 每日 FAQ（环保×辅料）第一篇：
① rPET 缝纫线：再生含量证据链与缝强验收（环保材料与工艺）
slug=recycled-polyester-sewing-thread-guide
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


# ══════════════════════ 文章一：rPET 缝纫线 ══════════════════════
T1 = {
    "zh": "rPET 縫紉線：再生含量怎麼證明、縫強怎麼驗｜TAGE",
    "en": "Recycled Polyester Sewing Thread: Custom Sourcing and Seam Tests | TAGE",
    "fr": "Fil à coudre en polyester recyclé : approvisionnement et essais | TAGE",
    "es": "Hilo de coser de poliéster reciclado: suministro y ensayos | TAGE",
    "ja": "再生ポリエステル縫い糸：調達と縫い目強度の検証｜TAGE",
    "ko": "재생 폴리에스터 봉제사: 조달과 봉제 강도 검증 | TAGE",
}
D1 = {
    "zh": "再生聚酯縫紉線的證據鏈怎麼建：GRS 交易憑證與品質平衡、rPET 縫強掉多少、ISO 2062 與 ISO 13935-2 該驗哪一項，以及能印在吊牌上的說法。",
    "en": "Recycled polyester sewing thread: how GRS transaction certificates work, where rPET loses seam strength, ISO 13935-2 testing and the claims you can print.",
    "fr": "Fil à coudre en polyester recyclé : certificats de transaction GRS, perte de résistance des coutures, essai ISO 13935-2 et allégations imprimables.",
    "es": "Hilo de coser de poliéster reciclado: certificados de transacción GRS, pérdida de resistencia en costura, ensayo ISO 13935-2 y alegaciones imprimibles.",
    "ja": "再生ポリエステル縫い糸の証明連鎖：GRS 取引証明書とマスバランス、縫い目強度の低下幅、ISO 13935-2 の試験、表示できる表現を整理します。",
    "ko": "재생 폴리에스터 봉제사의 증빙 체계: GRS 거래 인증서와 매스밸런스, 봉제 강도 저하 폭, ISO 13935-2 시험, 표시할 수 있는 문구를 정리합니다.",
}
CAT1 = {
    "zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux durables",
    "es": "Materiales sostenibles", "ja": "環境配慮素材と加工", "ko": "친환경 소재와 공정",
}
H1_1 = {
    "zh": "縫線裡的再生料：rPET 縫紉線怎麼驗、怎麼證明",
    "en": "The Recycled Thread Behind the Seam: rPET Sewing Thread, Tested and Documented",
    "fr": "Le fil recyclé derrière la couture : rPET, essais et preuves",
    "es": "El hilo reciclado detrás de la costura: rPET, ensayos y pruebas",
    "ja": "縫い目の向こうにある再生糸：rPET 縫い糸の試験と証明",
    "ko": "박음질 뒤의 재생사: rPET 봉제사의 시험과 증빙",
}

BODY1 = [
    ("p", {
        "zh": "再生聚酯縫紉線已經成為歐美服裝訂單的默認要求。現在的問題不是供應商能不能做，而是兩件事：圓錐上的再生含量能不能拿出文件，縫強在量產後還過不過。作為在東莞四家合作工廠協調輔料的供應方，我們每週都在報 rPET 線，摩擦幾乎都集中在這兩處——證書鏈，以及第一批大貨前沒人要、出事後才要的縫強報告。",
        "en": "Recycled polyester sewing thread is now the default ask on European and North American apparel programs. The question is no longer whether a supplier can offer it, but two things: whether the recycled content on the cone can be documented, and whether the seam still passes after bulk production. Quoting rPET thread every week from Dongguan, we see the friction in the same two places: the certificate chain, and the seam strength report nobody requests until the first bulk shipment fails.",
        "fr": "Le fil à coudre en polyester recyclé est devenu la demande par défaut des programmes européens et nord-américains. La question n'est plus de savoir si un fournisseur peut en proposer, mais si le contenu recyclé de la bobine est documentable et si la couture tient encore après la production en série. Nous chiffrons du fil rPET chaque semaine depuis Dongguan, et les frictions se concentrent aux mêmes endroits : la chaîne de certificats et le rapport de résistance de couture que personne ne demande avant le premier lot défaillant.",
        "es": "El hilo de coser de poliéster reciclado se ha vuelto el requisito por defecto en los programas europeos y norteamericanos. La pregunta ya no es si un proveedor puede ofrecerlo, sino si el contenido reciclado del cono se puede documentar y si la costura sigue pasando tras la producción en serie. Cotizamos hilo rPET cada semana desde Dongguan y la fricción aparece siempre en los mismos dos puntos: la cadena de certificados y el informe de resistencia de costura que nadie pide hasta que falla el primer lote.",
        "ja": "再生ポリエステル縫い糸は、欧米のアパレル発注では既定の要件になりました。論点は「供給できるか」ではなく、コーンの再生含有率を書類で示せるか、量産後に縫い目が基準を満たすかです。東莞で毎週 rPET 糸を見積もっている立場では、摩擦はいつも同じ二点に集まります。証明書の連鎖と、初回量産が問題を起こすまで誰も求めない縫い目強度の報告書です。",
        "ko": "재생 폴리에스터 봉제사는 유럽·북미 의류 발주에서 기본 요구가 되었습니다. 문제는 공급 가능성이 아니라 두 가지입니다. 콘의 재생 함량을 서류로 증명할 수 있는지, 그리고 양산 후에도 봉제 강도가 기준을 통과하는지. 둥관에서 매주 rPET사를 견적하는 입장에서 마찰은 늘 같은 두 곳에 있습니다. 인증서 체계와, 첫 양산이 실패하기 전에는 아무도 요구하지 않는 봉제 강도 성적서입니다.",
    }),
    ("h2", {
        "zh": "一、線裡的再生聚酯從哪來",
        "en": "1. Where the recycled polyester in a thread actually comes from",
        "fr": "1. D'où vient réellement le polyester recyclé d'un fil",
        "es": "1. De dónde viene realmente el poliéster reciclado de un hilo",
        "ja": "1. 糸の中の再生ポリエステルはどこから来るのか",
        "ko": "1. 실속의 재생 폴리에스터는 어디서 오는가",
    }),
    ("p", {
        "zh": "縫紉線是加捻的多股長絲，多數是 100% 聚酯，少數與棉芯紡。再生版本通常來自消費後 PET 瓶片熔紡，或來自厂内消費前長絲廢料的再造粒。化學解聚的原料存在，但在 40/2 以下的細度上量少價高。三條供應路線在稽核時表現完全不同：",
        "en": "A sewing thread is a twisted multifilament yarn, usually 100% polyester, sometimes corespun with cotton. The recycled version is normally melt-spun from post-consumer PET bottle flake, or regranulated from pre-consumer filament waste inside the mill. Chemically depolymerised feedstock exists but is scarce and expensive at counts finer than 40/2. The three routes behave completely differently under audit:",
        "fr": "Un fil à coudre est un fil multifilament torsadé, généralement 100 % polyester, parfois retors avec du coton. La version recyclée est le plus souvent filée à partir de flocons de PET post-consommation, ou régranulée à partir de déchets de filament pré-consommation de l'usine. La matière chimiquement dépolymérisée existe mais reste rare et chère en finesse inférieure à 40/2. Les trois filières se comportent très différemment en audit :",
        "es": "Un hilo de coser es un hilado multifilamento torcido, normalmente 100 % poliéster, a veces retorcido con algodón. La versión reciclada suele hilarse a partir de escamas de PET posconsumo, o regranularse a partir de residuo de filamento preconsumo de la propia fábrica. La materia químicamente despolimerizada existe, pero escasea y encarece por debajo de 40/2. Las tres rutas se comportan de forma muy distinta en auditoría:",
        "ja": "縫い糸は撚りをかけたマルチフィラメント糸で、多くはポリエステル 100%、一部は綿芯です。再生版は通常、使用済み PET ボトルのフレークを溶融紡糸したもの、または工場内の使用前フィラメント屑を再ペレット化したものです。化学解重合の原料も存在しますが、40/2 より細い番手では量が少なく高価です。三つの供給経路は監査で全く異なる挙動をします。",
        "ko": "봉제사는 연사를 꼰 멀티필라멘트사로, 대개 폴리에스터 100%이며 일부는 면 심사입니다. 재생 버전은 보통 사용 후 PET 병 플레이크를 용융 방사하거나, 공장 내 사용 전 필라멘트 폐사를 재펠릿화한 것입니다. 화학 해중합 원료도 있지만 40/2보다 가는 번수에서는 양이 적고 비쌉니다. 세 경로는 감사에서 전혀 다르게 작동합니다.",
    }),
    ("ul", [
        {"zh": "瓶到線的機械再生：GRS 線最常見的路線。要看的是指名到具體批次的交易憑證（TC），不是工厂的範圍證書（SC）——後者只證明体系存在，不證明這一櫃線的來源。",
         "en": "Bottle-to-thread mechanical recycling: the usual route for GRS thread. Ask for a transaction certificate naming the specific lot, not the mill's scope certificate, which proves the system exists but not where this carton came from.",
         "fr": "Recyclage mécanique bouteille-fil : la filière habituelle du fil GRS. Demandez un certificat de transaction nommant le lot précis, pas le certificat de portée de l'usine, qui prouve l'existence du système mais pas l'origine de ce carton.",
         "es": "Reciclado mecánico de botella a hilo: la ruta habitual del hilo GRS. Pida un certificado de transacción que nombre el lote concreto, no el certificado de alcance de la fábrica, que prueba que el sistema existe pero no el origen de esta caja.",
         "ja": "ボトルから糸への機械リサイクル：GRS 糸で最も一般的な経路です。求めるべきは特定ロットを示す取引証明書（TC）で、工場の範囲証明書（SC）ではありません。SC は仕組みの存在を示すだけで、この箱の由来は示しません。",
         "ko": "병-실 기계적 재활용: GRS사에서 가장 흔한 경로입니다. 요구할 것은 특정 로트를 명시한 거래 인증서(TC)이며, 공장의 범위 인증서(SC)가 아닙니다. SC는 체계의 존재를 증명할 뿐 이 카톤의 출처를 증명하지 않습니다."},
        {"zh": "消費前長絲廢料：價格更好，但再生含量常以整厂品質平衡計算。只在你書面接受品質平衡（mass balance）時才成立，否則「這批線含 100% 再生」是站不住的。",
         "en": "Pre-consumer filament waste: better priced, but the recycled content is often mass balance across the whole site. It only holds if the brand accepts mass balance in writing; otherwise 'this lot is 100% recycled' does not stand.",
         "fr": "Déchets de filament pré-consommation : meilleur prix, mais le contenu recyclé relève souvent d'un bilan matière à l'échelle du site. Cela ne tient que si la marque accepte le bilan matière par écrit ; sinon « ce lot est 100 % recyclé » ne résiste pas.",
         "es": "Residuo de filamento preconsumo: mejor precio, pero el contenido reciclado suele calcularse por balance de masas de toda la planta. Solo se sostiene si la marca acepta el balance de masas por escrito; si no, «este lote es 100 % reciclado» no resiste.",
         "ja": "使用前フィラメント屑：価格は有利ですが、再生含有率は工場全体のマスバランスで計上されることが多いです。ブランドがマスバランスを書面で認める場合にのみ成立し、そうでなければ「このロットは 100% 再生」は通りません。",
         "ko": "사용 전 필라멘트 폐사: 가격은 유리하지만 재생 함량이 공장 전체 매스밸런스로 계산되는 경우가 많습니다. 브랜드가 매스밸런스를 서면으로 수용할 때만 성립하며, 아니면 '이 로트는 100% 재생'은 통하지 않습니다."},
        {"zh": "化學解聚：強力與原生料相同，但供應有限、溢價在高位。報價前先要原料聲明，別把它當成常規選項。",
         "en": "Chemical depolymerisation: tenacity matches virgin, but availability is limited and the premium sits at the high end. Get the feedstock declaration before you quote it as an option.",
         "fr": "Dépolymérisation chimique : ténacité équivalente au vierge, mais disponibilité limitée et prime élevée. Exigez la déclaration de matière première avant d'en faire une option.",
         "es": "Despolimerización química: tenacidad igual al virgen, pero disponibilidad limitada y prima alta. Exija la declaración de materia prima antes de ofrecerla como opción.",
         "ja": "化学解重合：強度はバージン同等ですが供給が限られ、割高です。標準選択肢として提示する前に原料宣言を取得してください。",
         "ko": "화학 해중합: 강도는 신소재와 같지만 공급이 제한적이고 프리미엄이 높습니다. 표준 옵션으로 제시하기 전에 원료 선언을 받으십시오."},
    ]),
    ("h2", {
        "zh": "二、再生料對縫強做了什麼",
        "en": "2. What recycled content does to seam performance",
        "fr": "2. Ce que le contenu recyclé fait à la résistance de couture",
        "es": "2. Qué hace el contenido reciclado a la resistencia de costura",
        "ja": "2. 再生原料が縫い目強度に与える影響",
        "ko": "2. 재생 원료가 봉제 강도에 미치는 영향",
    }),
    ("p", {
        "zh": "機械再生會縮短分子鏈，強力通常下降。以 ISO 2062 測單紗斷裂強力，品質好的 rPET 線一般比原生同規格低 5–10%，細度越細差距越大。這不是不用它的理由，而是必須指定測試的理由：要的是用你實際面料做的 ISO 13935-2 縫強報告，不是通用面料的報告——縫口是線、針距、面料三者組成的系統。",
        "en": "Mechanical recycling shortens the polymer chain, so tenacity usually drops. Measured as single-end breaking force to ISO 2062, a good rPET thread lands 5 to 10 percent below the virgin equivalent, and the gap widens as the count gets finer. That is not a reason to avoid it; it is a reason to specify the test. Ask for a seam strength report to ISO 13935-2 on your actual shell fabric, not a generic one, because the seam is a system of thread, stitch density and fabric.",
        "fr": "Le recyclage mécanique raccourcit la chaîne polymère, donc la ténacité baisse. Mesurée en force de rupture du fil seul selon ISO 2062, un bon fil rPET se situe 5 à 10 % sous l'équivalent vierge, l'écart s'aggravant avec la finesse. Ce n'est pas un motif d'exclusion mais de spécification : exigez un rapport de résistance de couture selon ISO 13935-2 sur votre tissu réel, pas sur un tissu générique, car la couture est un système fil + densité de points + tissu.",
        "es": "El reciclado mecánico acorta la cadena polimérica, así que la tenacidad baja. Medida como fuerza de rotura de hilo individual según ISO 2062, un buen hilo rPET queda un 5 a 10 % por debajo del virgen equivalente, y la brecha crece al afinar el título. No es motivo para descartarlo sino para especificar el ensayo: exija un informe de resistencia de costura según ISO 13935-2 sobre su tejido real, no uno genérico, porque la costura es un sistema de hilo, densidad de puntada y tejido.",
        "ja": "機械リサイクルは高分子鎖を短くするため、強力は低下します。ISO 2062 の単糸引張強さで見ると、良質な rPET 糸はバージン同等品より 5〜10% 低く、番手が細いほど差が広がります。避ける理由ではなく、試験を指定する理由です。求めるのは実際の表地で取った ISO 13935-2 の縫い目強度報告であり、汎用生地の報告ではありません。縫い目は糸・針目密度・生地の系だからです。",
        "ko": "기계적 재활용은 고분자 사슬을 짧게 해 강도가 보통 낮아집니다. ISO 2062 단사 인장강도로 보면 양호한 rPET사는 신소재 동급 대비 5~10% 낮고, 번수가 가늘수록 격차가 커집니다. 피할 이유가 아니라 시험을 지정할 이유입니다. 필요한 것은 실제 겉감으로 시험한 ISO 13935-2 봉제 강도 성적서이며, 범용 원단 성적서가 아닙니다. 봉제선은 실·바늘땀 밀도·원단의 계이기 때문입니다.",
    }),
    ("callout", {
        "zh": "打樣前我們固定用這條經驗值：針距保持 12–14 針/英吋；中厚梭織把針號降一級（100/16 改 90/14，即針徑 1.0 mm 改 0.9 mm）；高速機台指定潤滑或黏結處理。我們見到的 rPET 縫口失效，多數是針熱與磨損，不是拉力不夠。",
        "en": "The rule we use before sampling: keep stitch density at 12 to 14 stitches per inch, drop one needle size on mid-weight wovens from 100/16 to 90/14 (1.0 mm to 0.9 mm), and specify a bonded or lubricated finish where the machine runs fast. Most rPET seam failures we see are needle heat and abrasion, not insufficient tensile strength.",
        "fr": "Notre règle avant échantillonnage : garder 12 à 14 points par pouce, descendre d'un numéro d'aiguille sur tissu mi-lourd de 100/16 à 90/14 (1,0 mm à 0,9 mm), et spécifier une finition liée ou lubrifiée à grande vitesse. La plupart des ruptures de couture rPET que nous voyons viennent de l'échauffement de l'aiguille et de l'abrasion, pas d'un manque de résistance.",
        "es": "La regla que usamos antes de muestrear: mantener 12 a 14 puntadas por pulgada, bajar un número de aguja en tejidos de peso medio de 100/16 a 90/14 (1,0 mm a 0,9 mm) y especificar acabado ligado o lubricado en máquinas rápidas. La mayoría de fallos de costura con rPET que vemos son calor de aguja y abrasión, no falta de resistencia.",
        "ja": "試作前の経験則です。針目密度は 12〜14 針/インチ、中厚の織物では針番手を 100/16 から 90/14（1.0 mm から 0.9 mm）へ一段下げ、高速機ではボンド加工または潤滑加工を指定します。私たちが見る rPET の縫い目破断は、引張強度不足ではなく針熱と摩耗が主因です。",
        "ko": "샘플 전 고정 기준입니다. 바늘땀 밀도 12~14바늘/인치, 중간 두께 직물은 바늘 호수를 100/16에서 90/14(1.0 mm에서 0.9 mm)로 한 단계 낮추고, 고속기에는 본딩 또는 윤활 가공을 지정합니다. 저희가 보는 rPET 봉제 실패는 대부분 인장강도 부족이 아니라 바늘 열과 마모입니다.",
    }),
    ("p", {
        "zh": "第二個影響是伸長率。同細度下 rPET 長絲的伸長常略高於原生料，在輕薄面料上會改變起皺表現。做女裝上衣用的嫘縈或細針織時，一定要在真實面料上試縫再確認色，不要只看線的規格表。",
        "en": "The second-order effect is elongation. At the same count, rPET filament often elongates slightly more than virgin, which changes pucker behaviour on lightweight fabrics. On a viscose top or a fine jersey, sew the real fabric before approving the colour; do not rely on the thread datasheet alone.",
        "fr": "L'effet de second ordre est l'allongement. À finesse égale, le filament rPET s'allonge souvent un peu plus que le vierge, ce qui modifie le froncement sur tissus légers. Sur une viscose ou un jersey fin, cousez le tissu réel avant de valider la couleur ; ne vous fiez pas à la fiche technique du fil.",
        "es": "El efecto de segundo orden es el alargamiento. A igual título, el filamento rPET suele alargarse algo más que el virgen, lo que cambia el fruncido en tejidos ligeros. En una viscosa de blusa o un punto fino, cosa el tejido real antes de aprobar el color; no se fíe solo de la ficha del hilo.",
        "ja": "二次的な影響は伸度です。同じ番手では rPET フィラメントの伸びがバージンよりやや大きく、薄地で皺（パッカリング）の出方が変わります。レーヨンのトップスや細番手ジャージでは、色承認の前に実地で縫って確認してください。糸のスペック表だけを信用しないことです。",
        "ko": "이차 효과는 신도입니다. 같은 번수에서 rPET 필라멘트는 신소재보다 신도가 약간 커서 얇은 원단에서 퍼커링 양상이 달라집니다. 레이온 상의나 세밀한 저지에서는 색 승인 전에 실제 원단으로 봉제해 확인하십시오. 실 사양서만 믿지 마십시오.",
    }),
    ("h2", {
        "zh": "三、色差與耐洗：rPET 的隱性成本",
        "en": "3. Colour and wash fastness: the hidden cost of rPET",
        "fr": "3. Couleur et solidité au lavage : le coût caché du rPET",
        "es": "3. Color y solidez al lavado: el coste oculto del rPET",
        "ja": "3. 色差と洗濯堅牢度：rPET の隠れたコスト",
        "ko": "3. 색차와 세탁 견뢰도: rPET의 숨은 비용",
    }),
    ("p", {
        "zh": "再生原料的批次色差更大，因為瓶片不是單一聚合物牌號。對一條要對色的線來說，這才是真正的成本驅動：更多實驗室打樣、更多備料批號、零售燈光下才暴露的色差風險。規格裡要寫耐洗色牢度按 ISO 105-C06、在你洗標標示的溫度下測，貼身穿著的再加 ISO 105-E04 耐汗漬；色差容差寫成 DEcmc 或 dE2000，「目視一致」不是可驗收的規格。",
        "en": "Recycled feedstock varies more between lots because bottle flake is not a single polymer grade. For a thread that must match a dyed shell, that is the real cost driver: more lab dips, more lots held, and a mismatch that only appears under retail lighting. Specify colour fastness to domestic laundering per ISO 105-C06 at the temperature printed on your care label, add perspiration fastness per ISO 105-E04 for skin-contact garments, and express the colour tolerance in DEcmc or dE2000. 'Visually matched' is not an acceptance criterion.",
        "fr": "La matière recyclée varie davantage d'un lot à l'autre, car le flocon de bouteille n'est pas une seule nuance de polymère. Pour un fil qui doit s'accorder à un tissu teint, c'est le vrai moteur de coût : plus de teintures d'essai, plus de lots immobilisés, et des écarts qui n'apparaissent qu'en lumière de magasin. Spécifiez la solidité des couleurs au lavage domestique selon ISO 105-C06 à la température indiquée sur l'étiquette d'entretien, ajoutez la solidité à la sueur selon ISO 105-E04 pour les vêtements portés à même la peau, et exprimez la tolérance en DEcmc ou dE2000. « Assorti visuellement » n'est pas un critère de réception.",
        "es": "La materia reciclada varía más entre lotes porque la escama de botella no es una sola referencia de polímero. Para un hilo que debe casar con un tejido teñido, ese es el verdadero motor de coste: más tintadas de laboratorio, más lotes retenidos y diferencias que solo aparecen con luz de tienda. Especifique solidez del color al lavado doméstico según ISO 105-C06 a la temperatura que figura en la etiqueta de cuidado, añada solidez al sudor según ISO 105-E04 en prendas de contacto con la piel y exprese la tolerancia en DEcmc o dE2000. «Igualado a ojo» no es un criterio de aceptación.",
        "ja": "再生原料はロット間の色差が大きくなります。ボトルフレークは単一のポリマーグレードではないからです。染色した表地に合わせる糸では、これが本当のコスト要因になります。試験染色の回数増、滞留ロットの増加、店頭照明で初めて出る色差です。洗濯堅牢度は ISO 105-C06 で、取扱い表示に書いた温度で試験するよう仕様に明記し、肌着類は ISO 105-E04 の汗堅牢度も加え、色差許容値は DEcmc か dE2000 で示してください。「目視で合致」は受入基準になりません。",
        "ko": "재생 원료는 로트 간 색차가 더 큽니다. 병 플레이크가 단일 폴리머 등급이 아니기 때문입니다. 염색한 겉감에 맞춰야 하는 실에서는 이것이 실제 원가 요인입니다. 시험 염색 횟수, 재고 로트, 매장 조명에서만 드러나는 색차입니다. 세탁 견뢰도는 ISO 105-C06으로 취급 표시에 적은 온도에서 시험하도록 사양에 명시하고, 피부 접촉 의류는 ISO 105-E04 땀 견뢰도를 추가하며, 색차 허용치는 DEcmc 또는 dE2000으로 표기하십시오. '육안 일치'는 합격 기준이 아닙니다.",
    }),
    ("h2", {
        "zh": "四、rPET 不能解決的事：掉纖維",
        "en": "4. What rPET thread does not fix: shedding",
        "fr": "4. Ce que le fil rPET ne règle pas : la perte de fibres",
        "es": "4. Lo que el hilo rPET no resuelve: el desprendimiento de fibras",
        "ja": "4. rPET 糸が解決しないもの：繊維脱落",
        "ko": "4. rPET사가 해결하지 못하는 것: 미세섬유 탈락",
    }),
    ("p", {
        "zh": "再生聚酯線洗滌時掉的微纖維，和原生聚酯線一樣多——聚合物本身沒變。若品牌的永續簡報裡有「微纖維」這一項，槓桿在紗線結構與針距，不在再生含量。測試方法已經有了：ISO 4484-1 測洗滌時從織物脫落的材料量，ISO 4484-2 分析洗滌水中的微塑料。能拿出報告的供應商，比承諾「低脫落」的供應商有用。不要讓再生含量被當成防脫落的解法賣出去。",
        "en": "A recycled polyester thread sheds microfibres in the wash exactly like a virgin one, because the polymer is the same. If a brand's brief includes microfibre shedding, the lever is yarn structure and stitch density, not recycled content. Test methods exist: ISO 4484-1 measures material loss from fabrics during washing, ISO 4484-2 analyses microplastics in the wash water. A supplier who can point to a report is worth more than one who promises low shed. Do not let recycled content be sold as a shedding fix.",
        "fr": "Un fil en polyester recyclé perd autant de microfibres au lavage qu'un fil vierge : le polymère est identique. Si le cahier des charges mentionne les microfibres, le levier est la structure du fil et la densité de points, pas le contenu recyclé. Les méthodes existent : ISO 4484-1 mesure la perte de matière des tissus au lavage, ISO 4484-2 analyse les microplastiques dans l'eau de lavage. Un fournisseur capable de produire un rapport vaut mieux qu'un fournisseur qui promet une faible perte. Ne laissez pas vendre le contenu recyclé comme solution aux microfibres.",
        "es": "Un hilo de poliéster reciclado desprende tantas microfibras al lavar como uno virgen: el polímero es el mismo. Si el pliego de la marca incluye microfibras, la palanca es la estructura del hilado y la densidad de puntada, no el contenido reciclado. Existen métodos: ISO 4484-1 mide la pérdida de material de los tejidos durante el lavado e ISO 4484-2 analiza los microplásticos en el agua. Un proveedor que puede mostrar un informe vale más que uno que promete baja liberación. No deje que el contenido reciclado se venda como solución al desprendimiento.",
        "ja": "再生ポリエステル糸は、洗濯時の微細繊維の脱落がバージン糸と同じです。ポリマーが同じだからです。ブランドの要件に微細繊維が入る場合、打ち手は糸の構造と針目密度であり、再生含有率ではありません。試験方法はあります。ISO 4484-1 は洗濯による織物からの材料減量を、ISO 4484-2 は洗濯水中のマイクロプラスチックを分析します。報告書を示せる供給者は「低脱落」を約束する供給者より価値があります。再生含有率を脱落対策として売らせてはいけません。",
        "ko": "재생 폴리에스터사는 세탁 시 미세섬유 탈락이 신소재사와 같습니다. 폴리머가 동일하기 때문입니다. 브랜드 요구에 미세섬유가 포함되면 지렛대는 사 구조와 바늘땀 밀도이지 재생 함량이 아닙니다. 시험 방법은 있습니다. ISO 4484-1은 세탁 중 직물의 재료 손실을, ISO 4484-2는 세탁수 중 미세플라스틱을 분석합니다. 성적서를 제시할 수 있는 공급자가 '저탈락'을 약속하는 공급자보다 가치 있습니다. 재생 함량이 탈락 대책으로 팔리게 두지 마십시오.",
    }),
    ("h2", {
        "zh": "五、線的聲稱要怎麼落在吊牌與洗標上",
        "en": "5. Matching the thread claim to what you print",
        "fr": "5. Accorder l'allégation sur le fil à ce qui est imprimé",
        "es": "5. Ajustar la alegación del hilo a lo que se imprime",
        "ja": "5. 糸の表示を吊り札と洗濯表示にどう落とすか",
        "ko": "5. 실 관련 문구를 행택과 취급 라벨에 어떻게 반영할까",
    }),
    ("ul", [
        {"zh": "GRS 只掛在線上是常見誤用：GRS 標誌通常要求整件產品達到含量門檻且認證範圍覆蓋產品本身，單一條線很少符合。線的聲稱寫具體：「縫紉線含 100% 再生聚酯，GRS 認證」，不要寫成整件衣服。",
         "en": "GRS on the thread alone is a common misuse: the GRS logo usually requires the whole product to meet the content threshold and the certification scope to cover that product, which a thread rarely does. Keep the thread claim specific: 'sewing thread contains 100% recycled polyester, GRS certified'.",
         "fr": "Le GRS sur le seul fil est un usage courant mais erroné : le logo exige en général que le produit entier atteigne le seuil et que la portée de certification couvre ce produit, ce qu'un fil remplit rarement. Restez précis : « fil à coudre contenant 100 % de polyester recyclé, certifié GRS ».",
         "es": "El GRS solo en el hilo es un uso habitual pero erróneo: el logotipo suele exigir que el producto entero alcance el umbral y que el alcance de la certificación cubra ese producto, algo que un hilo rara vez cumple. Sea preciso: «hilo de coser con 100 % de poliéster reciclado, certificado GRS».",
         "ja": "糸だけに GRS を付けるのはよくある誤用です。GRS ロゴは通常、製品全体が含有率の基準を満たし、認証範囲がその製品を覆うことを求め、糸単体では満たしません。「縫い糸は再生ポリエステル 100%、GRS 認証」と具体的に書いてください。",
         "ko": "실에만 GRS를 붙이는 것은 흔한 오용입니다. GRS 로고는 보통 제품 전체가 함량 기준을 충족하고 인증 범위가 그 제품을 포함해야 하며, 실 단독으로는 충족하지 못합니다. '봉제사는 재생 폴리에스터 100%, GRS 인증'처럼 구체적으로 쓰십시오."},
        {"zh": "RCS 是輕量聲稱：只驗再生含量，不含社會與環境準則。品牌只要含量時用它，並明說 RCS 不等於 GRS。",
         "en": "RCS is the lighter claim: recycled content verified, no social or environmental criteria. Use it when the brand only needs content, and say plainly that RCS is not GRS.",
         "fr": "Le RCS est l'allégation allégée : contenu recyclé vérifié, sans critères sociaux ou environnementaux. Utilisez-le si la marque ne veut que le contenu, en précisant que le RCS n'est pas le GRS.",
         "es": "El RCS es la alegación ligera: contenido reciclado verificado, sin criterios sociales ni ambientales. Úselo si la marca solo necesita el contenido y diga claramente que RCS no es GRS.",
         "ja": "RCS は軽量な表示です。再生含有率のみを検証し、社会・環境基準は含みません。含有率だけが必要な場合に使い、RCS は GRS ではないと明言してください。",
         "ko": "RCS는 경량 표시입니다. 재생 함량만 검증하고 사회·환경 기준은 없습니다. 함량만 필요할 때 사용하고, RCS가 GRS가 아님을 분명히 밝히십시오."},
        {"zh": "歐盟措辭：泛稱的「環保縫紉線」正是 ECGT（Directive (EU) 2024/825，2026 年 9 月 27 日起適用）視為誤導的說法，除非能證明公認的優異環境表現。寫材質與百分比，不要寫形容詞。",
         "en": "EU wording: a generic 'eco-friendly thread' is exactly what the ECGT rules (Directive (EU) 2024/825, applicable from 27 September 2026) treat as misleading unless recognised excellent environmental performance is demonstrated. Name the material and the percentage instead of using an adjective.",
         "fr": "Formulation UE : un « fil écologique » générique est précisément ce que la directive (UE) 2024/825 (applicable au 27 septembre 2026) juge trompeur, sauf performance environnementale excellente reconnue. Nommez la matière et le pourcentage.",
         "es": "Redacción UE: un «hilo ecológico» genérico es justo lo que la Directiva (UE) 2024/825 (aplicable desde el 27 de septiembre de 2026) considera engañoso salvo rendimiento ambiental excelente reconocido. Nombre el material y el porcentaje.",
         "ja": "EU の文言：漠然とした「エコな縫い糸」は、 Directive (EU) 2024/825（2026 年 9 月 27 日適用）が、認められた優れた環境性能を示せない限り誤認表示とみなす表現そのものです。形容詞ではなく素材と百分率を書いてください。",
         "ko": "EU 문구: 막연한 '친환경 봉제사'는 Directive (EU) 2024/825(2026년 9월 27일 적용)가 인정된 우수한 환경 성능을 입증하지 못하면 오인 표시로 보는 표현 그 자체입니다. 형용사 대신 소재와 백분율을 쓰십시오."},
    ]),
    ("h2", {
        "zh": "六、各市場的標籤與聲稱口徑",
        "en": "6. Market-by-market labelling notes",
        "fr": "6. Repères d'étiquetage par marché",
        "es": "6. Notas de etiquetado por mercado",
        "ja": "6. 市場別の表示要件",
        "ko": "6. 시장별 표시 요건",
    }),
    ("p", {
        "zh": "中國：纖維含量按 GB/T 29862 標註，直接接觸皮膚的產品要符合 GB 18401 的基本安全要求；縫紉線通常不單列為纖維成分項，但一旦寫「再生」，就要能拿第三方檢驗報告。歐盟：成衣纖維成分依 (EU) No 1007/2011，縫紉線一般不作為獨立成分項；ESPR (EU) 2024/1781 的紡織品工作計劃會把再生含量與耐久性納入數位產品護照，屆時線的來源也要進 BOM 資料。法國：宣稱受 Code de la consommation 約束，éco-responsable 這類泛稱不能單獨使用。西班牙：線的紙筒與外膜受 Real Decreto 1055/2022 與 Ley 7/2022 的包裝生產者責任約束。日本：混用率表示依家庭用品品質表示法，聲稱的紅線在景品表示法的優良誤認。韓國：環境聲稱受 표시광고법 管，童裝用線另受 어린이제품 안전특별법 的甲醛與偶氮限制。",
        "en": "China: fibre content is declared under GB/T 29862 and skin-contact products must meet the basic safety requirements of GB 18401. Sewing thread is usually not a separate composition item, but the moment you print recycled you need a third-party test report. EU: garment fibre composition follows Regulation (EU) No 1007/2011, where thread is generally not a standalone item, while the ESPR (EU) 2024/1781 textiles work plan will pull recycled content and durability into the digital product passport and thread origin into BOM data. France: claims fall under the Code de la consommation, and generic wording such as éco-responsable cannot stand alone. Spain: the paper cone and outer film fall under producer responsibility for packaging under Real Decreto 1055/2022 and Ley 7/2022. Japan: blend ratio is declared under the Household Goods Quality Labelling Act, and the Act against Unjustifiable Premiums and Misleading Representations draws the line on overstatement. Korea: environmental claims fall under the Act on Fair Labelling and Advertising, and childrenswear thread must meet formaldehyde and azo limits under the Special Act on Safety of Children's Products.",
        "fr": "Chine : la composition est déclarée selon GB/T 29862 et les produits en contact cutané doivent respecter les exigences de sécurité de base de GB 18401 ; le fil n'est généralement pas une rubrique de composition, mais l'mention « recyclé » exige un rapport d'essai tiers. UE : la composition des vêtements suit le règlement (UE) n° 1007/2011, le fil n'étant en principe pas une rubrique autonome ; le plan de travail textiles de l'ESPR (UE) 2024/1781 intégrera contenu recyclé et durabilité au passeport numérique, et l'origine du fil aux données de nomenclature. France : les allégations relèvent du Code de la consommation, et une formule générique comme éco-responsable ne tient pas seule. Espagne : le cône papier et le film extérieur relèvent de la responsabilité élargie du producteur d'emballages (Real Decreto 1055/2022, Ley 7/2022). Japon : le taux de mélange relève de la loi sur l'étiquetage de qualité des biens de consommation, et la loi contre les primes injustifiables et représentations trompeuses fixe la limite des surestimations. Corée : les allégations environnementales relèvent de la loi sur l'étiquetage et la publicité équitables, et le fil pour vêtements d'enfants doit respecter les limites de formaldéhyde et d'azocolorants.",
        "es": "China: la composición se declara según GB/T 29862 y los productos en contacto con la piel deben cumplir los requisitos básicos de GB 18401; el hilo no suele ser un epígrafe de composición, pero en cuanto se imprime «reciclado» hace falta un informe de terceros. UE: la composición de las prendas sigue el Reglamento (UE) n.º 1007/2011, donde el hilo no es normalmente un epígrafe autónomo, mientras que el plan de trabajo textil del ESPR (UE) 2024/1781 llevará contenido reciclado y durabilidad al pasaporte digital y el origen del hilo a los datos de BOM. Francia: las alegaciones se rigen por el Code de la consommation y una fórmula genérica como éco-responsable no se sostiene sola. España: el cono de papel y el film exterior entran en la responsabilidad ampliada del productor de envases (Real Decreto 1055/2022, Ley 7/2022). Japón: la mezcla se declara según la ley de etiquetado de calidad de bienes de consumo y la ley contra primas injustificables y representaciones engañosas marca el límite de las exageraciones. Corea: las alegaciones ambientales se rigen por la ley de etiquetado y publicidad justos, y el hilo para prendas infantiles debe cumplir los límites de formaldehído y colorantes azoicos.",
        "ja": "中国：繊維組成は GB/T 29862 で表示し、皮膚接触製品は GB 18401 の基本安全要件を満たす必要があります。縫い糸は通常、独立した組成項目ではありませんが、「再生」と書けば第三者試験報告書が要ります。EU：衣料の繊維組成は Regulation (EU) No 1007/2011 に従い、糸は通常独立項目ではありません。ESPR (EU) 2024/1781 の繊維作業計画は再生含有率と耐久性をデジタル製品パスポートに取り込み、糸の由来も BOM データに入ります。フランス：表示は Code de la consommation の対象で、éco-responsable のような漠然語は単独では通りません。スペイン：紙コーンと外装フィルムは Real Decreto 1055/2022 と Ley 7/2022 の包装生産者責任の対象です。日本：混用率は家庭用品品質表示法、誇大表示の線引きは景品表示法です。韓国：環境表示は 표시광고법, 子供服の糸は 어린이제품 안전특별법 のホルムアルデヒド・アゾ規制を受けます。",
        "ko": "중국: 섬유 조성은 GB/T 29862로 표시하고 피부 접촉 제품은 GB 18401 기본 안전 요건을 충족해야 합니다. 봉제사는 보통 독립 조성 항목이 아니지만 '재생'이라고 쓰면 제3자 시험 성적서가 필요합니다. EU: 의류 섬유 조성은 Regulation (EU) No 1007/2011을 따르며 실은 대개 독립 항목이 아닙니다. ESPR (EU) 2024/1781 섬유 작업계획은 재생 함량과 내구성을 디지털 제품 여권에 넣고 실의 출처도 BOM 데이터에 포함합니다. 프랑스: 표시는 Code de la consommation 대상이며 éco-responsable 같은 막연한 표현은 단독으로 통하지 않습니다. 스페인: 종이 콘과 외부 필름은 Real Decreto 1055/2022와 Ley 7/2022 포장 생산자 책임 대상입니다. 일본: 혼용률은 가정용품품질표시법(家庭用品品質表示法), 과대 표시의 경계는 경품표시법(景品表示法)입니다. 한국: 환경 표시는 표시광고법, 아동복용 실은 어린이제품 안전특별법의 포름알데히드·아조 염료 규제를 받습니다.",
    }),
    ("h2", {
        "zh": "七、寫進 RFQ 的五個問題",
        "en": "7. Five questions for the RFQ",
        "fr": "7. Cinq questions à mettre dans l'appel d'offres",
        "es": "7. Cinco preguntas para la solicitud",
        "ja": "7. RFQ に入れる五つの質問",
        "ko": "7. RFQ에 넣을 다섯 가지 질문",
    }),
    ("ul", [
        {"zh": "這批線的 GRS 交易憑證編號與有效期是多少？憑證上的含量百分比是多少？",
         "en": "What are the GRS transaction certificate number and validity for this lot, and what percentage does it state?",
         "fr": "Quel est le numéro et la validité du certificat de transaction GRS de ce lot, et quel pourcentage indique-t-il ?",
         "es": "¿Cuál es el número y la vigencia del certificado de transacción GRS de este lote y qué porcentaje indica?",
         "ja": "このロットの GRS 取引証明書番号と有効期限、記載された含有率はいくらですか。",
         "ko": "이 로트의 GRS 거래 인증서 번호와 유효기간, 기재된 함량은 얼마입니까?"},
        {"zh": "縫強報告是按 ISO 13935-2 在我們的真實面料上做的嗎？針距與針號是多少？",
         "en": "Was the seam strength report run to ISO 13935-2 on our actual fabric, and at what stitch density and needle size?",
         "fr": "Le rapport de résistance de couture suit-il ISO 13935-2 sur notre tissu réel, à quelle densité de points et quel numéro d'aiguille ?",
         "es": "¿El informe de resistencia de costura se hizo según ISO 13935-2 sobre nuestro tejido real, con qué densidad de puntada y número de aguja?",
         "ja": "縫い目強度の報告は ISO 13935-2 で当社の実地で実施され、針目密度と針番手はいくらですか。",
         "ko": "봉제 강도 성적서는 ISO 13935-2로 당사 실제 원단에서 시험했으며, 바늘땀 밀도와 바늘 호수는 얼마입니까?"},
        {"zh": "耐洗色牢度按 ISO 105-C06 測到多少級？測試溫度與我們的洗標一致嗎？",
         "en": "What grade does ISO 105-C06 colour fastness reach, and does the test temperature match our care label?",
         "fr": "Quel grade atteint la solidité ISO 105-C06, et la température d'essai correspond-elle à notre étiquette d'entretien ?",
         "es": "¿Qué grado alcanza la solidez según ISO 105-C06 y la temperatura de ensayo coincide con nuestra etiqueta de cuidado?",
         "ja": "ISO 105-C06 の洗濯堅牢度は何級で、試験温度は当社の取扱い表示と一致していますか。",
         "ko": "ISO 105-C06 세탁 견뢰도 등급은 얼마이며, 시험 온도가 당사 취급 표시와 일치합니까?"},
        {"zh": "換原料來源或染廠會不會提前通知？能不能提供批次留樣？",
         "en": "Will a change of feedstock source or dyehouse be notified in advance, and can you hold a retain sample per lot?",
         "fr": "Un changement de source de matière ou de teinturerie sera-t-il notifié d'avance, et pouvez-vous conserver un échantillon témoin par lot ?",
         "es": "¿Se avisará con antelación un cambio de fuente de materia o de tintorería, y pueden guardar una muestra testigo por lote?",
         "ja": "原料供給元や染色工場の変更は事前通知されますか。ロットごとの保留見本は保管できますか。",
         "ko": "원료 공급원이나 염색 공장 변경을 사전 통보합니까? 로트별 보관 샘플을 유지할 수 있습니까?"},
        {"zh": "如果我們的客戶只要「低脫落」，你們能給什麼？請給測試方法，不要給承諾。",
         "en": "If our customer asks for low shedding instead of recycled content, what can you offer? Give us a test method, not a promise.",
         "fr": "Si notre client demande une faible perte de fibres plutôt que du contenu recyclé, que proposez-vous ? Donnez une méthode d'essai, pas une promesse.",
         "es": "Si nuestro cliente pide baja liberación de fibras en lugar de contenido reciclado, ¿qué ofrecen? Den un método de ensayo, no una promesa.",
         "ja": "顧客が再生含有率ではなく「低脱落」を求めた場合、何を提示できますか。約束ではなく試験方法を示してください。",
         "ko": "고객이 재생 함량이 아니라 '저탈락'을 요구하면 무엇을 제시할 수 있습니까? 약속이 아니라 시험 방법을 주십시오."},
    ]),
    ("callout", {
        "zh": "再生含量是採購問題，縫強是工程問題。兩件事分開管：含量用證書編號管，縫強用試縫報告管。把它們混成一句「我們的線很環保」，客户既無法驗收，也無法轉給他的客戶。",
        "en": "Recycled content is a procurement question; seam strength is an engineering question. Manage them separately: content by certificate number, seam by a sewn-off test report. Roll them into one line such as our thread is eco-friendly and the buyer can neither accept it nor pass it on to their own customer.",
        "fr": "Le contenu recyclé est une question d'achat, la résistance de couture une question d'ingénierie. Gérez-les séparément : le contenu par numéro de certificat, la couture par un rapport d'essai sur pièce. Les fondre en « notre fil est écologique » ne permet ni réception ni transmission au client final.",
        "es": "El contenido reciclado es una cuestión de compras; la resistencia de costura, de ingeniería. Gestiónelos por separado: el contenido por número de certificado, la costura por un informe de ensayo cosido. Fundirlos en «nuestro hilo es ecológico» impide tanto la aceptación como el traslado al cliente final.",
        "ja": "再生含有率は調達の問題、縫い目強度はエンジニアリングの問題です。別々に管理してください。含有率は証明書番号で、縫い目は試縫い報告書で。これを「当社の糸は環境に優しい」の一言にまとめると、購入者は受入も転送もできなくなります。",
        "ko": "재생 함량은 구매 문제, 봉제 강도는 엔지니어링 문제입니다. 따로 관리하십시오. 함량은 인증서 번호로, 봉제선은 시봉 성적서로. 이를 '저희 실은 친환경'이라는 한 문장으로 합치면 고객은 합격 판정도, 최종 고객 전달도 할 수 없습니다.",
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
        {"zh": "<a href='sewing-thread-selection-guide.html'>縫紉線選型：tex 號數、針號與面料匹配</a>",
         "en": "<a href='sewing-thread-selection-guide.html'>Sewing thread selection: tex count, needle size and fabric matching</a>",
         "fr": "<a href='sewing-thread-selection-guide.html'>Choisir son fil : numéro tex, aiguille et tissu</a>",
         "es": "<a href='sewing-thread-selection-guide.html'>Selección de hilo: número tex, aguja y tejido</a>",
         "ja": "<a href='sewing-thread-selection-guide.html'>縫い糸の選定：テックス番手・針・生地の適合</a>",
         "ko": "<a href='sewing-thread-selection-guide.html'>봉제사 선정: 텍스 번수·바늘·원단 적합</a>"},
        {"zh": "<a href='recycled-content-claims-trims-grs-rcs.html'>再生含量聲稱：GRS 與 RCS 怎麼用</a>",
         "en": "<a href='recycled-content-claims-trims-grs-rcs.html'>Recycled content claims: how GRS and RCS work</a>",
         "fr": "<a href='recycled-content-claims-trims-grs-rcs.html'>Allégations de contenu recyclé : GRS et RCS</a>",
         "es": "<a href='recycled-content-claims-trims-grs-rcs.html'>Alegaciones de contenido reciclado: GRS y RCS</a>",
         "ja": "<a href='recycled-content-claims-trims-grs-rcs.html'>再生含有率の表示：GRS と RCS の使い方</a>",
         "ko": "<a href='recycled-content-claims-trims-grs-rcs.html'>재생 함량 표시: GRS와 RCS 활용</a>"},
        {"zh": "<a href='recycled-polyester-trims-guide.html'>再生聚酯輔料：織嗇、緞帶、縫線的取捨</a>",
         "en": "<a href='recycled-polyester-trims-guide.html'>Recycled polyester trims: labels, ribbons and thread</a>",
         "fr": "<a href='recycled-polyester-trims-guide.html'>Accessoires en polyester recyclé : étiquettes, rubans, fil</a>",
         "es": "<a href='recycled-polyester-trims-guide.html'>Complementos de poliéster reciclado: etiquetas, cintas, hilo</a>",
         "ja": "<a href='recycled-polyester-trims-guide.html'>再生ポリエステル副資材：ネーム・リボン・糸</a>",
         "ko": "<a href='recycled-polyester-trims-guide.html'>재생 폴리에스터 부자재: 라벨·리본·실</a>"},
        {"zh": "<a href='synthetic-trims-microplastic-shedding-guide.html'>合成輔料的微纖維脫落：實測口徑與可寫的說法</a>",
         "en": "<a href='synthetic-trims-microplastic-shedding-guide.html'>Microfibre shedding from synthetic trims: what can be tested</a>",
         "fr": "<a href='synthetic-trims-microplastic-shedding-guide.html'>Microfibres des accessoires synthétiques : ce qui se mesure</a>",
         "es": "<a href='synthetic-trims-microplastic-shedding-guide.html'>Microfibras de complementos sintéticos: qué se puede medir</a>",
         "ja": "<a href='synthetic-trims-microplastic-shedding-guide.html'>合成副資材の微細繊維脱落：測定できること</a>",
         "ko": "<a href='synthetic-trims-microplastic-shedding-guide.html'>합성 부자재 미세섬유 탈락: 측정 가능한 것</a>"},
    ]),
    ("cta", {
        "p": {
            "zh": "把您的面料、洗標溫度與年用量發給我們，我們回一份線的規格建議：含量證據怎麼給、縫強在哪種面料上要重測、以及哪些說法能直接印上吊牌。",
            "en": "Send your fabric, care-label temperature and annual volume, and we return a thread specification: how the content evidence is documented, where seam strength must be retested, and which claims can go straight onto the hang tag.",
            "fr": "Envoyez votre tissu, la température de l'étiquette d'entretien et vos volumes annuels : nous renvoyons une spécification de fil — preuves de contenu, points à retester et allégations imprimables telles quelles.",
            "es": "Envíe su tejido, la temperatura de la etiqueta de cuidado y el volumen anual: devolvemos una especificación de hilo, cómo documentar el contenido, dónde repetir el ensayo de costura y qué alegaciones pueden ir directas al hang tag.",
            "ja": "生地、取扱い表示の温度、年間使用量をお送りください。含有率の証拠の示し方、縫い目強度を再試験すべき箇所、吊り札にそのまま載せられる表現をまとめた糸仕様を返します。",
            "ko": "원단, 취급 표시 온도, 연간 사용량을 보내주시면 실 사양서를 회신합니다. 함량 증빙 방식, 봉제 강도를 다시 시험해야 할 지점, 행택에 바로 쓸 수 있는 문구를 정리합니다.",
        },
        "btn": {"zh": "索取線材規格建議", "en": "Request a thread specification", "fr": "Demander une spécification de fil",
                "es": "Pedir una especificación de hilo", "ja": "糸仕様の提案を依頼", "ko": "실 사양 제안 요청"},
    }),
]

for body, slug, T, D, CAT, H1 in [
    (BODY1, "recycled-polyester-sewing-thread-guide", T1, D1, CAT1, H1_1),
]:
    html = render(body)
    html = '  <section class="article-body">\n    <div class="container">\n\n' + html + "\n\n    </div>\n  </section>"
    build_page(slug, T, D, CAT, H1, M, html, "blog/%s.html" % slug)
    print("  EN desc len:", len(D["en"]), "| FR:", len(D["fr"]), "| ES:", len(D["es"]))
