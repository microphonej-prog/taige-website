#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Google Search Console 数据回流 —— 辅料站 taigetag.com 版

默认资源：sc-domain:taigetag.com（域名属性）。同账号下还能读 tagefabric.com 的数据。

原说明：Google Search Console 数据回流（收录 / 查询词 / sitemap / 单页检查）

凭据二选一：
  A) 服务账号（推荐）：tools/service_account.json —— GSC「设置→用户和权限」把服务账号邮箱加成用户即可
  B) OAuth 桌面应用：tools/client_secret.json + tools/token.json（下面三步；测试状态下 token 7 天过期）

首次配置（方式 B，只做一次）：
  1. Google Cloud 建项目 → 启用 "Google Search Console API"
  2. OAuth 同意屏幕 → 凭据 → 创建"桌面应用" → 下载 JSON → 存为 tools/client_secret.json
  3. python tools/gsc.py --auth      # 浏览器授权，token 存 tools/token.json

常用：
  python tools/gsc.py --queries             # 近 28 天查询词 Top50（含点击/展示/排名）
  python tools/gsc.py --pages               # 近 28 天各页面表现
  python tools/gsc.py --sitemaps            # sitemap 提交与抓取状态
  python tools/gsc.py --inspect /fabrics-for/leggings/   # 单页收录状态
  python tools/gsc.py --queries --days 90 --csv out.csv
