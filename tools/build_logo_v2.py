# -*- coding: utf-8 -*-
"""TAGE logo 构建 v2：T 形取自 TAGE-logo-T.ai（透明底单独 T），圆形底色用站点琥珀 #d99a2b
产物：images/logo-mark.svg、logo-mark-{512,256,192,128}.png、favicon.svg/.ico、apple-touch-icon
"""
import pymupdf, pathlib, re
from PIL import Image, ImageDraw

SRC_T = r"C:\Users\micro\Documents\公司资料\TAGE-logo-T.ai"
SRC_OLD = r"C:\Users\micro\Documents\公司资料\TAGE-logo.ai"
OUT = pathlib.Path(r"C:\Users\micro\taige-website")
IMG = OUT / "images"

CIRCLE = "#d99a2b"                      # 站点强调色（改版前的琥珀金）
INK = "#000000"
# 画布 = 旧标实际外框；T 的位置沿用旧标实测值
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


def glyph_box(src):
    return max(pymupdf.open(src)[0].get_drawings(), key=lambda x: len(x["items"]))["rect"]


d_old_t, tr_t = longest_path(SRC_OLD, MARK_BBOX)         # 画布内 T（位置已正确）
d_new_t, _ = longest_path(SRC_T, pymupdf.open(SRC_T)[0].rect)
box_new = glyph_box(SRC_T)

nums = lambda s: [float(x) for x in re.findall(r'-?\d+\.?\d*', s)]
a, b = nums(d_new_t), nums(d_old_t)
assert len(a) == len(b), "节点数不同，停止"
assert max(abs(x - y) for x, y in zip(a, b)) < 0.01, "轮廓不同，停止"
print(f"T 轮廓核对：{len(a)} 个数值，最大偏差 {max(abs(x-y) for x,y in zip(a,b)):.4f}")

# ---------- SVG ----------
r = SIZE / 2
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE} {SIZE}" '
       f'width="{SIZE}" height="{SIZE}" role="img" aria-label="TAGE">\n'
       f'  <title>TAGE</title>\n'
       f'  <circle cx="{r}" cy="{r}" r="{r}" fill="{CIRCLE}"/>\n'
       f'  <path transform="{tr_t}" d="{d_old_t}" fill="{INK}"/>\n</svg>\n')
for p in (IMG / "logo-mark.svg", OUT / "favicon.svg"):
    p.write_text(svg, encoding="utf-8")
print("logo-mark.svg", len(svg), "B | 圆色", CIRCLE)


# ---------- 位图合成（几何与 SVG 一致） ----------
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
        matrix=pymupdf.Matrix(tw / box_new.width, th / box_new.height),
        clip=box_new, alpha=True)
    t = Image.frombytes("RGBA", (pm.width, pm.height), pm.samples)
    if t.size != (tw, th):
        t = t.resize((tw, th), Image.LANCZOS)
    canvas.alpha_composite(t, (round(TARGET_T[0] * s), round(TARGET_T[1] * s)))
    return canvas


for px in (512, 256, 192, 128):
    compose(px).save(IMG / f"logo-mark-{px}.png")
print("logo-mark-{512,256,192,128}.png ✓")

base = compose(1024)
for px in (32, 16):
    base.resize((px, px), Image.LANCZOS).save(IMG / f"favicon-{px}.png")
base.resize((48, 48), Image.LANCZOS).save(OUT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])

bg = Image.new("RGBA", (180, 180), (247, 245, 240, 255))
inner = base.resize((154, 154), Image.LANCZOS)
bg.alpha_composite(inner, (13, 13))
bg.convert("RGB").save(IMG / "apple-touch-icon.png")
print("favicon.ico / favicon-16 / favicon-32 / apple-touch-icon ✓")
