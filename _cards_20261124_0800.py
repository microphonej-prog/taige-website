# -*- coding: utf-8 -*-
"""把两篇新文章卡片插到 blog/index.html 的 post-grid 顶部（六语 data-*）。"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
ENTITY = re.compile(r'&(?!(?:amp|quot|lt|gt|#x27|#\d+);)')


def esc(v):
    return ENTITY.sub('&amp;', v).replace('"', '&quot;')


def attrs(dd):
    return ' '.join('data-%s="%s"' % (l, esc(dd[l])) for l in LANGS)


CARDS = [
    dict(slug="garment-trims-category-list-guide.html",
         cat={"zh": "輔料基礎", "en": "Trims Basics", "fr": "Bases des accessoires",
              "es": "Fundamentos de accesorios", "ja": "副資材の基本", "ko": "부자재 기초"},
         h3={"zh": "服裝輔料八類清單：按功能，不按材質", "en": "Eight Groups of Garment Trims, Sorted by Function",
             "fr": "Huit groupes d'accessoires, triés par fonction", "es": "Ocho grupos de accesorios por función",
             "ja": "副資材 8 分類：素材ではなく機能で", "ko": "부자재 여덟 그룹: 소재가 아니라 기능"},
         p={"zh": "閉合、結構、標識、懸掛、彈性、裝飾、包裝、功能安全——每組一個責任人、一個必寫的數字，還有一份規格書的六個欄位。",
            "en": "Closures, structure, labels, hanging, elastic, decoration, packaging, safety: one owner, one number and six fields per line.",
            "fr": "Fermetures, structure, étiquettes, suspension, élastiques, décoration, emballage, sécurité : un responsable et un chiffre par groupe.",
            "es": "Cierres, estructura, etiquetas, colgado, elásticos, decoración, embalaje y seguridad: un responsable y una cifra por grupo.",
            "ja": "閉合・構造・表示・吊り下げ・伸縮・装飾・包装・機能安全。各グループの責任者と、必ず書く数値、仕様書の 6 項目。",
            "ko": "여밈, 구조, 라벨, 걸이, 신축, 장식, 포장, 안전. 그룹마다 책임자와 반드시 적을 수치, 사양서 여섯 항목."}),
    dict(slug="molded-pulp-packaging-apparel-guide.html",
         cat={"zh": "包裝包材", "en": "Packaging", "fr": "Emballage",
              "es": "Embalaje", "ja": "包装資材", "ko": "포장 자재"},
         h3={"zh": "紙漿模塑包裝：模具決定划不划算", "en": "Molded Pulp: One Tool Decides Whether It Pays",
             "fr": "Pâte moulée : un moule décide de la rentabilité", "es": "Pulpa moldeada: un molde decide la rentabilidad",
             "ja": "パルプモールド：金型 1 つで採算が決まる", "ko": "펄프 몰드: 금형 하나가 채산성을 결정"},
         p={"zh": "濕壓與乾壓怎麼分、1.5–3 mm 壁厚配多少重量、模具與起訂量、海運含水率，以及可堆肥宣稱該引哪個標準。",
            "en": "Wet-press or dry-press, 1.5 to 3 mm walls against load, tooling and MOQ, moisture at sea, and which standard a compostable claim needs.",
            "fr": "Voie humide ou sèche, parois de 1,5 à 3 mm selon la charge, outillage et quantité minimale, humidité en mer et la norme d'une allégation compostable.",
            "es": "Prensado húmedo o seco, paredes de 1,5 a 3 mm según carga, utillaje y cantidad mínima, humedad en alta mar y qué norma exige una alegación compostable.",
            "ja": "湿式か乾式か、1.5〜3 mm の肉厚と荷重、金型と最小ロット、海上の含水率、コンポスト表示に必要な規格。",
            "ko": "습식인가 건식인가, 1.5~3 mm 벽두께와 하중, 금형과 최소 수량, 해상 함수율, 컴포스트 표시에 필요한 규격."}),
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
