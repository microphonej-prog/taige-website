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
    dict(slug="japan-plastic-recycling-law-garment-packaging-bags.html",
         cat={"zh": "環保法規與合規", "en": "Regulations & Compliance", "fr": "Réglementation et conformité",
              "es": "Normativa y cumplimiento", "ja": "環境法規と適合", "ko": "환경 규제와 적합성"},
         h3={"zh": "日本市場的服裝包裝袋：兩條法律決定了厚度、標示與說法",
             "en": "In Japan, Two Statutes Decide Your Garment Bag's Film, Mark and Wording",
             "fr": "Au Japon, deux lois décident du film, du marquage et des mentions de votre sac",
             "es": "En Japón, dos leyes deciden el film, el marcado y las menciones de su bolsa",
             "ja": "日本の衣類用ポリ袋は、二つの法律が厚み・表示・表現を決めています",
             "ko": "일본 의류 비닐봉투는 두 개의 법이 두께·표시·표현을 결정합니다"},
         p={"zh": "容リ法把回收成本壓在賣方身上，塑膠資源循環法把衣類用カバー列進十二項指定製品。40 µm 到 30 µm 的取捨與下單前要的五份資料。",
            "en": "One law allocates the recycling cost to the seller, the other names garment covers among twelve designated products. The 40 to 30 µm trade-off and five documents to request.",
            "fr": "Une loi met le coût du recyclage à la charge du vendeur, l'autre classe les housses parmi douze produits désignés. L'arbitrage 40 à 30 µm et cinq documents à exiger.",
            "es": "Una ley traslada el coste del reciclaje al vendedor, la otra incluye las fundas entre doce productos designados. El dilema de 40 a 30 µm y cinco documentos.",
            "ja": "一方は再商品化費用を販売者に配分し、他方は衣類用カバーを十二品目に位置づけます。40 から 30 µm の取捨と発注前に揃える五つの資料。",
            "ko": "한 법은 재활용 비용을 판매자에게 배분하고, 다른 법은 의류용 커버를 12개 품목에 포함합니다. 40에서 30 µm로 줄이는 선택과 발주 전 다섯 자료."}),
    dict(slug="bpa-free-thermal-price-ticket-guide.html",
         cat={"zh": "環保材料與工藝", "en": "Materials & Processes", "fr": "Matériaux et procédés",
              "es": "Materiales y procesos", "ja": "素材と加工", "ko": "소재와 공정"},
         h3={"zh": "價格貼紙最小，卻是最先被追問環保的那一片",
             "en": "The Price Sticker Is the Smallest Trim, and the First One Questioned",
             "fr": "Le ticket de prix est le plus petit accessoire, et le premier interrogé",
             "es": "El ticket de precio es el accesorio más pequeño y el primero en ser cuestionado",
             "ja": "価格シールは最も小さい副資材であり、最初に環境を問われる一片です",
             "ko": "가격 스티커는 가장 작은 부자재이면서 가장 먼저 환경을 질문받는 조각입니다"},
         p={"zh": "BPA 已被 REACH 附件 XVII 第 66 項限制在 0.02%，雙酚 S 與無酚型怎麼選；玻璃紙離型紙為何是回收瓶頸。",
            "en": "BPA is capped at 0.02% by REACH Annex XVII entry 66. Choosing between BPS and phenol-free, and why the glassine liner is the real bottleneck.",
            "fr": "Le BPA est plafonné à 0,02 % par l'annexe XVII entrée 66 du règlement REACH. BPS ou sans phénol, et pourquoi la doublure glassine bloque le recyclage.",
            "es": "El BPA está limitado al 0,02 % por el anexo XVII entrada 66 de REACH. BPS o sin fenol, y por qué el soporte glassine bloquea el reciclaje.",
            "ja": "BPA は REACH 附属書 XVII 第 66 項で 0.02% に制限。BPS と無フェノールの選択、グラシン台紙が再資源化の瓶颈になる理由。",
            "ko": "BPA는 REACH 부속서 XVII 제66항으로 0.02%로 제한됩니다. BPS와 무페놀의 선택, 글라신 이형지가 재활용 병목인 이유."}),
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
