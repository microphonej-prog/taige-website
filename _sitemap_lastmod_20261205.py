#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把本次改动页面的 sitemap lastmod 刷成今天（按 <loc> 精确替换）。"""
import re, os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
TODAY = '2026-12-05'
LANGS = ['en', 'ja', 'ko', 'fr', 'es']
HOSTS = ['hang-tag-paper-types', 'hang-tag-lamination-guide', 'clothing-label-compliance-eu',
         'poly-bag-types', 'recycled-paper-packaging', 'woven-label-types',
         'care-label-multilingual-guide', 'garment-packaging-for-ecommerce',
         'amazon-fba-apparel-packaging-guide', 'apparel-packaging-recyclability-guide']
urls = []
for h in HOSTS:
    urls.append(f'https://taigetag.com/blog/{h}.html')
    for l in LANGS:
        urls.append(f'https://taigetag.com/{l}/blog/{h}.html')

p = os.path.join(ROOT, 'sitemap.xml')
s = open(p, encoding='utf-8', newline='').read()
hit, miss = 0, []
for u in urls:
    pat = re.compile(r'(<loc>' + re.escape(u) + r'</loc>\s*<lastmod>)([^<]*)(</lastmod>)')
    s2, n = pat.subn(lambda m: m.group(1) + TODAY + m.group(3), s)
    if n == 1:
        s = s2; hit += 1
    else:
        miss.append((u, n))
print('lastmod 更新', hit, '/', len(urls))
print('未命中:', miss or '无')
if '--apply' in sys.argv:
    assert hit == len(urls), '有未命中，拒绝写盘'
    open(p, 'w', encoding='utf-8', newline='').write(s)
    print('已写 sitemap.xml')
else:
    print('[DRY] 未写盘')
