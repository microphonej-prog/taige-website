# -*- coding: utf-8 -*-
"""把代码生成的 logo（.brand-mark 字母 T）与内联 data-URI favicon 换成 TAGE 真 logo 资源"""
import pathlib, re, sys

ROOT = pathlib.Path(r"C:\Users\micro\taige-website")
APPLY = "--apply" in sys.argv
SKIP_DIRS = {"tools", "node_modules", ".git", "images", "css", "js"}

OLD_MARK = '<span class="brand-mark">T</span>'
FAV_RE = re.compile(r'<link rel="icon" href="data:image/svg\+xml,[^"]*">')

files = [p for p in ROOT.rglob("*.html") if not (set(p.relative_to(ROOT).parts) & SKIP_DIRS)]
n_mark = n_fav = n_css = 0
changed = []

for p in files:
    s = p.read_text(encoding="utf-8", errors="surrogateescape")
    depth = len(p.relative_to(ROOT).parts) - 1
    P = "../" * depth
    new_mark = (f'<img class="brand-mark" src="{P}images/logo-mark.svg" alt="TAGE" '
                f'width="42" height="42" decoding="async">')
    fav_links = (f'<link rel="icon" type="image/svg+xml" href="{P}favicon.svg">\n'
                 f'<link rel="icon" type="image/png" sizes="32x32" href="{P}images/favicon-32.png">\n'
                 f'<link rel="apple-touch-icon" sizes="180x180" href="{P}images/apple-touch-icon.png">')
    o = s
    s, c1 = s.replace(OLD_MARK, new_mark), s.count(OLD_MARK)
    s, c2 = FAV_RE.subn(fav_links, s)
    s, c3 = s.replace("css/style.css?v=13", "css/style.css?v=14"), s.count("css/style.css?v=13")
    n_mark += c1; n_fav += c2; n_css += c3
    if s != o:
        changed.append(p)
        if APPLY:
            p.write_text(s, encoding="utf-8", errors="surrogateescape")

print(f"{'已改' if APPLY else '将改'} 文件 {len(changed)} / 扫描 {len(files)}")
print(f"  品牌标 {n_mark} 处、favicon {n_fav} 处、CSS 版本 {n_css} 处")
miss = [str(p.relative_to(ROOT)) for p in files[:0]]
if n_mark != len(files):
    print(f"  ! 有 {len(files) - n_mark} 个页面没有匹配到 brand-mark")
