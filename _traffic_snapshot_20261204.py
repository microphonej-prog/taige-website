# -*- coding: utf-8 -*-
"""辅料站 taigetag.com 近期 GSC 数据速览：总量、环比、日趋势、国家、设备、新页收录。"""
import sys, datetime
sys.path.insert(0, r"C:\Users\micro\taige-website\tools")
import gsc  # noqa: E402

svc = gsc.service()
SITE = "sc-domain:taigetag.com"
end = datetime.date.today() - datetime.timedelta(days=2)


def q(start, stop, dims, limit=1000):
    body = {"startDate": start.isoformat(), "endDate": stop.isoformat(),
            "dimensions": dims, "rowLimit": limit}
    return gsc._exec(svc.searchanalytics().query(siteUrl=SITE, body=body)).get("rows", [])


def span(days, offset=0):
    e = end - datetime.timedelta(days=offset)
    s = e - datetime.timedelta(days=days - 1)
    return s, e


print("今天:", datetime.date.today(), "| 数据截至:", end)

for label, off in (("近28天", 0), ("前28天", 28)):
    s, e = span(28, off)
    tot = q(s, e, [])
    r = tot[0] if tot else {}
    print("%s %s~%s: 点击=%d 展示=%.0f CTR=%.2f%% 均排=%.1f" % (
        label, s, e, round(r.get("clicks", 0)), r.get("impressions", 0), r.get("ctr", 0) * 100, r.get("position", 0)))

print("\n--- 近14天日趋势 ---")
s, e = span(14)
print("%-12s %6s %8s %6s" % ("date", "点击", "展示", "均排"))
for row in sorted(q(s, e, ["date"]), key=lambda x: x["keys"][0]):
    print("%-12s %6d %8.0f %6.1f" % (row["keys"][0], round(row["clicks"]), row["impressions"], row["position"]))

print("\n--- 近28天 国家/地区 Top8 ---")
s, e = span(28)
for row in sorted(q(s, e, ["country"]), key=lambda x: -x["impressions"])[:8]:
    print("%4s  点击 %4d  展示 %6.0f  CTR %5.2f%%" % (row["keys"][0], round(row["clicks"]), row["impressions"], row["ctr"] * 100))

print("\n--- 近28天 设备 ---")
for row in sorted(q(s, e, ["device"]), key=lambda x: -x["impressions"]):
    print("%-10s 点击 %4d  展示 %6.0f" % (row["keys"][0], round(row["clicks"]), row["impressions"]))

print("\n--- 近28天 页面 Top15（按展示）---")
for row in sorted(q(s, e, ["page"]), key=lambda x: -x["impressions"])[:15]:
    p = row["keys"][0].replace("https://taigetag.com", "")
    print("%-58s 点击 %3d 展示 %5.0f CTR %5.2f%% 排 %.1f" % (p, round(row["clicks"]), row["impressions"], row["ctr"] * 100, row["position"]))

print("\n--- 新页索引状态 ---")
for path in ["/videos.html", "/en/videos.html"]:
    req = {"inspectionUrl": "https://taigetag.com" + path, "siteUrl": SITE}
    try:
        r = gsc._exec(svc.urlInspection().index().inspect(body=req))["inspectionResult"]["indexStatusResult"]
        print(path, "|", r.get("coverageState"), "| 最后抓取:", r.get("lastCrawlTime", "—"), "| verdict:", r.get("verdict"))
    except Exception as ex:
        print(path, "查询失败:", ex)
