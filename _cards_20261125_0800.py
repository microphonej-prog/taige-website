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
    dict(slug="sustainable-buttons-corozo-rpet-bio-resin.html",
         cat={"zh": "環保材料", "en": "Eco Materials", "fr": "Matières durables",
              "es": "Materiales sostenibles", "ja": "環境配慮素材", "ko": "친환경 소재"},
         h3={"zh": "永續紐扣：象牙果、再生 PET 與生物基樹脂",
             "en": "Sustainable Buttons: Corozo, Recycled PET and Bio-Resin",
             "fr": "Boutons durables : corozo, PET recyclé et bio-résine",
             "es": "Botones sostenibles: corozo, PET reciclado y biorresina",
             "ja": "サステナブルなボタン：コロゾ・再生PET・バイオ樹脂",
             "ko": "지속 가능한 단추: 코로조·재생 PET·바이오 수지"},
         p={"zh": "GRS 證明的是監管鏈不是性能。三種材料的成本倍數、兩項決定樣品的測試，以及「可降解」為什麼不能寫。",
            "en": "GRS proves chain of custody, not performance. Three materials, two tests that decide the sample, and why biodegradable is a claim to avoid.",
            "fr": "GRS prouve une chaîne, pas une performance. Trois matières, deux essais décisifs, et pourquoi « biodégradable » est à éviter.",
            "es": "GRS prueba una cadena, no un rendimiento. Tres materias, dos ensayos decisivos y por qué «biodegradable» debe evitarse.",
            "ja": "GRS が証明するのは監査チェーンで、性能ではありません。3 素材、サンプルを決める 2 試験、そして「生分解」と書けない理由。",
            "ko": "GRS는 관리 체계를 증명할 뿐 성능은 아닙니다. 세 소재, 샘플을 결정하는 두 시험, 그리고 ‘생분해’를 쓸 수 없는 이유."}),
    dict(slug="recyclable-hang-tags-deinking-guide.html",
         cat={"zh": "環保與循環", "en": "Eco & Circularity", "fr": "Écologie et circularité",
              "es": "Ecología y circularidad", "ja": "環境と循環", "ko": "환경과 순환"},
         h3={"zh": "可回收吊牌：覆膜、燙金與塑膠扣如何毀掉一張紙",
             "en": "Recyclable Hang Tags: How Lamination and Foil Break the Paper Loop",
             "fr": "Étiquettes recyclables : pelliculage et dorure cassent la boucle",
             "es": "Etiquetas reciclables: laminado y estampado rompen el ciclo",
             "ja": "リサイクル可能な吊牌：ラミネートと箔が紙の循環を壊す",
             "ko": "재활용 가능한 행택: 라미네이팅과 박이 종이 순환을 끊는다"},
         p={"zh": "離解性與脫墨性兩項測試、五個擋住回收的加工特徵，以及換掉之後成本與質感的實際代價。",
            "en": "The two tests that matter, five features that block recycling, and what each swap actually costs in look and money.",
            "fr": "Les deux essais qui comptent, cinq finitions qui bloquent le recyclage, et le coût réel de chaque alternative.",
            "es": "Los dos ensayos que importan, cinco acabados que bloquean el reciclaje y el coste real de cada alternativa.",
            "ja": "重要な 2 試験、リサイクルを妨げる 5 つの加工、そして代替案の見た目とコストの実際。",
            "ko": "중요한 두 시험, 재활용을 막는 다섯 가지 가공, 그리고 대안의 외관·비용 실제."}),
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
