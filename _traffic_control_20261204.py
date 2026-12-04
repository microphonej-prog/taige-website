# -*- coding: utf-8 -*-
"""对照诊断：tagefabric.com 同期是否同样断崖 + taigetag 品牌词表现。"""
import sys, datetime
sys.path.insert(0, r"C:\Users\micro\taige-website\tools")
import gsc

svc = gsc.service(force_oauth=True)
end = datetime.date.today() - datetime.timedelta(days=2)
start = end - datetime.timedelta(days=13)


def daily(site):
    body = {"startDate": start.isoformat(), "endDate": end.isoformat(),
            "dimensions": ["date"], "rowLimit": 100}
    return {r["keys"][0]: r for r in
            gsc._exec(svc.searchanalytics().query(siteUrl=site, body=body)).get("rows", [])}


a = daily("sc-domain:taigetag.com")
b = daily("sc-domain:tagefabric.com")
print("%-12s %18s %18s" % ("date", "taigetag 展示", "tagefabric 展示"))
for d in sorted(set(a) | set(b)):
    print("%-12s %18.0f %18.0f" % (d, a.get(d, {}).get("impressions", 0), b.get(d, {}).get("impressions", 0)))

# 品牌词：按 query 找含 tage 的词
print("\n== taigetag 品牌词（近 28 天 vs 11-27 后）==")
start2 = end - datetime.timedelta(days=27)
body = {"startDate": start2.isoformat(), "endDate": end.isoformat(),
        "dimensions": ["query", "date"], "rowLimit": 5000}
rows = gsc._exec(svc.searchanalytics().query(siteUrl="sc-domain:taigetag.com", body=body)).get("rows", [])
brand = [r for r in rows if "tage" in r["keys"][0].lower() or "泰阁" in r["keys"][0] or "泰閣" in r["keys"][0]]
pre = sum(r["impressions"] for r in brand if r["keys"][1] <= "2026-11-26")
post = sum(r["impressions"] for r in brand if r["keys"][1] > "2026-11-26")
print("品牌词条数 %d | 11-26 前展示 %.0f | 11-27 后展示 %.0f" % (len(brand), pre, post))
for r in sorted(brand, key=lambda x: -x["impressions"])[:6]:
    print("  %-28s %s 展示 %.0f 点击 %d" % (r["keys"][0], r["keys"][1], r["impressions"], round(r["clicks"])))
