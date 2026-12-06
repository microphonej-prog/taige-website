# -*- coding: utf-8 -*-
import os, re, subprocess
os.chdir(r"C:\Users\micro\taige-website")
out = subprocess.run(['git', 'log', '--since=7 days ago', '--diff-filter=A', '--name-only', '--format=', '--', 'blog/*.html'],
                     capture_output=True, text=True, encoding='utf-8').stdout
files = sorted({l.strip() for l in out.splitlines() if l.strip().endswith('.html') and 'index' not in os.path.basename(l)})
sm = open('sitemap.xml', encoding='utf-8').read()
print(f"{'file':60} {'zh_noindex':10} {'en_noindex':10} {'zh_sm':6} {'en_sm':6}")
tot = {'zh': 0, 'en': 0}
for f in files:
    base = os.path.basename(f)
    row = [base[:58]]
    for path, key in [(f, 'zh'), ('en/' + f, 'en')]:
        if os.path.exists(path):
            s = open(path, encoding='utf-8', errors='replace').read()
            ni = 'noindex' in s
            urls = 'https://taigetag.com/' + ('en/blog/' + base if key == 'en' else 'blog/' + base)
            in_sm = urls in sm
        else:
            ni, in_sm = 'MISSING', False
        row += [str(ni), str(in_sm)]
        if ni is True:
            tot[key] += 1
    print(f"{row[0]:60} {row[1]:10} {row[2]:10} {row[3]:6} {row[4]:6}")
print('noindex counts:', tot, 'total posts:', len(files))
