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
    dict(slug="recycled-cotton-woven-label-guide.html",
         cat={"zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux durables",
              "es": "Materiales sostenibles", "ja": "環境配慮素材と加工", "ko": "친환경 소재와 공정"},
         h3={"zh": "再生棉織嘜：GRS 4.0 要證明什麼，短纖維又讓你付多少代價",
             "en": "Recycled Cotton Woven Labels: What GRS 4.0 Certifies, What Short Staple Costs",
             "fr": "Étiquettes tissées en coton recyclé : GRS 4.0 et le coût de la fibre courte",
             "es": "Etiquetas tejidas de algodón reciclado: GRS 4.0 y el coste de la fibra corta",
             "ja": "再生コットンの織りラベル：GRS 4.0 の証明と短繊維のコスト",
             "ko": "재생 면 직조 라벨: GRS 4.0의 증명과 짧은 섬유의 비용"},
         p={"zh": "20% 可認證、50% 才能掛 logo；強力掉多少、色差怎麼控、六個市場的標籤各寫什麼。",
            "en": "Certifiable at 20 percent, logo at 50: how much strength drops, how to control shade, and what six markets print.",
            "fr": "Certifiable à 20 %, logo à 50 % : perte de résistance, maîtrise de la teinte et ce qu'impriment six marchés.",
            "es": "Certificable al 20 %, logotipo al 50 %: cuánta resistencia se pierde, cómo controlar el tono y qué imprime cada mercado.",
            "ja": "20% で認証、50% でロゴ。強度の低下、色差の管理、六市場の表示を整理します。",
            "ko": "20%면 인증, 50%여야 로고. 강도 저하, 색차 관리, 여섯 시장의 표시를 정리합니다."}),
    dict(slug="higg-msi-fem-trims-data-guide.html",
         cat={"zh": "認證與碳足跡", "en": "Certification & Carbon", "fr": "Certification et carbone",
              "es": "Certificación y carbono", "ja": "認証とカーボン", "ko": "인증과 탄소"},
         h3={"zh": "Higg MSI 與 Higg FEM：品牌來要數據時能給什麼",
             "en": "Higg MSI vs Higg FEM: What a Trim Supplier Can Hand Over",
             "fr": "Higg MSI et Higg FEM : ce qu'un fournisseur peut remettre",
             "es": "Higg MSI y Higg FEM: qué puede entregar un proveedor",
             "ja": "Higg MSI と Higg FEM：供給会社が出せるデータ",
             "ko": "Higg MSI와 Higg FEM: 공급사가 줄 수 있는 데이터"},
         p={"zh": "一個評材料、一個問工廠；四項可自證的營運數字，以及為何 MSI 分數不能當產品碳足跡。",
            "en": "One scores materials, one asks the factory: four numbers you can prove, and why an MSI score is not a footprint.",
            "fr": "L'un note les matières, l'autre interroge l'usine : quatre chiffres prouvables et pourquoi un score MSI n'est pas une empreinte.",
            "es": "Una puntúa materiales, otra pregunta a la fábrica: cuatro cifras demostrables y por qué una MSI no es una huella.",
            "ja": "一方は素材、他方は工場。自社で示せる四つの数値と、MSI スコアがカーボンフットプリントにならない理由。",
            "ko": "하나는 소재, 다른 하나는 공장. 스스로 입증할 네 가지 수치와 MSI 점수가 탄소발자국이 아닌 이유."}),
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
