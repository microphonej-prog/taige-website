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
    dict(slug="canada-federal-plastics-registry-poly-bags.html",
         cat={"zh": "環保法規與合規", "en": "Packaging Regulation", "fr": "Réglementation",
              "es": "Normativa de envases", "ja": "環境規制", "ko": "환경 규제"},
         h3={"zh": "加拿大聯邦塑料登記：客戶會向你要哪九個數字",
             "en": "Canada's Plastics Registry: the Nine Numbers Your Buyer Will Ask For",
             "fr": "Registre canadien des plastiques : les neuf chiffres demandés",
             "es": "Registro canadiense de plásticos: los nueve datos que pedirán",
             "ja": "カナダのプラスチック登録：買い手が求める九つの数値",
             "ko": "캐나다 플라스틱 등록제: 바이어가 요구할 9가지 숫자"},
         p={"zh": "按樹脂、樹脂來源、廢棄流報公斤數；九個欄位怎麼換算、再生含量卡在哪、哪三種聲稱不能印。",
            "en": "Kilograms by resin, source and waste stream: how the nine fields are converted, where recycled content stalls, and three claims to avoid.",
            "fr": "Des kilogrammes par résine, origine et flux : conversion des neuf champs, blocages sur le recyclé et trois allégations à éviter.",
            "es": "Kilogramos por resina, origen y flujo: cómo se convierten los nueve campos, dónde se atasca el reciclado y tres afirmaciones a evitar.",
            "ja": "樹脂・由来・廃棄流ごとのキロ。九項目の換算、再生素材で止まる理由、書いてはいけない三つの主張。",
            "ko": "수지·원료·폐기 흐름별 킬로그램. 9개 항목 환산, 재생 함량이 막히는 지점, 쓰면 안 되는 세 가지 주장."}),
    dict(slug="honeycomb-paper-packaging-apparel-guide.html",
         cat={"zh": "環保材料與工藝", "en": "Sustainable Materials", "fr": "Matériaux durables",
              "es": "Materiales sostenibles", "ja": "環境配慮素材と加工", "ko": "친환경 소재와 공정"},
         h3={"zh": "蜂窩紙取代氣泡袋：四個用得上它的位置",
             "en": "Honeycomb Paper Instead of Bubble Wrap: Four Places It Works",
             "fr": "Le nid d'abeille au lieu du film à bulles : quatre usages",
             "es": "Nido de abeja en vez de plástico de burbujas: cuatro usos",
             "ja": "プチプチの代わりにハニカム紙：効く四つの場所",
             "ko": "에어캡 대신 허니컴 종이: 실제로 통하는 네 곳"},
         p={"zh": "單一材質進紙流，但驗收看含水率、邊壓、平壓與 ISTA；換材質要算破損率與運輸體積，不是只看材料。",
            "en": "One material into the paper stream — but inspect moisture, edge crush, flat crush and ISTA, and count damage and volume, not just material.",
            "fr": "Une seule matière en filière papier — mais contrôlez humidité, compression, ISTA, et comptez avaries et volume.",
            "es": "Un solo material al flujo del papel, pero controle humedad, compresión e ISTA, y cuente daños y volumen.",
            "ja": "単一素材で紙の回収へ。ただし含水率・圧縮・ISTA を検収し、破損率と容積まで数えること。",
            "ko": "단일 소재로 종이 회수. 다만 함수율·압축·ISTA를 검수하고 파손률과 부피까지 계산해야 합니다."}),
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
