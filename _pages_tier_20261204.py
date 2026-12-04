# -*- coding: utf-8 -*-
"""taigetag.com 页面价值分层：
  A 留+提质 : 有展示且排名 <=20
  B 改标题   : 展示 >=50 但 0 点击（排前页却没点击）
  C 加深     : 有展示但排名 >20（攒权重）
  D 无展示   : sitemap 里有、90 天 0 展示（合并 / noindex 候选）
产出：tools/reports/pages_tier_<today>.csv + 控制台摘要
"""
import csv
import datetime
import json
import os
import re
import sys
from collections import Counter, defaultdict
from urllib.parse import unquote, urlparse

sys.path.insert(0, r"C:\Users\micro\taige-website\tools")
import gsc  # noqa: E402

ROOT = r"C:\Users\micro\taige-website"
SITE = "https://taigetag.com"
TODAY = datetime.date.today()
DAYS = 90

# ---------- 1) GSC 90 天按页面 ----------
svc = gsc.service()
end = TODAY - datetime.timedelta(days=2)
start = end - datetime.timedelta(days=DAYS - 1)
body = {"startDate": start.isoformat(), "endDate": end.isoformat(),
        "dimensions": ["page"], "rowLimit": 25000}
rows = gsc._exec(svc.searchanalytics().query(siteUrl="sc-domain:taigetag.com", body=body)).get("rows", [])
perf = {}
for r in rows:
    perf[r["keys"][0]] = (r["clicks"], r["impressions"], r["ctr"], r["position"])
print("GSC %s~%s 有展示的页面：%d" % (start, end, len(perf)))

# ---------- 2) sitemap 全量 URL ----------
sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
urls = re.findall(r"<loc>(.*?)</loc>", sm)
urls = [u for u in urls if u.endswith(".html") or u.endswith("/")]
print("sitemap URL 数：", len(urls))

# ---------- 3) 本地页面：字数 + 入链数 ----------
def local_path(u):
    p = urlparse(u).path
    if p.endswith("/"):
        p = p + "index.html"
    return os.path.normpath(os.path.join(ROOT, unquote(p.lstrip("/"))))

TEXT = re.compile(r"<script.*?</script>|<style.*?</style>", re.S)
TAG = re.compile(r"<[^>]+>")
CJK = re.compile(r"[\u3400-\u9fff\u3040-\u30ff\uac00-\ud7a3]")   # 中日韩：汉字/假名/谚文
WORD = re.compile(r"[A-Za-z][A-Za-z'-]+")
HREF = re.compile(r'href="([^"#?]+)', re.I)

body_text_len = {}
inlinks = Counter()
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in {".git", "node_modules", "__pycache__", "tools"}]
    for fn in filenames:
        if not fn.endswith(".html"):
            continue
        path = os.path.join(dirpath, fn)
        html = open(path, encoding="utf-8", errors="ignore").read()
        txt = TAG.sub(" ", TEXT.sub(" ", html))
        n_cjk = len(CJK.findall(txt))
        n_word = len(WORD.findall(txt))
        body_text_len[os.path.normpath(path)] = n_cjk + n_word
        for raw in HREF.findall(html):
            t = unquote(raw.strip())
            if t.startswith(("http://", "https://", "mailto:", "tel:", "data:", "javascript:", "//")):
                continue
            tgt = os.path.normpath(os.path.join(dirpath, t))
            inlinks[tgt] += 1

# ---------- 4) 分层 ----------
out = []
for u in urls:
    lp = local_path(u)
    clicks, imps, ctr, pos = perf.get(u, (0, 0, 0.0, 0.0))
    wc = body_text_len.get(lp, 0)
    il = inlinks.get(lp, 0)
    if imps == 0:
        tier = "D 无展示"
    elif imps >= 50 and clicks == 0 and pos <= 20:
        tier = "B 改标题"
    elif pos <= 20:
        tier = "A 留+提质"
    else:
        tier = "C 加深"
    out.append(dict(url=u, path=urlparse(u).path or "/", tier=tier, clicks=round(clicks),
                    impressions=round(imps), ctr=round(ctr * 100, 2), position=round(pos, 1),
                    words=wc, inlinks=il))

REP = os.path.join(ROOT, "tools", "reports")
os.makedirs(REP, exist_ok=True)
csv_path = os.path.join(REP, "pages_tier_%s.csv" % TODAY.strftime("%Y%m%d"))
with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
    w.writeheader()
    w.writerows(sorted(out, key=lambda d: -d["impressions"]))
print("CSV ->", csv_path)

cnt = Counter(d["tier"] for d in out)
print("\n=== 分层结果（共 %d 个 sitemap 页面）===" % len(out))
for k in sorted(cnt):
    sub = [d for d in out if d["tier"] == k]
    print("%-10s %5d 页  展示合计 %7d  点击合计 %5d  平均字数 %5d  平均入链 %.1f" % (
        k, cnt[k], sum(d["impressions"] for d in sub), sum(d["clicks"] for d in sub),
        sum(d["words"] for d in sub) / max(1, len(sub)), sum(d["inlinks"] for d in sub) / max(1, len(sub))))

def show(title, items, n=12):
    print("\n--- %s ---" % title)
    for d in items[:n]:
        print("%-56s 展示%5d 点击%3d 排%5.1f 字数%5d 入链%3d" % (
            d["path"][:56], d["impressions"], d["clicks"], d["position"], d["words"], d["inlinks"]))

A = sorted([d for d in out if d["tier"] == "A 留+提质"], key=lambda d: -d["impressions"])
B = sorted([d for d in out if d["tier"] == "B 改标题"], key=lambda d: -d["impressions"])
C = sorted([d for d in out if d["tier"] == "C 加深"], key=lambda d: -d["impressions"])
D = [d for d in out if d["tier"] == "D 无展示"]

show("B 改标题：高展示 0 点击，排名在前 20", B)
show("A 留+提质：有展示且排名前 20（按展示）", A)
show("C 加深：有展示但排名 >20", C)
D.sort(key=lambda d: (d["words"], d["inlinks"]))
show("D 无展示：字数最少、无入链（合并/noindex 首选）", D, 15)

print("\nD 层字数分布：<=300 字 %d 页 / <=600 字 %d 页 / >600 字 %d 页" % (
    sum(1 for d in D if d["words"] <= 300),
    sum(1 for d in D if 300 < d["words"] <= 600),
    sum(1 for d in D if d["words"] > 600)))
print("D 层语言分布：", dict(Counter(d["path"].split("/")[1] if d["path"].startswith("/" + d["path"].split("/")[1] + "/") and d["path"].split("/")[1] in
                                  ("en", "fr", "es", "ja", "ko", "de", "pt") else "zh" for d in D)))
