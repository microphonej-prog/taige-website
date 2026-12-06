# -*- coding: utf-8 -*-
"""补齐 ja/ko/fr/es 的本地化增值（第二次迭代）：修正质检 FAIL 的语种。"""
import io
import sys

EDITS = {
    "_eco_a_20261125_1400.py": [
        # A ja：日本市场的品质表示与洗护符号
        ("フランス向け洗濯表示ラベルがドイツ版と同じ稿面を共有することはほとんどありません。",
         "フランス向け洗濯表示ラベルがドイツ版と同じ稿面を共有することはほとんどありません。日本市場向けに同じ製品を展開するなら、家庭用品品質表示法に基づく品質表示と JIS L 0001 の洗濯表示が加わり、混用率と原産国の欄も必要になります。"),
        ("吊り札に環境訴求として載せると、グリーンクレームの領域に入ります。",
         "吊り札に環境訴求として載せると、グリーンクレームの領域に入ります。日本で同じ訴求を出すと景品表示法の優良誤認として扱われ得ます。"),
        # A ko：韩国的品质表示与尺寸
        ("프랑스용 취급표시 라벨이 독일판과 같은 원고를 공유하는 경우는 거의 없습니다.",
         "프랑스용 취급표시 라벨이 독일판과 같은 원고를 공유하는 경우는 거의 없습니다. 같은 제품을 한국에도 판매한다면 품질경영 및 공산품안전관리법에 따른 품질 표시와 취급 표시, 혼용률·원산지 표기가 추가되고 KS K 0051 사이즈 체계를 함께 맞춰야 합니다."),
        ("행택에 친환경 소구점으로 쓰면 그린워싱 규제 영역에 들어갑니다.",
         "행택에 친환경 소구점으로 쓰면 그린워싱 규제 영역에 들어갑니다. 한국에서는 같은 표현이 표시광고법상 허위·과장 표시로 문제될 수 있습니다."),
    ],
    "_eco_b_20261125_1400.py": [
        # B fr：GPSR 责任主体 + 标签/计量
        ("ce guide sépare les trois et indique de quel document vient chaque chiffre.",
         "ce guide sépare les trois et indique de quel document vient chaque chiffre. Le règlement (UE) 2023/988 (GPSR) ajoute un responsable identifiable dans l'Union, donnée désormais demandée dans certains questionnaires."),
        ("personne ne les a classés « une question, un document ».",
         "personne ne les a classés « une question, un document ». Côté étiquetage, la composition fibreuse déclarée doit correspondre à la fiche produit et le marquage d'entretien reste conforme à l'EN ISO 3758 ; sur une étiquette tissée de 3 cm de large, il ne reste alors presque plus de champ libre."),
        ("sans preuve, on n'écrit pas la phrase.",
         "sans preuve, on n'écrit pas la phrase. Le Code de la consommation s'y ajoute côté français, et une mention d'allégation doit pouvoir être reliée à une pièce du dossier."),
        # B es：GPSR + 标签/计量
        ("esta guía separa las tres y señala de qué documento sale cada cifra.",
         "esta guía separa las tres y señala de qué documento sale cada cifra. El Reglamento (UE) 2023/988 (GPSR) añade un responsable identificable en la Unión, un dato que ya aparece en algunos cuestionarios."),
        ("nadie los había archivado «una pregunta, un documento».",
         "nadie los había archivado «una pregunta, un documento». En etiquetado, la composición de fibras declarada debe coincidir con la ficha de producto y el marcado de cuidado sigue la EN ISO 3758; en una etiqueta tejida de 3 cm de ancho queda muy poco campo libre."),
        ("jurisdicciones distintas, una sola lógica: sin prueba, no se escribe la frase.",
         "jurisdicciones distintas, una sola lógica: sin prueba, no se escribe la frase. La Ley 7/2022 de residuos añade obligaciones de información que conviene revisar antes de responder."),
        # B ko：韩国品质表示
        ("각 숫자가 어느 증빙에서 나오는지 정리합니다.",
         "각 숫자가 어느 증빙에서 나오는지 정리합니다. 한국 거래처라면 품질경영 및 공산품안전관리법에 따른 품질 표시와 취급 표시, 혼용률·원산지 표기가 기본 요건이고 KS K 0051 사이즈 체계를 함께 확인합니다."),
    ],
}

for f, pairs in EDITS.items():
    s = io.open(f, encoding="utf-8").read()
    for a, b in pairs:
        n = s.count(a)
        if n != 1:
            print("!! 命中 %d 次: %s" % (n, a[:40]))
            sys.exit(1)
        s = s.replace(a, b)
    io.open(f, "w", encoding="utf-8", newline="").write(s)
    print("patched", f, len(pairs), "edits")
