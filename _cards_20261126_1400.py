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
    dict(slug="carbon-footprint-hang-tag-label.html",
         cat={"zh": "認證與碳數據", "en": "Certification & Carbon Data", "fr": "Certification et données carbone",
              "es": "Certificación y datos de carbono", "ja": "認証とカーボンデータ", "ko": "인증과 탄소 데이터"},
         h3={"zh": "吊牌上的碳數字是聲明，不是報告",
             "en": "A Carbon Number on a Hang Tag Is a Claim, Not a Report",
             "fr": "Un chiffre carbone sur une étiquette est une allégation, pas un rapport",
             "es": "Una cifra de carbono en una etiqueta es una declaración, no un informe",
             "ja": "下げ札のカーボン数値は報告書ではなく表明です",
             "ko": "행택의 탄소 수치는 보고서가 아니라 주장입니다"},
         p={"zh": "55 × 90 mm、300 g/m² 一張 1.485 克——碳數字怎麼算、哪一級證據可以印、供應商要交哪些資料。",
            "en": "A 55 × 90 mm tag at 300 g/m² weighs 1.485 g. How the carbon figure is built, which evidence level may be printed, and the data to demand.",
            "fr": "Une étiquette 55 × 90 mm en 300 g/m² pèse 1,485 g. Comment se construit le chiffre, quel niveau de preuve imprimer, quelles données exiger.",
            "es": "Una etiqueta de 55 × 90 mm en 300 g/m² pesa 1,485 g. Cómo se construye la cifra, qué nivel de prueba imprimir y qué datos exigir.",
            "ja": "55 × 90 mm、300 g/m² で 1 枚 1.485 g。数値の組み立て方、刷れる証拠水準、求めるべきデータ。",
            "ko": "55 × 90 mm, 300 g/m²이면 한 장 1.485 g. 수치 구성 방식, 인쇄 가능한 증거 수준, 요구할 데이터."}),
    dict(slug="recycled-ribbon-rpet-vs-paper-guide.html",
         cat={"zh": "環保材料與工藝", "en": "Materials & Processes", "fr": "Matériaux et procédés",
              "es": "Materiales y procesos", "ja": "素材と加工", "ko": "소재와 공정"},
         h3={"zh": "再生緞帶：rPET 改變了什麼，紙質在哪裡勝出",
             "en": "Recycled Ribbon: What rPET Changes, and Where Paper Wins",
             "fr": "Ruban recyclé : ce que le rPET change, et où le papier gagne",
             "es": "Cinta reciclada: qué cambia el rPET y dónde gana el papel",
             "ja": "再生リボン：rPET が変えるもの、紙が勝る場面",
             "ko": "재생 리본: rPET가 바꾸는 것, 종이가 이기는 지점"},
         p={"zh": "15 mm 緞帶每米 2.7 克，一個蝴蝶結 8 克。rPET 的強力、耐熱與色差，紙繩與棉帶的取捨，GRS 與牢度文件。",
            "en": "2.7 g per metre at 15 mm, 8 g per bow. rPET on strength, heat and shade, the paper-cord trade-off, and the GRS papers.",
            "fr": "2,7 g au mètre en 15 mm, 8 g par nœud. Le rPET en résistance, chaleur et teinte, l'arbitrage papier, les documents GRS.",
            "es": "2,7 g por metro a 15 mm, 8 g por lazo. El rPET en resistencia, calor y tono, el dilema del papel y los documentos GRS.",
            "ja": "15 mm で 1 m 2.7 g、結び一つ 8 g。rPET の強度・耐熱・色差、紙紐との取捨、GRS 書類。",
            "ko": "15 mm에서 1 m 2.7 g, 장식 하나 8 g. rPET의 강도·내열·색차, 종이끈과의 선택, GRS 서류."}),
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
