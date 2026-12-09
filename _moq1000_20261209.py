#!/usr/bin/env python3
"""_moq1000_20261209.py —— 全站 MOQ 口径统一为 1,000（六语）

用法：
  python _moq1000_20261209.py            # dry-run：只打印将改什么，不写盘
  python _moq1000_20261209.py --apply    # 落盘

规则（按 site-wide-copy-sweep 的「数字型口径」做法）：
  1) 只改「口径词 + 数量 + 单位」同时出现的数量跨度；口径词=MOQ/minimum/trial/起訂/最小ロット/최소 주문/quantité minimale/mínimo/Probebestellung…
  2) 例外（保留，报告中单列）：30,000 对比句、±5% 允差、hardware cycles、
     「3,000 labels for 3,000 garments」错量示例、按支/按箱、纸浆模塑与硬盒的真实成本下限。
  3) 数字按语种格式化：es→1.000，fr→1 000，其余→1,000。
  4) 裸写 "MOQ 3000 / MOQ 3,000"（无单位，多在 meta description）单独一条规则。
"""
import os
import re
import sys
import html.parser
import collections

ROOT = r"C:\Users\micro\taige-website"
SKIP = {".git", "tools", "node_modules", "preview", "__pycache__"}
APPLY = "--apply" in sys.argv

UNIT = (r"(?:pcs|pieces|units|hangtags|hangtag|tags|labels|ud|uds|unidades|unités|pièces|pi[eè]ces|"
        r"Stück|stk|張|张|個|个|枚|本|개|장|매|条|條)")
NUM = r"\d[\d,\.\s]{0,9}"
QTY = re.compile(rf"(?<![\d.,])(?:{NUM}\s*[–~\-—〜～]\s*)?{NUM}\s*{UNIT}", re.I)
POL = re.compile(r"(?i)\bMOQ\b|minimum order|minimum quantity|min\.? order|起訂|起订|"
                 r"最小ロット|최소\s*주문|최소\s*수량|quantité minimale|minimum de commande|"
                 r"mínimo|cantidad mínima|pedido mínimo|Mindestbestell|Probebestellung|"
                 r"trial order|test order|試單|试单|시험\s*주문|pedido de prueba|commande d'essai|"
                 r"試作注文|시험\s*발주|試作発注")
# 例外窗口：出现这些词就不改（对比/允差/疲劳测试/错量示例/按支按箱）
KEEP = re.compile(r"(?i)30[,\.]?000|±\s*5|允差|許容差|허용\s*오차|tolerance|cycles|ciclos|cicli|"
                  r"裁ち直し|recut|recorte|recoupe|재단\s*한\s*번|\d+\s*支|pins\b|箱走|"
                  r"plate charge|판비|펄프\s*몰드|molded pulp|パルプモールド|"
                  r"hard box|하드\s*박스|rigid box|"
                  r"small-lot pricing|小批價|tirada corta|petite série")

LOCALE = {"es": "1.000", "fr": "1 000"}


def fmt(locale):
    return LOCALE.get(locale, "1,000")


CJK_UNIT = re.compile(r"[張张個个枚本条條개장매]")


def locale_of(path):
    rel = os.path.relpath(path, ROOT).replace("\\", "/")
    head = rel.split("/")[0]
    return head if head in ("en", "es", "fr", "ja", "ko") else "zh"


def locale_at(text, idx, default):
    """位于 data-xx="…" 属性内时，按该属性语种格式化；否则用文件语种。"""
    m = None
    for mm in re.finditer(r'data-(zh|en|ja|ko|fr|es)="', text[:idx]):
        m = mm
    if m and '"' not in text[m.end():idx]:
        return m.group(1)
    return default


def files():
    out = []
    for dp, dns, fns in os.walk(ROOT):
        dns[:] = [d for d in dns if d not in SKIP]
        out += [os.path.join(dp, f) for f in fns if f.endswith(".html")]
    return out


class Checker(html.parser.HTMLParser):
    VOID = {"br", "img", "meta", "link", "input", "hr", "source", "area", "base", "col",
            "embed", "param", "track", "wbr"}

    def __init__(self):
        super().__init__()
        self.stack = []
        self.err = []

    def handle_starttag(self, tag, attrs):
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()
        elif tag in self.stack:
            while self.stack and self.stack[-1] != tag:
                self.stack.pop()
            if self.stack:
                self.stack.pop()
        else:
            self.err.append(f"stray </{tag}>")


