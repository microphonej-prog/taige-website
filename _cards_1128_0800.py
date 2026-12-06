# -*- coding: utf-8 -*-
"""把本轮两篇文章卡片插到 blog/index.html 的 post-grid 顶部（六语 data-*）。"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
ENTITY = re.compile(r'&(?!(?:amp|quot|lt|gt|#x27|#\d+);)')


def esc(v):
    return ENTITY.sub('&amp;', v).replace('"', '&quot;')


def attrs(dd):
    return ' '.join('data-%s="%s"' % (l, esc(dd[l])) for l in LANGS)


CARDS = [
    dict(slug="water-soluble-embroidery-backing-eco-guide.html",
         cat={"zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux durables",
              "es": "Materiales sostenibles", "ja": "環境配慮素材と加工", "ko": "친환경 소재와 공정"},
         h3={"zh": "水溶性襯紙不是紙：它溶進洗水之後，環保聲明才開始變得危險",
             "en": "Wash-Away Backing Does Not Disappear. It Dissolves, and That Is a Different Claim",
             "fr": "Un support hydrosoluble ne disparaît pas : il se dissout, et ce n'est pas la même allégation",
             "es": "La entretela hidrosoluble no desaparece: se disuelve, y eso es otra afirmación",
             "ja": "水溶性裏地は消えるのではなく溶ける。だから表示が難しくなります",
             "ko": "수용성 받침대는 사라지는 것이 아니라 녹습니다. 그래서 표시가 어려워집니다"},
         p={"zh": "PVA 溶進洗水的 COD 負荷、OECD 301/302 的差別、三種走法留下的廢棄物，以及歐日韓標示規則如何限制你的說法。附五項可驗證規格數字。",
            "en": "The COD load PVA leaves in wash water, why OECD 301 and 302 are different tests, what each backing route leaves behind, and the five numbers a spec sheet should carry.",
            "fr": "La charge de DCO laissée par le PVA, la différence entre OCDE 301 et 302, les déchets de chaque filière et les cinq chiffres à inscrire au cahier des charges.",
            "es": "La carga de DQO que deja el PVA, la diferencia entre OCDE 301 y 302, el residuo de cada ruta y las cinco cifras que debe llevar la especificación.",
            "ja": "PVA が排水に残す COD 負荷、OECD 301 と 302 の違い、各方式が残す廃棄物、仕様書に入れるべき五つの数値。",
            "ko": "PVA가 폐수에 남기는 COD 부하, OECD 301과 302의 차이, 각 방식이 남기는 폐기물, 사양서에 넣어야 할 다섯 수치."}),
    dict(slug="bluesign-approved-trims-guide.html",
         cat={"zh": "認證與碳足跡", "en": "Certification & Carbon", "fr": "Certification et carbone",
              "es": "Certificación y carbono", "ja": "認証と炭素", "ko": "인증과 탄소"},
         h3={"zh": "一張 bluesign 標誌，並不等於一塊乾淨的織嘜",
             "en": "A bluesign Logo Is Not the Same Thing as a Clean Woven Label",
             "fr": "Un logo bluesign n'est pas une étiquette tissée propre",
             "es": "Un logotipo bluesign no es una etiqueta tejida limpia",
             "ja": "bluesign のロゴは、きれいな織りネームそのものではありません",
             "ko": "bluesign 로고가 곧 깨끗한 직조 라벨은 아닙니다"},
         p={"zh": "bluesign APPROVED、PRODUCT、SYSTEM PARTNER 三種標誌差在哪；織嘜與緞帶在染整、上漿、塗層三個環節的化學品風險；四種證書各自證明什麼。",
            "en": "What separates bluesign APPROVED, PRODUCT and SYSTEM PARTNER, where a label meets chemistry in dyeing, sizing and coating, and what each of the four certificates proves.",
            "fr": "Ce qui distingue APPROVED, PRODUCT et SYSTEM PARTNER, les points chimiques en teinture, encollage et enduction, et ce que prouve chacun des quatre certificats.",
            "es": "Qué distingue APPROVED, PRODUCT y SYSTEM PARTNER, dónde la etiqueta toca la química en tintura, encolado y recubrimiento, y qué prueba cada certificado.",
            "ja": "APPROVED・PRODUCT・SYSTEM PARTNER の違い、染色・糊付け・コーティングの薬品リスク、四つの証明書が証明する範囲。",
            "ko": "APPROVED·PRODUCT·SYSTEM PARTNER의 차이, 염색·호부·코팅의 화학물질 위험, 네 인증서가 증명하는 범위."}),
]

READ = {"zh": "閱讀全文 →", "en": "Read more →", "fr": "Lire la suite →", "es": "Leer más →",
        "ja": "続きを読む →", "ko": "자세히 보기 →"}

blocks = []
for c in CARDS:
    blocks.append('      <article class="post-card">')
    blocks.append('        <span class="tag" %s>%s</span>' % (attrs(c["cat"]), esc(c["cat"]["zh"])))
    blocks.append('        <h3 %s>%s</h3>' % (attrs(c["h3"]), esc(c["h3"]["zh"])))
    blocks.append('        <p %s>%s</p>' % (attrs(c["p"]), esc(c["p"]["zh"])))
    blocks.append('        <a class="more" href="%s" %s>%s</a>' % (c["slug"], attrs(READ), esc(READ["zh"])))
    blocks.append('      </article>')

new = "\n".join(blocks) + "\n"
path = "blog/index.html"
s = open(path, encoding="utf-8").read()
anchor = '      <div class="post-grid">\n'
assert s.count(anchor) == 1, s.count(anchor)
for c in CARDS:
    assert c["slug"] not in s, c["slug"]
s = s.replace(anchor, anchor + new, 1)
open(path, "w", encoding="utf-8", newline="").write(s)
print("inserted 2 cards into blog/index.html; file now %d bytes" % len(s.encode("utf-8")))
