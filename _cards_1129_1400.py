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
    dict(slug="korea-packaging-epr-garment-bags.html",
         cat={"zh": "環保法規與合規", "en": "Regulations and Compliance", "fr": "Réglementation et conformité",
              "es": "Normativa y cumplimiento", "ja": "環境法規と適合", "ko": "환경 규제와 적합성"},
         h3={"zh": "韓國包裝 EPR：一個袋子上的兩種標示，少一個就卡關",
             "en": "Two Marks on a Korean Poly Bag, and Only One Carries a Grade",
             "fr": "Deux marquages sur un sac coréen, un seul porte une note",
             "es": "Dos marcados en una bolsa coreana, solo uno lleva calificación",
             "ja": "韓国の袋に付く二つの表示、等級があるのは一つだけ",
             "ko": "한국 포장백의 두 표시, 등급이 붙는 것은 하나뿐"},
         p={"zh": "分類排出標示與回收等級兩套邏輯、材質結構自主評估怎麼做、等級被哪些複合結構拉低，以及進口商申報時要的八項資料。",
            "en": "How the sorting mark and the recyclability grade differ, what pushes a bag down a grade, and the eight data points the importer needs to file.",
            "fr": "Ce qui distingue le marquage de tri de la note de recyclabilité, ce qui fait baisser la note et les huit données à fournir à l'importateur.",
            "es": "En qué se diferencian el marcado de separación y la calificación, qué baja la nota y los ocho datos que necesita el importador.",
            "ja": "分別排出表示と再活用等級の違い、等級を下げる複合構造、輸入者が申告に必要とする八つのデータ。",
            "ko": "분리배출 표시와 재활용 등급의 차이, 등급을 떨어뜨리는 구조, 수입업자가 신고에 필요한 여덟 가지 자료."}),
    dict(slug="reusable-garment-mailer-spec-guide.html",
         cat={"zh": "循環與減量", "en": "Circularity and Reduction", "fr": "Circularité et réduction",
              "es": "Circularidad y reducción", "ja": "循環と削減", "ko": "순환과 감축"},
         h3={"zh": "可重複使用的寄件袋，先寫往返次數再談材質",
             "en": "Write the Trip Count Before You Choose the Fabric",
             "fr": "Écrivez le nombre de rotations avant de choisir la matière",
             "es": "Escriba el número de viajes antes de elegir el material",
             "ja": "素材を選ぶ前に往復回数を決める",
             "ko": "소재를 고르기 전에 왕복 횟수를 정하십시오"},
         p={"zh": "三種真的在跑的回收模式、rPET 織物與 PU 塗層的規格、袋子自己的洗護標籤，以及 8–15 趟的損益平衡。",
            "en": "Three return models that ship, the rPET and PU spec, the bag's own care label, and the 8 to 15 trip break-even.",
            "fr": "Trois modèles réellement en circulation, la spécification rPET et PU, l'étiquette d'entretien du sac et le seuil de 8 à 15 rotations.",
            "es": "Tres modelos que circulan, la especificación rPET y PU, la etiqueta de cuidado de la bolsa y el equilibrio entre 8 y 15 viajes.",
            "ja": "実際に回っている三つの方式、rPET と PU の仕様、袋自身の取扱い表示、8〜15 往復の損益分岐。",
            "ko": "실제로 운영되는 세 가지 방식, rPET와 PU 사양, 백 자체의 취급 라벨, 8~15회 손익분기."}),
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
