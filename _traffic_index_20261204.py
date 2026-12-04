# -*- coding: utf-8 -*-
"""11-27 断崖诊断：抽样页面索引状态。"""
import sys
sys.path.insert(0, r"C:\Users\micro\taige-website\tools")
import gsc

svc = gsc.service()
SITE = "sc-domain:taigetag.com"

PAGES = [
    "/",
    "/en/",
    "/ja/",
    "/blog/poly-bag-thickness-guide.html",
    "/ja/blog/clothing-label-compliance-south-korea.html",
    "/en/blog/small-batch-fast-reorder-trims.html",
    "/videos.html",
]

for p in PAGES:
    url = "https://taigetag.com" + p
    try:
        r = gsc._exec(svc.urlInspection().index().inspect(
            body={"inspectionUrl": url, "siteUrl": SITE}))["inspectionResult"]
        idx = r.get("indexStatusResult", {})
        print("%-52s %-26s 抓取:%s 规范:%s" % (
            p, idx.get("coverageState", "?"),
            (idx.get("lastCrawlTime") or "-")[:10],
            (idx.get("googleCanonical") or "-").replace("https://taigetag.com", "")))
    except Exception as e:
        print(p, "ERR", e)
