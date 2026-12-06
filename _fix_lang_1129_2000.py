# -*- coding: utf-8 -*-
"""把 ja/ko/fr/es 里混入的外语法条名改成目标语言的自然写法（保留法条准确性）。"""
p = "_build_1129_2000.py"
s = open(p, encoding="utf-8").read()

REPL = [
 # A: ja —— 韩国法条改用日文惯用名
 ("韓国は 표시광고법 と環境部の環境表示・広告審査指針に加え、包装に 분리배출 표시 が付きます。",
  "韓国は表示広告法と環境部の環境表示・広告審査指針に加え、包装に分別排出表示が付きます。"),
 # A: ko —— 日本法条改用韩文惯用名
 ("일본은家庭用品品質表示法이 품질 표시를, 景品表示法이 환경 표시를 맡습니다.",
  "일본은 「가정용품 품질표시법」이 품질 표시를, 「경품표시법」이 환경 표시를 맡습니다."),
 # B: fr
 ("et la loi sur l'étiquetage qualité pour 品質表示 ;",
  "et la loi japonaise sur l'étiquetage de qualité ;"),
 # B: es
 ("y la ley de etiquetado de calidad para 品質表示;",
  "y la ley japonesa de etiquetado de calidad;"),
 # B: ja
 ("韓国は 표시광고법 と 자원의 절약과 재활용촉진에 관한 법률 による 표시 의무 と 분리배출 표시 です。",
  "韓国は表示広告法と資源節約再活用促進法に基づく表示義務と分離排出表示です。"),
 # B: ko
 ("일본은容器包装リサイクル법의 식별 표시와家庭用品品質表示法의 품질 표시",
  "일본은 「용기포장 재활용법」의 식별 표시와 「가정용품 품질표시법」의 품질 표시"),
]
for old, new in REPL:
    n = s.count(old)
    print(("OK  " if n == 1 else "MISS"), n, old[:40])
    assert n == 1, old[:40]
    s = s.replace(old, new)

open(p, "w", encoding="utf-8", newline="").write(s)
print("patched")
