# -*- coding: utf-8 -*-
"""Independent final verification of tools/i18n/zh.json."""
import json, os, re

BASE = r"C:\Users\micro\taige-website"
zp = os.path.join(BASE, "tools/i18n/zh.json")
raw = open(zp, "rb").read()
print("BOM:", raw[:3] == b"\xef\xbb\xbf", "| size:", len(raw))
zh = json.loads(raw.decode("utf-8"), strict=True)
ja = json.load(open(os.path.join(BASE, "tools/i18n/ja.json"), encoding="utf-8"))

bad = []

def paths(o, pre=""):
    out = set()
    if isinstance(o, dict):
        for k, v in o.items():
            out.add(pre + "/" + k)
            out |= paths(v, pre + "/" + k)
    elif isinstance(o, list):
        for x in o:
            out |= paths(x, pre + "[]")
    return out

if paths(zh) != paths(ja):
    bad.append("key paths differ: extra=%s missing=%s"
               % (sorted(paths(zh) - paths(ja)), sorted(paths(ja) - paths(zh))))
if "_header" in zh or "_footer" in zh:
    bad.append("_header/_footer present")

for slug, p in zh["pages"].items():
    n = dict(
        types=len(p["types"]["items"]), matrix=len(p["matrix"]["rows"]),
        specs=len(p["specs"]["rows"]), steps=len(p["process"]["steps"]),
        faq=len(p["faq"]), more=len(p["faq_more"]), rel=len(p["related"]["items"]))
    ok = (5 <= n["types"] <= 6 and 4 <= n["matrix"] <= 5 and 5 <= n["specs"] <= 6
          and 5 <= n["steps"] <= 6 and 4 <= n["faq"] <= 5 and 2 <= n["more"] <= 3
          and 5 <= n["rel"] <= 6)
    t = len(re.findall(r"[\u4e00-\u9fff]", p["title"]))
    d = len(re.findall(r"[\u4e00-\u9fff]", p["desc"]))
    print("%-24s %s %s" % (slug, n, "OK" if ok and t <= 32 and 60 <= d <= 80 else "FAIL"))
    if not ok:
        bad.append(slug + " counts " + str(n))
    if t > 32 or not (60 <= d <= 80):
        bad.append("%s title/desc %d/%d" % (slug, t, d))
    # structure of each table row
    for grp in ("matrix", "specs"):
        w = len(p[grp]["headers"])
        for r in p[grp]["rows"]:
            if len(r) != w:
                bad.append("%s.%s row width %d != %d" % (slug, grp, len(r), w))
    for it in p["types"]["items"] + p["related"]["items"]:
        if len(it) != 2:
            bad.append("%s types/related item not a pair" % slug)
    for q in p["faq"] + p["faq_more"]:
        if len(q) != 2:
            bad.append("%s faq not a pair" % slug)
    for href, _ in p["related"]["items"]:
        if not os.path.exists(os.path.join(BASE, href)):
            bad.append("%s missing href %s" % (slug, href))

# simplified-only glyphs not in the earlier list
SIMP2 = "纹评档标织灯胶线纸带铁银钢铜雾张准确钮缝"  # 嘜 is a HK/TW label character, not simplified
hits = {c for c in SIMP2 if any(c in t for pg in zh["pages"].values() for t in [json.dumps(pg, ensure_ascii=False)])}
if hits:
    bad.append("simplified chars: " + "".join(sorted(hits)))

# required facts per page
for slug, p in zh["pages"].items():
    s = json.dumps(p, ensure_ascii=False)
    needs = {"MOQ": "1,000", "MOV": "USD 100", "sample": "7–10個工作日",
             "bulk": "15–25個工作日", "AQL": "AQL 2.5", "sampleFee": "打樣費於大貨抵扣"}
    for k, v in needs.items():
        if v not in s:
            bad.append("%s missing %s (%s)" % (slug, k, v))

print("\ntitles:")
for slug, p in zh["pages"].items():
    print("  %-24s %s" % (slug, p["title"]))
print("\nFAILURES:", len(bad))
for b in bad:
    print("  -", b)
