# -*- coding: utf-8 -*-
import os, re
os.chdir(r"C:\Users\micro\taige-website")
files = ['en/blog/bagasse-paper-hang-tags-guide.html',
         'en/blog/carbon-neutral-packaging-bag-iso-14068.html',
         'en/blog/epd-paper-hang-tags-iso-14025.html',
         'en/blog/espr-unsold-stock-destruction-ban-trims.html',
         'en/blog/hang-tag-supplier-carbon-data-scope2.html',
         'en/blog/ocean-bound-plastic-garment-bags-guide.html',
         'en/blog/packaging-tape-guide.html']
sm = open('sitemap.xml', encoding='utf-8').read()
for f in files:
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<meta[^>]*name="robots"[^>]*>', s)
    url = 'https://taigetag.com/' + f.replace('\\', '/')
    print(f, '| robots:', (m.group(0) if m else 'NONE'), '| in_sitemap:', url in sm)
