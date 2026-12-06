# -*- coding: utf-8 -*-
"""2026-12-01 14:00：把两篇新文章的卡片插到 blog/index.html 顶部。"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]


def esc(v):
    v = re.sub(r'&(?!(?:amp|quot|lt|gt|#x27|#\d+);)', '&amp;', v)
    return v.replace('"', '&quot;')


def A(d):
    return ' '.join('data-%s="%s"' % (l, esc(d[l])) for l in LANGS)


CARDS = [
    dict(slug="green-claims-hang-tags-japan-korea-china.html",
         cat={"zh": "綠色聲明與綠色洗白", "en": "Green Claims", "fr": "Allégations environnementales",
              "es": "Alegaciones ambientales", "ja": "グリーン主張と表示", "ko": "그린워싱과 표시"},
         h3={"zh": "吊牌環保聲明的日韓中紅線：三套法規怎麼管",
             "en": "Green Claims on Hang Tags: Japan, Korea and China Compared",
             "fr": "Allégations vertes sur étiquettes : Japon, Corée, Chine",
             "es": "Alegaciones verdes en etiquetas: Japón, Corea y China",
             "ja": "下げ札の環境表示：日本・韓国・中国のルール",
             "ko": "행택 환경 표시: 일본·한국·중국 규정 비교"},
         p={"zh": "日本看不實證廣告訴規、韓國看舉證責任、中國看廣告法第 28 條。一句英文在三地的合規成本完全不同，附對照表與五類證據。",
            "en": "Japan's prior-substantiation rule, Korea's burden of proof, China's Advertising Law Article 28. One English line, three very different compliance costs.",
            "fr": "L'obligation de preuve japonaise, la charge de la preuve coréenne, l'article 28 chinois. Une phrase anglaise, trois coûts de conformité.",
            "es": "La prueba previa japonesa, la carga de la prueba coreana, el artículo 28 chino. Una frase en inglés, tres costes distintos.",
            "ja": "日本の不実証広告規制、韓国の立証責任、中国の広告法第 28 条。同じ英文が三市場で別の適合コストになります。",
            "ko": "일본의 불실증 광고 규제, 한국의 입증 책임, 중국 광고법 제28조. 같은 영문이 세 시장에서 다른 적합 비용을 만듭니다."}),
    dict(slug="pcr-poly-bag-en-15343-recycled-content.html",
         cat={"zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux et procédés",
              "es": "Materiales y procesos", "ja": "環境素材と加工", "ko": "친환경 소재와 공정"},
         h3={"zh": "再生膠袋的「30% 再生」怎麼證明：EN 15343 追溯",
             "en": "What 30% Recycled on a Poly Bag Requires: EN 15343",
             "fr": "Ce que « 30 % recyclé » exige : la traçabilité EN 15343",
             "es": "Qué exige el «30 % reciclado»: trazabilidad EN 15343",
             "ja": "ポリ袋の「30% 再生」に必要な証明：EN 15343",
             "ko": "비닐봉지 '30% 재생' 증명: EN 15343 추적"},
         p={"zh": "PCR 與 PIR 不同，質量平衡與物理隔離不同；加了再生料之後落鏢與拉伸都會掉。證書要核對哪四項、採購單該寫哪六條。",
            "en": "PCR is not PIR and mass balance is not segregation; dart and tensile strength fall when recyclate goes in. Four fields to check, six lines to write.",
            "fr": "PCR n'est pas PIR, le bilan massique n'est pas la ségrégation ; chute et traction baissent. Quatre champs à vérifier, six lignes à écrire.",
            "es": "PCR no es PIR y el balance de masa no es segregación; caída y tracción bajan. Cuatro campos que revisar, seis líneas que escribir.",
            "ja": "PCR と PIR は別、マスバランスと物理分離も別。再生材で落錘と引張が落ちます。確認する四項目と発注書の六項目。",
            "ko": "PCR과 PIR은 다르고 매스밸런스와 물리적 분리도 다릅니다. 재생 원료로 다트·인장이 떨어집니다. 확인할 네 항목과 발주서 여섯 항목."}),
]
READ = {"zh": "閱讀全文 →", "en": "Read more →", "fr": "Lire la suite →", "es": "Leer más →",
        "ja": "続きを読む →", "ko": "자세히 보기 →"}

blocks = []
for c in CARDS:
    blocks.append('      <article class="post-card">')
    blocks.append('        <span class="tag" %s>%s</span>' % (A(c["cat"]), esc(c["cat"]["zh"])))
    blocks.append('        <h3 %s>%s</h3>' % (A(c["h3"]), esc(c["h3"]["zh"])))
    blocks.append('        <p %s>%s</p>' % (A(c["p"]), esc(c["p"]["zh"])))
    blocks.append('        <a class="more" href="%s" %s>%s</a>' % (c["slug"], A(READ), esc(READ["zh"])))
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
print("inserted 2 cards; file now %d bytes" % len(s.encode("utf-8")))
