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
    dict(slug="italy-conai-packaging-epr-garment-bags.html",
         cat={"zh": "環保法規與合規", "en": "Regulations & Compliance", "fr": "Réglementation et conformité",
              "es": "Normativa y cumplimiento", "ja": "環境法規と適合", "ko": "환경 규제와 적합성"},
         h3={"zh": "在義大利，服裝袋是一個按克計價的品項",
             "en": "In Italy a Garment Bag Is a Line Item Measured in Grams",
             "fr": "En Italie, le sac de vêtement est un poste chiffré au gramme",
             "es": "En Italia, la bolsa de prendas es una partida que se mide en gramos",
             "ja": "イタリアでは、衣類用袋はグラム単位で計上される費目です",
             "ko": "이탈리아에서 의류 봉투는 그램 단위로 계상되는 비용 항목입니다"},
         p={"zh": "CONAI 環境貢獻費按噸計、包裝環境標籤自 2023 年起強制、複合結構要分組件申報。附申報表與三種常見錯誤。",
            "en": "CONAI is charged by the tonne, the packaging label has been mandatory since 2023, and laminates are declared component by component. A declaration table and three costly mistakes.",
            "fr": "La CAC se paie à la tonne, le marquage est obligatoire depuis 2023 et les complexes se déclarent par composant. Tableau de déclaration et trois erreurs coûteuses.",
            "es": "La CAC se cobra por tonelada, el marcado es obligatorio desde 2023 y los laminados se declaran por componentes. Tabla de declaración y tres errores caros.",
            "ja": "CONAI はトン単位の課金、包装表示は 2023 年から義務、複合材は部材ごとに申告。申告表と損失の大きい三つの誤り。",
            "ko": "CONAI는 톤 단위 과금, 포장 표시는 2023년부터 의무, 복합재는 부품별 신고. 신고표와 비용이 큰 세 가지 실수."}),
    dict(slug="seed-paper-hang-tags-guide.html",
         cat={"zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux durables",
              "es": "Materiales sostenibles", "ja": "環境配慮素材と加工", "ko": "친환경 소재와 공정"},
         h3={"zh": "種子紙吊牌：一張會被種進土裡的標籤，代價是規格要重寫",
             "en": "A Seed Paper Hang Tag Gets Planted, Not Thrown Away",
             "fr": "Une étiquette en papier à semer se plante au lieu d'être jetée",
             "es": "Una etiqueta de papel con semillas se planta, no se tira",
             "ja": "シードペーパーの下げ札は、捨てられるのではなく植えられます",
             "ko": "씨앗 종이 행택은 버려지는 대신 심어집니다"},
         p={"zh": "水性墨可、上光與燙金不可；EN 13432 不適用於帶種子的吊牌；種子跨境檢疫怎麼查。附四種材料對比表。",
            "en": "Water-based ink works, varnish and hot foil do not, and EN 13432 does not apply to a tag with seeds. Four materials compared.",
            "fr": "Encre aqueuse oui, vernis et dorure non, et l'EN 13432 ne s'applique pas à une étiquette avec graines. Quatre matériaux comparés.",
            "es": "Tinta al agua sí, barniz y estampado no, y la EN 13432 no aplica a una etiqueta con semillas. Cuatro materiales comparados.",
            "ja": "水性インクは可、ニスと箔は不可、EN 13432 は種子入りタグに適用されません。四素材の比較表付き。",
            "ko": "수성 잉크 가능, 코팅과 박 불가, EN 13432는 씨앗 태그에 적용되지 않습니다. 네 가지 소재 비교표."}),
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
