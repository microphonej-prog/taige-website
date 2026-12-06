# -*- coding: utf-8 -*-
"""往 blog/index.html 的 post-grid 顶部插入两篇新文章卡片（幂等，带断言）"""
import re

PATH = "blog/index.html"
s = open(PATH, encoding="utf-8").read()

CARDS = [
    dict(slug="eudr-paper-hang-tags-due-diligence",
         tag=("環保法規與合規", "Regulation and Compliance", "Réglementation et conformité",
              "Normativa y cumplimiento", "環境規制とコンプライアンス", "환경 규제와 컴플라이언스"),
         h=("EUDR 與紙質吊牌：FSC 之外，還要地塊座標",
            "Paper Hang Tags Under EUDR: FSC Is Not the End of the List",
            "Étiquettes papier et EUDR : le FSC ne suffit pas",
            "Etiquetas de papel y EUDR: el FSC no lo cierra",
            "紙の吊り札とEUDR：FSCだけでは終わらない",
            "종이 행택과 EUDR: FSC만으로 끝나지 않는다"),
         p=("原生漿吊牌與紙袋在範圍、100% 再生紙板不在；買家要的五項資料，以及混入原生漿後整批回到範圍的判法。",
            "Virgin-fibre tags and bags are in scope, 100 percent recycled board is not. The five data points buyers request, and what a splash of virgin pulp changes.",
            "Étiquettes et sacs en fibre vierge sont visés, le carton 100 % recyclé non. Les cinq données exigées et l'effet d'un peu de fibre vierge.",
            "Etiquetas y bolsas de fibra virgen entran, el cartón 100 % reciclado no. Los cinco datos exigidos y el efecto de un poco de fibra virgen.",
            "バージン材の吊り札と紙袋は対象、100%再生板紙は対象外。求められる五つのデータと、バージン材を少し混ぜた時の扱い。",
            "신규 섬유 행택·봉투는 대상, 100% 재생 판지는 제외. 요구되는 다섯 자료와 신규 펄프를 조금 섞었을 때의 판정.")),
    dict(slug="eco-friendly-zipper-material-guide",
         tag=("環保材料與工藝", "Sustainable Materials", "Matériaux durables",
              "Materiales sostenibles", "環境配慮素材と加工", "친환경 소재와 공정"),
         h=("環保拉鏈：鏈帶、齒與拉頭分開指定",
            "Eco Zippers: Specify Tape, Teeth and Slider Separately",
            "Fermeture écologique : ruban, dents et curseur à part",
            "Cremallera ecológica: cinta, dientes y cursor aparte",
            "環境配慮ファスナー：テープ・務歯・スライダーを分ける",
            "친환경 지퍼: 테이프·치·슬라이더를 따로"),
         p=("rPET 鏈帶、PA 或 POM 齒、壓鑄拉頭是三種聚合物。EN 16732 的測試清單、GRS 交易憑證與可換拉頭的設計順序。",
            "rPET tape, PA or POM teeth and a die-cast slider are three polymers. The EN 16732 test list, GRS certificates and designing a replaceable slider.",
            "Ruban rPET, dents PA ou POM, curseur moulé : trois polymères. Liste d'essais EN 16732, TC GRS et curseur remplaçable.",
            "Cinta rPET, dientes PA o POM y cursor fundido: tres polímeros. Lista EN 16732, TC GRS y cursor reemplazable.",
            "rPET テープ、PA か POM の務歯、ダイカストのスライダーは三つのポリマー。EN 16732 の試験、GRS TC、交換できるスライダー。",
            "rPET 테이프, PA 또는 POM 치, 다이캐스트 슬라이더는 세 폴리머. EN 16732 시험, GRS TC, 교체 가능한 슬라이더.")),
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
