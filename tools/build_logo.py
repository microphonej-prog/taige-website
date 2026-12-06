# -*- coding: utf-8 -*-
"""从 TAGE-logo.ai（PDF 兼容矢量）生成网站用 logo 资源：SVG + 多尺寸透明 PNG + favicon"""
import pymupdf, pathlib, re

SRC = r"C:\Users\micro\Documents\公司资料\TAGE-logo.ai"
OUT = pathlib.Path(r"C:\Users\micro\taige-website")
IMG = OUT / "images"; IMG.mkdir(exist_ok=True)

BBOX = pymupdf.Rect(169.2442169189453, 153.51181030273438, 312.0732116699219, 296.3418273925781)
AMBER, INK = "#f39800", "#000000"

doc = pymupdf.open(SRC)
page = doc[0]
drawings = page.get_drawings()
print("paths:", len(drawings))

# ---------- 1. 干净 SVG（去掉 clipPath / inkscape 命名空间） ----------
d2 = pymupdf.open(); d2.insert_pdf(doc, from_page=0, to_page=0)
pg = d2[0]; pg.set_cropbox(BBOX)
raw = pg.get_svg_image()

paths = [p for p in re.findall(r'<path[^>]*d="[^"]*"[^>]*/?>', raw)
         if "C" in re.search(r'd="([^"]*)"', p).group(1)]             # 只要带曲线的路径，丢掉矩形 clip
# 按 d 长度判定：短的是圆盘，长的是字形
paths_sorted = sorted(paths, key=lambda p: len(re.search(r'd="([^"]*)"', p).group(1)))
disc = paths_sorted[0]; glyph = paths_sorted[-1]
assert disc != glyph, paths

def mk(p, fill):
    m = re.search(r'd="([^"]*)"', p)
    tr = re.search(r'transform="([^"]*)"', p)
    t = f' transform="{tr.group(1)}"' if tr else ''
    return f'  <path{t} d="{m.group(1)}" fill="{fill}"/>'

w, h = round(BBOX.width, 3), round(BBOX.height, 3)
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
       f'role="img" aria-label="TAGE">\n'
       f'  <title>TAGE</title>\n' + mk(disc, AMBER) + "\n" + mk(glyph, INK) + "\n</svg>\n")
(IMG / "logo-mark.svg").write_text(svg, encoding="utf-8")
(OUT / "favicon.svg").write_text(svg, encoding="utf-8")
print("logo-mark.svg", len(svg), "B")

# ---------- 2. 透明 PNG ----------
for px in (512, 256, 128):
    pm = page.get_pixmap(matrix=pymupdf.Matrix(px / BBOX.width, px / BBOX.width), clip=BBOX, alpha=True)
    pm.save(str(IMG / f"logo-mark-{px}.png"))
    print(f"logo-mark-{px}.png {pm.width}x{pm.height}")

# ---------- 3. favicon / apple-touch-icon ----------
from PIL import Image

big = page.get_pixmap(matrix=pymupdf.Matrix(1024 / BBOX.width, 1024 / BBOX.width), clip=BBOX, alpha=True)
rgba = Image.frombytes("RGBA", (big.width, big.height), big.samples)
rgba.putalpha(rgba.getchannel("A"))

# 透明底小图标
for px in (32, 16):
    rgba.resize((px, px), Image.LANCZOS).save(IMG / f"favicon-{px}.png")

# iOS/Android 主屏图标：铺米白底（避免 iOS 把透明当黑）
for px, name in ((180, "apple-touch-icon.png"), (192, "logo-mark-192.png")):
    bg = Image.new("RGBA", (px, px), (247, 245, 240, 255))
    inner = rgba.resize((int(px * .82), int(px * .82)), Image.LANCZOS)
    if inner.mode != "RGBA":
        inner = inner.convert("RGBA")
    off = (px - inner.width) // 2
    bg.alpha_composite(inner, (off, off))
    bg.convert("RGB").save(IMG / name, quality=95)

# 多尺寸 ico（16/32/48），透明底
rgba.resize((48, 48), Image.LANCZOS).save(
    OUT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
print("favicon.ico / favicon-32.png / favicon-16.png / apple-touch-icon.png / logo-mark-192.png ✓")
