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
    dict(slug="sustainable-wash-care-labels-guide.html",
         cat={"zh": "環保與循環", "en": "Eco & Circularity", "fr": "Écologie et circularité",
              "es": "Ecología y circularidad", "ja": "環境と循環", "ko": "환경과 순환"},
         h3={"zh": "永續洗水標：洗滌說明如何延長衣服壽命",
             "en": "Sustainable Wash Care Labels That Extend Garment Life",
             "fr": "Des étiquettes d'entretien qui prolongent la vie du vêtement",
             "es": "Etiquetas de cuidado que alargan la vida de la prenda",
             "ja": "服の寿命を延ばす洗濯表示ラベル",
             "ko": "의류 수명을 늘리는 세탁 표시 라벨"},
         p={"zh": "符號的邊界、30 °C 文案、rPET 緞帶與色牢度驗收，以及歐盟、法國、日本、韓國、中國的標示義務對照。",
            "en": "Where the symbols stop, how 30 °C wording changes washing, rPET tape and fastness testing, plus marking duties in five markets.",
            "fr": "Les limites des symboles, l'effet d'une consigne 30 °C, le ruban rPET et les essais de solidité, plus les obligations de cinq marchés.",
            "es": "Dónde acaban los símbolos, el efecto del 30 °C, la cinta rPET y los ensayos de solidez, más las obligaciones de cinco mercados.",
            "ja": "記号の限界、30 °C の文言効果、rPET テープと堅牢度試験、そして 5 市場の表示義務。",
            "ko": "기호의 한계, 30 °C 문구의 효과, rPET 테이프와 견뢰도 시험, 그리고 5개 시장의 표시 의무."}),
    dict(slug="linerless-labels-release-liner-waste.html",
         cat={"zh": "環保材料", "en": "Eco Materials", "fr": "Matières durables",
              "es": "Materiales sostenibles", "ja": "環境配慮素材", "ko": "친환경 소재"},
         h3={"zh": "永續貼紙底紙：無底紙與底紙回收怎麼做",
             "en": "Sustainable Sticker Liners: Linerless and Recycling Routes",
             "fr": "Doublures durables : sans support et filières de recyclage",
             "es": "Portadores sostenibles: sin soporte y rutas de reciclaje",
             "ja": "サステナブルな台紙：ライナーレスと回収ルート",
             "ko": "지속 가능한 이형지: 라이너리스와 회수 경로"},
         p={"zh": "底紙佔掉一半材料卻沒有人看見。三條路線的材料帳、導入前提，以及 PPWR 與五個市場對可回收聲明要的證據。",
            "en": "The liner takes half the material and nobody sees it. Three routes, their adoption conditions, and the evidence claims need under PPWR.",
            "fr": "La doublure prend la moitié de la matière et personne ne la voit. Trois solutions, leurs conditions et les preuves exigées par le PPWR.",
            "es": "El portador ocupa la mitad del material y nadie lo ve. Tres rutas, sus condiciones y las pruebas que exige el PPWR.",
            "ja": "台紙は素材の半分を占めるのに誰も見ません。3 つのルートと導入条件、PPWR が求める根拠。",
            "ko": "이형지는 소재의 절반을 차지하지만 아무도 보지 않습니다. 세 가지 경로와 도입 조건, PPWR이 요구하는 근거."}),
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
