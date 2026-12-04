# -*- coding: utf-8 -*-
"""生成 taigetag.com 视频承接页 /videos.html（6 语种）+ VideoObject 结构化数据。

设计原则：
- 复用各语种 about.html 的 header/footer（保证导航、语言切换、悬浮客服一致）
- 只替换 <main>、<head> 元信息与 JSON-LD
- 新样式内联在页面里，不改全局 css 版本号（避免 2995 个页面全量刷版本）
"""
import json
import os
import re
import subprocess

ROOT = r"C:\Users\micro\taige-website"
SITE = "https://taigetag.com"
UPLOAD_DATE = "2026-11-30T09:00:00+08:00"   # 含时区，GSC 建议项

# 视频：文件名 -> (英文名, 各语种卡标题/正文)
VIDEOS = [
    ("workshop.mp4", "workshop"),
    ("printing.mp4", "printing"),
    ("lamination.mp4", "lamination"),
    ("packaging.mp4", "packaging"),
    ("woven-label-warp.mp4", "warp"),
    ("slitting-rewinding.mp4", "slitting"),
]


def dur_iso(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
        capture_output=True, text=True).stdout.strip()
    sec = float(out)
    return "PT%dS" % round(sec), round(sec)


CONTENT = {
    "en": dict(prefix="en/",h2="Six stages we run every week",  sub="Six clips from the lines that make your hang tags, labels and packaging.", hl="en", title="Factory Videos: Custom Hang Tags & Woven Labels | TAGE",
        desc="Real production footage: offset printing, die-cutting, woven-label looms, lamination and packing. Custom garment trims from a Dongguan manufacturer, MOQ 3000.",
        h1="Factory Videos: How Custom Trims Are Made",
        lead="No stock footage and no renders. These clips come from the production partner we work with every week in Dongguan &mdash; the same lines that print hang tags, weave labels and pack orders for our customers. Watch a process, then ask us anything about it.",
        cards=[
            ("Inside the Production Line", "A walk through the plant: finishing equipment, totes of printed work and palletised cartons waiting for dispatch. On-site visits and live video tours are welcome &mdash; most buyers find it faster than reading a catalogue."),
            ("Offset Printing", "A sheet-fed offset press running cardstock for hang tags. Colour accuracy is decided here: Pantone matching, spot colours and heavy ink coverage that stays even across a full production run."),
            ("Lamination and Varnish", "Matte and gloss film lamination over printed sheet &mdash; the stage that decides how a hang tag feels in the hand and how well it holds up on a retail floor."),
            ("Packing and Final Check", "Hand counting, inspection and polybagging before the cartons close. Custom label orders are checked against the approved proof, not only against the artwork file."),
            ("Weaving Woven Labels", "Thousands of warp threads under tension on a label loom. Density and weave are set here &mdash; which is why damask and satin labels stay legible even at small sizes."),
            ("Slitting and Rewinding", "Finished label tape slit to the width on your spec sheet and rewound onto rolls, ready for your sewing floor."),
        ],
        note="&dagger; All footage is from our production partner&rsquo;s floor &mdash; the workshop we work with on every order.",
        cta_h="Want a sample before you commit?",
        cta_p="Send your artwork or a reference sample. We quote against your spec &mdash; usually within one working day &mdash; and sampling fees are credited back on bulk orders.",
        cta_btn="Request a Quote"),

    "zh-Hant": dict(prefix="",h2="我們每週都在跑的六道工序",  sub="六段影片，來自替您生產吊牌、織嘜與包裝袋的產線。", hl="zh-Hant", title="工廠影片：吊牌、織嘜、包裝袋的實際生產過程 | TAGE",
        desc="真實產線影片：吊牌膠印、模切、織嘜織造、覆膜與包裝。東莞泰閣包裝，客製服裝輔料製造商，MOQ 3000。",
        h1="工廠影片：客製輔料是怎麼做出來的",
        lead="沒有素材庫影片，也沒有三維渲染圖。這些畫面來自我們每週合作的生產夥伴 &mdash;&mdash; 同一條產線在為客戶印吊牌、織嘜、包裝出貨。先看製程，有問題直接問我們。",
        cards=[
            ("走進生產產線", "從後道設備、裝滿印刷品的周轉箱，到等待出貨的整棧紙箱。我們歡迎實地驗廠與線上看廠 &mdash;&mdash; 多數採購反映，這比翻樣本冊快得多。"),
            ("膠印工序", "單張紙膠印機正在印刷吊牌卡紙。色彩準確度就是在這裡決定的：Pantone 對色、專色與大墨量覆蓋，整批生產中保持一致。"),
            ("覆膜與上光", "印刷面覆上霧膜或亮膜 &mdash;&mdash; 這道工序決定吊牌拿在手裡的手感，以及它在零售賣場上能撐多久。"),
            ("包裝與終檢", "裝箱前的人工計數、檢驗與入袋。客製標籤訂單是對照已確認的打樣核對，而不只是對照設計檔。"),
            ("織嘜織造", "織機上數千根經紗同時張緊。密度與組織在這裡定下來 &mdash;&mdash; 這也是緞面與提花織嘜即使做小尺寸依然清晰的原因。"),
            ("分切與複捲", "成品織嘜帶按您規格書上的寬度分切、複捲成卷，直接送進您的車縫產線。"),
        ],
        note="&dagger; 所有畫面來自我們合作工廠的產線 &mdash;&mdash; 每一張訂單都由這裡生產。",
        cta_h="下單前想先看樣？",
        cta_p="把您的設計稿或參考樣寄給我們。我們依您的規格報價 &mdash;&mdash; 通常一個工作日內回覆 &mdash;&mdash; 打樣費在大貨訂單中可折抵。",
        cta_btn="取得報價"),

    "ja": dict(prefix="ja/",h2="毎週稼働している6つの工程",  sub="吊り札・ラベル・パッケージを作るラインの6本の映像。", hl="ja", title="工場動画：カスタム吊り札・織りネーム・包装資材の製造現場 | TAGE",
        desc="実際の生産ライン映像：オフセット印刷、型抜き、織りネーム織機、ラミネート、梱包。東莞のアパレル資材メーカー、MOQ 3000。",
        h1="工場動画：カスタム資材はこうして作られる",
        lead="ストック映像もレンダリング画像もありません。ここに映っているのは、東莞で毎週協働している生産パートナーの現場です &mdash;&mdash; 吊り札の印刷、織りネームの製織、梱包を行っている、まさにそのラインです。工程をご覧になったうえで、ご質問は直接どうぞ。",
        cards=[
            ("生産ラインの内部", "仕上げ設備、印刷物を積んだコンテナ、出荷待ちのパレット。工場見学・オンラインでのライン見学も歓迎です &mdash;&mdash; カタログを読むより速い、という声が多く寄せられます。"),
            ("オフセット印刷", "吊り札用の板紙を走らせる枚葉オフセット機。色の正確さはここで決まります：Pantone 合わせ、特色、そして大ロットでもムラの出ないベタ塗り。"),
            ("ラミネートとニス", "印刷面へのマット／グロスフィルム貼り &mdash;&mdash; 吊り札の手触りと、店頭での耐久性を決める工程です。"),
            ("梱包と最終検査", "箱詰め前の手作業による数量確認、検品、ポリ袋詰め。カスタムラベルのご注文は、入稿データではなく承認済みの校正刷りと照合します。"),
            ("織りネームの製織", "織機の上で何千本もの経糸が張られています。密度と組織がここで決まり、小さなサイズでもダマスクやサテンの織りネームが鮮明に読める理由でもあります。"),
            ("スリットと巻き直し", "仕様書どおりの幅にスリットし、ロール状に巻き直した織りネームテープ。そのまま縫製ラインへ。"),
        ],
        note="&dagger; 映像はすべて生産パートナーの現場で撮影したものです &mdash;&mdash; ご注文はすべてここで生産されます。",
        cta_h="ご発注前にサンプルをご希望ですか？",
        cta_p="データまたは参考サンプルをお送りください。仕様に沿ってお見積りします &mdash;&mdash; 通常は営業日1日以内 &mdash;&mdash; サンプル代は量産時に充当いたします。",
        cta_btn="見積りを依頼"),

    "ko": dict(prefix="ko/",h2="매주 운영하는 6개 공정",  sub="행택·라벨·포장재를 만드는 라인의 6개 영상.", hl="ko", title="공장 영상: 맞춤 행택·직조 라벨·포장재 생산 현장 | TAGE",
        desc="실제 생산 라인 영상: 오프셋 인쇄, 형압, 직조 라벨 직기, 라미네이팅, 포장. 둥관 의류 부자재 제조사, MOQ 3000.",
        h1="공장 영상: 맞춤 부자재는 이렇게 만들어집니다",
        lead="스톡 영상도, 렌더링 이미지도 아닙니다. 둥관에서 매주 함께 작업하는 생산 파트너의 현장입니다 &mdash;&mdash; 행택을 인쇄하고, 라벨을 짜고, 주문을 포장하는 바로 그 라인입니다. 공정을 보시고 궁금한 점은 바로 문의하세요.",
        cards=[
            ("생산 라인 내부", "후가공 설비와 인쇄물을 담은 컨테이너, 출고를 기다리는 팔레트까지 둘러봅니다. 공장 방문과 온라인 라인 투어를 환영합니다 &mdash;&mdash; 카탈로그보다 빠르다는 반응이 많습니다."),
            ("오프셋 인쇄", "행택용 카드지를 인쇄하는 매엽 오프셋 인쇄기. 색 정확도가 여기서 결정됩니다: Pantone 매칭, 별색, 대량 생산에서도 균일한 고농도 인쇄."),
            ("라미네이팅과 코팅", "인쇄면에 무광·유광 필름을 합지하는 공정 &mdash;&mdash; 행택의 손맛과 매장에서의 내구성을 좌우합니다."),
            ("포장과 최종 검사", "포장 전 수작업 수량 확인, 검품, 비닐 포장. 맞춤 라벨 주문은 디자인 파일이 아니라 승인된 교정본과 대조해 확인합니다."),
            ("직조 라벨 제직", "직기에 수천 가닥의 경사가 팽팽하게 걸려 있습니다. 밀도와 조직이 여기서 정해지며, 작은 사이즈에서도 다마스크·새틴 라벨이 또렷하게 읽히는 이유입니다."),
            ("슬리팅과 리와인딩", "완성된 라벨 테이프를 사양서의 폭으로 슬리팅해 롤로 감습니다. 봉제 라인에 바로 투입됩니다."),
        ],
        note="&dagger; 모든 영상은 생산 파트너 현장에서 촬영했습니다 &mdash;&mdash; 모든 주문이 이곳에서 생산됩니다.",
        cta_h="주문 전에 샘플을 받아보시겠습니까?",
        cta_p="도안 또는 참고 샘플을 보내주세요. 사양에 맞춰 견적을 드립니다 &mdash;&mdash; 보통 영업일 1일 이내 &mdash;&mdash; 샘플 비용은 양산 주문 시 차감됩니다.",
        cta_btn="견적 요청"),

    "fr": dict(prefix="fr/",h2="Six étapes que nous produisons chaque semaine",  sub="Six séquences des lignes qui fabriquent vos hang tags, étiquettes et emballages.", hl="fr", title="Vidéos d'usine : hang tags et étiquettes tissées sur mesure | TAGE",
        desc="Images réelles de production : impression offset, découpe, métiers à tisser, pelliculage et emballage. Accessoires textiles sur mesure à Dongguan, MOQ 3000.",
        h1="Vidéos d'usine : comment sont fabriqués nos accessoires",
        lead="Aucune image de banque, aucun rendu 3D. Ces séquences viennent du partenaire de production avec lequel nous travaillons chaque semaine à Dongguan &mdash;&mdash; les mêmes lignes qui impriment les hang tags, tissent les étiquettes et emballent les commandes de nos clients. Regardez un procédé, puis posez-nous vos questions.",
        cards=[
            ("Dans la ligne de production", "Une visite de l'atelier : finition, bacs de produits imprimés et palettes en attente d'expédition. Visites sur place et visites vidéo en direct bienvenues &mdash;&mdash; la plupart des acheteurs trouvent cela plus rapide qu'un catalogue."),
            ("Impression offset", "Une presse offset feuille à feuille sur carton pour hang tags. C'est ici que se décide la fidélité des couleurs : Pantone, tons directs et aplats denses qui restent réguliers sur toute la série."),
            ("Pelliculage et vernis", "Pelliculage mat ou brillant sur la feuille imprimée &mdash;&mdash; l'étape qui détermine le toucher du hang tag et sa tenue en point de vente."),
            ("Emballage et contrôle final", "Comptage manuel, contrôle et mise sous sachet avant fermeture des cartons. Les commandes d'étiquettes sur mesure sont vérifiées contre le bon à tirer approuvé, pas seulement contre le fichier."),
            ("Tissage des étiquettes", "Des milliers de fils de chaîne sous tension sur un métier à tisser. La densité et l'armure se décident ici &mdash;&mdash; d'où la lisibilité des étiquettes damassées et satin même en petit format."),
            ("Refente et rembobinage", "Le ruban d'étiquettes est refendu à la largeur de votre cahier des charges puis rembobiné en rouleaux, prêt pour votre atelier de couture."),
        ],
        note="&dagger; Toutes les images proviennent de l'atelier de notre partenaire de production &mdash;&mdash; celui qui fabrique chacune de nos commandes.",
        cta_h="Besoin d'un échantillon avant de vous engager ?",
        cta_p="Envoyez votre fichier ou un échantillon de référence. Nous chiffrons selon votre cahier des charges &mdash;&mdash; généralement sous un jour ouvré &mdash;&mdash; et les frais d'échantillonnage sont déduits des commandes en série.",
        cta_btn="Demander un devis"),

    "es": dict(prefix="es/",h2="Seis etapas que producimos cada semana",  sub="Seis clips de las líneas que fabrican sus hang tags, etiquetas y embalajes.", hl="es", title="Vídeos de fábrica: etiquetas y hang tags personalizados | TAGE",
        desc="Imágenes reales de producción: impresión offset, troquelado, telares de etiquetas, laminado y embalaje. Accesorios textiles a medida en Dongguan, MOQ 3000.",
        h1="Vídeos de fábrica: así se fabrican los accesorios a medida",
        lead="Sin imágenes de banco ni renders. Estos clips provienen del socio de producción con el que trabajamos cada semana en Dongguan &mdash;&mdash; las mismas líneas que imprimen hang tags, tejen etiquetas y embalan pedidos de nuestros clientes. Vea un proceso y pregúntenos lo que quiera.",
        cards=[
            ("Dentro de la línea de producción", "Un recorrido por la planta: acabados, cajas de producto impreso y palés esperando despacho. Aceptamos visitas presenciales y recorridos por vídeo en directo &mdash;&mdash; a la mayoría de los compradores les resulta más rápido que un catálogo."),
            ("Impresión offset", "Una prensa offset de pliegos con cartulina para hang tags. Aquí se decide la exactitud del color: igualación Pantone, colores directos y grandes coberturas de tinta que se mantienen uniformes en toda la tirada."),
            ("Laminado y barnizado", "Laminado mate o brillante sobre la hoja impresa &mdash;&mdash; la etapa que define el tacto del hang tag y su resistencia en el punto de venta."),
            ("Embalaje y control final", "Recuento manual, inspección y bolsado antes de cerrar las cajas. Los pedidos de etiquetas a medida se verifican contra la prueba aprobada, no solo contra el archivo de diseño."),
            ("Tejido de etiquetas", "Miles de hilos de urdimbre en tensión sobre un telar. La densidad y el ligamento se fijan aquí &mdash;&mdash; por eso las etiquetas de damasco y satén siguen siendo legibles en tamaños pequeños."),
            ("Corte y rebobinado", "La cinta de etiquetas terminada se corta al ancho de su ficha técnica y se rebobina en rollos, lista para su línea de costura."),
        ],
        note="&dagger; Todas las imágenes son del taller de nuestro socio de producción &mdash;&mdash; el mismo que fabrica cada pedido.",
        cta_h="¿Necesita una muestra antes de decidir?",
        cta_p="Envíe su arte o una muestra de referencia. Cotizamos según su especificación &mdash;&mdash; normalmente en un día hábil &mdash;&mdash; y el coste de muestras se descuenta en pedidos de producción.",
        cta_btn="Solicitar cotización"),
}

