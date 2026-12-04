# -*- coding: utf-8 -*-
"""D 层薄页处理映射 v2（修正口径）
- 只处理 /blog/ 文章页（videos/about/contact/products/privacy 等不计）
- 字数阈值按语种：拉丁语系 <900 词；中日韩 <1500 字
- 合并目标只能是有真实展示的页面（避免薄页指向薄页）
- 相似度 >=0.5 才判"合并"，否则按入链数判 noindex / 观察
"""
import csv
import os
import re
from collections import Counter, defaultdict

ROOT = r"C:\Users\micro\taige-website"
CSV_IN = os.path.join(ROOT, "tools", "reports", "pages_tier_20261204.csv")
LANGS = ("en", "fr", "es", "ja", "ko", "de", "pt")
CJK_LANGS = ("zh", "ja", "ko")

rows = list(csv.DictReader(open(CSV_IN, encoding="utf-8-sig")))


def lang_of(path):
    seg = path.strip("/").split("/")
    return seg[0] if seg[0] in LANGS else "zh"


def is_blog(path):
    return "/blog/" in path and path.endswith(".html") and not path.endswith("/blog/index.html")


def tokens(path):
    slug = os.path.basename(path).replace(".html", "")
    parts = [p for p in re.split(r"[-_]", slug.lower()) if p]
    stop = {"guide", "vs", "the", "and", "for", "how", "what", "is", "a", "to", "in", "of", "index"}
    return {p for p in parts if p not in stop and len(p) > 2}


pool = defaultdict(list)
for r in rows:
    if is_blog(r["path"]) and int(r["impressions"]) > 0:
        pool[lang_of(r["path"])].append(r)


def thin_limit(lang):
    return 1500 if lang in CJK_LANGS else 900


thin = [r for r in rows
        if r["tier"] == "D 无展示" and is_blog(r["path"])
        and int(r["words"]) < thin_limit(lang_of(r["path"]))]

out = []
for r in thin:
    lg = lang_of(r["path"])
    tk = tokens(r["path"])
    best, best_score, best_inter = None, 0.0, 0
    for c in pool.get(lg, []):
        if c["path"] == r["path"]:
            continue
        ct = tokens(c["path"])
        if not tk or not ct:
            continue
        inter = len(tk & ct)
        score = inter / len(tk | ct)
        cand = (score, int(c["impressions"]), inter)
        cur = (best_score, int(best["impressions"]) if best else 0, best_inter)
        if inter >= 2 and cand > cur:
            best, best_score, best_inter = c, score, inter

    words, il = int(r["words"]), int(r["inlinks"])
    if best and best_score >= 0.5 and int(best["impressions"]) >= 30:
        decision = "合并进目标页"
    elif il <= 2:
        decision = "noindex"
    else:
        decision = "观察（补内容或加内链）"

    out.append(dict(path=r["path"], lang=lg, words=words,
                    threshold=thin_limit(lg), inlinks=il,
                    target=best["path"] if decision == "合并进目标页" else "",
                    similar=round(best_score, 2) if best else 0,
                    target_impr=int(best["impressions"]) if best else 0,
                    decision=decision))

out.sort(key=lambda d: (d["decision"], d["words"]))
csv_out = os.path.join(ROOT, "tools", "reports", "thin_pages_plan_20261204.csv")
with open(csv_out, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
    w.writeheader()
    w.writerows(out)

cnt = Counter(d["decision"] for d in out)
print("薄页总数:", len(out), dict(cnt))
print("按语种:", dict(Counter(d["lang"] for d in out)))


def show(title, items, n=15):
    print("\n--- %s ---" % title)
    for d in items[:n]:
        tgt = ("→ %s (相似%.2f/展示%d)" % (d["target"], d["similar"], d["target_impr"])) if d["target"] else ""
        print("%-50s %4d/%4d 入链%2d %-16s %s" % (
            d["path"][:50], d["words"], d["threshold"], d["inlinks"], d["decision"], tgt))


show("A. 合并进目标页", [d for d in out if d["decision"] == "合并进目标页"], 20)
show("B. noindex（入链<=2）", [d for d in out if d["decision"] == "noindex"], 20)
show("C. 观察", [d for d in out if d["decision"].startswith("观察")], 10)
print("\nCSV ->", csv_out)
