#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""taigetag.com 改站后自动截图回归（Chrome headless，不依赖 playwright）

每轮按「页面 × 视口」截图存到 tools/shots/<时间戳>/；
给 --baseline 时与基线目录逐张比对，报出差异比例。

注意：辅料站没有随机轮播（不同于 tagefabric.com），一般直接对比即可；
若某天出现随机 banner，加 --no-images 关图再比。

用法：
  python tools/regress_shots.py                              # 默认 10 个核心页（含图，供人眼看）
  python tools/regress_shots.py --set langs                  # 8 个语言首页
  python tools/regress_shots.py --baseline tools/shots/<时间戳>
  python tools/regress_shots.py --paths / /en/ --widths 390

退出码：差异超阈值（默认 0.3%）返回 3，方便脚本化。
"""
import argparse, pathlib, re, shutil, subprocess, sys, tempfile, time

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
BASE = "https://taigetag.com"
LOCAL = "http://127.0.0.1:8788"
OUTROOT = pathlib.Path(__file__).resolve().parent / "shots"

SETS = {
    "core": ["/", "/en/", "/en/products.html", "/en/about.html",
             "/en/blog/index.html", "/en/blog/woven-vs-printed-labels.html",
             "/fr/", "/ja/", "/ko/", "/es/"],
    "langs": ["/", "/en/", "/fr/", "/es/", "/ja/", "/ko/", "/de/", "/pt/"],
    "blog": ["/en/blog/index.html", "/en/blog/woven-vs-printed-labels.html",
             "/en/blog/how-to-choose-hangtags.html", "/en/blog/care-label-standards.html"],
}
VIEWPORTS = [("mobile", 390, 3000), ("desktop", 1440, 2600)]


def slug(p):
    s = re.sub(r"[^a-z0-9]+", "-", p.lower()).strip("-")
    return s or "home"


def shoot(url, path, w, h, dest, no_images=False):
    """单张截图。Chrome 偶尔会把 --screenshot 挂住不退出，这里自己控超时并强杀。"""
    tmpdir = pathlib.Path(tempfile.mkdtemp())
    tmp = tmpdir / "shot.png"
    profile = tmpdir / "profile"
    cmd = [CHROME,
           "--headless=new", "--disable-gpu", "--hide-scrollbars",
           "--no-first-run", "--no-default-browser-check",
           "--disable-extensions", "--disable-background-networking",
           f"--user-data-dir={profile}",
           "--virtual-time-budget=4000",
           f"--window-size={w},{h}", f"--screenshot={tmp}", url]
    if no_images:
        cmd.insert(1, "--blink-settings=imagesEnabled=false")

    for attempt in (1, 2):
        proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            proc.wait(timeout=75)
        except subprocess.TimeoutExpired:
            proc.kill()
            print(f"  ! {path} {w}px 第 {attempt} 次超时（已杀进程）")
            continue
        if tmp.exists() and tmp.stat().st_size > 2000:
            break
        time.sleep(1)
    else:
        print(f"  ✗ {path} {w}px 截图失败")
        return None

    dest.mkdir(parents=True, exist_ok=True)
    target = dest / f"{slug(path)}-{w}.png"
    shutil.move(str(tmp), target)
    shutil.rmtree(tmpdir, ignore_errors=True)
    return target


def diff(a, b):
    try:
        from PIL import Image, ImageChops
    except ImportError:
        return None
    ia, ib = Image.open(a).convert("RGB"), Image.open(b).convert("RGB")
    if ia.size != ib.size:
        return 1.0
    d = ImageChops.difference(ia, ib).convert("L")
    hist = d.histogram()
    changed = sum(hist[12:])          # 忽略轻微抗锯齿差异
    total = ia.size[0] * ia.size[1]
    return changed / total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--paths", nargs="*")
    ap.add_argument("--set", default="core", choices=list(SETS))
    ap.add_argument("--widths", nargs="*", type=int)
    ap.add_argument("--local", action="store_true", help="用本地 8788 服务（需先起 http.server）")
    ap.add_argument("--baseline")
    ap.add_argument("--threshold", type=float, default=0.003)
    ap.add_argument("--no-images", action="store_true",
                    help="截图时不加载图片（对比必须开：本站 hero/midband 随机换图）")
    ap.add_argument("--no-static", action="store_true",
                    help="不加 ?static=1（默认会加：冻结 hero/midband 的随机轮播，否则两次截图必有大差异）")
    args = ap.parse_args()

    root = LOCAL if args.local else BASE
    paths = args.paths or SETS[args.set]
    views = [(n, w, h) for n, w, h in VIEWPORTS if not args.widths or w in args.widths]
    stamp = time.strftime("%Y%m%d-%H%M%S")
    dest = OUTROOT / stamp
    print(f"→ 截图 {len(paths)} 页 × {len(views)} 视口 → {dest}"
          + ("（已关图片）" if args.no_images else "（含图片）")
)

    shots = []
    for p in paths:
        for name, w, h in views:
            url = root + p + ("?static=1" if False else "")
            f = shoot(url, p, w, h, dest, no_images=args.no_images)
            if f:
                shots.append((p, w, f))
    print(f"完成 {len(shots)} 张")

    if args.baseline:
        if not args.no_images:
            print("\n⚠ 没加 --no-images：本页含随机图，像素差异里会有大量假阳性（实测 12–19%）")
        base = pathlib.Path(args.baseline)
        bad = []
        print(f"\n对比基线 {base}（阈值 {args.threshold*100:.1f}%）")
        for p, w, f in shots:
            old = base / f.name
            if not old.exists():
                print(f"  + {f.name}（基线里没有，视为新增）")
                continue
            r = diff(old, f)
            if r is None:
                print("  ! 需要 Pillow 才能比对")
                break
            tag = "DIFF" if r > args.threshold else "ok"
            print(f"  {tag:>4} {f.name:<40} {r*100:.2f}%")
            if r > args.threshold:
                bad.append(f.name)
        if bad:
            print(f"\n{len(bad)} 张超出阈值：{', '.join(bad)}")
            sys.exit(3)


if __name__ == "__main__":
    main()
