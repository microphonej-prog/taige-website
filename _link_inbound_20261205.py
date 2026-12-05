#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""计算入链数（谁在链向它），找出真正的孤岛文章。"""
import re, os, glob, json, collections
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.abspath(__file__))
BLOG = os.path.join(ROOT, 'blog')
LANGS = ['en', 'ja', 'ko', 'fr', 'es']

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hrefs = []
        self.section = None
        self.depth = 0
        self.in_body = False
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'section':
            cls = d.get('class') or ''
            if 'article-body' in cls:
                self.in_body = True; self.depth = 1; return
            if self.in_body:
                self.depth += 1
        if tag == 'a' and d.get('href'):
            h = d['href']
            if h.endswith('.html') and not h.startswith(('http', '#')):
                self.hrefs.append((h, 'body' if self.in_body else 'outer'))
    def handle_endtag(self, tag):
        if tag == 'section' and self.in_body:
            self.depth -= 1
            if self.depth == 0: self.in_body = False

files = sorted(f for f in glob.glob(os.path.join(BLOG, '*.html'))
               if not os.path.basename(f).startswith('_')
               and os.path.basename(f) != 'index.html')
slugs = {os.path.basename(f)[:-5] for f in files}

inbound = collections.Counter()
inbound_src = collections.defaultdict(set)
outbound = {}
for f in files:
    slug = os.path.basename(f)[:-5]
    s = open(f, encoding='utf-8').read()
    p = P(); p.feed(s)
    outs = {h for h, where in p.hrefs if h != 'index.html'}
    outbound[slug] = outs
    for h in outs:
        t = h[:-5]
        if t in slugs and t != slug:
            inbound[t] += 1
            inbound_src[t].add(slug)

print('=== 入链最少（孤岛候选）===')
rank = sorted(slugs, key=lambda s: (inbound[s], -len(outbound[s])))
for s in rank[:30]:
    print(f'  入链{inbound[s]:2d} 出链{len(outbound[s])} | {s}')
print('\n入链 0 的文章数:', sum(1 for s in slugs if inbound[s] == 0))
print('入链 <=2 的文章数:', sum(1 for s in slugs if inbound[s] <= 2))
print('入链中位数:', sorted(inbound[s] for s in slugs)[len(slugs)//2])
json.dump({'inbound': dict(inbound), 'outbound': {k: sorted(v) for k, v in outbound.items()}},
          open(os.path.join(ROOT, 'tools', 'link_graph.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('\n已写 tools/link_graph.json')
