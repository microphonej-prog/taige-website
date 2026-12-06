#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lighthouse 移动端/桌面端审计（SEO 用 Core Web Vitals）

用法：
    python tools/lighthouse_audit.py                       # 默认审首页（移动+桌面）
    python tools/lighthouse_audit.py --paths / /fabrics/ /fabrics-for/leggings/
    python tools/lighthouse_audit.py --urls https://tagefabric.com/ --desktop-only

产物：tools/lighthouse/<时间戳>/<slug>-<form>.json（含完整报告），终端打印分数表。
依赖：lighthouse 13.x（已在 F:\\hermes\\node 全局装）+ 本机 Chrome。
"""
import argparse, json, os, pathlib, re, subprocess, sys, time

NODE = r"F:\hermes\node\node.exe"
LH = r"F:\hermes\node\node_modules\lighthouse\cli\index.js"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
BASE = "https://taigetag.com"
OUTROOT = pathlib.Path(__file__).resolve().parent / "lighthouse"

# 阈值：SEO/性能低于这个数就标红，方便一眼看出退化
WARN = {"performance": 0.80, "accessibility": 0.90, "best-practices": 0.90, "seo": 0.95}


def slug(path):
    s = re.sub(r"[^a-z0-9]+", "-", path.lower()).strip("-")
    return s or "home"


def run(url, form):
    d = OUTROOT / time.strftime("%Y%m%d-%H%M%S")
    d.mkdir(parents=True, exist_ok=True)
    out = d / f"{slug(url.replace(BASE, ''))}-{form}.json"
    cmd = [NODE, LH, url,
           "--output=json", f"--output-path={out}",
           "--only-categories=performance,accessibility,best-practices,seo",
           "--chrome-flags=--headless=new --no-sandbox --disable-gpu",
           "--quiet"]
    if form == "desktop":
        cmd.append("--preset=desktop")
    env = dict(os.environ, CHROME_PATH=CHROME)
    r = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=300)
    if not out.exists():
        print(f"  ✗ {url} [{form}] 失败: {r.stderr.strip()[:200]}")
        return None
    rep = json.loads(out.read_text(encoding="utf-8"))
    cats = {k: round(v.get("score") or 0, 3) for k, v in rep.get("categories", {}).items()}
    a = rep.get("audits", {})
    metrics = {
        "LCP": (a.get("largest-contentful-paint") or {}).get("displayValue"),
        "CLS": (a.get("cumulative-layout-shift") or {}).get("displayValue"),
        "TBT": (a.get("total-blocking-time") or {}).get("displayValue"),
        "FCP": (a.get("first-contentful-paint") or {}).get("displayValue"),
    }
    return {"url": url, "form": form, "scores": cats, "metrics": metrics, "file": str(out)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--paths", nargs="*", default=["/"])
    ap.add_argument("--urls", nargs="*", default=None)
    ap.add_argument("--desktop-only", action="store_true")
    ap.add_argument("--mobile-only", action="store_true")
    args = ap.parse_args()
    targets = args.urls or [BASE + p for p in args.paths]
    forms = ["desktop"] if args.desktop_only else (["mobile"] if args.mobile_only else ["mobile", "desktop"])

    rows = []
    for u in targets:
        for form in forms:
            print(f"→ {u} [{form}] ...", flush=True)
            res = run(u, form)
            if res:
                rows.append(res)

    print("\n页面 | 形态 | 性能 | 无障碍 | 最佳实践 | SEO | LCP | CLS | TBT")
    print("--- | --- | --- | --- | --- | --- | --- | --- | ---")
    for r in rows:
        s = r["scores"]
        flags = []
        for k, th in WARN.items():
            if s.get(k) is not None and s[k] < th:
                flags.append(k)
        star = " ⚠" if flags else ""
        print(f"{r['url'].replace(BASE, '') or '/'} | {r['form']} | "
              f"{s.get('performance')} | {s.get('accessibility')} | {s.get('best-practices')} | {s.get('seo')} | "
              f"{r['metrics']['LCP']} | {r['metrics']['CLS']} | {r['metrics']['TBT']}{star}")
    if rows:
        print(f"\n报告目录：{pathlib.Path(rows[0]['file']).parent}")
    bad = [f"{r['url']} {r['form']}" for r in rows
           if any((r['scores'].get(k) or 1) < th for k, th in WARN.items())]
    if bad:
        print("低于阈值：" + "; ".join(bad))
        sys.exit(2)


if __name__ == "__main__":
    main()
