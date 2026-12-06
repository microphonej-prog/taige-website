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
    dict(slug="france-agec-textile-epr-care-label-guide.html",
         cat={"zh": "環保法規", "en": "Eco Compliance", "fr": "Conformité environnementale",
              "es": "Cumplimiento ambiental", "ja": "環境規制", "ko": "환경 규제"},
         h3={"zh": "法國紡織品 EPR 與 Triman：洗水標上的生態貢獻費怎麼印",
             "en": "France's Textile EPR and the Triman Mark on Care Labels",
             "fr": "REP textile en France : le Triman sur l'étiquette d'entretien",
             "es": "REP textil en Francia: el Triman en la etiqueta de cuidado",
             "ja": "フランス繊維EPRとTriman：洗濯表示ラベルの刷り方",
             "ko": "프랑스 섬유 EPR과 Triman: 취급표시 라벨 인쇄"},
         p={"zh": "義務在品牌、改動在標籤。三個張貼位置、30 × 60 mm 的毫米預算、洗五次還讀得出來的條件。",
            "en": "The duty is the brand's, the change is the label's. Three positions, a 30 x 60 mm budget, and what still reads after five washes.",
            "fr": "L'obligation est à la marque, la modification à l'étiquette. Trois positions, un budget de 30 x 60 mm, et ce qui reste lisible après cinq lavages.",
            "es": "La obligación es de la marca, el cambio de la etiqueta. Tres posiciones, un presupuesto de 30 x 60 mm y qué sigue legible tras cinco lavados.",
            "ja": "義務はブランドに、変更はラベルに。3 つの位置、30 × 60 mm の設計、5 回洗っても読める条件。",
            "ko": "의무는 브랜드에, 변경은 라벨에. 세 가지 위치, 30 × 60 mm 설계, 다섯 번 세탁 후에도 읽히는 조건."}),
    dict(slug="trims-supplier-esg-data-request-guide.html",
         cat={"zh": "認證與碳", "en": "Certification & Carbon", "fr": "Certification et carbone",
              "es": "Certificación y carbono", "ja": "認証と炭素", "ko": "인증과 탄소"},
         h3={"zh": "輔料廠怎麼回品牌的 ESG 數據問卷",
             "en": "Answering a Brand's ESG Data Request as a Trims Supplier",
             "fr": "Répondre à une demande de données ESG quand on est accessoiriste",
             "es": "Responder a una solicitud de datos ESG como proveedor de accesorios",
             "ja": "副資材工場がブランドのESGデータ要求にどう答えるか",
             "ko": "부자재 공장이 브랜드 ESG 데이터 요청에 답하는 방법"},
         p={"zh": "廠級數據、管理體系、產品碳足跡是三件事。單位怎麼給、憑證要哪兩張、哪些話不能寫。",
            "en": "Facility data, management systems and product footprint are three different things. Which units, which two certificates, and which sentences to avoid.",
            "fr": "Données du site, systèmes de management et empreinte produit sont trois choses. Quelles unités, quels deux certificats, quelles phrases éviter.",
            "es": "Datos de planta, sistemas de gestión y huella de producto son tres cosas. Qué unidades, qué dos certificados y qué frases evitar.",
            "ja": "拠点データ、マネジメント体制、製品炭素足跡は別物。単位の出し方、必要な 2 つの証明書、書いてはいけない文。",
            "ko": "공장 데이터, 경영 체계, 제품 탄소발자국은 서로 다른 것입니다. 단위 제시 방식, 필요한 두 가지 증명서, 쓰면 안 되는 문장."}),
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
