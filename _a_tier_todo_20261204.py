# -*- coding: utf-8 -*-
"""A 层 30 页提质清单：高展示 / 排名 9-20 / 字数偏少 → 每页给出该补什么。"""
import csv
import datetime
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, r"C:\Users\micro\taige-website\tools")
import gsc  # noqa: E402

ROOT = r"C:\Users\micro\taige-website"
TIER = os.path.join(ROOT, "tools", "reports", "pages_tier_20261204.csv")
SITE = "https://taigetag.com"

rows = list(csv.DictReader(open(TIER, encoding="utf-8-sig")))
cand = [r for r in rows
        if r["tier"] == "A 留+提质"
        and 9 <= float(r["position"]) <= 20
        and int(r["words"]) < 1500]
cand.sort(key=lambda r: -int(r["impressions"]))
sel = cand[:30]
print("符合条件：%d 页，取前 %d 页" % (len(cand), len(sel)))

# ---- 一次拉 90 天 page+query，本地按页聚合 ----
svc = gsc.service()
end = datetime.date.today() - datetime.timedelta(days=2)
start = end - datetime.timedelta(days=89)
body = {"startDate": start.isoformat(), "endDate": end.isoformat(),
        "dimensions": ["page", "query"], "rowLimit": 25000}
raw = gsc._exec(svc.searchanalytics().query(siteUrl="sc-domain:taigetag.com", body=body)).get("rows", [])
pq = defaultdict(list)
for r in raw:
    pq[r["keys"][0]].append((r["keys"][1], r["impressions"], round(r["clicks"]), r["position"]))
print("page+query 行数：", len(raw))


def local(p):
    return os.path.join(ROOT, p.lstrip("/").replace("/", os.sep))


out = []
for r in sel:
    url = SITE + r["path"]
    p = local(r["path"])
    html = open(p, encoding="utf-8", errors="ignore").read()
    txt = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", txt)
    n_h2 = len(re.findall(r"<h2", html))
    n_h3 = len(re.findall(r"<h3", html))
    has_faq_markup = "FAQPage" in html
    has_callout = "callout" in html
    has_table = "<table" in html
    words = int(r["words"])
    # 该页 query 里排名 11-40（有希望进首页）的长尾
    qs = sorted(pq.get(url, []), key=lambda x: -x[1])
    push = [q for q in qs if 8 <= q[3] <= 40][:6]
    todo = []
    if not has_callout:
        todo.append("首段后加 40–60 字直接回答块")
    if not has_faq_markup:
        todo.append("补 3 条长尾 FAQ + FAQPage 结构化数据")
    if not has_table:
        todo.append("补一张规格/对比表")
    if words < 1000:
        todo.append("正文扩到 1,200 字以上")
    if n_h3 < 4:
        todo.append("加 3–4 个小标题分段")
    out.append(dict(path=r["path"], impressions=int(r["impressions"]), clicks=int(r["clicks"]),
                    ctr=r["ctr"], position=float(r["position"]), words=words,
                    h2=n_h2, h3=n_h3, faq="是" if has_faq_markup else "否",
                    callout="是" if has_callout else "否", table="是" if has_table else "否",
                    top_queries=" / ".join("%s(%d@%.0f)" % (q[0][:34], q[1], q[3]) for q in push[:4]),
                    todo="；".join(todo) if todo else "仅加长尾 FAQ"))

csv_out = os.path.join(ROOT, "tools", "reports", "a_tier_todo_20261204.csv")
with open(csv_out, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
    w.writeheader()
    w.writerows(out)

L = ["# A 层 30 页提质清单 · 2026-12-04", "",
     "筛选口径：A 层（有展示且排名 ≤20）中 **排名 9–20、正文 <1,500 字/词**，按展示降序取前 30。", "",
     "| # | 页面 | 展示 | 排名 | 字数 | H2/H3 | 有FAQ | 该页可推进的长尾词 | 该补什么 |",
     "|---|---|---|---|---|---|---|---|---|"]
for i, d in enumerate(out, 1):
    L.append("| %d | %s | %d | %.1f | %d | %d/%d | %s | %s | %s |" % (
        i, d["path"], d["impressions"], d["position"], d["words"], d["h2"], d["h3"],
        d["faq"], d["top_queries"], d["todo"]))

L += ["", "## 共性（30 页里）", "",
      "- 缺 FAQPage 结构化数据：%d 页" % sum(1 for d in out if d["faq"] == "否"),
      "- 缺直接回答块（callout）：%d 页" % sum(1 for d in out if d["callout"] == "否"),
      "- 无表格：%d 页" % sum(1 for d in out if d["table"] == "否"),
      "- 正文 <1,000 字：%d 页" % sum(1 for d in out if d["words"] < 1000), "",
      "## 执行顺序建议", "",
      "1. 先做「排名 9–12」的页（只差一步进首页，收益最快）；",
      "2. 每页只动三件事：直接回答块 + 3 条长尾 FAQ（用上表的原词）+ 一张表；",
      "3. 改完必须同步六语种对应页，否则 hreflang 不一致；",
      "4. 一次提交 3–5 页，观察 7 天再下一批。"]
open(os.path.join(ROOT, "tools", "reports", "a_tier_todo_20261204.md"), "w", encoding="utf-8").write("\n".join(L))

print("\n%-52s %5s %5s %5s %s" % ("page", "展示", "排", "字", "todo"))
for d in out[:15]:
    print("%-52s %5d %5.1f %5d %s" % (d["path"][:52], d["impressions"], d["position"], d["words"], d["todo"][:48]))
print("\nMD/CSV ->", csv_out)
