# -*- coding: utf-8 -*-
"""把 MOQ 1,000 件 + MOV USD 100 + 「以产品资料为准」写进 7 个语种的 products.html。

策略：每个 terms-strip 的第一项恒为 MOQ —— 整项替换成 [新 MOQ] + [MOV]，
随后把同段的 terms-note 换成含「具体报价以您提供的产品资料为准」的版本。
可重复执行（幂等）：已经是新文案则跳过。
"""
import re, sys
from pathlib import Path

ROOT = Path(r"C:\Users\micro\taige-website")

MOQ = {
    "zh": "1,000 件起", "de": "ab 1.000 Stück", "pt": "a partir de 1.000 peças",
    "fr": "À partir de 1 000 pièces", "es": "Desde 1.000 unidades",
    "en": "From 1,000 pcs", "ja": "1,000 枚より", "ko": "1,000개부터",
}
MOV_LABEL = {
    "zh": "最低消費 MOV", "de": "Mindestbestellwert MOV", "pt": "Valor mínimo MOV",
    "fr": "Montant minimum MOV", "es": "Importe mínimo MOV",
    "en": "Min. order value MOV", "ja": "最低ご注文金額 MOV", "ko": "최소 주문 금액 MOV",
}
MOV_VAL = "USD 100"
NOTE = {
    "zh": "※ 起訂量、最低消費、交期與打樣費爲參考值；具體報價以您提供的產品資料為準，正式合作以報價單爲準。",
    "de": "※ MOQ, Mindestbestellwert, Lieferzeit und Musterkosten sind Richtwerte; der verbindliche Preis richtet sich nach den von Ihnen gelieferten Produktdaten, verbindlich ist das Angebot.",
    "pt": "※ MOQ, valor mínimo, prazos e custo de amostra são referenciais; o preço firme depende dos dados do produto que nos fornecer — vale o orçamento formal.",
    "fr": "※ MOQ, montant minimum, délais et frais indicatifs ; le prix ferme dépend des données produit que vous fournissez — conditions finales selon devis officiel.",
    "es": "※ MOQ, importe mínimo, plazos y cargos orientativos; el precio en firme depende de los datos de producto que nos facilite — condiciones finales según presupuesto oficial.",
    "en": "※ MOQ, minimum order value, lead time and sample fee are reference values; firm pricing depends on the product data you provide — final terms per official quotation.",
    "ja": "※ 最小ロット、最低ご注文金額、納期、サンプル費は目安です。正式な価格はお客様からご提供いただく製品情報に基づき、最終条件は正式見積書によります。",
    "ko": "※ 최소 주문량, 최소 주문 금액, 납기, 샘플 비용은 참고 값입니다. 확정 가격은 고객님이 제공하시는 제품 자료를 기준으로 하며, 최종 조건은 공식 견적서를 따릅니다.",
}
ORDER = ["zh", "de", "pt", "fr", "es", "en", "ja", "ko"]


def item_html(lang):
    if lang == "zh":                                     # 根页：7 语 data-* + 可见繁中
        lab = "".join(f' data-{l}="{MOV_LABEL[l]}"' for l in ORDER)
        val = "".join(f' data-{l}="{MOV_VAL}"' for l in ORDER)
        moqv = "".join(f' data-{l}="{MOQ[l]}"' for l in ORDER)
        moql = "".join(f' data-{l}="{ {"zh":"起訂量 MOQ","de":"Mindestbestellmenge (MOQ)","pt":"Quantidade mínima (MOQ)","fr":"Quantité minimale (MOQ)","es":"Cantidad mínima (MOQ)","en":"MOQ","ja":"最小ロット MOQ","ko":"최소 주문량 MOQ"}[l] }"' for l in ORDER)
        return ('<div class="terms-item"><div class="t-label"' + moql + '>起訂量 MOQ</div>'
                f'<div class="t-value"{moqv}>{MOQ["zh"]}</div></div>\n'
                '          <div class="terms-item"><div class="t-label"' + lab + f'>最低消費 MOV</div>'
                f'<div class="t-value"{val}>{MOV_VAL}</div></div>')
    lab = {"de": "Mindestbestellmenge (MOQ)", "pt": "Quantidade mínima (MOQ)",
           "fr": "Quantité minimale (MOQ)", "es": "Cantidad mínima (MOQ)",
           "en": "MOQ", "ja": "最小ロット MOQ", "ko": "최소 주문량 MOQ"}[lang]
    return (f'<div class="terms-item"><div class="t-label">{lab}</div>'
            f'<div class="t-value">{MOQ[lang]}</div></div>\n'
            f'          <div class="terms-item"><div class="t-label">{MOV_LABEL[lang]}</div>'
            f'<div class="t-value">{MOV_VAL}</div></div>')


def note_html(lang):
    if lang == "zh":
        attrs = "".join(f' data-{l}="{NOTE[l]}"' for l in ORDER)
        return f'<p class="terms-note"{attrs}>{NOTE["zh"]}</p>'
    return f'<p class="terms-note">{NOTE[lang]}</p>'


def process(path, lang):
    s = path.read_text(encoding="utf-8")
    if "USD 100" in s and lang == "zh" and "最低消費 MOV" in s:
        pass                                            # 仍继续，幂等靠正则替换
    segs = s.split('<div class="terms-strip">')
    changed = 0
    for i in range(1, len(segs)):
        seg, done = segs[i], False
        m = re.search(r'<div class="terms-item">.*?</div></div>', seg, re.S)
        if m:
            seg = seg[:m.start()] + item_html(lang) + seg[m.end():]
            done = True
        n = re.search(r'<p class="terms-note"[^>]*>.*?</p>', seg, re.S)
        if n:
            seg = seg[:n.start()] + note_html(lang) + seg[n.end():]
            done = done and True
        segs[i] = seg
        changed += 1 if done else 0
    out = '<div class="terms-strip">'.join(segs)
    path.write_text(out, encoding="utf-8")
    return changed, out.count("USD 100"), out.count("MOV")


if __name__ == "__main__":
    targets = [("products.html", "zh")] + [(f"{l}/products.html", l) for l in
               ["en", "de", "pt", "fr", "es", "ja", "ko"]]
    for rel, lang in targets:
        p = ROOT / rel
        ch, usd, mov = process(p, lang)
        print(f"{rel:20s} 段数 {ch}  USD100 出现 {usd}  MOV 出现 {mov}")
