# -*- coding: utf-8 -*-
"""logo 构建 v3：T 单独成 SVG（透明），圆形底由 CSS 生成（background: var(--amber)）
产物：
  images/logo-t.svg          —— 页头用，只有黑色 T，画布与旧标同尺寸（142.829），位置沿用旧标
  favicon.svg / favicon.ico / favicon-*.png / apple-touch-icon —— 图标无法用 CSS，圆底由本脚本代码生成
"""
import pymupdf, pathlib, re
from PIL import Image, ImageDraw

SRC_T = r"C:\Users\micro\Documents\公司资料\TAGE-logo-T.ai"
SRC_OLD = r"C:\Users\micro\Documents\公司资料\TAGE-logo.ai"
OUT = pathlib.Path(r"C:\Users\micro\taige-website")
IMG = OUT / "images"

CIRCLE = "#d99a2b"     # 与 css --amber 同色；仅用于 favicon（网页上的圆由 CSS 画）
INK = "#000000"
MARK_BBOX = pymupdf.Rect(169.2442169189453, 153.51181030273438,
                         312.0732116699219, 296.3418273925781)
SIZE = round(MARK_BBOX.width, 3)
TARGET_T = (206.628 - MARK_BBOX.x0, 186.150 - MARK_BBOX.y0,
            276.262 - MARK_BBOX.x0, 273.159 - MARK_BBOX.y0)


def longest_path(src, crop):
    d = pymupdf.open(src)
    d2 = pymupdf.open(); d2.insert_pdf(d, from_page=0, to_page=0)
    pg = d2[0]; pg.set_cropbox(crop)
    svg = pg.get_svg_image()
    cands = []
    for m in re.finditer(r'<path((?:\s+transform="[^"]*")?)\s+d="([^"]*)"', svg):
        if "C" not in m.group(2):
            continue
        tr = re.search(r'transform="([^"]*)"', m.group(1) or "")
        cands.append((m.group(2), tr.group(1) if tr else ""))
    return max(cands, key=lambda x: len(x[0]))


d_old_t, tr_t = longest_path(SRC_OLD, MARK_BBOX)
d_new_t, _ = longest_path(SRC_T, pymupdf.open(SRC_T)[0].rect)
box_new = max(pymupdf.open(SRC_T)[0].get_drawings(), key=lambda x: len(x["items"]))["rect"]

nums = lambda s: [float(x) for x in re.findall(r'-?\d+\.?\d*', s)]
a, b = nums(d_new_t), nums(d_old_t)
assert len(a) == len(b) and max(abs(x - y) for x, y in zip(a, b)) < 0.01, "T 轮廓不一致"
print(f"T 轮廓核对通过（{len(a)} 个数值，最大偏差 {max(abs(x-y) for x,y in zip(a,b)):.4f}）")

# ---------- 1. 只有 T 的 SVG（页头用，圆在 CSS 里画） ----------
t_only = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE} {SIZE}" '
          f'width="{SIZE}" height="{SIZE}" role="img" aria-label="TAGE">\n'
          f'  <title>TAGE</title>\n'
          f'  <path transform="{tr_t}" d="{d_old_t}" fill="{INK}"/>\n</svg>\n')
(IMG / "logo-t.svg").write_text(t_only, encoding="utf-8")
print("images/logo-t.svg", len(t_only), "B（仅 T，无背景）")

# ---------- 2. favicon 等图标：圆底由代码合成 ----------
composite = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE} {SIZE}" '
             f'width="{SIZE}" height="{SIZE}" role="img" aria-label="TAGE">\n'
             f'  <title>TAGE</title>\n'
             f'  <circle cx="{SIZE/2}" cy="{SIZE/2}" r="{SIZE/2}" fill="{CIRCLE}"/>\n'
             f'  <path transform="{tr_t}" d="{d_old_t}" fill="{INK}"/>\n</svg>\n')
(OUT / "favicon.svg").write_text(composite, encoding="utf-8")
(IMG / "logo-mark.svg").write_text(composite, encoding="utf-8")   # 非页头场景（社交图/邮件等）保留完整版


def compose(px):
    s = px / SIZE
    canvas = Image.new("RGBA", (px, px), (0, 0, 0, 0))
    ss = 4
    disc = Image.new("RGBA", (px * ss, px * ss), (0, 0, 0, 0))
    ImageDraw.Draw(disc).ellipse([0, 0, px * ss - 1, px * ss - 1], fill=CIRCLE)
    canvas.alpha_composite(disc.resize((px, px), Image.LANCZOS))
    tw = round((TARGET_T[2] - TARGET_T[0]) * s)
    th = round((TARGET_T[3] - TARGET_T[1]) * s)
    pm = pymupdf.open(SRC_T)[0].get_pixmap(
        matrix=pymupdf.Matrix(tw / box_new.width, th / box_new.height), clip=box_new, alpha=True)
    t = Image.frombytes("RGBA", (pm.width, pm.height), pm.samples)
    if t.size != (tw, th):
        t = t.resize((tw, th), Image.LANCZOS)
    canvas.alpha_composite(t, (round(TARGET_T[0] * s), round(TARGET_T[1] * s)))
    return canvas


for px in (512, 256, 192, 128):
    compose(px).save(IMG / f"logo-mark-{px}.png")
base = compose(1024)
for px in (32, 16):
    base.resize((px, px), Image.LANCZOS).save(IMG / f"favicon-{px}.png")
base.resize((48, 48), Image.LANCZOS).save(OUT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
bg = Image.new("RGBA", (180, 180), (247, 245, 240, 255))
bg.alpha_composite(base.resize((154, 154), Image.LANCZOS), (13, 13))
bg.convert("RGB").save(IMG / "apple-touch-icon.png")
print("图标重建完成：favicon.svg/.ico/favicon-{16,32}.png/apple-touch-icon/logo-mark-*.png")
