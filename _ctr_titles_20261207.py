#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""CTR 优化 2026-12-07：5 个页面只改 title 与 meta description（六语）。"""
import re, html, sys

L = lambda s: len(s)

DATA = {
 "blog/clothing-label-compliance-india.html": {
  "t": {
   "zh": "印度服裝標籤：MRP 標價、Legal Metrology 與洗滌符號",
   "en": "India Clothing Labels: MRP, Legal Metrology & Care Symbols",
   "ja": "インド衣料ラベル：MRP・Legal Metrology・洗濯表示の必須項目",
   "ko": "인도 의류 라벨: MRP·Legal Metrology·세탁 표시 필수 항목",
   "fr": "Étiquettes vêtements Inde : MRP, Legal Metrology et entretien",
   "es": "Etiquetas de ropa India: MRP, Legal Metrology y cuidado",
  },
  "d": {
   "zh": "印度販售服裝須標 MRP、淨含量、生產年月、進口商與原產國。本文列出 Legal Metrology 規則要求的欄位、成分與洗滌符號，以及 Amazon、Myntra 對商品頁的附加規定。",
   "en": "MRP, net quantity, importer name and country of origin: the fields India's Legal Metrology rules require, plus fibre content and care symbols for marketplaces.",
   "ja": "インドで販売する衣料に必要な MRP、内容量、製造年月、輸入業者、原産国の表示を Legal Metrology 規則に沿って整理。繊維組成・洗濯記号と EC モールの追加要件も解説します。",
   "ko": "인도에서 판매하는 의류에 필요한 MRP, 내용량, 제조 연월, 수입업체, 원산지 표시를 Legal Metrology 규칙에 맞춰 정리했습니다. 섬유 조성·세탁 기호와 이커머스 추가 요건도 다룹니다.",
   "fr": "MRP, quantité nette, importateur et pays d'origine : les mentions exigées par les Legal Metrology Rules indiennes, plus la composition et les symboles d'entretien.",
   "es": "MRP, cantidad neta, importador y país de origen: las menciones que exigen las Legal Metrology Rules de India, más composición y símbolos de cuidado.",
  },
 },
 "blog/compostable-packaging-certification-guide.html": {
  "t": {
   "zh": "可堆肥包裝認證：EN 13432 測什麼、聲明怎麼寫",
   "en": "EN 13432 Compostable Packaging: Tests & Claim Limits",
   "ja": "EN 13432 堆肥化包装：試験項目と表示できる範囲",
   "ko": "EN 13432 퇴비화 포장: 시험 항목과 표시 한계",
   "fr": "EN 13432 emballage compostable : tests et mentions",
   "es": "EN 13432 embalaje compostable: ensayos y menciones",
  },
  "d": {
   "zh": "EN 13432 測的是崩解率、生物降解與生態毒性；本文對比 ASTM D6400 與 OK compost，說明工業堆肥與家庭堆肥怎麼分，以及包裝上能寫與不能寫的聲明。",
   "en": "What EN 13432 actually tests — disintegration, biodegradation, ecotoxicity — how it differs from ASTM D6400 and OK compost, and which claims you may print.",
   "ja": "EN 13432 が試験する崩壊率・生分解性・生態毒性を解説し、ASTM D6400 と OK compost との違い、工業堆肥と家庭堆肥の区分、表示できる範囲まで整理します。",
   "ko": "EN 13432가 시험하는 붕괴율·생분해성·생태독성을 정리하고 ASTM D6400·OK compost와의 차이, 산업·가정 퇴비 구분, 표시 가능 범위를 설명합니다.",
   "fr": "Ce que teste réellement l'EN 13432 (désintégration, biodégradation, écotoxivité), l'écart avec l'ASTM D6400 et OK compost, et les mentions autorisées.",
   "es": "Qué ensaya realmente la EN 13432 (desintegración, biodegradación, ecotoxicidad), su diferencia con ASTM D6400 y OK compost, y qué se puede declarar.",
  },
 },
 "blog/fusible-interlining-guide.html": {
  "t": {
   "zh": "黏合襯怎麼選：PA/PES/PE 塗層與 130–150℃ 壓燙窗口",
   "en": "Fusible Interlining: PA/PES Coating & Fusing Temperature",
   "ja": "接着芯地：PA/PES/PE 樹脂と 130–150℃ のプレス条件",
   "ko": "접착 심지: PA/PES/PE 수지와 130–150℃ 프레스 조건",
   "fr": None,   # 2026-11-28 已优化，保留不动
   "es": "Entretela fusible: PA/PES/PE y ventana 130–150 °C",
  },
  "d": {
   "zh": "黏合襯起泡多出在匹配而非檔次：三類基布怎麼選、PA/PES/PE 塗層的耐洗差異，以及 130–150℃、1.5–3 bar、10–15 秒的壓燙窗口與缺陷改法。",
   "en": "Blistering is a mismatch, not a cheap interlining: base fabric choice, PA/PES/PE coating wash resistance, and the 130–150 °C, 1.5–3 bar, 10–15 s window.",
   "ja": "芯地の膨れは品質より組み合わせが原因です。基布の選び方、PA/PES/PE 樹脂の耐洗性、130–150℃・1.5–3 bar・10–15 秒のプレス条件と不良対策を解説します。",
   "ko": "심지 부풀음은 등급보다 궁합 문제입니다. 기포지 선택, PA/PES/PE 수지 내세탁성, 130–150℃·1.5–3 bar·10–15초 프레스 조건과 불량 대책을 정리했습니다.",
   "fr": None,
   "es": "El ampollado es un problema de combinación: elección de base, resistencia al lavado de PA/PES/PE y ventana de 130–150 °C, 1,5–3 bar y 10–15 s.",
  },
 },
 "blog/garment-trims-inventory-management.html": {
  "t": {
   "zh": "輔料庫存管理：安全庫存、補貨點公式與呆滯料控制",
   "en": "Trims Inventory Management: Reorder Point & Safety Stock",
   "ja": "副資材の在庫管理：安全在庫・発注点の計算と滞留在庫",
   "ko": "부자재 재고 관리: 안전 재고·발주점 계산과 사장 재고",
   "fr": "Stocks d'accessoires : stock de sécurité et point de commande",
   "es": "Inventario de accesorios: seguridad y punto de pedido",
  },
  "d": {
   "zh": "輔料庫存做不好，不是斷料停線就是呆滯料積壓。本文從 BOM 建庫存基準，講清安全庫存與補貨點公式、批次與色差管理、呆滯料與尾數處理，並附框架訂單、盤點與驗收要點。",
   "en": "How to set a trims reorder point and safety stock from your BOM, control batches and shade variation, and clear dead stock — with the formulas and audit points.",
   "ja": "副資材の在庫管理を誤ると欠品によるライン停止と滞留在庫が同時に起きます。BOM から安全在庫と発注点を計算し、ロット・色差管理、滞留在庫と端数の処理まで解説します。",
   "ko": "부자재 재고 관리를 잘못하면 결품 라인 중단과 사장 재고가 동시에 발생합니다. BOM에서 안전 재고와 발주점을 계산하고 로트·색차 관리, 사장 재고 처리까지 정리했습니다.",
   "fr": "Fixer un seuil de réapprovisionnement et un stock de sécurité à partir de la nomenclature, gérer lots et nuances, et éliminer les invendus.",
   "es": "Cómo fijar el punto de pedido y el stock de seguridad desde el BOM, controlar lotes y tonalidades y eliminar el stock muerto.",
  },
 },
 "blog/hang-tag-back-printing-guide.html": {
  "t": {
   "zh": "吊牌背面印什麼：條碼尺寸、原產國與法定文字",
   "en": "Hang Tag Back Printing: Barcode, Origin & Legal Text Sizes",
   "ja": "下げ札の裏面印刷：バーコード寸法・原産国・法定表示",
   "ko": "행택 뒷면 인쇄: 바코드 치수·원산지·법정 표시",
   "fr": "Impression au dos d'une étiquette : code-barres et origine",
   "es": "Reverso de la etiqueta: código de barras y origen",
  },
  "d": {
   "zh": "吊牌背面是法定表面：EAN 條碼留白 37.3×25.9 mm、法定文字 1.5 mm 字高、原產國與歐盟責任方，逐市場對照歐、美、日、韓必印項目與紙張克重。",
   "en": "What goes on a hang tag back: EAN quiet zone 37.3 × 25.9 mm, 1.5 mm legal text, country of origin and EU responsible person — market by market, in mm.",
   "ja": "下げ札の裏面設計。EAN バーコードの余白 37.3×25.9 mm、法定表示の文字高 1.5 mm、原産国と EU 責任事業者、市場別の必須項目を整理します。",
   "ko": "행택 뒷면 설계. EAN 바코드 여백 37.3×25.9 mm, 법정 문구 1.5 mm, 원산지와 EU 책임자, 시장별 필수 항목을 정리했습니다.",
   "fr": "Ce qui figure au dos : code-barres EAN et zones de silence 37,3 × 25,9 mm, mentions légales à 1,5 mm, origine et responsable UE.",
   "es": "Qué lleva el reverso: código EAN y zonas de silencio de 37,3 × 25,9 mm, textos legales a 1,5 mm, origen y responsable UE.",
  },
 },
}

