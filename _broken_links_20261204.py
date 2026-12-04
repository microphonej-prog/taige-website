# -*- coding: utf-8 -*-
"""扫描站内本地死链（href/src 指向不存在的文件），对应 GSC 的 404 项。"""
import os
import re
from collections import Counter, defaultdict
from urllib.parse import unquote, urlparse

ROOT = r"C:\Users\micro\taige-website"
SKIP_DIRS = {".git", "node_modules", "__pycache__", "tools"}
ATTR = re.compile(r'(?:href|src)="([^"#?]+)', re.I)

broken = defaultdict(set)      # 目标 -> 引用它的页面集合
checked = 0

for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
    for fn in filenames:
        if not fn.endswith(".html"):
            continue
        checked += 1
        path = os.path.join(dirpath, fn)
        try:
            html = open(path, encoding="utf-8", errors="ignore").read()
        except OSError:
            continue
        for raw in ATTR.findall(html):
            t = unquote(raw.strip())
            if not t or t.startswith(("http://", "https://", "mailto:", "tel:", "data:", "javascript:", "//")):
                continue
            target = os.path.normpath(os.path.join(dirpath, t))
            if target.startswith(ROOT) and not os.path.exists(target):
                rel = os.path.relpath(target, ROOT).replace("\\", "/")
                broken[rel].add(os.path.relpath(path, ROOT).replace("\\", "/"))

print("扫描 HTML 文件：", checked)
print("死链目标数：", len(broken))
tot = sum(len(v) for v in broken.values())
print("死链引用总数：", tot)

# 按目标聚合，只打印被引用 >=2 次的（多为导航/模板性问题）
rows = sorted(broken.items(), key=lambda kv: -len(kv[1]))
print("\n被多处引用的死链（Top 25）：")
for tgt, srcs in rows[:25]:
    print("  %-70s %2d 处引用  例: %s" % (tgt, len(srcs), sorted(srcs)[0]))

ext = Counter(os.path.splitext(t)[1].lower() for t in broken)
print("\n按类型：", dict(ext))
