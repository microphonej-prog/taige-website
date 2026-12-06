#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""辅料站 taigetag.com 最近 N 天流量快照（按日 + 环比 + 页面/词/国家/设备）

用法：
    python tools/gsc_week.py                 # 默认近 7 天 + 上周对比
    python tools/gsc_week.py --days 28
    python tools/gsc_week.py --site sc-domain:tagefabric.com

注意：GSC 数据有 2 天延迟，最后 1–2 天常常只回补了一部分，
所以同时打印「完整日」的同周期对比，别看未回补的那几天做结论。
"""
import argparse
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gsc import service, _exec  # noqa: E402

from datetime import date, timedelta  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default="sc-domain:taigetag.com")
    ap.add_argument("--days", type=int, default=7)
    args = ap.parse_args()
    svc = service()

    def q(s, e, dims, rows=1000):
        body = {"startDate": s.isoformat(), "endDate": e.isoformat(),
                "dimensions": dims, "rowLimit": rows}
        return _exec(svc.searchanalytics().query(siteUrl=args.site, body=body)).get("rows", [])

    end = date.today() - timedelta(days=2)          # GSC 2 天延迟
    start = end - timedelta(days=args.days - 1)
    p_end, p_start = start - timedelta(days=1), start - timedelta(days=args.days)

    def total(s, e):
        r = q(s, e, [])
        return r[0] if r else {}

    a, b = total(start, end), total(p_start, p_end)

    def fmt(d):
        return (f"点击 {int(d.get('clicks', 0))} | 展示 {int(d.get('impressions', 0))} | "
                f"CTR {round(d.get('ctr', 0) * 100, 2)}% | 排名 {round(d.get('position', 0), 1)}")

    print(f"{args.site}\n本期 {start} → {end}\n上周 {p_start} → {p_end}")
    print("\n[合计] 本周 " + fmt(a))
    print("[合计] 上周 " + fmt(b))
    if b.get("clicks"):
        print(f"[环比] 点击 {round((a.get('clicks', 0) - b['clicks']) / b['clicks'] * 100, 1)}% | "
              f"展示 {round((a.get('impressions', 0) - b['impressions']) / b['impressions'] * 100, 1)}%")

    daily = {r["keys"][0]: r for r in q(start, end, ["date"])}
    prev = {r["keys"][0]: r for r in q(p_start, p_end, ["date"])}
    print("\n[按日] 日期 | 点击 | 上周同星期 | 展示 | 上周展示")
    for d in sorted(daily):
        p = (date.fromisoformat(d) - timedelta(days=7)).isoformat()
        pr = prev.get(p, {})
        print(f"{d} | {int(daily[d].get('clicks', 0)):>4} | {int(pr.get('clicks', 0)):>6} | "
              f"{int(daily[d].get('impressions', 0)):>5} | {int(pr.get('impressions', 0)):>5}")

    for dim, label, n in [("page", "页面", 12), ("query", "查询词", 12),
                         ("country", "国家", 8), ("device", "设备", 4)]:
        rows = q(start, end, [dim])
        rows.sort(key=lambda r: (-r.get("clicks", 0), -r.get("impressions", 0)))
        print(f"\n[本期 {label} Top{n}]")
        for r in rows[:n]:
            print(f"{r['keys'][0][:88]} | 点击 {int(r.get('clicks', 0))} | "
                  f"展示 {int(r.get('impressions', 0))} | CTR {round(r.get('ctr', 0) * 100, 2)}% | "
                  f"排名 {round(r.get('position', 0), 1)}")


if __name__ == "__main__":
    main()