LANGS = ["zh", "en", "ja", "ko", "fr", "es"]

def esc(v):
    return html.escape(v, quote=True)

def set_attr(block, lang, value, prefix="data-"):
    key = prefix + lang
    pat = re.compile(r'%s="[^"]*"' % re.escape(key))
    if not pat.search(block):
        raise SystemExit("MISSING %s" % key)
    return pat.sub(lambda m: '%s="%s"' % (key, esc(value)), block, count=1)

def main():
    problems = []
    for path, spec in DATA.items():
        s = open(path, encoding="utf-8").read()
        orig = s
        # ---- title tag ----
        m = re.search(r'<title([^>]*)>(.*?)</title>', s, re.S)
        if not m:
            problems.append((path, "no <title>")); continue
        attrs, inner = m.group(1), m.group(2)
        new_attrs = attrs
        for lg in LANGS:
            v = spec["t"][lg]
            if v is None:
                continue
            new_attrs = set_attr(new_attrs, lg, v)
        new_title = '<title%s>%s</title>' % (new_attrs, esc(spec["t"]["zh"]))
        s = s[:m.start()] + new_title + s[m.end():]

        # ---- meta description ----
        m2 = re.search(r'<meta name="description"[\s\S]*?>', s)
        if not m2:
            problems.append((path, "no meta description")); continue
        blk = m2.group(0)
        new_blk = blk
        for lg in LANGS:
            v = spec["d"][lg]
            if v is None:
                continue
            new_blk = set_attr(new_blk, lg, v)
        # content 与 data-zh 同步
        new_blk = re.sub(r'content="[^"]*"', 'content="%s"' % esc(spec["d"]["zh"]), new_blk, count=1)
        s = s[:m2.start()] + new_blk + s[m2.end():]

        open(path, "w", encoding="utf-8", newline="").write(s)

        # ---- verify: every new title/desc exact once ----
        chk = open(path, encoding="utf-8").read()
        for lg in LANGS:
            tv = spec["t"][lg]
            if tv is not None and chk.count(esc(tv)) != 1:
                problems.append((path, "title %s count=%d" % (lg, chk.count(esc(tv)))))
            dv = spec["d"][lg]
            if dv is not None and chk.count(esc(dv)) != 1:
                problems.append((path, "desc %s count=%d" % (lg, chk.count(esc(dv)))))
        # structural sanity: tag balance for title/meta
        for tag in ("title",):
            o, c = chk.count("<title"), chk.count("</title>")
            if o != c:
                problems.append((path, "title tag imbalance %d/%d" % (o, c)))
        print("OK  %-58s  zh_title=%d字  en_title=%d字符  en_desc=%d字符  zh_desc=%d字  changed=%s"
              % (path, L(spec["t"]["zh"]), L(spec["t"]["en"]), L(spec["d"]["en"]),
                 L(spec["d"]["zh"]), s != orig))
        print("     new zh title: %s" % spec["t"]["zh"])
        print("     new en title: %s" % spec["t"]["en"])

    print("\n问题:", problems if problems else "无")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
