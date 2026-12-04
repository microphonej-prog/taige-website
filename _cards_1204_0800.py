# -*- coding: utf-8 -*-
"""往 blog/index.html 的 post-grid 顶部插入 2026-12-04 08:00 两篇新文章卡片（幂等，带断言）"""
import re

PATH = "blog/index.html"
s = open(PATH, encoding="utf-8").read()

CARDS = [
    dict(slug="espr-unsold-stock-destruction-ban-trims",
         tag=("環保法規與合規", "Environmental Regulation", "Réglementation environnementale",
              "Normativa ambiental", "環境法規と適合", "환경 규제와 적합성"),
         h=("歐盟 2026 年禁止銷毀未售服裝：輔料怎麼處置",
            "EU Bans Destroying Unsold Apparel: What Happens to Trims",
            "L'UE interdit de détruire les invendus : et les accessoires ?",
            "La UE prohíbe destruir invendidos: ¿y los complementos?",
            "EU が未販売衣料の廃棄禁止：副資材はどうする",
            "EU 미판매 의류 폐기 금지: 부자재는 어떻게"),
         p=("第 25 條管到哪裡、過期吊牌四條路、再標籤要留什麼文件。",
            "Where Article 25 stops, four routes for obsolete tags, and the files relabelling needs.",
            "Où s'arrête l'article 25, quatre voies pour les étiquettes obsolètes, les justificatifs du ré-étiquetage.",
            "Dónde se detiene el artículo 25, cuatro vías para etiquetas obsoletas y los papeles del reetiquetado.",
            "第25条の範囲、期限切れ吊り札の四経路、再ラベリングで残す書類。",
            "제25조 적용 범위, 만료 행택 네 경로, 재라벨링에 남길 서류.")),
    dict(slug="amazon-climate-pledge-friendly-trims-evidence",
         tag=("認證與碳", "Certification and Carbon", "Certification et carbone",
              "Certificación y carbono", "認証と炭素", "인증과 탄소"),
         h=("Amazon 氣候友善標章：輔料的證據鏈",
            "Amazon Climate Pledge Friendly: The Trim Evidence Chain",
            "Climate Pledge Friendly : la chaîne de preuves des accessoires",
            "Climate Pledge Friendly: la cadena de pruebas",
            "Amazon 気候変動認証：副資材の証拠の連鎖",
            "Amazon 기후 친화 인증: 부자재 증거 사슬"),
         p=("FSC 在印廠、GRS 看交易證書、換供應商要重開證書。",
            "FSC sits with the printer, GRS turns on the TC, and a supplier change reopens the file.",
            "FSC chez l'imprimeur, GRS via le TC, changement de fournisseur = nouveaux certificats.",
            "FSC en el impresor, GRS vía TC, y cambiar de proveedor reabre el expediente.",
            "FSC は印刷会社、GRS は TC、供給先変更で証明書は再取得。",
            "FSC는 인쇄사, GRS는 TC, 공급사 변경 시 증명서 재발급.")),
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
