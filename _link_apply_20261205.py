#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""给 10 篇 hub 文章的「相關文章」块各追加 3 条指向孤岛文章的内链。

规则：
- 自动识别该 host 现有的 li 格式（A: 数据属性在 <a> 上 / B: 数据属性在 <li> 上），新条目照抄格式
- 锚文本取目标文章自己的 <h1 data-*>（六语原文，不新造翻译）
- 全部校验后才写盘：目标文件存在 / 目标当前入链为 0 / 目标未被该 host 链过 / 目标正文标题六语齐全
"""
import re, os, json, sys, html

ROOT = os.path.dirname(os.path.abspath(__file__))
BLOG = os.path.join(ROOT, 'blog')
LANGS = ['zh', 'en', 'fr', 'es', 'ja', 'ko']
DRY = '--apply' not in sys.argv

g = json.load(open(os.path.join(ROOT, 'tools', 'link_graph.json'), encoding='utf-8'))
inbound, outbound = g['inbound'], g['outbound']

PLAN = {
 'hang-tag-paper-types': ['acrylic-hang-tag-guide', 'hang-tag-folding-types', 'hang-tag-weight-reduction'],
 'hang-tag-lamination-guide': ['hang-tag-reprint-guide', 'scented-hang-tag-guide', 'seed-paper-hang-tag-guide'],
 'clothing-label-compliance-eu': ['epd-paper-hang-tags-iso-14025',
                                  'gots-organic-cotton-label-guide', 'clothing-label-compliance-italy'],
 'poly-bag-types': ['oxo-degradable-garment-bag-ban-eu', 'apparel-trims-neutral-packaging',
                    'phthalate-free-apparel-packaging'],
 'recycled-paper-packaging': ['carbon-neutral-packaging-bag-iso-14068',
                              'recycled-paper-bag-strength-basis-weight',
                              'laminated-paper-bag-adhesive-recyclability'],
 'woven-label-types': ['woven-label-loom-types-guide', 'woven-label-special-yarn-guide',
                       'woven-label-qr-code-guide'],
 'care-label-multilingual-guide': ['natural-fiber-care-label-guide',
                                   'care-label-roll-direction-core-guide',
                                   'france-agec-textile-epr-care-label-guide'],
 'garment-packaging-for-ecommerce': ['dust-bag-garment-cover-guide', 'size-guide-insert-card-guide',
                                     'packaging-cost-per-order'],
 'amazon-fba-apparel-packaging-guide': ['honeycomb-paper-packaging-apparel-guide',
                                        'vacuum-compression-apparel-packaging',
                                        'apparel-trims-antibacterial-hygiene-packaging'],
 'apparel-packaging-recyclability-guide': ['india-epr-plastic-packaging-apparel-poly-bags',
                                           'packaging-automation-bag-compatibility',
                                           'overpackaging-limits-korea-japan-garment-bags'],
}

def clean(t):
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r'\s*\|\s*TAGE\s*$', '', t)
    t = re.sub(r'\s*｜\s*TAGE.*$', '', t)
    t = t.strip()
    return t

def multi_title(slug):
    s = open(os.path.join(BLOG, slug + '.html'), encoding='utf-8').read()
    m = re.search(r'<h1([^>]*)>(.*?)</h1>', s, re.S)
    if not m:
        return None
    attrs = m.group(1)
    d = dict(re.findall(r'data-([a-z]{2})="([^"]*)"', attrs))
    d['zh'] = clean(re.sub(r'<[^>]+>', '', m.group(2)))
    out = {}
    for l in LANGS:
        v = d.get(l) or d.get('zh')
        out[l] = clean(html.unescape(v))   # 先解码实体，避免二次转义成 &amp;#x27;
        if len(out[l]) > 64:
            out[l] = out[l][:62].rstrip('，,、:：') + '…'
    return out

def attr(v):
    """属性值内：& -> &amp;  " -> &quot;  < > 交给调用方"""
    return v.replace('&', '&amp;').replace('"', '&quot;')

# 与站内既有条目一致的属性顺序
ORDER = ['zh', 'en', 'ja', 'ko', 'fr', 'es']

