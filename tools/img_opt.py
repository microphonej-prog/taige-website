#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""图片批处理：缩放 + 压缩 + 转 WebP（服务 LCP / 首屏体积）

默认是**干跑**：只打印每张图处理后的预估体积，不写任何文件。
加 --write 才真正输出到 --out 目录（原图不动）。

用法：
  python tools/img_opt.py --src site/images/hero                    # 干跑看收益
  python tools/img_opt.py --src site/images/hero --width 2000 --write
  python tools/img_opt.py --src site/images/banner --webp --write --out F:/hermes/cache/imgout

规则（与技能里的图池约定一致）：
  * 横图不放大（源宽 < 目标宽时保持原尺寸）
  * JPEG 渐进式、`optimize=True`、按目标体积二分质量（默认上限质量 82）
  * 颗粒重的图优先降尺寸，不猛降质量：--max-kb 触发时先降宽再降质量
"""
import argparse, pathlib, sys

try:
    from PIL import Image, ImageStat
except ImportError:
    sys.exit("需要 Pillow：python -m pip install pillow")

SRC_EXT = {".jpg", ".jpeg", ".png", ".webp"}


def brightness(im):
    st = ImageStat.Stat(im.convert("L").resize((64, 64)))
    return round(st.mean[0], 1)


def encode(im, fmt, quality):
    import io
    buf = io.BytesIO()
    if fmt == "WEBP":
        im.save(buf, "WEBP", quality=quality, method=6)
    else:
        im.save(buf, "JPEG", quality=quality, optimize=True, progressive=True,
                subsampling=1 if quality >= 75 else 2)
    return buf.getvalue()


def process(path, width, max_kb, fmt, quality_cap):
    im = Image.open(path)
    im = im.convert("RGB")
    ow, oh = im.size
    if width and ow > width:
        im = im.resize((width, round(oh * width / ow)), Image.LANCZOS)
    w, h = im.size
    limit = max_kb * 1024 if max_kb else None
    q = quality_cap
    data = encode(im, fmt, q)
    if limit:
        # 先降质量到 68 为止，仍超就再缩 10% 尺寸（颗粒图优先降尺寸）
        while len(data) > limit and q > 68:
            q -= 4
            data = encode(im, fmt, q)
        while len(data) > limit and w > 1200:
            w, h = round(w * 0.9), round(h * 0.9)
            im = im.resize((w, h), Image.LANCZOS)
            data = encode(im, fmt, q)
    if len(data) >= path.stat().st_size and not (width and ow > width):
        # 源图已经比我们的输出更小 → 原样保留，别越压越大
        data = path.read_bytes()
        q_tag = "原图更小"
    else:
        q_tag = q
    return {"src": str(path), "name": path.name, "q": q_tag, "from": f"{ow}×{oh}",
            "to": f"{w}×{h}", "kb_from": round(path.stat().st_size / 1024),
            "kb_to": round(len(data) / 1024), "fmt": fmt, "bright": brightness(im),
            "data": data}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--out")
    ap.add_argument("--width", type=int, default=2400)
    ap.add_argument("--max-kb", type=int, default=0)
    ap.add_argument("--quality", type=int, default=82)
    ap.add_argument("--webp", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    src = pathlib.Path(args.src)
    files = sorted([p for p in src.iterdir() if p.suffix.lower() in SRC_EXT]) if src.is_dir() else [src]
    if not files:
        sys.exit(f"{src} 里没有图片")

    fmt = "WEBP" if args.webp else "JPEG"
    out = pathlib.Path(args.out) if args.out else src
    total_from = total_to = 0
    rows = []
    for p in files:
        r = process(p, args.width, args.max_kb, fmt, args.quality)
        total_from += r["kb_from"]; total_to += r["kb_to"]
        rows.append(r)
        mark = "→ 写" if args.write else "（干跑）"
        print(f"{r['name']:<34} {r['from']:>11} → {r['to']:<11} q{r['q']:<3} "
              f"{r['kb_from']:>6} KB → {r['kb_to']:>6} KB   亮度 {r['bright']}{'  ' + mark if args.write else ''}")
        if args.write:
            out.mkdir(parents=True, exist_ok=True)
            ext = ".webp" if fmt == "WEBP" else ".jpg"
            dest = out / (p.stem + ext)
            dest.write_bytes(r["data"])
    saved = total_from - total_to
    pct = (saved / total_from * 100) if total_from else 0
    print(f"\n合计 {len(rows)} 张：{total_from} KB → {total_to} KB，省 {saved} KB（{pct:.0f}%）")
    if not args.write:
        print("干跑模式，未写文件。确认收益后加 --write。")


if __name__ == "__main__":
    main()