"""
import argparse, csv, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
SECRET = HERE / "client_secret.json"
TOKEN = HERE / "token.json"
SERVICE = HERE / "service_account.json"   # 服务账号密钥（有则优先，无 7 天过期问题）
DEFAULT_SITE = "sc-domain:taigetag.com"
SCOPES = ["https://www.googleapis.com/auth/webmasters.readonly"]


def _exec(req, tries=3):
    """网络抖动（本机 Clash TUN 下偶发 SSL EOF）时重试几次再放弃。"""
    import time as _t
    last = None
    for i in range(tries):
        try:
            return req.execute()
        except Exception as e:                      # noqa: BLE001  (SSL/超时/5xx 都重试)
            last = e
            if i < tries - 1:
                _t.sleep(2 + 2 * i)
    raise last


def service(force_oauth=False):
    from googleapiclient.discovery import build

    # 优先用服务账号：不会 7 天过期，也不需要 OAuth 同意屏幕
    if SERVICE.exists() and not force_oauth:
        from google.oauth2 import service_account
        creds = service_account.Credentials.from_service_account_file(str(SERVICE), scopes=SCOPES)
        print(f"凭据：服务账号（{creds.service_account_email}）")
        return build("searchconsole", "v1", credentials=creds, cache_discovery=False)

    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request
    if not TOKEN.exists():
        sys.exit("缺少 tools/token.json 或 tools/service_account.json —— 先跑一次：python tools/gsc.py --auth")
    creds = Credentials.from_authorized_user_file(str(TOKEN), SCOPES)
    if creds.expired and creds.refresh_token:
        creds.refresh(Request())
        TOKEN.write_text(creds.to_json(), encoding="utf-8")
    print("凭据：OAuth 用户（token.json）")
    return build("searchconsole", "v1", credentials=creds, cache_discovery=False)


def do_auth(site):
    from google_auth_oauthlib.flow import InstalledAppFlow
    if not SECRET.exists():
        sys.exit(f"缺少 {SECRET} —— 见本文件顶部三步配置")
    flow = InstalledAppFlow.from_client_secrets_file(str(SECRET), SCOPES)
    creds = flow.run_local_server(port=0, prompt="consent")
    TOKEN.write_text(creds.to_json(), encoding="utf-8")
    print(f"授权完成，token 已写入 {TOKEN}")


def query(svc, site, days, dims, row_limit=50, page_filter=None):
    from datetime import date, timedelta
    end = date.today() - timedelta(days=2)          # GSC 数据有 2 天延迟
    start = end - timedelta(days=days - 1)
    body = {"startDate": start.isoformat(), "endDate": end.isoformat(),
            "dimensions": dims, "rowLimit": row_limit}
    if page_filter:
        url = page_filter if page_filter.startswith("http") else "https://tagefabric.com" + page_filter
        url = url.replace("tagefabric.com", site.split(":")[-1].lstrip("/"))
        body["dimensionFilterGroups"] = [{"filters": [
            {"dimension": "page", "operator": "equals", "expression": url}]}]
    res = _exec(svc.searchanalytics().query(siteUrl=site, body=body))
    return res.get("rows", []), start, end


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default=DEFAULT_SITE)
    ap.add_argument("--oauth", action="store_true",
                    help="强制用 OAuth token.json（服务账号还没被加进该 GSC 资源时用这个）")
    ap.add_argument("--auth", action="store_true")
    ap.add_argument("--queries", action="store_true")
    ap.add_argument("--pages", action="store_true")
    ap.add_argument("--sitemaps", action="store_true")
    ap.add_argument("--sites", action="store_true", help="列出已授权的 GSC 资源（先跑这个确认 site 值）")
    ap.add_argument("--pairs", action="store_true",
                    help="按「页面 + 查询词」两维拉数据（配合 --filter-page 看某页到底被哪些词带流量）")
    ap.add_argument("--filter-page", metavar="PATH", help="只看这一页，如 /ja/blog/xxx.html")
    ap.add_argument("--inspect", metavar="PATH")
    ap.add_argument("--days", type=int, default=28)
    ap.add_argument("--rows", type=int, default=50)
    ap.add_argument("--csv")
    args = ap.parse_args()

    if args.auth:
        do_auth(args.site)
        return
    if not any([args.queries, args.pages, args.pairs, args.sitemaps, args.inspect, args.sites]):
        ap.error("至少给一个动作：--sites / --queries / --pages / --sitemaps / --inspect / --auth")

    svc = service(force_oauth=args.oauth)

    if args.sites:
        res = _exec(svc.sites().list())
        rows = res.get("siteEntry", [])
        if not rows:
            print("该账号下没有已验证的 GSC 资源")
        for r in rows:
            print(f"{r.get('siteUrl')} | 权限 {r.get('permissionLevel')}")
        print("\n下一步：把上面那条 siteUrl 原样传给 --site（域名属性以 sc-domain: 开头）")
        return
    out_rows = []

    if args.queries or args.pages or args.pairs:
        if args.pairs:
            dims, dim = ["page", "query"], "page + query"
        else:
            dims = ["query" if args.queries else "page"]
            dim = dims[0]
        rows, start, end = query(svc, args.site, args.days, dims, args.rows,
                                 page_filter=args.filter_page)
        print(f"{args.site} · {dim} · {start} → {end} · {len(rows)} 行")
        print(f"{dim} | 点击 | 展示 | CTR | 平均排名")
        for r in rows:
            k = " › ".join(r["keys"]) if len(r["keys"]) > 1 else r["keys"][0]
            out_rows.append([k, r.get("clicks", 0), r.get("impressions", 0),
                             round(r.get("ctr", 0) * 100, 2), round(r.get("position", 0), 1)])
            print(f"{k} | {r.get('clicks',0)} | {r.get('impressions',0)} | "
                  f"{round(r.get('ctr',0)*100,2)}% | {round(r.get('position',0),1)}")

    if args.sitemaps:
        res = _exec(svc.sitemaps().list(siteUrl=args.site))
        sm = res.get("sitemap", [])
        if not sm:
            print("没有已提交的 sitemap")
        for s in sm:
            print(f"{s.get('path')} | 类型 {s.get('type')} | 最后提交 {s.get('lastSubmitted')} | "
                  f"错误 {s.get('errors','0')} | 警告 {s.get('warnings','0')}")

    if args.inspect:
        url = args.inspect if args.inspect.startswith("http") else "https://taigetag.com" + args.inspect
        body = {"inspectionUrl": url, "siteUrl": args.site, "languageCode": "en-US"}
        r = _exec(svc.urlInspection().index().inspect(body=body))
        idx = (r.get("inspectionResult") or {}).get("indexStatusResult") or {}
        print(f"URL: {url}")
        for k in ("verdict", "coverageState", "robotsTxtState", "indexingState",
                  "lastCrawlTime", "pageFetchState", "googleCanonical", "userCanonical"):
            if k in idx:
                print(f"  {k}: {idx[k]}")

    if args.csv and out_rows:
        with open(args.csv, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["key", "clicks", "impressions", "ctr_pct", "avg_position"])
            w.writerows(out_rows)
        print(f"CSV → {args.csv}")


if __name__ == "__main__":
    main()
