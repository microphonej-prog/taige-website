# -*- coding: utf-8 -*-
import re, subprocess, os
os.chdir(r"C:\Users\micro\taige-website")
out = subprocess.run(['git', 'log', '--since=7 days ago', '--diff-filter=A', '--name-only', '--format=', '--', 'blog/*.html'],
                     capture_output=True, text=True, encoding='utf-8').stdout
files = sorted({l.strip() for l in out.splitlines() if l.strip().endswith('.html') and 'index' not in os.path.basename(l)})
for f in files:
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<title[^>]*data-en="([^"]*)"', s)
    zh = re.search(r'<title[^>]*data-zh="([^"]*)"', s)
    print(f"{f}\t{(zh.group(1) if zh else '')}\t{(m.group(1) if m else '')}")
print("TOTAL", len(files))
