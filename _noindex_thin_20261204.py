# -*- coding: utf-8 -*-
"""给薄页加 <meta name="robots" content="noindex,follow">，并从 sitemap 摘除。

用法：
  python _noindex_thin_20261204.py --limit 3        # 只处理前 3 个（样例）
  python _noindex_thin_20261204.py                  # 处理全部
  python _noindex_thin_20261204.py --all-write      # 同上，并重写 sitemap
"""
import argparse
import csv
import os
import re

ROOT = r"C:\Users\micro\taige-website"
PLAN = os.path.join(ROOT, "tools", "reports", "thin_pages_plan_20261204.csv")
SITE = "https://taigetag.com"
META = '<meta name="robots" content="noindex,follow">'
ANCHOR = re.compile(r'(<meta name="viewport"[^>]*>)', re.I)


def local(rel):
    return os.path.join(ROOT, rel.lstrip("/").replace("/", os.sep))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--all-write", action="store_true")
    a = ap.parse_args()

    rows = [r for r in csv.DictReader(open(PLAN, encoding="utf-8-sig"))
            if r["decision"] == "noindex"]
    if a.limit:
        rows = rows[: a.limit]

    done, skipped = [], []
    for r in rows:
        p = local(r["path"])
        if not os.path.exists(p):
            skipped.append((r["path"], "文件不存在"))
            continue
        html = open(p, encoding="utf-8").read()
        if 'name="robots"' in html and "noindex" in html:
            skipped.append((r["path"], "已存在 noindex"))
            continue
        m = ANCHOR.search(html)
        if not m:
            skipped.append((r["path"], "无 viewport 锚点"))
            continue
        new = html[: m.end()] + "\n" + META + html[m.end():]
        open(p, "w", encoding="utf-8", newline="\n").write(new)
        done.append(r["path"])

    print("已加 noindex：%d 个" % len(done))
    for d in done:
        print("  +", d)
    if skipped:
        print("跳过：%d 个" % len(skipped))
        for s, why in skipped[:10]:
            print("  -", s, "|", why)

    if a.all_write:
        sm_path = os.path.join(ROOT, "sitemap.xml")
        sm = open(sm_path, encoding="utf-8").read()
        removed = 0
        for d in done:
            url = SITE + d
            pat = r"\s*<url>\s*<loc>%s</loc>.*?</url>" % re.escape(url)
            sm, n = re.subn(pat, "", sm, flags=re.S)
            removed += n
        open(sm_path, "w", encoding="utf-8", newline="\n").write(sm)
        print("sitemap 摘除条目：%d" % removed)


if __name__ == "__main__":
    main()
