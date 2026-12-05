#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""用 HTMLParser 正确统计正文内链（兼容单/双引号 href），并检查 en 页是否残留 &#x27; 死链。"""
import re, os, glob, json, collections
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.abspath(__file__))
BLOG = os.path.join(ROOT, 'blog')

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth_sec = 0
        self.in_body = False
        self.hrefs = []
        self.stack = []
        self.cur_a = None
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'section' and 'article-body' in (d.get('class') or ''):
            self.in_body = True; self.depth_sec = 1; return
        if self.in_body and tag == 'section':
            self.depth_sec += 1
        if self.in_body and tag == 'a' and d.get('href'):
            h = d['href']
            if h.endswith('.html') and not h.startswith(('http', '#')):
                self.hrefs.append(h)
    def handle_endtag(self, tag):
        if self.in_body and tag == 'section':
            self.depth_sec -= 1
            if self.depth_sec == 0:
                self.in_body = False

files = sorted(f for f in glob.glob(os.path.join(BLOG, '*.html'))
               if not os.path.basename(f).startswith('_')
               and os.path.basename(f) != 'index.html')
rows = []
for f in files:
    s = open(f, encoding='utf-8').read()
    p = P(); p.feed(s)
    hs = [h for h in p.hrefs if h != 'index.html']
    rows.append({'slug': os.path.basename(f)[:-5], 'n': len(set(hs)),
                 'n_raw': len(hs), 'size': len(s)})

rows.sort(key=lambda r: (r['n'], r['size']))
print('文章总数:', len(rows))
c = collections.Counter(r['n'] for r in rows)
print('=== 正文内链数分布（含相關文章块）===')
for k in sorted(c): print(f'  {k} 条: {c[k]} 篇')
print('平均 %.2f' % (sum(r['n'] for r in rows)/len(rows)))
print('\n=== 最少的 20 篇 ===')
for r in rows[:20]: print(f"  {r['n']:2d} | {r['slug']}")

# en 页死链检查
bad = collections.Counter()
for lang in ['en', 'ja', 'ko', 'fr', 'es']:
    n = 0
    for f in glob.glob(os.path.join(ROOT, lang, 'blog', '*.html')):
        if '&#x27;' in open(f, encoding='utf-8').read():
            n += 1
    bad[lang] = n
print('\n=== 各语种目录中含 &#x27; 转义死链的页数 ===')
print(dict(bad))
json.dump(rows, open(os.path.join(ROOT, 'tools', 'link_scan2.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
