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
    dict(slug="laminated-paper-bag-adhesive-recyclability.html",
         cat={"zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux durables",
              "es": "Materiales sostenibles", "ja": "環境配慮素材と加工", "ko": "친환경 소재와 공정"},
         h3={"zh": "紙袋覆膜怎麼選：三種膠系與殘留溶劑",
             "en": "Lamination for Custom Paper Bags: Three Adhesives Compared",
             "fr": "Contrecollage des sacs papier : trois colles comparées",
             "es": "Laminado de bolsas de papel: tres adhesivos comparados",
             "ja": "紙袋のラミネート：三つの接着系を比較",
             "ko": "종이백 라미네이팅: 세 가지 접착계 비교"},
         p={"zh": "溶劑型、水性與無溶劑在殘留溶劑、VOC 與回漿上的差別，附 GB/T 10004 的驗收數字與 PPWR 可回收性核對。",
            "en": "Solvent-based, water-based and solventless compared on residual solvent, VOC and repulpability, with GB/T 10004 acceptance figures.",
            "fr": "Solvant, aqueux et sans solvant comparés sur les solvants résiduels, les COV et la repulpabilité, avec les valeurs de GB/T 10004.",
            "es": "Con disolvente, al agua y sin disolvente comparados en disolvente residual, COV y repulpabilidad, con valores de GB/T 10004.",
            "ja": "溶剤型・水性・無溶剤を残留溶剤、VOC、パルプ化で比較。GB/T 10004 の受入値付き。",
            "ko": "용제형·수성·무용제를 잔류용제, VOC, 재펄프화로 비교. GB/T 10004 검수 수치 포함."}),
    dict(slug="oxo-degradable-garment-bag-ban-eu.html",
         cat={"zh": "綠色聲明與綠色洗白", "en": "Green Claims & Greenwashing", "fr": "Allégations et écoblanchiment",
              "es": "Alegaciones y lavado verde", "ja": "グリーン主張とグリーンウォッシュ", "ko": "그린워싱과 표시"},
         h3={"zh": "「可降解」不能再隨便印：歐盟紅線與替代路線",
             "en": "Biodegradable Claims the EU Bans, and What to Print Instead",
             "fr": "Les allégations biodégradables interdites dans l'UE",
             "es": "Las alegaciones biodegradables prohibidas en la UE",
             "ja": "EU が禁じる「生分解性」表示と代替案",
             "ko": "EU가 금지하는 '생분해성' 표시와 대안"},
         p={"zh": "氧化降解自 2021 年被禁、(EU) 2024/825 收緊籠統宣稱；三條合規路線與該向供應商要的五份憑證。",
            "en": "Oxo-degradable has been banned since 2021 and (EU) 2024/825 tightens generic claims: three compliant routes and five documents to request.",
            "fr": "L'oxo-dégradable est interdit depuis 2021 et (UE) 2024/825 resserre les allégations génériques : trois voies conformes et cinq pièces à demander.",
            "es": "El oxo-degradable está prohibido desde 2021 y (UE) 2024/825 aprieta las alegaciones genéricas: tres rutas conformes y cinco documentos.",
            "ja": "酸化分解性は 2021 年から禁止、(EU) 2024/825 で包括表示も厳格化。三つの適合ルートと求めたい五つの書類。",
            "ko": "산화분해성은 2021년부터 금지, (EU) 2024/825로 포괄 표시도 강화. 세 가지 적합 경로와 요구할 다섯 가지 서류."}),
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
