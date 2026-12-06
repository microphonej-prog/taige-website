# -*- coding: utf-8 -*-
import glob, os, re
os.chdir(r"C:\Users\micro\taige-website")
for l in ['en', 'ja', 'ko', 'fr', 'es']:
    bad = []
    for f in glob.glob(l + '/blog/*.html'):
        if 'noindex' in open(f, encoding='utf-8', errors='replace').read():
            bad.append(os.path.basename(f))
    print(l, len(bad), bad[:40])
print('--- category pages ---')
for p in ['en/hang-tags.html', 'en/woven-labels.html', 'en/care-labels.html', 'en/packaging-bags.html', 'en/paper-bags.html', 'en/brochures.html']:
    print(p, os.path.exists(p), os.path.getsize(p) if os.path.exists(p) else '-')
print('--- root category variants ---')
print([os.path.basename(x) for x in glob.glob('en/*labels*.html') + glob.glob('en/*tags*.html') + glob.glob('en/*bag*.html') + glob.glob('en/*brochur*.html')])
