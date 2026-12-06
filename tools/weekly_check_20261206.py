# -*- coding: utf-8 -*-
import glob, os, re, io

os.chdir(r"C:\Users\micro\taige-website")

# 1) 各语种 已发布/总页数
print("== LANG COVERAGE ==")
for l in ['en', 'ja', 'ko', 'fr', 'es']:
    fs = glob.glob(l + '/*.html') + glob.glob(l + '/blog/*.html')
    fs = [f for f in fs if os.path.basename(f) != 'index.html' or True]
    ok = [f for f in fs if 'noindex' not in open(f, encoding='utf-8', errors='replace').read()]
    blog_noindex = len([f for f in glob.glob(l + '/blog/*.html') if 'noindex' in open(f, encoding='utf-8', errors='replace').read()])
    print(f"{l}: published={len(ok)} total={len(fs)} blog_noindex={blog_noindex}")

# 2) 全站死链扫描
print("== DEAD LINKS ==")
missing = {}
count_files = 0
dirs = ['.'] + ['blog', 'en', 'en/blog', 'ja', 'ja/blog', 'ko', 'ko/blog', 'fr', 'fr/blog', 'es', 'es/blog']
for d in dirs:
    for page in glob.glob(os.path.join(d, '*.html')):
        count_files += 1
        try:
            s = open(page, encoding='utf-8', errors='replace').read()
        except Exception:
            continue
        for h in re.findall(r'href="([^"]+)"', s):
            if h.startswith(('http', 'mailto:', 'tel:', '#', 'javascript:', 'data:')):
                continue
            t = h.split('?')[0].split('#')[0]
            if not t:
                continue
            if t.startswith('/'):
                p = os.path.normpath(os.path.join('.', t.lstrip('/')))
            else:
                p = os.path.normpath(os.path.join(os.path.dirname(page), t))
            if not os.path.exists(p):
                missing[(h, p)] = missing.get((h, p), 0) + 1
print(f"scanned_files={count_files}")
print(f"dead_link_kinds={len(missing)}")
for k, v in sorted(missing.items(), key=lambda x: -x[1])[:25]:
    print(v, k)
