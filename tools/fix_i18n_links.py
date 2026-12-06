# -*- coding: utf-8 -*-
"""修复版收尾：语种 products/index 详情链接本地化 + 去「（英文）」标注 + 详情按钮改黄色(btn-amber)
上一版 bug：把语言代码字典当字符串对替换，导致 "ja"/"es" 等字母串被替换，页面被污染。
本版：只做显式字符串对替换，并逐文件校验 <html lang> 与 rel="stylesheet" 完好。
"""
import pathlib, re, sys

R = pathlib.Path(__file__).resolve().parent.parent
APPLY = "--apply" in sys.argv
SLUGS = ["hang-tags", "woven-labels", "care-labels", "apparel-packaging-bags", "custom-paper-bags", "brochure-printing"]

PAIRS = {"ja": ("詳細仕様を見る（英語）", "詳細仕様を見る"),
         "ko": ("전체 사양 보기(영어)", "전체 사양 보기"),
         "fr": ("Voir la fiche complète (anglais)", "Voir la fiche complète"),
         "es": ("Ver ficha completa (inglés)", "Ver ficha completa"),
         "zh": ("查看完整規格（英文）", "查看完整規格")}

FILES = {"ja": ("ja/products.html", "ja/index.html"),
         "ko": ("ko/products.html", "ko/index.html"),
         "fr": ("fr/products.html", "fr/index.html"),
         "es": ("es/products.html", "es/index.html"),
         "zh": ("products.html", "index.html")}

for lang, paths in FILES.items():
    pre = "" if lang == "zh" else "../en/"
    pre_root = "en/" if lang == "zh" else "../en/"
    for fn in paths:
        p = R / fn
        s = p.read_text(encoding="utf-8"); o = s
        n_link = n_lab = n_cls = 0
        for slug in SLUGS:
            for pre_fix in (pre_root, pre):
                old = f'href="{pre_fix}{slug}.html"'
                if old in s:
                    s = s.replace(old, f'href="{slug}.html"'); n_link += 1
            # 详情按钮改黄色
            for cls in ("btn-ghost",):
                old_a = f'<a class="btn {cls}" href="{slug}.html"'
                if old_a in s:
                    s = s.replace(old_a, f'<a class="btn btn-amber" href="{slug}.html"'); n_cls += 1
        old_lab, new_lab = PAIRS[lang]
        if old_lab in s:
            n_lab = s.count(old_lab); s = s.replace(old_lab, new_lab)
        # 安全性校验
        assert re.search(r'<html lang="[a-zA-Z\-]+"', s), f"{fn}: html lang 异常"
        assert 'rel="stylesheet"' in s, f"{fn}: 丢失样式表链接"
        if s != o:
            if APPLY: p.write_text(s, encoding="utf-8")
            print(f"{'OK ' if APPLY else '将改'} {fn}: 链接 {n_link} / 按钮class {n_cls} / 标注 {n_lab}")
        else:
            print(f"--  {fn}: 无变化")
