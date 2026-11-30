# -*- coding: utf-8 -*-
"""给 about 页补「查看全部工厂影片」入口，并修掉语言目录下 poster 路径 404。"""
import os
import re

ROOT = r"C:\Users\micro\taige-website"

LABELS = {
    "": dict(
        href="videos.html",
        attrs=('data-zh="觀看全部六段工廠影片 →" data-de="Alle sechs Produktionsvideos ansehen →" '
               'data-pt="Ver todos os seis vídeos de produção →" data-fr="Voir les six vidéos de production →" '
               'data-es="Ver los seis vídeos de producción →" data-en="Watch all six production videos →" '
               'data-ja="工場動画を6本すべて見る →" data-ko="생산 영상 6편 모두 보기 →"'),
        text="觀看全部六段工廠影片 →"),
    "en/": dict(href="videos.html", attrs="", text="Watch all six production videos →"),
    "ja/": dict(href="videos.html", attrs="", text="工場動画を6本すべて見る →"),
    "ko/": dict(href="videos.html", attrs="", text="생산 영상 6편 모두 보기 →"),
    "fr/": dict(href="videos.html", attrs="", text="Voir les six vidéos de production →"),
    "es/": dict(href="videos.html", attrs="", text="Ver los seis vídeos de producción →"),
}

LINK_TMPL = ('\n      <p style="margin-top:16px;"><a href="{href}"{attrs} '
             'style="font-weight:700;color:var(--amber,#d99a2b);text-decoration:none;">{text}</a></p>')

for prefix, cfg in LABELS.items():
    path = os.path.join(ROOT, prefix, "about.html")
    html = open(path, encoding="utf-8").read()
    orig = html

    # 1) 语言目录里的 poster 路径缺 ../
    if prefix:
        html = html.replace('poster="videos/', 'poster="../videos/')

    # 2) 在唯一的 terms-note 段落之后补链接
    attrs = (" " + cfg["attrs"]) if cfg["attrs"] else ""
    link = LINK_TMPL.format(href=cfg["href"], attrs=attrs, text=cfg["text"])
    m = re.search(r'<p class="terms-note"[^>]*>.*?</p>', html, re.S)
    assert m, path
    if "videos.html" not in html[m.end():m.end() + 400]:
        html = html[:m.end()] + link + html[m.end():]
    else:
        print("skip link (already)", path)

    if html != orig:
        open(path, "w", encoding="utf-8", newline="\n").write(html)
        print("patched", path, "posters_fixed=", prefix != "")
