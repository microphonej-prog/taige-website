# -*- coding: utf-8 -*-
"""往 blog/index.html 的 post-grid 顶部插入两篇新文章卡片（幂等，带断言）"""
import re

PATH = "blog/index.html"
s = open(PATH, encoding="utf-8").read()

CARDS = [
    dict(slug="bagasse-paper-hang-tags-guide",
         tag=("環保材料與工藝", "Sustainable Materials", "Matériaux durables",
              "Materiales sostenibles", "環境配慮素材と加工", "친환경 소재와 공정"),
         h=("蔗渣紙吊牌：無木纖維的規格與聲明",
            "Bagasse Paper Hang Tags: Specs and Claims",
            "Étiquettes en bagasse : specs et allégations",
            "Etiquetas de bagazo: specs y alegaciones",
            "バガス紙の吊り札：規格と表示",
            "버개스 종이 행택: 규격과 표시"),
         p=("短纖維讓 300 g/m² 只等於 250–280 的白卡：克重補多少、無木與可堆肥聲明怎麼寫。",
            "Short fibre makes 300 g/m² behave like 250–280: how much weight to add, and which claims hold.",
            "La fibre courte rend un 300 g/m² équivalent à 250–280 : grammage à ajouter et allégations.",
            "La fibra corta hace que 300 g/m² rinda como 250–280: gramaje a añadir y alegaciones.",
            "短繊維では 300 g/m² が 250〜280 相当に。坪量の補い方と表示の書き方。",
            "짧은 섬유라 300 g/m²가 250~280 수준. 평량 보정과 표시 방법.")),
    dict(slug="ocean-bound-plastic-garment-bags-guide",
         tag=("認證與碳", "Certification and Carbon", "Certification et carbone",
              "Certificación y carbono", "認証と炭素", "인증과 탄소"),
         h=("海洋塑料衣袋：OBP 認證與追溯鏈",
            "Ocean-Bound Plastic Garment Bags: OBP Proof",
            "Sacs en plastique océanique : preuves OBP",
            "Bolsas de plástico oceánico: pruebas OBP",
            "海洋プラスチック衣料袋：OBP証明",
            "해양 플라스틱 의류 봉투: OBP 증명"),
         p=("50 公里與 200 公尺怎麼定義、交易證書要收幾張、膜厚與聲明怎麼配。",
            "The 50 km and 200 m rules, which certificates to collect, and how thick the film must run.",
            "Les règles 50 km et 200 m, les certificats à collecter et l'épaisseur du film.",
            "Las reglas de 50 km y 200 m, los certificados a reunir y el espesor del film.",
            "50km・200m の定義、集める証明、フィルム厚の決め方。",
            "50km·200m 정의, 받아야 할 증명, 필름 두께 설정.")),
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
