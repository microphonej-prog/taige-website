# -*- coding: utf-8 -*-
"""最近 10 天流量复盘：日趋势 / 页面 / 国家 / 设备 / 索引状态"""
import datetime
import sys
from collections import defaultdict

sys.path.insert(0, r"C:\Users\micro\taige-website\tools")
import gsc

SITE = "sc-domain:taigetag.com"
svc = gsc.service()
today = datetime.date.today()
end = today - datetime.timedelta(days=1)
print("今天:", today, "| 数据截止:", end)


def q(dims, days, extra=None, limit=200):
    body = {"startDate": (end - datetime.timedelta(days=days - 1)).isoformat(),
            "endDate": end.isoformat(), "dimensions": dims, "rowLimit": limit}
    if extra:
        body.update(extra)
    return gsc._exec(svc.searchanalytics().query(siteUrl=SITE, body=body)).get("rows", [])


# 1) 14 天日趋势
print("\n=== 14 天日趋势 ===")
rows = q(["date"], 14, limit=30)
rows.sort(key=lambda r: r["keys"][0])
for r in rows:
    print("  %s  点击%3d  展示%6d  CTR %5.2f%%  均排 %5.1f" % (
        r["keys"][0], round(r["clicks"]), r["impressions"],
        r["ctr"] * 100, r["position"]))

# 2) 近 7 天 vs 前 7 天
def tot(days_back_from, n):
    e = end - datetime.timedelta(days=days_back_from)
    s = e - datetime.timedelta(days=n - 1)
    body = {"startDate": s.isoformat(), "endDate": e.isoformat(),
            "dimensions": ["date"], "rowLimit": 50}
    rs = gsc._exec(svc.searchanalytics().query(siteUrl=SITE, body=body)).get("rows", [])
    return sum(r["clicks"] for r in rs), sum(r["impressions"] for r in rs), s, e


c1, i1, s1, e1 = tot(0, 7)
c0, i0, s0, e0 = tot(7, 7)
print("\n=== 近 7 天 vs 前 7 天 ===")
print("  %s~%s: 点击 %d 展示 %d" % (s1, e1, c1, i1))
print("  %s~%s: 点击 %d 展示 %d" % (s0, e0, c0, i0))

# 3) 近 7 天仍有点击的页面
print("\n=== 近 7 天 Top 页面（有点击的）===")
for r in q(["page"], 7, limit=50):
    if r["clicks"] > 0:
        print("  %-64s 点击%2d 展示%4d 排%5.1f" % (
            r["keys"][0].replace("https://taigetag.com", ""), round(r["clicks"]),
            r["impressions"], r["position"]))

# 4) 近 7 天国家
print("\n=== 近 7 天国家 ===")
for r in q(["country"], 7, limit=20):
    print("  %-4s 点击%2d 展示%4d" % (r["keys"][0], round(r["clicks"]), r["impressions"]))

# 5) 近 7 天设备
print("\n=== 近 7 天设备 ===")
for r in q(["device"], 7, limit=10):
    print("  %-8s 点击%2d 展示%4d" % (r["keys"][0], round(r["clicks"]), r["impressions"]))

# 6) 近 7 天有展示但 0 点击的页面数
p7 = q(["page"], 7, limit=5000)
z = [r for r in p7 if r["clicks"] == 0]
print("\n近 7 天有展示页面: %d，其中 0 点击: %d" % (len(p7), len(z)))
