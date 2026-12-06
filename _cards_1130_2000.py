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
    dict(slug="hang-tag-weight-reduction.html",
         cat={"zh": "循環與減量", "en": "Circularity & Reduction", "fr": "Circularité et réduction",
              "es": "Circularidad y reducción", "ja": "循環と減量", "ko": "순환과 감량"},
         h3={"zh": "吊牌減重：從 350 到 300 g/m²，少掉的是紙還是挺度",
             "en": "Downgauging Hang Tags From 350 to 300 g/m²: What You Keep and What You Lose",
             "fr": "Alléger une étiquette de 350 à 300 g/m² : ce que vous gagnez et perdez",
             "es": "Aligerar una etiqueta de 350 a 300 g/m²: qué se gana y qué se pierde",
             "ja": "下げ札の減量：350 から 300 g/m² で残るもの、失うもの",
             "ko": "행택 감량: 350에서 300 g/m²로 낮출 때 남는 것과 잃는 것"},
         p={"zh": "一張 55×90 mm 吊牌少 14% 的紙，挺度卻可能掉 37%；鬆厚度怎麼補回來、五個樣怎麼簽。",
            "en": "14% less paper, but up to 37% less stiffness: how bulk buys the caliper back and which five samples to sign.",
            "fr": "14 % de papier en moins, jusqu'à 37 % de rigidité en moins : comment le bouffant rattrape, et quels échantillons signer.",
            "es": "Un 14 % menos de papel y hasta un 37 % menos de rigidez: cómo el volumen recupera el espesor y qué muestras firmar.",
            "ja": "紙は 14% 減でも剛性は最大 37% 低下。嵩高さで厚さを取り戻す方法と、承認すべき 5 つのサンプル。",
            "ko": "종이는 14% 줄지만 강성은 최대 37% 떨어집니다. 벌키로 두께를 되찾는 방법과 승인할 샘플 5종."}),
    dict(slug="cbam-metal-trims-carbon-data.html",
         cat={"zh": "環保法規與合規", "en": "Regulation & Compliance", "fr": "Réglementation et conformité",
              "es": "Normativa y cumplimiento", "ja": "環境規制とコンプライアンス", "ko": "환경 규제와 컴플라이언스"},
         h3={"zh": "CBAM 與金屬輔料：鋼製鈕扣、鉚釘與氣眼的碳數據怎麼給",
             "en": "CBAM Carbon Data for Metal Trims: Custom Snaps and Rivets",
             "fr": "Données carbone CBAM pour accessoires métalliques : boutons et rivets",
             "es": "Datos de carbono CBAM para complementos metálicos: botones y remaches",
             "ja": "CBAM と金属副資材：スナップ・リベットの炭素データ提出",
             "ko": "CBAM와 금속 부자재: 스냅·리벳 탄소 데이터 제출"},
         p={"zh": "哪些部件落在附件一、廠裡能給哪些文件、鎳釋放與標籤義務怎麼在同一次驗貨裡被查。",
            "en": "Which parts fall inside Annex I, which documents a factory can hand over, and how nickel and labelling are checked in the same inspection.",
            "fr": "Quelles pièces entrent dans l'annexe I, quels documents l'usine peut remettre, et comment nickel et étiquetage se vérifient ensemble.",
            "es": "Qué piezas entran en el anexo I, qué documentos puede entregar la fábrica y cómo se revisan níquel y etiquetado a la vez.",
            "ja": "附属書 I に入る部品、工場が出せる書類、そしてニッケルと表示が同じ検品で確認される流れ。",
            "ko": "부속서 I 대상 부품, 공장이 제출할 서류, 니켈과 표시가 같은 검품에서 확인되는 방식."}),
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
