# -*- coding: utf-8 -*-
"""2026-12-06 方案第2章执行：英文首页 title/description 按方案重写 + x-default 统一下沉到 /en/
幂等：每处替换先断言出现 1 次，已改过则跳过。
"""
import pathlib, sys

R = pathlib.Path(r"C:\Users\micro\taige-website")

NEW_TITLE = "Custom Hang Tags, Labels & Packaging Manufacturer | TAGE"
NEW_DESC = ("Custom hang tags, woven labels, care labels and apparel packaging from Dongguan, China. "
            "OEM/ODM service, custom sampling and global shipping.")

changes = []

def rep(path, old, new, label, count=1):
    p = R / path
    s = p.read_text(encoding="utf-8")
    if new in s:
        print(f"SKIP  {label}（已是新值）"); return
    n = s.count(old)
    if n != count:
        print(f"FAIL  {label}: 期望 {count} 次，实际 {n} 次"); sys.exit(1)
    p.write_text(s.replace(old, new), encoding="utf-8")
    changes.append((path, label))
    print(f"OK    {label}  ({n} 处)")

# 1) 英文首页 title + description
rep("en/index.html",
    '<title>Dongguan Tage Packaging Products Co., Ltd. - Hang Tags, Woven Labels, Care Labels &amp; Packaging Bags</title>',
    f"<title>{NEW_TITLE}</title>", "en/index.html title")

rep("en/index.html",
    '<meta name="description" content="Garment trims manufacturer &amp; supply partner — custom hang tags, woven labels, care labels, poly bags, eco paper bags. OEM support, worldwide delivery.">',
    f'<meta name="description" content="{NEW_DESC}">', "en/index.html description")

# 2) 根页 data-en 保持与英文首页一致
rep("index.html",
    'data-en="Dongguan Tage Packaging Products Co., Ltd. - Hang Tags, Woven Labels, Care Labels & Packaging Bags"',
    f'data-en="{NEW_TITLE}"', "index.html data-en title")
rep("index.html",
    'data-en="Garment trims manufacturer &amp; supply partner — custom hang tags, woven labels, care labels, poly bags, eco paper bags. OEM support, worldwide delivery."',
    f'data-en="{NEW_DESC}"', "index.html data-en description")

# 3) x-default 统一指向英文（方案第十章多语言配置原则）
for f in ["index.html", "en/index.html", "ja/index.html", "ko/index.html", "fr/index.html", "es/index.html"]:
    rep(f, '<link rel="alternate" hreflang="x-default" href="https://taigetag.com/">',
        '<link rel="alternate" hreflang="x-default" href="https://taigetag.com/en/">', f"{f} x-default")

print(f"\n共 {len(changes)} 处改动")
print("title 字符数:", len(NEW_TITLE), "| description 字符数:", len(NEW_DESC))
