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
    dict(slug="recycled-content-claims-trims-grs-rcs.html",
         cat={"zh": "環保合規", "en": "Eco Compliance", "fr": "Conformité environnementale",
              "es": "Cumplimiento ambiental", "ja": "環境コンプライアンス", "ko": "환경 컴플라이언스"},
         h3={"zh": "再生含量怎麼寫才站得住：GRS／RCS 與交易證書",
             "en": "Making a Recycled Content Claim Hold Up",
             "fr": "Rendre une allégation de contenu recyclé solide",
             "es": "Que una alegación de contenido reciclado resista",
             "ja": "再生材比率の表示を成立させるには",
             "ko": "재생 함량 표시가 견디게 하려면"},
         p={"zh": "三份文件、兩個門檻、三種最常見的錯誤寫法；織嘜、吊牌、膠袋各自該走哪一條認證路線。",
            "en": "Three documents, two thresholds and three wording failures, plus which certification route fits labels, tags and bags.",
            "fr": "Trois documents, deux seuils et trois formulations fautives, et la bonne voie de certification pour labels, étiquettes et sacs.",
            "es": "Tres documentos, dos umbrales y tres redacciones fallidas, y qué vía de certificación encaja con etiquetas, colgantes y bolsas.",
            "ja": "3 つの文書、2 つの基準、よくある 3 つの誤り。織りラベル・下げ札・袋それぞれの認証ルート。",
            "ko": "세 가지 문서, 두 가지 기준, 세 가지 흔한 표기 오류. 라벨·행택·봉투에 맞는 인증 경로."}),
    dict(slug="plastic-free-hang-tag-attachment-guide.html",
         cat={"zh": "環保材料", "en": "Eco Materials", "fr": "Matières durables",
              "es": "Materiales sostenibles", "ja": "環境配慮素材", "ko": "친환경 소재"},
         h3={"zh": "吊牌掛法去塑：紙卡扣與棉繩怎麼選",
             "en": "Replacing the Plastic Barb on a Hang Tag",
             "fr": "Remplacer l'attache plastique d'une étiquette",
             "es": "Sustituir la pinza plástica de una etiqueta",
             "ja": "下げ札のプラ留め具を置き換える",
             "ko": "행택의 플라스틱 고정구 바꾸기"},
         p={"zh": "五種替代方案的拉力、孔徑、成本對照，與「無塑」在法規上能寫到哪裡。",
            "en": "Five replacements compared on force, hole size and cost, and how far a plastic-free claim can legally go.",
            "fr": "Cinq solutions comparées en force, perçage et coût, et la portée légale du mot sans plastique.",
            "es": "Cinco alternativas comparadas en fuerza, taladro y coste, y hasta dónde llega legalmente sin plástico.",
            "ja": "5 つの代替案を引抜強度・穴径・コストで比較し、プラ不使用と書ける範囲を示します。",
            "ko": "다섯 가지 대안을 인장강도·구멍 지름·비용으로 비교하고 탈플라스틱 표기의 범위를 정리합니다."}),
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
