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
    dict(slug="germany-verpackg-lucid-garment-packaging-bags.html",
         cat={"zh": "環保法規與合規", "en": "Environmental Compliance", "fr": "Conformité environnementale",
              "es": "Cumplimiento ambiental", "ja": "環境規制と適合", "ko": "환경 규제와 적합성"},
         h3={"zh": "德國的註冊在買家名下，資料在你手上",
             "en": "Germany's Registration Is in the Buyer's Name, the Data Is Yours",
             "fr": "L'inscription allemande est au nom de l'acheteur, les données sont chez vous",
             "es": "El registro alemán va a nombre del comprador, los datos son tuyos",
             "ja": "ドイツの登録は買い手名義、データは作り手の手元に",
             "ko": "독일 등록은 바이어 명의, 데이터는 공급사 손에"},
         p={"zh": "VerpackG 與 LUCID 的兩項義務、按公斤申報的陷阱，以及訂製包裝廠必須交出的六項資料。",
            "en": "Two duties under VerpackG and LUCID, the kilogram trap in reporting, and the six data points a bag supplier must hand over.",
            "fr": "Deux obligations sous VerpackG et LUCID, le piège du kilogramme, et les six données qu'un fabricant doit transmettre.",
            "es": "Dos obligaciones bajo VerpackG y LUCID, la trampa del kilogramo y los seis datos que debe entregar el fabricante.",
            "ja": "VerpackG と LUCID の二つの義務、キロ単位申告の落とし穴、供給者が渡すべき 6 項目。",
            "ko": "VerpackG와 LUCID의 두 가지 의무, 킬로그램 신고의 함정, 공급사가 넘겨야 할 여섯 항목."}),
    dict(slug="pe-coated-vs-water-based-coated-paper-bags.html",
         cat={"zh": "環保材料與工藝", "en": "Materials & Processes", "fr": "Matériaux et procédés",
              "es": "Materiales y procesos", "ja": "素材と加工", "ko": "소재와 공정"},
         h3={"zh": "紙袋的可回收性，取決於那層比頭髮還薄的塗層",
             "en": "A Paper Bag's Recyclability Hangs on a Coating Thinner Than a Hair",
             "fr": "La recyclabilité d'un sac papier tient à un couchage plus fin qu'un cheveu",
             "es": "La reciclabilidad de una bolsa depende de un recubrimiento más fino que un cabello",
             "ja": "紙袋のリサイクル性は髪の毛より薄いコーティングで決まる",
             "ko": "종이백의 재활용성은 머리카락보다 얇은 코팅이 결정한다"},
         p={"zh": "PE 淋膜 10–30 g/m² 與水性塗層 3–8 g/m² 的差別、三個能定案的測試，以及不會被退回的寫法。",
            "en": "PE lamination at 10-30 g/m² against a 3-8 g/m² dispersion coating, three tests that settle it, and wording that is not sent back.",
            "fr": "Complexage PE de 10-30 g/m² contre un couchage dispersé de 3-8 g/m², trois essais décisifs et une formulation qui ne revient pas.",
            "es": "Laminado PE de 10-30 g/m² frente a un recubrimiento disperso de 3-8 g/m², tres ensayos decisivos y una redacción que no se devuelve.",
            "ja": "PE 10〜30 g/m² と水系 3〜8 g/m² の違い、結論が出る三つの試験、差し戻されない表示。",
            "ko": "PE 10~30 g/m²와 수성 3~8 g/m²의 차이, 결론을 내리는 세 시험, 반려되지 않는 표기."}),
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
