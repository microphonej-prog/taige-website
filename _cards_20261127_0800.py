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
    dict(slug="india-epr-plastic-packaging-apparel-poly-bags.html",
         cat={"zh": "環保法規與合規", "en": "Regulations & Compliance", "fr": "Réglementation et conformité",
              "es": "Normativa y cumplimiento", "ja": "環境法規と適合", "ko": "환경 규제와 적합성"},
         h3={"zh": "在印度，服裝包裝袋不是贈品，而是一份要申報的物料",
             "en": "In India, a Garment Poly Bag Is a Declared Material, Not a Free Extra",
             "fr": "En Inde, le sac de vêtement est une matière déclarée, pas un accessoire gratuit",
             "es": "En India, la bolsa de prendas es un material declarado, no un extra gratuito",
             "ja": "インドでは、衣類用ポリ袋は「ただの袋」ではなく申告すべき資材です",
             "ko": "인도에서 의류 비닐봉투는 덤이 아니라 신고해야 하는 자재입니다"},
         p={"zh": "印度把生產者、進口商與品牌拉進同一條 EPR 義務；120 µm 只針對購物袋，服裝袋另有分類。附規格表與索證清單。",
            "en": "India puts producer, importer and brand under one EPR duty. The 120-micron rule covers carry bags, not garment bags. A spec table and document checklist.",
            "fr": "L'Inde place producteur, importateur et marque sous une même obligation EPR. Les 120 microns visent les sacs de caisse, pas les sacs de vêtement.",
            "es": "India sitúa a productor, importador y marca bajo una misma obligación EPR. Las 120 micras afectan a bolsas de caja, no a bolsas de prendas.",
            "ja": "インドは生産者・輸入者・ブランドを同じ EPR 義務の下に置きます。120 µm は買物袋が対象で、衣類用袋は別分類です。",
            "ko": "인도는 생산자·수입자·브랜드를 같은 EPR 의무 아래 둡니다. 120 µm는 쇼핑백 대상이며 의류 봉투는 별도 분류입니다."}),
    dict(slug="recycled-paper-desiccant-sachets-guide.html",
         cat={"zh": "循環與減量", "en": "Circularity & Reduction", "fr": "Circularité et réduction",
              "es": "Circularidad y reducción", "ja": "循環と削減", "ko": "순환과 감축"},
         h3={"zh": "乾燥劑小袋，是紙箱裡最後一塊沒人管的塑膠",
             "en": "The Desiccant Sachet Is the Last Plastic Nobody Specifies",
             "fr": "Le sachet déshydratant, dernier plastique que personne ne spécifie",
             "es": "La bolsita desecante es el último plástico que nadie especifica",
             "ja": "乾燥剤の小袋は、誰も指定しない最後のプラスチックです",
             "ko": "제습제 봉투는 아무도 규격을 정하지 않는 마지막 플라스틱입니다"},
         p={"zh": "劑量按 DIN 55473 算、紙袋與 PE 複合袋的回收去向不同、再生溫度有上限，還有打包前的移除動作。",
            "en": "Dose to DIN 55473, paper and PE-coated sachets go to different streams, regeneration has a temperature ceiling, and baling needs one removal step.",
            "fr": "Dosage DIN 55473, papier et complexé PE ne vont pas dans la même filière, la régénération a un plafond et la mise en balle exige une étape.",
            "es": "Dosis según DIN 55473, papel y laminado PE van a flujos distintos, la regeneración tiene techo y el empacado exige un paso previo.",
            "ja": "DIN 55473 の剤量、紙と PE 複合で行き先が違い、再生には温度上限があり、梱包前の取り出し作業が要ります。",
            "ko": "DIN 55473 용량, 종이와 PE 라미네이트의 상이한 흐름, 재생 온도 한계, 그리고 베일 포장 전 제거 단계."}),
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
