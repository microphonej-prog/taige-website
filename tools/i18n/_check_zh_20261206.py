# -*- coding: utf-8 -*-
"""Validate zh.json against ja.json structure and the hard requirements."""
import json, os, re, sys

BASE = r"C:\Users\micro\taige-website"
zh = json.load(open(os.path.join(BASE, "tools/i18n/zh.json"), encoding="utf-8"))
ja = json.load(open(os.path.join(BASE, "tools/i18n/ja.json"), encoding="utf-8"))

def shape(o):
    if isinstance(o, dict):
        return {k: shape(v) for k, v in o.items()}
    if isinstance(o, list):
        return [shape(o[0])] if o and isinstance(o[0], (dict, list)) else ["LIST"]
    return "STR"

errs, warns = [], []

# ---- 1. structure identical to ja.json
if list(zh.keys()) != list(ja.keys()):
    errs.append("top keys differ: %s vs %s" % (list(zh.keys()), list(ja.keys())))
if list(zh["pages"].keys()) != list(ja["pages"].keys()):
    errs.append("page slugs differ")
for slug in ja["pages"]:
    a, b = ja["pages"][slug], zh["pages"][slug]
    if list(a.keys()) != list(b.keys()):
        errs.append("%s: key order/set differs %s vs %s" % (slug, list(a.keys()), list(b.keys())))
        continue
    for k in a:
        if isinstance(a[k], dict) and list(a[k].keys()) != list(b[k].keys()):
            errs.append("%s.%s sub-keys differ %s vs %s" % (slug, k, list(a[k].keys()), list(b[k].keys())))

# ---- 2. counts
print("%-24s %5s %5s %5s %6s %6s %4s %4s %7s" % ("page", "types", "matrx", "specs", "steps", "faq", "fm", "rel", "t/d CJK"))
for slug, p in zh["pages"].items():
    c = {
        "types": len(p["types"]["items"]),
        "matrix": len(p["matrix"]["rows"]),
        "specs": len(p["specs"]["rows"]),
        "process": len(p["process"]["steps"]),
        "faq": len(p["faq"]),
        "faq_more": len(p["faq_more"]),
        "related": len(p["related"]["items"]),
    }
    ok = (5 <= c["types"] <= 6 and 4 <= c["matrix"] <= 5 and 5 <= c["specs"] <= 6
          and 5 <= c["process"] <= 6 and 4 <= c["faq"] <= 5 and 2 <= c["faq_more"] <= 3
          and 5 <= c["related"] <= 6)
    if not ok:
        errs.append("%s: count out of range %s" % (slug, c))
    tcjk = len(re.findall(r"[\u4e00-\u9fff]", p["title"]))
    dcjk = len(re.findall(r"[\u4e00-\u9fff]", p["desc"]))
    if tcjk > 32:
        errs.append("%s: title too long %d" % (slug, tcjk))
    if not (60 <= dcjk <= 80):
        errs.append("%s: desc CJK %d not in 60-80" % (slug, dcjk))
    print("%-24s %5d %5d %5d %6d %6d %4d %4d %7s"
          % (slug, c["types"], c["matrix"], c["specs"], c["process"], c["faq"], c["faq_more"], c["related"], "%d/%d" % (tcjk, dcjk)))

# ---- 3. flat text for language checks
def flat(o, out):
    if isinstance(o, str):
        out.append(o)
    elif isinstance(o, list):
        for x in o:
            flat(x, out)
    elif isinstance(o, dict):
        for x in o.values():
            flat(x, out)
texts = []
flat(zh["pages"], texts)
blob = "\n".join(texts)

