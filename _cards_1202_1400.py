# -*- coding: utf-8 -*-
"""把 2026-12-02 14:00 两篇文章卡片插到 blog/index.html 的 post-grid 顶部（六语 data-*）。"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
ENTITY = re.compile(r'&(?!(?:amp|quot|lt|gt|#x27|#\d+);)')


def esc(v):
    return ENTITY.sub('&amp;', v).replace('"', '&quot;')


def attrs(dd):
    return ' '.join('data-%s="%s"' % (l, esc(dd[l])) for l in LANGS)


CARDS = [
    dict(slug="recycled-polyester-sewing-thread-guide.html",
         cat={"zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux durables",
              "es": "Materiales sostenibles", "ja": "環境配慮素材と加工", "ko": "친환경 소재와 공정"},
         h3={"zh": "rPET 縫紉線：含量怎麼證、縫強怎麼驗",
             "en": "rPET Sewing Thread: Document the Content, Test the Seam",
             "fr": "Fil rPET : prouver le contenu, tester la couture",
             "es": "Hilo rPET: documentar el contenido, ensayar la costura",
             "ja": "rPET 縫い糸：含有率の証明と縫い目の試験",
             "ko": "rPET 봉제사: 함량 증빙과 봉제 강도 시험"},
         p={"zh": "GRS 交易憑證與品質平衡的差別、ISO 2062 與 ISO 13935-2 各驗什麼、耐洗色牢度，以及能印上吊牌的具體說法。",
            "en": "Where GRS transaction certificates and mass balance differ, what ISO 2062 and ISO 13935-2 each prove, wash fastness, and the wording a hang tag can carry.",
            "fr": "Ce qui distingue certificat de transaction GRS et bilan matière, ce que prouvent ISO 2062 et ISO 13935-2, la solidité au lavage et les mentions imprimables.",
            "es": "En qué se diferencian el certificado de transacción GRS y el balance de masas, qué prueban ISO 2062 e ISO 13935-2, la solidez al lavado y las menciones imprimibles.",
            "ja": "GRS 取引証明書とマスバランスの違い、ISO 2062 と ISO 13935-2 が示す内容、洗濯堅牢度、吊り札に載せられる表現。",
            "ko": "GRS 거래 인증서와 매스밸런스의 차이, ISO 2062와 ISO 13935-2가 증명하는 것, 세탁 견뢰도, 행택에 쓸 수 있는 문구."}),
    dict(slug="sustainable-garment-hanger-material-guide.html",
         cat={"zh": "循環與減量", "en": "Circularity and Reduction", "fr": "Circularité et réduction",
              "es": "Circularidad y reducción", "ja": "循環と削減", "ko": "순환과 감축"},
         h3={"zh": "沒人回收的衣架：材質、承重與回收趟數",
             "en": "The Hanger Nobody Collects: Material, Load and Reuse Trips",
             "fr": "Le cintre que personne ne collecte : matière, charge, rotations",
             "es": "La percha que nadie recoge: material, carga y rotaciones",
             "ja": "誰も回収しないハンガー：素材・荷重・回収回数",
             "ko": "아무도 회수하지 않는 옷걸이: 소재·하중·회수 횟수"},
         p={"zh": "四種材質能拿出的文件與實際去向、ISO 2233 承重測試、3–5 趟與 8–15 趟的分界，以及包裝 EPR 管不到它的地方。",
            "en": "What four materials can document and where they end up, the ISO 2233 load test, why 3 to 5 trips differ from 8 to 15, and where packaging EPR stops applying.",
            "fr": "Ce que quatre matières permettent de documenter et où elles finissent, l'essai ISO 2233, pourquoi 3 à 5 rotations diffèrent de 8 à 15 et où s'arrête la REP emballages.",
            "es": "Qué pueden documentar cuatro materiales y dónde acaban, el ensayo ISO 2233, por qué 3 a 5 rotaciones difieren de 8 a 15 y dónde termina la RAP de envases.",
            "ja": "四つの素材で証明できることと実際の行き先、ISO 2233 の荷重試験、3〜5 回と 8〜15 回の違い、包装 EPR が及ばない範囲。",
            "ko": "네 소재가 증명할 수 있는 것과 실제 행방, ISO 2233 하중 시험, 3~5회와 8~15회의 차이, 포장 EPR이 미치지 않는 범위."}),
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
