# -*- coding: utf-8 -*-
"""2026-12-02 08:00 把本轮两篇卡片插到 blog/index.html 的 post-grid 顶部（六语 data-*）。"""
import re

LANGS = ["zh", "en", "fr", "es", "ja", "ko"]
ENTITY = re.compile(r'&(?!(?:amp|quot|lt|gt|#x27|#\d+);)')


def esc(v):
    return ENTITY.sub('&amp;', v).replace('"', '&quot;')


def attrs(dd):
    return ' '.join('data-%s="%s"' % (l, esc(dd[l])) for l in LANGS)


CARDS = [
    dict(slug="heat-transfer-label-eco-footprint.html",
         cat={"zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux durables",
              "es": "Materiales sostenibles", "ja": "環境配慮素材と加工", "ko": "친환경 소재와 공정"},
         h3={"zh": "熱轉印標的環保帳：膜、油墨與洗後去向",
             "en": "The Environmental Ledger of a Heat Transfer Label",
             "fr": "Le bilan environnemental d'une étiquette transférée",
             "es": "El balance ambiental de una etiqueta transferida",
             "ja": "熱転写ラベル一枚の環境収支",
             "ko": "열전사 라벨 한 장의 환경 수지"},
         p={"zh": "載體膜廢料的重量怎麼算、PVC 塑膠漿與水性油墨的取捨、ISO 6330 洗滌與回收端的取捨，附五市場合規對照表。",
            "en": "How to weigh carrier film waste, PVC plastisol versus water-based ink, ISO 6330 wash testing and what blocks recycling, with a five-market duty table.",
            "fr": "Peser les chutes de film, plastisol PVC contre encre aqueuse, essais ISO 6330 et ce qui bloque le recyclage, avec un tableau des cinq marchés.",
            "es": "Pesar el residuo de film, plastisol de PVC frente a tinta al agua, ensayos ISO 6330 y qué bloquea el reciclaje, con tabla de cinco mercados.",
            "ja": "キャリアフィルム廃棄量の試算、PVC プラスチゾルと水性インクの比較、ISO 6330 洗濯試験、リサイクルを妨げる要因と五市場の義務一覧。",
            "ko": "캐리어 필름 폐기량 계산, PVC 플라스티졸과 수성 잉크 비교, ISO 6330 세탁 시험, 재활용을 막는 요인과 다섯 시장 의무표."}),
    dict(slug="trim-scrap-closed-loop-recycling.html",
         cat={"zh": "循環與減量", "en": "Circularity &amp; Reduction", "fr": "Circularité et réduction",
              "es": "Circularidad y reducción", "ja": "循環と削減", "ko": "순환과 감량"},
         h3={"zh": "從廢邊到再生料：輔料廠的邊角料閉環",
             "en": "From Selvage to Recyclate: Closing the Loop on Trim Scrap",
             "fr": "De la lisière au recyclat : boucler la boucle des chutes",
             "es": "Del orillo al reciclado: cerrar el ciclo de los recortes",
             "ja": "耳端材から再生原料へ：端材ループの作り方",
             "ko": "귀단에서 재생 원료로: 단면 순환 만들기"},
         p={"zh": "織唛廢邊、紙袋模切邊、膠袋膜邊與緞帶短頭各自的正確去向，EN 643 分級、GRS 消費前料的算法，以及 ESG 稽核要的五份記錄。",
            "en": "Where woven label selvage, paper trim, bag film and ribbon offcuts should go: EN 643 grades, GRS pre-consumer rules and five audit records.",
            "fr": "Où doivent aller lisières, chutes de papier, film de sachets et ruban : grades EN 643, règles GRS et cinq pièces d'audit.",
            "es": "A dónde deben ir orillos, recortes de papel, film de bolsas y cinta: grados EN 643, reglas GRS y cinco registros de auditoría.",
            "ja": "織ラベルの耳、紙の抜き端材、袋のフィルム、リボン端切れの正しい行き先。EN 643 の等級、GRS の消費前ルール、監査の五記録。",
            "ko": "직조 라벨 귀단, 종이 타발 단면, 봉지 필름, 리본 자투리의 올바른 행선지. EN 643 등급, GRS 소비 전 규칙, 감사 다섯 기록."}),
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