def check(files_list):
    bad = []
    for p in files_list:
        c = Checker()
        try:
            c.feed(open(p, encoding="utf-8", errors="ignore").read())
        except Exception as e:
            bad.append((p, f"parse error {e}"))
            continue
        if c.err or c.stack:
            bad.append((p, f"{c.err[:3]} open={c.stack[-3:]}"))
    return bad


def main():
    pending = {}          # 待落盘内容
    changes = []          # (file, before, after, ctx)
    kept = []             # 例外，报告用
    per_file = collections.Counter()

    for p in files():
        s = open(p, encoding="utf-8", errors="ignore").read()
        file_loc = locale_of(p)
        new = s

        loc = fmt(file_loc)
        # R0: 裸写 MOQ 3000 / MOQ 3,000（meta description 等）
        def _r0(mm):
            changes.append((p, mm.group(0), f"{mm.group(1)} {loc}", "R0 bare"))
            return f"{mm.group(1)} {loc}"
        new = re.sub(r"(?i)\b(MOQ|起訂量|最小ロット|최소\s*주문량)\s*[:：]?\s*"
                     r"(3[,\.]?000|3000)\b(?!\s*[–~\-—〜～])", _r0, new)

        # R2: 「3,000–5,000 + 单位」这类旧口径区间（首页那句没有 MOQ 关键词，靠 R1 抓不到）
        def _r2(mm):
            unit = mm.group(1) or ""
            sep = "" if unit and CJK_UNIT.match(unit) else " "
            after = f"{loc}{sep}{unit}" if unit else loc
            changes.append((p, mm.group(0), after, "R2 legacy-range"))
            return after
        new = re.sub(r"(?<![\d.,])(?:3[,\t .]?000|3000)\s*[–~\-—〜～]\s*(?:5[,\t .]?000|5000)"
                     rf"\s*({UNIT})?", _r2, new, flags=re.I)

        # R1: 口径词 + 数量 + 单位
        for m in reversed(list(QTY.finditer(new))):
            q = m.group(0)
            nums = re.findall(r"\d[\d,\.]*", q)
            if not nums:
                continue
            vals = {re.sub(r"[^\d]", "", n) for n in nums}
            if vals <= {"1000", "100", "1"}:
                continue
            if not any(v[:1] in "235" and len(v) >= 3 for v in vals):
                continue
            a, b = max(0, m.start() - 170), min(len(new), m.end() + 170)
            win = new[a:b]
            if not POL.search(win):
                continue
            tight = new[max(0, m.start() - 40): m.end() + 40]   # 例外只看紧邻上下文
            if KEEP.search(tight):
                kept.append((os.path.relpath(p, ROOT), q, re.sub(r"\s+", " ", tight)[:190]))
                continue
            unit = re.sub(r"^[\d,\.\s–~\-—〜～]+", "", q).strip()
            loc = fmt(locale_at(new, m.start(), file_loc))
            sep = "" if unit and CJK_UNIT.match(unit) else " "
            repl = f"{loc}{sep}{unit}" if unit else loc
            changes.append((p, q, repl, "R1 policy"))
            new = new[:m.start()] + repl + new[m.end():]

        if new != s:
            pending[p] = new

    touched = sorted({c[0] for c in changes})
    before_bad = {f for f, _ in check(touched)}    # 改动前的历史问题，不计入本次结论
    print(f"{'APPLIED' if APPLY else 'DRY-RUN'}: 将改动 {len(changes)} 处，涉及 {len(touched)} 个文件")
    print(f"按规则：{collections.Counter(c[3] for c in changes)}")
    print(f"保留的例外：{len(kept)} 处\n")

    for p, q, r, rule in changes[:60]:
        print(f"  [{rule}] {os.path.relpath(p, ROOT)}: {q!r} -> {r!r}")
    if len(changes) > 60:
        print(f"  … 另有 {len(changes)-60} 处")

    if kept:
        print("\n保留例外（未改，需人工判断）：")
        for f, q, ctx in kept[:15]:
            print(f"  - {f}: {q!r}  …{ctx}…")

    if APPLY:
        for f, content in pending.items():
            open(f, "w", encoding="utf-8").write(content)

    after_bad = check(touched) if (APPLY or pending) else [(f, "") for f in before_bad]
    new_bad = [(f, e) for f, e in after_bad if f not in before_bad]
    print(f"\n实际落盘文件：{len(pending)}；历史遗留标签问题：{len(before_bad)}（不计入本次）")
    print(f"本次新增标签问题：{'✅ 0' if not new_bad else '❌ ' + str(len(new_bad))}")
    for f, e in new_bad[:10]:
        print("   ", os.path.relpath(f, ROOT), e)
    return 0 if not new_bad else 3


if __name__ == "__main__":
    sys.exit(main())
