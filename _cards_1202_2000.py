# -*- coding: utf-8 -*-
"""把 2026-12-02 20:00 两篇文章卡片插到 blog/index.html 的 post-grid 顶部（六语 data-*）。"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
ENTITY = re.compile(r'&(?!(?:amp|quot|lt|gt|#x27|#\d+);)')


def esc(v):
    return ENTITY.sub('&amp;', v).replace('"', '&quot;')


def attrs(dd):
    return ' '.join('data-%s="%s"' % (l, esc(dd[l])) for l in LANGS)


CARDS = [
    dict(slug="nir-sortable-garment-bag-hang-tag.html",
         cat={"zh": "循環與減量", "en": "Circularity and Reduction", "fr": "Circularité et réduction",
              "es": "Circularidad y reducción", "ja": "循環と削減", "ko": "순환과 감축"},
         h3={"zh": "黑膠袋與黑吊牌：為什麼在分選線上消失",
             "en": "Black Bags and Black Tags: Why They Vanish at Sorting",
             "fr": "Sacs et étiquettes noirs : pourquoi ils disparaissent au tri",
             "es": "Bolsas y etiquetas negras: por qué desaparecen en el triaje",
             "ja": "黒い袋と黒い吊り札：選別ラインで消える理由",
             "ko": "검은 봉투와 검은 행택: 선별 라인에서 사라지는 이유"},
         p={"zh": "碳黑吸收近紅外光，PE 覆膜與塑料吊粒讓整張吊牌降級。哪些必須換材質、哪些只要減墨，以及該向供應商要什麼測試報告。",
            "en": "Carbon black swallows near-infrared light, and PE lamination or a plastic barb downgrades the whole tag. What must change material, what needs only less ink, and which test report to request.",
            "fr": "Le noir de carbone absorbe le proche infrarouge, et un pelliculage PE ou une attache plastique déclassent toute l'étiquette. Ce qui doit changer de matière, ce qui demande moins d'encre et quel rapport exiger.",
            "es": "El negro de carbono absorbe el infrarrojo cercano y el laminado PE o un precinto plástico degradan toda la etiqueta. Qué debe cambiar de material, qué solo necesita menos tinta y qué informe pedir.",
            "ja": "カーボンブラックは近赤外光を吸収し、PE ラミやプラ製タグピンは吊り札全体を低級化します。素材を変える項目、インキを減らすだけで足りる項目、取るべき試験報告書を整理します。",
            "ko": "카본블랙은 근적외선을 흡수하고 PE 라미네이트나 플라스틱 태그핀이 행택 전체를 저급화합니다. 소재를 바꿔야 할 항목, 잉크만 줄이면 되는 항목, 받아야 할 시험 성적서를 정리합니다."}),
    dict(slug="soy-vegetable-ink-hang-tag-paper-bag.html",
         cat={"zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux durables",
              "es": "Materiales sostenibles", "ja": "環境配慮素材と加工", "ko": "친환경 소재와 공정"},
         h3={"zh": "大豆油墨印吊牌與紙袋：真正改變的是什麼",
             "en": "Soy Ink on Tags and Paper Bags: What It Really Changes",
             "fr": "Encre végétale sur étiquettes et sacs : ce qui change",
             "es": "Tinta vegetal en etiquetas y bolsas: qué cambia",
             "ja": "大豆インキの吊り札と紙袋：実際に変わるもの",
             "ko": "콩기름 잉크 행택과 종이봉투: 실제로 달라지는 것"},
         p={"zh": "VOC 到底省在哪一段、脫墨與礦物油風險怎麼算、四種油墨體系怎麼選，以及哪些聲稱能印、哪些會被判綠色洗白。",
            "en": "Where the VOC saving actually happens, how deinking and mineral-oil risk are measured, how four ink systems compare, and which claims survive scrutiny.",
            "fr": "Où se fait réellement l'économie de COV, comment se mesurent désencrage et risque d'huiles minérales, comment comparer quatre systèmes d'encre et quelles allégations tiennent.",
            "es": "Dónde se produce realmente el ahorro de COV, cómo se miden desentintado y riesgo de aceites minerales, cómo comparar cuatro sistemas y qué alegaciones resisten.",
            "ja": "VOC の削減が実際どこで起きるのか、脱墨性と鉱物油リスクの測り方、四つのインキ方式の比較、そして通用する表示と通用しない表示。",
            "ko": "VOC 절감이 실제 어디서 일어나는지, 탈묵성과 광물유 위험을 어떻게 측정하는지, 네 가지 잉크 방식의 비교, 통하는 표시와 통하지 않는 표시."}),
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
