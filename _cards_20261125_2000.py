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
    dict(slug="oeko-tex-eco-passport-trims-guide.html",
         cat={"zh": "認證與碳", "en": "Certification & Carbon", "fr": "Certification et carbone",
              "es": "Certificación y carbono", "ja": "認証と炭素", "ko": "인증과 탄소"},
         h3={"zh": "ECO PASSPORT 認證的是油墨與膠，不是吊牌",
             "en": "ECO PASSPORT Certifies the Ink, Not the Hang Tag",
             "fr": "L'ECO PASSPORT certifie l'encre, pas l'étiquette",
             "es": "La ECO PASSPORT certifica la tinta, no la etiqueta",
             "ja": "ECO PASSPORT が認証するのはインクで、吊り札ではない",
             "ko": "ECO PASSPORT가 인증하는 것은 잉크이지 행택이 아니다"},
         p={"zh": "證書持有人是油墨廠還是輔料廠，決定買家該要哪一張。四類 BOM 項目、四個可核驗測試。",
            "en": "Who holds the certificate decides which one the buyer needs. Four BOM lines, four tests that can be verified.",
            "fr": "Le titulaire du certificat décide lequel demander. Quatre lignes de nomenclature, quatre essais vérifiables.",
            "es": "Quién ostenta el certificado decide cuál pedir. Cuatro líneas del BOM, cuatro ensayos verificables.",
            "ja": "証明書の保有者が誰かで、求めるべき 1 枚が変わります。BOM の 4 項目と検証可能な 4 試験。",
            "ko": "증서 보유 주체에 따라 요구할 서류가 달라집니다. BOM 네 항목과 검증 가능한 네 가지 시험."}),
    dict(slug="mono-material-poly-bag-recyclability-design.html",
         cat={"zh": "循環與減量", "en": "Circularity & Reduction", "fr": "Circularité et réduction",
              "es": "Circularidad y reducción", "ja": "循環と削減", "ko": "순환과 감량"},
         h3={"zh": "單一材質膠袋：可回收性在選樹脂時就定了",
             "en": "Mono-Material Bags: Recyclability Is Fixed at the Resin",
             "fr": "Sacs mono-matériau : la recyclabilité se fige à la résine",
             "es": "Bolsas monomaterial: la reciclabilidad se fija en la resina",
             "ja": "モノマテリアル袋：リサイクル性は樹脂選定で決まる",
             "ko": "단일 소재 백: 재활용성은 수지 선택에서 정해진다"},
         p={"zh": "碳黑顏料、阻隔層、紙吊頭三處最常把袋子擋在回收流外；「可回收」該怎麼寫才不違規。",
            "en": "Carbon black, barrier layers and paper headers are what keep a bag out of the stream, plus how to word the claim.",
            "fr": "Noir de carbone, couches barrière et cartes cartonnées excluent le sac de la filière, et comment formuler l'allégation.",
            "es": "Negro de carbono, barreras y cabeceras de cartón dejan la bolsa fuera, y cómo redactar la alegación.",
            "ja": "カーボンブラック・バリア層・紙ヘッダーが回収流から外す主因です。表示の書き方も解説。",
            "ko": "카본블랙, 배리어층, 종이 헤더가 회수 흐름을 막는 주범입니다. 표시 문장법도 정리."}),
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
