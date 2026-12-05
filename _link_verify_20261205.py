#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""改动后验证：链接可达性 / 语言页是否含新链 / noindex 回归 / 图指标变化。"""
import re, os, glob, json
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.abspath(__file__))
BLOG = os.path.join(ROOT, 'blog')
LANGS = ['en', 'ja', 'ko', 'fr', 'es']

HOSTS = ['hang-tag-paper-types', 'hang-tag-lamination-guide', 'clothing-label-compliance-eu',
         'poly-bag-types', 'recycled-paper-packaging', 'woven-label-types',
         'care-label-multilingual-guide', 'garment-packaging-for-ecommerce',
         'amazon-fba-apparel-packaging-guide', 'apparel-packaging-recyclability-guide']
plan = json.load(open(os.path.join(ROOT, 'tools', 'link_plan.json'), encoding='utf-8'))
targets = []
for h in HOSTS:
    for item in plan[h]:
        targets.append(re.search(r'href="([a-z0-9\-]+\.html)"', item).group(1))

print('=== 1) 目标文件存在性 ===')
bad = [t for t in targets if not os.path.exists(os.path.join(BLOG, t))]
print('目标数', len(targets), '| 不存在:', bad or '无')

print('\n=== 2) 根页 & 五语页是否都含新链 ===')
miss = []
for h in HOSTS:
    for t in [re.search(r'href="([a-z0-9\-]+\.html)"', i).group(1) for i in plan[h]]:
        for d in [os.path.join(ROOT, 'blog')] + [os.path.join(ROOT, l, 'blog') for l in LANGS]:
            p = os.path.join(d, h + '.html')
            s = open(p, encoding='utf-8').read()
            if 'href="%s"' % t not in s and "href='%s'" % t not in s:
                miss.append((os.path.relpath(p, ROOT), t))
print('缺失', len(miss), miss[:5])

print('\n=== 3) noindex 回归检查 ===')
reg = []
for h in HOSTS:
    for d in [os.path.join(ROOT, 'blog')] + [os.path.join(ROOT, l, 'blog') for l in LANGS]:
        p = os.path.join(d, h + '.html')
        s = open(p, encoding='utf-8').read()
        if 'noindex' in s:
            reg.append(os.path.relpath(p, ROOT))
print('带 noindex 的页:', reg or '无（全部可索引）')

print('\n=== 4) hreflang 条数抽样 ===')
for h in HOSTS[:3]:
    for d, label in [(os.path.join(ROOT, 'blog'), 'zh')] + [(os.path.join(ROOT, l, 'blog'), l) for l in LANGS]:
        s = open(os.path.join(d, h + '.html'), encoding='utf-8').read()
        print(f'  {label:2s} {h[:38]:40s} hreflang={len(re.findall("hreflang=", s))}')
    print()

print('=== 5) 内链图变化 ===')
g = json.load(open(os.path.join(ROOT, 'tools', 'link_graph.json'), encoding='utf-8'))
scan = json.load(open(os.path.join(ROOT, 'tools', 'link_scan2.json'), encoding='utf-8'))
old_in, old_out = g['inbound'], g['outbound']

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.h = []
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'a' and d.get('href') and d['href'].endswith('.html'):
            self.h.append(d['href'])

files = sorted(f for f in glob.glob(os.path.join(BLOG, '*.html'))
               if not os.path.basename(f).startswith('_') and os.path.basename(f) != 'index.html')
slugs = {os.path.basename(f)[:-5] for f in files}
new_in = {s: 0 for s in slugs}
new_out = {}
for f in files:
    slug = os.path.basename(f)[:-5]
    p = P(); p.feed(open(f, encoding='utf-8').read())
    outs = {h for h in p.h if h != 'index.html'}
    new_out[slug] = len(outs)
    for h in outs:
        t = h[:-5]
        if t in slugs and t != slug:
            new_in[t] += 1

old_orph = sum(1 for s in slugs if old_in.get(s, 0) == 0)
new_orph = sum(1 for s in slugs if new_in[s] == 0)
print(f'孤岛（0 入链）: {old_orph} → {new_orph}  （减少 {old_orph - new_orph}）')
oa = sum(len(v) for v in old_out.values()) / len(slugs)
na = sum(new_out.values()) / len(slugs)
print(f'平均出链: {oa:.2f} → {na:.2f}')
print('新增入链的目标（前 10）:')
for t in sorted(set(x[:-5] for x in targets), key=lambda s: -new_in.get(s, 0))[:10]:
    print(f'  {t:56s} 入链 {old_in.get(t,0)} → {new_in.get(t,0)}')
json.dump({'new_inbound': new_in, 'new_outbound': new_out},
          open(os.path.join(ROOT, 'tools', 'link_graph_after.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
