# -*- coding: utf-8 -*-
"""往 blog/index.html 的 post-grid 顶部插入 2026-12-04 14:00 两篇新文章卡片（幂等，带断言）"""
import re

PATH = "blog/index.html"
s = open(PATH, encoding="utf-8").read()

CARDS = [
    dict(slug="eu-microplastics-restriction-glitter-hang-tags",
         tag=("環保法規與合規", "Environmental Regulation", "Réglementation environnementale",
              "Normativa ambiental", "環境法規と適合", "환경 규제와 적합성"),
         h=("亮粉吊牌與歐盟微塑膠限制：5 毫米門檻怎麼判",
            "Glitter Hang Tags and the EU Microplastics Restriction",
            "Étiquettes à paillettes et restriction UE sur les microplastiques",
            "Etiquetas con purpurina y la restricción UE de microplásticos",
            "ラメ入り吊り札とEU微プラスチック規制：5mmの線",
            "글리터 행택과 EU 미세플라스틱 규제: 5mm 기준"),
         p=("粒徑、聚合物身份、降解測試三道門檻，3 毫米亮片與燙鑽各自差在哪，要索取哪五份資料。",
            "Particle size, polymer identity and degradability, where 3 mm sequins and hot-fix stones differ, and the five documents to request.",
            "Taille, nature du polymère, biodégradabilité, le cas des sequins de 3 mm et des strass, et les cinq documents à demander.",
            "Tamaño, identidad del polímero, biodegradabilidad, el caso de lentejuelas de 3 mm y pedrería, y los cinco documentos.",
            "粒径・ポリマー同定・分解試験の三基準、3mm スパンコールとストーンの違い、求める五書類。",
            "입도·폴리머 정체·분해 시험 세 기준, 3mm 스팽글과 스톤의 차이, 요구할 다섯 서류.")),
    dict(slug="recycled-hang-tag-brightness-oba",
         tag=("環保材料與工藝", "Materials and Processes", "Matériaux et procédés",
              "Materiales y procesos", "素材と加工", "소재와 공정"),
         h=("再生紙吊牌為什麼看起來灰：亮度、螢光增白劑與補白",
            "Why Recycled Hang Tags Look Grey",
            "Pourquoi les étiquettes en papier recyclé paraissent grises",
            "Por qué las etiquetas de papel reciclado se ven grises",
            "再生紙の吊り札が灰色に見える理由",
            "재생지 행택이 회색으로 보이는 이유"),
         p=("ISO 2470 怎麼讀、增白劑為何被品牌清單點名、三種補白做法各自的回收代價。",
            "How to read ISO 2470, why brighteners get flagged, and the recycling cost of three ways to add white.",
            "Lire l'ISO 2470, pourquoi les azurants sont restreints, et le coût recyclage de trois façons d'ajouter du blanc.",
            "Leer la ISO 2470, por qué se restringen los abrillantadores y el coste de reciclaje de tres formas de añadir blanco.",
            "ISO 2470 の読み方、増白剤が制限される理由、三つの補白とリサイクル代价。",
            "ISO 2470 판독법, 증백제가 제한되는 이유, 세 가지 백색 보정의 재활용 비용.")),
]

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
LH = dict(zip(LANGS, range(6)))


def card_html(c):
    tag = " ".join('data-%s="%s"' % (l, c["tag"][LH[l]]) for l in LANGS)
    h = " ".join('data-%s="%s"' % (l, c["h"][LH[l]]) for l in LANGS)
    p = " ".join('data-%s="%s"' % (l, c["p"][LH[l]]) for l in LANGS)
    more = " ".join('data-%s="%s"' % (l, v) for l, v in zip(
        LANGS, ["閱讀全文 →", "Read more →", "Lire la suite →", "Leer más →", "続きを読む →", "자세히 보기 →"]))
    return ('      <article class="post-card">\n'
            '        <span class="tag" %s>%s</span>\n'
            '        <h3 %s>%s</h3>\n'
            '        <p %s>%s</p>\n'
            '        <a class="more" href="%s.html" %s>閱讀全文 →</a>\n'
            '      </article>\n') % (tag, c["tag"][0], h, c["h"][0], p, c["p"][0], c["slug"], more)


anchor = '      <div class="post-grid">\n'
assert s.count(anchor) == 1, "post-grid anchor: %d" % s.count(anchor)

new_cards = ""
for c in CARDS:
    if 'href="%s.html"' % c["slug"] in s:
        print("skip (already present):", c["slug"])
        continue
    new_cards += card_html(c)

assert new_cards, "no card generated"
s = s.replace(anchor, anchor + new_cards, 1)
open(PATH, "w", encoding="utf-8", newline="").write(s)
print("inserted cards:", new_cards.count('<article class="post-card">'))
for c in CARDS:
    print(c["slug"], "hits:", s.count('href="%s.html"' % c["slug"]))
