#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""只提交本次内链优化的文件（不用 git add -A，避免带上别的 job 的半成品）。"""
import subprocess, os

ROOT = os.path.dirname(os.path.abspath(__file__))
LANGS = ['en', 'ja', 'ko', 'fr', 'es']
HOSTS = ['hang-tag-paper-types', 'hang-tag-lamination-guide', 'clothing-label-compliance-eu',
         'poly-bag-types', 'recycled-paper-packaging', 'woven-label-types',
         'care-label-multilingual-guide', 'garment-packaging-for-ecommerce',
         'amazon-fba-apparel-packaging-guide', 'apparel-packaging-recyclability-guide']
files = [f'blog/{h}.html' for h in HOSTS]
for l in LANGS:
    files += [f'{l}/blog/{h}.html' for h in HOSTS]
files.append('sitemap.xml')
files += ['_link_scan2_20261205.py', '_link_inbound_20261205.py', '_link_apply_20261205.py',
          '_link_verify_20261205.py', '_sitemap_lastmod_20261205.py']
missing = [f for f in files if not os.path.exists(os.path.join(ROOT, f))]
assert not missing, missing
lf = 'F:/hermes/cache/scratch/link_paths.txt'
open(lf, 'w', encoding='utf-8', newline='\n').write('\n'.join(files))
print('待提交文件数:', len(files))

def run(cmd):
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(' '.join(cmd[:3]), '->', r.returncode, (r.stdout or '')[-400:], (r.stderr or '')[-400:])
    return r

run(['git', 'add', '--pathspec-from-file=' + lf])
run(['git', '-c', 'credential.helper=', '-c', 'credential.helper=!gh auth git-credential',
     'commit', '-q', '-m',
     '内链优化：10 篇 hub 文章各补 3 条同主题内链，30 篇孤岛文章获得首个入链（六语同步）'])
