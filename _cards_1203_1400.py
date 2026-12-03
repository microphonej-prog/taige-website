# -*- coding: utf-8 -*-
"""往 blog/index.html 的 post-grid 顶部插入两篇新文章卡片（幂等，带断言）"""
import re

PATH = "blog/index.html"
s = open(PATH, encoding="utf-8").read()

CARDS = [
    dict(slug="recycled-paper-bag-strength-basis-weight",
         tag=("環保材料與工藝", "Sustainable Materials", "Matériaux durables",
              "Materiales sostenibles", "環境配慮素材と加工", "친환경 소재와 공정"),
         h=("100% 再生紙袋：纖維變短後，克重與提手要補多少",
            "100% Recycled Paper Bags: Basis Weight and Handle Compensation",
            "Sacs 100 % recyclé : grammage et poignée à compenser",
            "Bolsas 100 % recicladas: gramaje y asa a compensar",
            "100%再生紙の紙袋：坪量と手提げの補い方",
            "100% 재생 종이 봉투: 평량과 손잡이 보정"),
         p=("再生纖維更短、抗張低 10–20%：克重補多少、提手貼片要多寬、印前該做哪三項測試。",
            "Shorter fibres run 10 to 20 percent lower in tensile: how much g/m² to add, how wide the patch, which tests to run.",
            "Fibre plus courte, traction 10 à 20 % moindre : grammage à ajouter, renfort, essais.",
            "Fibra más corta, tracción 10 a 20 % menor: gramaje, refuerzo y ensayos.",
            "短い繊維で引張は 10〜20% 低下。坪量の足し方、補強幅、試験項目。",
            "짧은 섬유로 인장 10~20% 저하. 평량 보정, 보강 폭, 시험 항목.")),
    dict(slug="overpackaging-limits-korea-japan-garment-bags",
         tag=("環保法規與合規", "Regulation and Compliance", "Réglementation et conformité",
              "Normativa y cumplimiento", "環境規制とコンプライアンス", "환경 규제와 컴플라이언스"),
         h=("過度包裝紅線：韓國空隙比與日本層數",
            "Overpacking Limits: Korea Void Ratio and Japan Layers",
            "Sur-emballage : vide en Corée, couches au Japon",
            "Sobreembalaje: hueco en Corea, capas en Japón",
            "過大包装の上限：韓国の空隙率と日本の層数",
            "과대포장 상한: 한국 공간비율과 일본 층수"),
         p=("韓國 20%／2 層、日本衣架袋收費、歐盟 2030 年 50%——服裝袋怎麼改尺寸與層數。",
            "Korea 20 percent and two layers, Japan charging for covers, EU 50 percent in 2030: how to re-cut the bag.",
            "Corée 20 % et deux couches, Japon qui facture les housses, UE 50 % en 2030.",
            "Corea 20 % y dos capas, Japón cobrando fundas, UE 50 % en 2030.",
            "韓国 20%・2 層、日本のカバー有料化、EU 2030 年 50%。袋の寸法と層の直し方。",
            "한국 20%·2회, 일본 커버 유료화, EU 2030년 50%. 봉투 치수와 층 조정.")),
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
