#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""IndexNow 提交本次改动的 60 个 URL。"""
import json, urllib.request, os

KEY = 'IMPLQzV8ZJL3XT7alCYPLLhxLidYNlkc'
LANGS = ['en', 'ja', 'ko', 'fr', 'es']
HOSTS = ['hang-tag-paper-types', 'hang-tag-lamination-guide', 'clothing-label-compliance-eu',
         'poly-bag-types', 'recycled-paper-packaging', 'woven-label-types',
         'care-label-multilingual-guide', 'garment-packaging-for-ecommerce',
         'amazon-fba-apparel-packaging-guide', 'apparel-packaging-recyclability-guide']
urls = [f'https://taigetag.com/blog/{h}.html' for h in HOSTS]
for l in LANGS:
    urls += [f'https://taigetag.com/{l}/blog/{h}.html' for h in HOSTS]
body = json.dumps({
    'host': 'taigetag.com',
    'key': KEY,
    'keyLocation': f'https://taigetag.com/{KEY}.txt',
    'urlList': urls,
}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body,
                             headers={'Content-Type': 'application/json; charset=utf-8'})
try:
    with urllib.request.urlopen(req, timeout=45) as r:
        print('IndexNow HTTP', r.status, '| URL 数', len(urls))
        print('200/202 = 已接收')
except Exception as e:
    print('IndexNow 失败:', type(e).__name__, e)
