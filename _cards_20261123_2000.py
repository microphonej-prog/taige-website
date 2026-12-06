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
    dict(slug="seam-sealing-tape-waterproof-guide.html",
         cat={"zh": "防水輔料", "en": "Waterproof Trims", "fr": "Accessoires imperméables",
              "es": "Accesorios impermeables", "ja": "防水副資材", "ko": "방수 부자재"},
         h3={"zh": "防水服裝貼條：寬度、材質與驗收", "en": "Seam Sealing Tape: Widths, Types and Testing",
             "fr": "Bande de scellage : largeurs, types et essais", "es": "Cinta de sellado: anchos, tipos y ensayos",
             "ja": "シームテープ：幅・材質・試験方法", "ko": "심테이프: 폭, 소재, 시험"},
         p={"zh": "面料十萬毫米，縫線仍會漏。寬度、膜材、熱風參數與儲存水解，五個數字決定一櫃貨有沒有白做。",
            "en": "A 10,000 mm fabric still leaks at the seam. Width, film, hot air settings and storage life: five numbers decide the container.",
            "fr": "Un tissu 10 000 mm fuit à la couture. Largeur, film, air chaud, stockage : cinq chiffres décident du conteneur.",
            "es": "Un tejido de 10.000 mm filtra por la costura. Ancho, film, aire caliente y almacenamiento: cinco cifras deciden el contenedor.",
            "ja": "10,000 mm の生地でも縫い目から漏れます。幅・フィルム・ホットエア・保管で決まる5つの数値。",
            "ko": "10,000 mm 원단도 솔기에서 샙니다. 폭, 필름, 핫에어, 보관 — 다섯 수치가 컨테이너를 결정합니다."}),
    dict(slug="hang-tag-printing-defect-troubleshooting-guide.html",
         cat={"zh": "吊牌工藝", "en": "Hang Tag Printing", "fr": "Impression d'étiquettes",
              "es": "Impresión de etiquetas", "ja": "タグ印刷", "ko": "행택 인쇄"},
         h3={"zh": "吊牌印刷缺陷診斷：六種真實問題", "en": "Hang Tag Printing Defects: The Six Real Ones",
             "fr": "Défauts d'impression : les six réels", "es": "Defectos de impresión: los seis reales",
             "ja": "ハングタグ印刷の不良6つ", "ko": "행택 인쇄 불량 여섯 가지"},
         p={"zh": "墨屎、背印、套印不準、地污、模切豁口、箔針孔——成因、對策與責任方，附一段能寫進訂單的驗收條款。",
            "en": "Hickeys, set-off, misregistration, scumming, die nicks, foil pinholes: cause, fix and owner, plus an inspection clause.",
            "fr": "Pâtés, maculage, repérage, engraissement, encoches, piqûres : cause, remède, responsable et une clause de réception.",
            "es": "Manchas, repintado, registro, entintado, muescas, poros: causa, solución, responsable y una cláusula de recepción.",
            "ja": "ゴミ付き・裏移り・見当ズレ・地汚れ・型抜き欠け・箔ピンホール。原因、対策、担当と検査条項。",
            "ko": "히키, 뒷묻음, 겹침 어긋남, 바탕 번짐, 다이컷 결손, 박 핀홀. 원인과 대책, 담당, 검사 조항."}),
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
