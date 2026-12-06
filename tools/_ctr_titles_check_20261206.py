# -*- coding: utf-8 -*-
"""CTR 优化 2026-12-06：候选词长度校验（第二轮）。"""
import re

D = {
 'p1': {
  'zh': '吊牌槍與膠針怎麼配：針長、針徑與針型對應哪類吊牌，哪五類面料不能打孔，斷針登記與檢針記錄怎麼做，還有按千支計的採購成本與上線前檢查清單，一次講清。',
  'en': 'Pin lengths, needle gauges and pin types by hang tag, five fabrics that must never be pierced, needle-break logs, inspection records and cost per 1,000 pins.',
 },
 'p2': {
  'zh': '標籤起皺、歪斜、洗後起拱，多數不是標籤廠做壞，而是標籤規格與車縫工藝沒對上。一張表列六種高頻缺陷的成因與對策，講清縮水率匹配、折法與縫份、驗收標準與技術包怎麼寫。',
  'en': 'Wrinkled, skewed or curled labels are usually a spec-versus-sewing mismatch. One table covers six defects, shrink matching, fold allowances and acceptance limits.',
 },
 'p3': {
  'zh': '出口澳新的服裝標籤要求與美歐不同：護理標籤在澳大利亞屬強制信息標準，纖維成分參照 AS/NZS 2622，原產地聲明受《競爭與消費者法》約束，兒童睡衣另有阻燃警告標籤要求。',
  'en': 'Australia and New Zealand label rules: mandatory care labelling, AS/NZS 1957 symbols, AS/NZS 2622 fibre content, origin claims and nightwear warnings.',
 },
 'p4': {
  'zh': '皮牌（皮標）是牛仔、皮衣與箱包常用的高端輔料。真皮、二層皮、PU 與超纖皮牌的材質差異、壓印與燙金工藝、設計與規格要點、起訂量、打樣驗收標準，一篇講清服裝品牌該怎麼選。',
  'en': 'Leather patch labels for denim, jackets and bags: real versus split leather, PU and microfiber, embossing and foil stamping, specs, MOQ and sample checks.',
 },
 'p5': {
  'zh': '洗水標扎人、主嘜發硬發癢是貼身衣物退貨的主因。對比緞面織嘜、平紋織嘜與無感印標的舒適度與成本，講清洗護標註、特殊尺碼體系與直接接觸皮膚的安全要求。',
  'en': 'Itchy care labels and stiff main labels drive returns in intimate apparel. Compare satin woven, plain woven and tagless prints, plus care marking and skin-safety rules.',
 },
}

def cjk(s):
    return len(re.findall(r'[\u3400-\u9fff\u3040-\u30ff\uac00-\ud7a3]', s))

for k, v in D.items():
    print(k, 'zh total=%d cjk=%d' % (len(v['zh']), cjk(v['zh'])), '| en=%d %s' % (len(v['en']), 'OK' if 150 <= len(v['en']) <= 160 else 'FIX'))
