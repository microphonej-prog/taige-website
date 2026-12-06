# -*- coding: utf-8 -*-
"""把本轮 5 篇 × 6 语 = 30 个 URL 的 sitemap lastmod 刷到 2026-12-06。"""
import re

SLUGS = ['clothing-tagging-gun-swift-tack-guide', 'garment-label-sewing-defect-troubleshooting',
         'clothing-label-compliance-australia', 'leather-patch-labels', 'underwear-label-guide']
PREFIX = ['blog', 'en/blog', 'fr/blog', 'es/blog', 'ja/blog', 'ko/blog']
TODAY = '2026-12-06'

s = open('sitemap.xml', encoding='utf-8').read()
hits = 0

for slug in SLUGS:
    for p in PREFIX:
        loc = 'https://taigetag.com/%s/%s.html' % (p, slug)
        block_pat = re.compile(r'<url>(?:(?!</url>).)*?<loc>%s</loc>.*?</url>' % re.escape(loc), re.S)
        blocks = block_pat.findall(s)
        assert len(blocks) == 1, '%s 命中 %d 块' % (loc, len(blocks))
        b = blocks[0]
        nb = re.sub(r'<lastmod>[^<]*</lastmod>', '<lastmod>%s</lastmod>' % TODAY, b, count=1)
        assert nb != b or '<lastmod>%s<' % TODAY in b
        s = s.replace(b, nb, 1)
        hits += 1

open('sitemap.xml', 'w', encoding='utf-8', newline='').write(s)
print('更新 lastmod 的 URL 数:', hits)

# 合法性与一致性校验
import xml.etree.ElementTree as ET
ET.parse('sitemap.xml')
tot = len(re.findall(r'<loc>', s))
print('sitemap 合法，<loc> 总数:', tot)
for slug in SLUGS:
    n = len(re.findall(r'<loc>[^<]*%s\.html</loc>' % slug, s))
    print('  %-45s %d 条' % (slug, n))
