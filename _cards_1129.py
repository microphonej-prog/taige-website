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
    dict(slug="bio-based-garment-bag-content-verification.html",
         cat={"zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux durables",
              "es": "Materiales sostenibles", "ja": "環境配慮素材と加工", "ko": "친환경 소재와 공정"},
         h3={"zh": "生物基包裝袋：ASTM D6866 與 EN 16640 到底證明瞭什麼",
             "en": "Bio-Based Garment Bags: What ASTM D6866 and EN 16640 Actually Prove",
             "fr": "Sacs biosourcés : ce que l'ASTM D6866 et l'EN 16640 prouvent vraiment",
             "es": "Bolsas biobasadas: qué prueban ASTM D6866 y EN 16640",
             "ja": "バイオマス配合の包装袋：ASTM D6866 と EN 16640 が証明する範囲",
             "ko": "바이오 기반 포장백: ASTM D6866과 EN 16640이 증명하는 것"},
         p={"zh": "放射性碳檢測測的是生物基碳比例，不是質量、也不是可堆肥。三種聲稱各要哪份文件、採購單該寫哪七個數字。",
            "en": "Radiocarbon testing measures bio-based carbon, not bio-based mass or compostability. Which document each claim needs, and seven numbers for the PO.",
            "fr": "L'essai au radiocarbone mesure le carbone biosourcé, pas la masse ni la compostabilité. Le document exigé pour chaque allégation, et sept chiffres pour la commande.",
            "es": "El radiocarbono mide carbono biobasado, no masa ni compostabilidad. Qué documento exige cada afirmación y siete cifras para el pedido.",
            "ja": "放射性炭素が測るのはバイオマス炭素であり、質量でも堆肥化でもありません。主張ごとに必要な書類と発注書に書く七つの数値。",
            "ko": "방사성 탄소가 측정하는 것은 바이오 탄소이며 질량이나 퇴비화가 아닙니다. 주장별 필요 서류와 발주서에 적을 일곱 수치."}),
    dict(slug="trim-freight-carbon-iso-14083-guide.html",
         cat={"zh": "認證與碳足跡", "en": "Certification & Carbon", "fr": "Certification et carbone",
              "es": "Certificación y carbono", "ja": "認証と炭素", "ko": "인증과 탄소"},
         h3={"zh": "輔料走空運還是海運：ISO 14083 下的碳帳怎麼算",
             "en": "Air vs Sea Freight for Custom Garment Trims: The Carbon Math Under ISO 14083",
             "fr": "Fret aérien ou maritime : le calcul carbone selon l'ISO 14083",
             "es": "Aéreo o marítimo: el cálculo de carbono según la ISO 14083",
             "ja": "航空か海上か：ISO 14083 で炭素をどう数えるか",
             "ko": "항공인가 해상인가: ISO 14083 탄소 계산"},
         p={"zh": "ISO 14083 把一趟輔料運輸變成買家可審的數字。噸公里、體積重、膜厚 µm，兩個實算範例與四個槓桿的效果排序。",
            "en": "ISO 14083 turns a trim shipment into a number your buyer can audit: tonne-kilometres, volumetric weight, two worked examples, four levers ranked.",
            "fr": "L'ISO 14083 transforme une expédition en chiffre auditable : tonnes-kilomètres, poids volumétrique, deux exemples chiffrés, quatre leviers classés.",
            "es": "La ISO 14083 convierte un envío en cifra auditable: toneladas-kilómetro, peso volumétrico, dos ejemplos y cuatro palancas ordenadas.",
            "ja": "ISO 14083 は輸送を監査可能な数字に変えます。トンキロ、容積重量、二つの試算、四つのレバーの効果順。",
            "ko": "ISO 14083은 운송을 감사 가능한 숫자로 바꿉니다. 톤킬로, 용적 중량, 두 가지 사례, 네 가지 지렛대의 효과 순."}),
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
