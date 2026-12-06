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
    dict(slug="hang-tag-supplier-carbon-data-scope2.html",
         cat={"zh": "認證與碳足跡", "en": "Certification & Carbon", "fr": "Certification et carbone",
              "es": "Certificación y carbono", "ja": "認証と炭素", "ko": "인증과 탄소"},
         h3={"zh": "吊牌供應商能交出的碳數據，比客戶想像的少",
             "en": "The Carbon Data a Hang Tag Supplier Can Actually Hand Over",
             "fr": "Les données carbone qu'un fournisseur d'étiquettes peut remettre",
             "es": "Los datos de carbono que un proveedor de etiquetas puede entregar",
             "ja": "下げ札サプライヤーが実際に提出できる炭素データ",
             "ko": "행택 공급사가 실제로 넘길 수 있는 탄소 데이터"},
         p={"zh": "一張吊牌訂單產生的是電費單：Scope 2 兩種算法、綠證要對得上序號、工廠真能交出的五份資料，以及三個不能印的聲稱。",
            "en": "An order produces an electricity bill: the two Scope 2 methods, certificates that reconcile by serial, five documents a plant can really send, and three claims to leave out.",
            "fr": "Une commande produit une facture d'électricité : les deux méthodes Scope 2, des certificats réconciliables, cinq pièces réelles et trois allégations à écarter.",
            "es": "Un pedido produce una factura eléctrica: los dos métodos Scope 2, certificados que cuadran por serie, cinco documentos reales y tres afirmaciones a evitar.",
            "ja": "注文が生むのは電気料金です。Scope 2 の二方式、シリアルで突合する証書、実際に出せる五資料、書いてはいけない三つの主張。",
            "ko": "주문이 만드는 것은 전기요금입니다. 두 가지 Scope 2 방식, 일련번호로 맞추는 인증서, 실제로 넘길 수 있는 다섯 자료, 쓰지 말아야 할 세 가지 주장."}),
    dict(slug="sustainable-trims-green-premium-breakdown.html",
         cat={"zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux durables",
              "es": "Materiales sostenibles", "ja": "環境配慮素材と加工", "ko": "친환경 소재와 공정"},
         h3={"zh": "綠色溢價的五個抽屜，只有兩個是法規",
             "en": "Five Drawers Inside a Green Premium, and Only Two Are Legal",
             "fr": "Cinq tiroirs dans une prime verte, dont deux seulement sont légaux",
             "es": "Cinco cajones dentro de una prima verde, y solo dos son legales",
             "ja": "グリーンプレミアムの五つの引き出し、義務はそのうち二つ",
             "ko": "그린 프리미엄의 다섯 서랍, 그중 의무는 둘뿐"},
         p={"zh": "紙、油墨、認證、檢測、起訂量各漲多少，哪些是法規或客戶技術包逼出來的，以及怎麼把兩份報價拉平再比。",
            "en": "What paper, ink, certification, testing and minimum order each add, which parts a rule or a technical package forces, and how to level two quotes.",
            "fr": "Ce que coûtent papier, encre, certification, essais et quantité minimale, ce qui est imposé, et comment aligner deux devis.",
            "es": "Qué añaden papel, tinta, certificación, ensayos y pedido mínimo, qué es obligatorio y cómo igualar dos cotizaciones.",
            "ja": "紙、インク、認証、試験、最小ロットがそれぞれ何を上乗せするか、何が義務か、二つの見積をどう揃えるか。",
            "ko": "종이, 잉크, 인증, 시험, 최소 주문량이 각각 얼마를 더하는지, 무엇이 의무인지, 두 견적을 어떻게 맞추는지."}),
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
