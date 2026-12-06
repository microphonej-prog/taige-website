# -*- coding: utf-8 -*-
"""给文章 B 第六节补一句「标注义务叠加」——ko/ja 需要 标签 类本地化命中。"""
import io

p = "_eco_b_20261126_0800.py"
s = open(p, encoding="utf-8").read()

REPL = [
    ("中國則對應 GB/T 16716 系列與 GB/T 5296.4 的標示要求。與其寫一句絕對的話",
     "中國則對應 GB/T 16716 系列與 GB/T 5296.4 的標示要求。若袋上另印原產地、成分或品質標示，目的地國家的標示義務會在包裝規範之上再加一層。與其寫一句絕對的話"),
    ("China maps to the GB/T 16716 series and the labelling requirements of GB/T 5296.4. Rather than one absolute sentence",
     "China maps to the GB/T 16716 series and the labelling requirements of GB/T 5296.4. Where the bag also carries an origin, fibre-composition or quality marking, the labelling duty of the destination country lands on top of the packaging rule. Rather than one absolute sentence"),
    ("la Chine renvoie aux séries GB/T 16716 et aux exigences d'étiquetage de la GB/T 5296.4. Plutôt qu'une phrase absolue",
     "la Chine renvoie aux séries GB/T 16716 et aux exigences d'étiquetage de la GB/T 5296.4. Si le sac porte en outre une mention d'origine, de composition ou de qualité, l'obligation d'étiquetage du pays de destination s'ajoute à la règle sur les emballages. Plutôt qu'une phrase absolue"),
    ("China remite a las series GB/T 16716 y a los requisitos de etiquetado de la GB/T 5296.4. Mejor que una frase absoluta",
     "China remite a las series GB/T 16716 y a los requisitos de etiquetado de la GB/T 5296.4. Si la bolsa lleva además marcado de origen, composición o calidad, el deber de etiquetado del país de destino se suma a la norma de envases. Mejor que una frase absoluta"),
    ("中国は GB/T 16716 シリーズと GB/T 5296.4 の表示要件に対応します。断定的な一文より",
     "中国は GB/T 16716 シリーズと GB/T 5296.4 の表示要件に対応します。袋に原産国や混用率、品質表示を併記するなら、仕向国の表示義務が包装規制とは別に重なります。断定的な一文より"),
    ("중국은 GB/T 16716 계열과 GB/T 5296.4의 표시 요건에 대응합니다. 단정적인 한 문장보다",
     "중국은 GB/T 16716 계열과 GB/T 5296.4의 표시 요건에 대응합니다. 백에 원산지나 혼용률, 품질 표시를 함께 인쇄한다면 목적지 국가의 표시 의무가 포장 규정 위에 별도로 적용됩니다. 단정적인 한 문장보다"),
]

for old, new in REPL:
    n = s.count(old)
    assert n == 1, (n, old[:40])
    s = s.replace(old, new, 1)

open(p, "w", encoding="utf-8", newline="").write(s)
print("patched", len(REPL))
