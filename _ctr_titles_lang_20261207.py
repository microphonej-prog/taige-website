#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把 5 个页面的 title/description 同步到 5 个语种目录的静态页（只改这两行，不动其它）。"""
import re, html, importlib.util, sys

spec = importlib.util.spec_from_file_location("m", "_ctr_titles_20261207.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
DATA = m.DATA
LANGS = ["en", "fr", "es", "ja", "ko"]


def main():
    bad = []
    for path, d in DATA.items():
        slug = path.split("/", 1)[1]
        for lg in LANGS:
            lp = "%s/%s" % (lg, path)
            s = open(lp, "rb").read().decode("utf-8")
            orig = s
            # --- title ---
            tval = d["t"][lg]
            if tval is not None:
                mm = re.search(r'<title>(.*?)</title>', s, re.S)
                if not mm:
                    bad.append((lp, "no title")); continue
                old_t = mm.group(1)
                s = s[:mm.start()] + '<title>%s</title>' % html.escape(tval) + s[mm.end():]
            # --- description ---
            dval = d["d"][lg]
            if dval is None:
                print("%-4s %-56s changed=%s (desc kept)" % (lg, slug, s != orig))
                open(lp, "wb").write(s.encode("utf-8"))
                continue
            m2 = re.search(r'<meta name="description" content="([^"]*)">', s)
            if not m2:
                bad.append((lp, "no desc")); continue
            s = s[:m2.start()] + '<meta name="description" content="%s">' % html.escape(dval) + s[m2.start() + len(m2.group(0)):]
            open(lp, "wb").write(s.encode("utf-8"))
            # verify
            chk = open(lp, "rb").read().decode("utf-8")
            if tval is not None and chk.count(html.escape(tval)) != 1:
                bad.append((lp, "title verify %d" % chk.count(html.escape(tval))))
            if chk.count(html.escape(d["d"][lg])) != 1:
                bad.append((lp, "desc verify"))
            print("%-4s %-56s changed=%s" % (lg, slug, s != orig))
    print("\n问题:", bad if bad else "无")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