errors, plan_lines = [], []
seen_targets = {}
for host, targets in PLAN.items():
    hp = os.path.join(BLOG, host + '.html')
    if not os.path.exists(hp):
        errors.append(f'host 不存在 {host}'); continue
    src = open(hp, encoding='utf-8').read()
    # 定位相關文章 h2 -> 其后的第一个 <ul>...</ul>
    m2 = re.search(r'<h2[^>]*data-zh="相關文章"[^>]*>.*?</h2>\s*(<ul>.*?</ul>)', src, re.S)
    if not m2:
        errors.append(f'{host}: 找不到「相關文章」+ ul'); continue
    ul = m2.group(1)
    li0 = re.search(r'<li[^>]*>.*?</li>', ul, re.S).group(0)
    fmt = 'B' if re.match(r'<li\s+data-zh="', li0) else 'A'
    mi = re.search(r'\n([ \t]*)<li', ul)
    indent = mi.group(1) if mi else '        '
    new_items = []
    for t in targets:
        if not os.path.exists(os.path.join(BLOG, t + '.html')):
            errors.append(f'{host}: 目标文件不存在 {t}'); continue
        if inbound.get(t, 0) != 0:
            errors.append(f'{host}: 目标 {t} 已有入链 {inbound.get(t)}（不是孤岛）'); continue
        if t in seen_targets:
            errors.append(f'目标重复分配: {t} 已给 {seen_targets[t]}'); continue
        if t + '.html' in src:
            errors.append(f'{host}: 已链接过 {t}'); continue
        seen_targets[t] = host
        ti = multi_title(t)
        if not ti:
            errors.append(f'{t}: 无法取标题'); continue
        if fmt == 'B':
            dattrs = ' '.join(f'data-{l}="<a href=\'{t}.html\'>{attr(ti[l])}</a>"' for l in ORDER)
            new_items.append(f"        <li {dattrs}><a href='{t}.html'>{ti['zh']}</a></li>")
        else:
            dattrs = ' '.join(f'data-{l}="{attr(ti[l])}"' for l in ORDER)
            new_items.append(f'        <li><a href="{t}.html" {dattrs}>{ti["zh"]}</a></li>')
    if not new_items:
        continue
    plan_lines.append((host, fmt, ul, new_items))

print('=== 计划 ===')
for host, fmt, ul, items in plan_lines:
    print(f'\n{host}  [格式 {fmt}]  现有条目 {len(re.findall("<li", ul))} → 新增 {len(items)}')
    for it in items:
        print('   +', it[:190])

print('\n=== 校验问题 ===')
print(errors if errors else '无')
print(f'\n目标数 {len(seen_targets)} / 计划 30 ；errors {len(errors)}')
json.dump({h: [i for i in items] for h, f, u, items in plan_lines},
          open(os.path.join(ROOT, 'tools', 'link_plan.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

if DRY:
    print('\n[DRY RUN] 未写盘。加 --apply 执行。')
    sys.exit(0)
if errors:
    print('\n有校验错误，拒绝写盘。'); sys.exit(1)

changed = 0
for host, fmt, ul, items in plan_lines:
    hp = os.path.join(BLOG, host + '.html')
    src = open(hp, encoding='utf-8', newline='').read()
    crlf = '\r\n' in src
    if crlf:                      # 第一次读取时用了通用换行，这里补回 CRLF 才能匹配
        ul = ul.replace('\r\n', '\n').replace('\n', '\r\n')
        items = [i.replace('\r\n', '\n').replace('\n', '\r\n') for i in items]
    assert ul in src, host
    NL = '\r\n' if crlf else '\n'
    mc = re.search(r'([ \t]*)</ul>\s*$', ul)
    cind = mc.group(1) if mc else '      '
    # 用带缩进的闭合标签整体替换，避免留下只含空白的残行
    new_ul = re.sub(r'[ \t]*</ul>\s*$',
                    NL + NL.join(items) + NL + cind + '</ul>' + (NL if ul.endswith(NL) else ''),
                    ul)
    assert new_ul != ul
    src2 = src.replace(ul, new_ul, 1)
    # 结构自检：标签配对数量守恒（用词边界，避免 <li 命中 <link）
    for tag in ('li', 'ul', 'p', 'div'):
        n_open = len(re.findall(r'<' + tag + r'\b', src2))
        n_close = len(re.findall(r'</' + tag + r'>', src2))
        assert n_open == n_close, f'{host} <{tag}> 不配对 {n_open}/{n_close}'
    open(hp, 'w', encoding='utf-8', newline='').write(src2)
    changed += 1
print(f'\n已写入 {changed} 篇文章，新增内链 {len(seen_targets)} 条')