# ---- 4. simplified characters (simplified-only glyphs; none valid in traditional)
SIMP = ("为这个发产们时说会对开关门问间电话头买卖学习见观号编转输边页显达运进连结选适应与从来后别么术专业务东车马鸟鱼龙长语标签证货单价质纸带丝织卫读请让认识规则图书画红绿蓝银铁钢张团员场处备复夹师归当录彻径态总恶惯战户执扩扫扬护报择据换损数断旧极构标树样权检楼欢欧毁气汉汤沟没泽洁浅测济浓涂润涨渐温满滚滤湾湿灯灵灾热牵独狭狮猎猪献环现码础祸离种积称稳穷竞笔筑简篮类粮纪约级纯线练组细终绍经绘给络绝统继绩续维综缓缘缩网罗罚义联声职肃肠肤胜脑脸腊腾艺节芦苏苹茧荐荣药莱莲获营萧虑虽虾蚀蚁蛮补装视览觉触计订讨训议讯记讲讳许论设访评词译试诗诚诞询详误课谁调谈诺变谷贝负贡财责贤败贩贪购贮贯贱贴贵贷贸费贺贼赁资宾赏赔赖赚赛赞赠赶跃践踪轨轮软轻载较辅辆辈辉辑辐辖辗辙辞迁过还远违迟逊递逻遗邓邮邻郑释针钉钓钟钥钦钱钻铃铅铺链销锁锅锋错锡锦键镇镜闪闭闯闲闷闸闹闻阀阁阅队阶阳阴阵际陆陈陕险随隐难雏雾顶项顺须顽顾顿颁预领颇颈颊频颗题颜额风飘飞饥饭饮饰饱饼馆驱驳驾驶骑验骤鲁鲜鸡鸣鸦鸽鹅鹰麦齐齿龄龟")
simps = sorted({ch for ch in blob if ch in SIMP})
if simps:
    for ch in simps:
        ctx = [t for t in texts if ch in t][:2]
        errs.append("SIMPLIFIED %s -> %s" % (ch, " | ".join(c[:60] for c in ctx)))

# ---- 5. hard facts present on every page
for slug, p in zh["pages"].items():
    s = json.dumps(p, ensure_ascii=False)
    for fact, pat in [
        ("MOQ 1,000", r"1,000"),
        ("MOV USD 100", r"USD 100"),
        ("sampling 7–10", r"7–10個工作日"),
        ("bulk 15–25", r"15–25個工作日"),
        ("AQL 2.5", r"AQL 2\.5"),
        ("sample fee deductible", r"打樣費於大貨抵扣"),
    ]:
        if not re.search(pat, s):
            errs.append("%s: missing %s" % (slug, fact))
if "ΔE ≤2" not in blob:
    warns.append("ΔE ≤2 appears only on some pages (check intent)")
for bad in ["自有工廠", "我們的工廠", "自家工廠", "工廠直營"]:
    if bad in blob:
        errs.append("forbidden factory claim: " + bad)
if "生產團隊" not in blob and "合作產線" not in blob:
    warns.append("no mention of 生產團隊／合作產線 (not required, but avoids factory claim)")

# ---- 6. related hrefs exist
missing = []
for slug, p in zh["pages"].items():
    for href, label in p["related"]["items"]:
        if not href.startswith("blog/") or not href.endswith(".html"):
            errs.append("%s: related href not blog/: %s" % (slug, href))
            continue
        if not os.path.exists(os.path.join(BASE, href)):
            missing.append("%s -> %s" % (slug, href))
if missing:
    errs.append("missing blog files: " + ", ".join(missing))

# ---- 7. Taiwan vocabulary spot check
for term in ["織嘜", "洗水標", "吊牌", "包裝袋", "紙袋", "宣傳冊", "起訂量", "刀模", "燙金", "擊凸", "覆膜", "打樣", "大貨"]:
    if term not in blob:
        warns.append("term missing from zh.json: " + term)

print("\n--- ERRORS (%d) ---" % len(errs))
for e in errs:
    print(" ", e)
print("--- WARNINGS (%d) ---" % len(warns))
for w in warns:
    print(" ", w)
print("\nJSON OK, pages:", len(zh["pages"]), "| bytes:", os.path.getsize(os.path.join(BASE, "tools/i18n/zh.json")))
