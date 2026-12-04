# -*- coding: utf-8 -*-
"""诊断 11-27 起的曝光断崖：60 天日趋势、按语种/设备拆分、页面数变化。"""
import sys, datetime
from collections import defaultdict
sys.path.insert(0, r"C:\Users\micro\taige-website\tools")
import gsc

svc = gsc.service()
SITE = "sc-domain:taigetag.com"
end = datetime.date.today() - datetime.timedelta(days=2)
start = end - datetime.timedelta(days=59)


def q(dims, limit=2000):
    body = {"startDate": start.isoformat(), "endDate": end.isoformat(),
            "dimensions": dims, "rowLimit": limit}
    return gsc._exec(svc.searchanalytics().query(siteUrl=SITE, body=body)).get("rows", [])


# 1) 60 天日趋势
daily = {r["keys"][0]: r for r in q(["date"])}
print("== 60 天日趋势（展示 / 点击）==")
for d in sorted(daily):
    r = daily[d]
    bar = "#" * int(r["impressions"] / 25)
    print("%s  %5.0f  %3d  %s" % (d, r["impressions"], round(r["clicks"]), bar))

# 2) 按语种前缀拆分：断崖前后各 5 天
def lang_of(url):
    from urllib.parse import urlparse
    p = urlparse(url).path.lstrip("/")
    for l in ("en", "fr", "es", "ja", "ko", "de", "pt"):
        if p.startswith(l + "/"):
            return l
    return "zh"


before = {}
after = {}
for r in q(["page", "date"]):
    d = r["keys"][1]
    bucket = before if d <= "2026-11-26" else after
    bucket.setdefault(lang_of(r["keys"][0]), [0, 0, 0])  # 展示, 点击, 天数集合
    b = bucket[lang_of(r["keys"][0])]
    b[0] += r["impressions"]
    b[1] += r["clicks"]

print("\n== 语种对比（11-07~11-26 共20天 vs 11-27~12-02 共6天，折算为日均）==")
print("%-6s %12s %12s %8s" % ("语种", "前期日均展示", "后期日均展示", "变化"))
for l in sorted(set(before) | set(after)):
    b = before.get(l, [0, 0, 0])[0] / 20
    a = after.get(l, [0, 0, 0])[0] / 6
    print("%-6s %12.0f %12.0f %7.0f%%" % (l, b, a, (a / b - 1) * 100 if b else 0))

# 3) 有展示的页面数
pages = q(["page"])
print("\n60 天内有展示的页面数：", len(pages))