NAV_FIX_RE = re.compile(r'\s*class="active"')

STYLE = """
  <style>
    .video-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px;margin-top:26px}
    .video-card{background:var(--white,#fff);border:1px solid var(--line,#e5e0d5);border-radius:12px;overflow:hidden;box-shadow:0 2px 10px rgba(22,34,46,.06)}
    .video-card video{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;display:block;background:#000}
    .video-card .vc-body{padding:16px 18px 20px}
    .video-card h3{margin:0 0 8px;font-size:17px;line-height:1.35}
    .video-card p{margin:0;font-size:14px;line-height:1.65;color:var(--text-muted,#5b6b7a)}
    .video-meta{display:inline-block;font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--amber,#d99a2b);margin-bottom:6px}
    @media(max-width:640px){.video-grid{gap:18px}.video-card h3{font-size:16px}}
  </style>
"""


def read_shell(lang):
    """取出该语种 about.html 的 header 与 footer 片段。"""
    path = os.path.join(ROOT, CONTENT[lang]["prefix"], "about.html")
    html = open(path, encoding="utf-8").read()
    header = re.search(r"<header class=\"site-header\">.*?</header>", html, re.S).group(0)
    header = NAV_FIX_RE.sub("", header)
    tail = html[html.index("<footer"):]
    return header, tail


def hreflang_block():
    rows = []
    order = [("zh-Hant", ""), ("en", "en/"), ("ja", "ja/"), ("ko", "ko/"), ("fr", "fr/"), ("es", "es/")]
    for code, prefix in order:
        rows.append('  <link rel="alternate" hreflang="%s" href="%s/%svideos.html">' % (code, SITE, prefix))
    rows.append('  <link rel="alternate" hreflang="x-default" href="%s/videos.html">' % SITE)
    return "\n".join(rows)


def build(lang):
    c = CONTENT[lang]
    prefix = c["prefix"]
    url = "%s/%svideos.html" % (SITE, prefix)
    header, tail = read_shell(lang)

    # 视频元数据
    vmeta = []
    for fname, key in VIDEOS:
        iso, secs = dur_iso(os.path.join(ROOT, "videos", fname))
        vmeta.append((fname, key, iso, secs))

    cards_html = []
    schema_videos = []
    for i, (fname, key, iso, secs) in enumerate(vmeta):
        title, body = c["cards"][i]
        poster = fname.replace(".mp4", "-poster.jpg")
        cards_html.append(
            '        <figure class="video-card">\n'
            '          <video src="%svideos/%s" poster="%svideos/%s" controls preload="none" playsinline muted '
            'width="1280" height="720"></video>\n'
            '          <figcaption class="vc-body">\n'
            '            <span class="video-meta">%s</span>\n'
            '            <h3>%s</h3>\n'
            '            <p>%s</p>\n'
            '          </figcaption>\n'
            '        </figure>' % (
                "../" if prefix else "", fname, "../" if prefix else "", poster,
                ("%02d" % (i + 1)), title, body))
        vid_id = "%s/videos/%s#video" % (SITE, fname)
        schema_videos.append({
            "@type": "VideoObject",
            "@id": vid_id,
            "name": re.sub("<[^>]+>", "", title),
            "description": re.sub("<[^>]+>", "", body)[:280],
            "thumbnailUrl": "%s/videos/%s" % (SITE, poster),
            "contentUrl": "%s/videos/%s" % (SITE, fname),
            "uploadDate": UPLOAD_DATE,
            "duration": iso,
            "inLanguage": c["hl"],
            "publisher": {"@id": "%s/#organization" % SITE},
        })

    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "@id": url + "#webpage",
                "name": re.sub("&[a-z]+;", "", c["title"]),
                "description": re.sub("&[a-z]+;", "", c["desc"]),
                "url": url,
                "inLanguage": c["hl"],
                "isPartOf": {"@id": "%s/#website" % SITE},
                "primaryImageOfPage": {"@type": "ImageObject", "url": "%s/videos/workshop-poster.jpg" % SITE},
            },
            {
                "@type": "ItemList",
                "name": "Factory production videos",
                "itemListElement": [
                    {"@type": "ListItem", "position": i + 1, "item": {"@id": v["@id"]}}
                    for i, v in enumerate(schema_videos)
                ],
            },
        ] + schema_videos,
    }
    schema_json = json.dumps(schema, ensure_ascii=False, indent=1)

    hero_bg = "banner-products random-bg"
    data_bg = ('data-bg="../images/hero-bg-user1.jpg,../images/hero-bg-user2.jpg,../images/hero-bg-user3.jpg,'
               '../images/banner-products.jpg"') if prefix else \
              ('data-bg="images/hero-bg-user1.jpg,images/hero-bg-user2.jpg,images/hero-bg-user3.jpg,'
               'images/banner-products.jpg"')

    cta_bg = '../images/cta-bg.jpg' if prefix else 'images/cta-bg.jpg'

    html = """<!DOCTYPE html>
<html lang="{hl}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='20' fill='%23d99a2b'/><text x='50' y='68' font-size='52' text-anchor='middle' fill='%2316222e' font-family='Arial' font-weight='800'>T</text></svg>">
<link rel="stylesheet" href="{up}css/style.css?v=13">
<link rel="canonical" href="{url}">
{hreflang}
<meta property="og:type" content="video.other">
<meta property="og:site_name" content="TAGE Packaging">
<meta property="og:title" content="{ogtitle}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site}/videos/workshop-poster.jpg">
<meta property="og:video" content="{site}/videos/workshop.mp4">
<meta name="twitter:card" content="summary_large_image">
{style}
<script type="application/ld+json">
{schema}
</script>
</head>
<body>

{header}

<main>
  <section class="page-hero {hero_bg}" {data_bg}>
    <div class="container">
      <div class="crumb"><a href="index.html">Home</a> / Videos</div>
      <h1>{h1}</h1>
      <p>{lead_short}</p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <div class="kicker">Production Footage</div>
        <h2>{h2}</h2>
        <p>{lead}</p>
      </div>
      <div class="video-grid">
{cards}
      </div>
      <p class="terms-note">{note}</p>
    </div>
  </section>

  <section class="cta banner-cta">
    <div class="container">
      <h2>{cta_h}</h2>
      <p>{cta_p}</p>
      <a class="btn btn-amber" href="contact.html">{cta_btn}</a>
    </div>
  </section>
</main>

{tail}""".format(
        hl=c["hl"], title=c["title"], desc=c["desc"], up="../" if prefix else "",
        url=url, hreflang=hreflang_block(), ogtitle=re.sub("&[a-z]+;", "", c["title"]),
        site=SITE, style=STYLE, schema=schema_json, header=header,
        hero_bg=hero_bg, data_bg=data_bg, h1=c["h1"], h2=c["h2"], lead=c["lead"],
        lead_short=c["sub"],
        cards="\n".join(cards_html), note=c["note"],
        cta_h=c["cta_h"], cta_p=c["cta_p"], cta_btn=c["cta_btn"], tail=tail)

    out = os.path.join(ROOT, prefix, "videos.html")
    open(out, "w", encoding="utf-8", newline="\n").write(html)
    return out, len(html)


if __name__ == "__main__":
    for lang in CONTENT:
        out, size = build(lang)
        print("%-8s %7d bytes  %s" % (lang, size, out))
