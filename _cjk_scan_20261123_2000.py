import re, importlib
SL = ["seam-sealing-tape-waterproof-guide", "hang-tag-printing-defect-troubleshooting-guide"]
for mod in ("body_20261123_2000_a", "body_20261123_2000_b"):
    m = importlib.import_module(mod)
    texts = []
    for kind, val in m.BLOCKS:
        if kind == "table":
            texts.extend(val["head"])
            for row in val["rows"]: texts.extend(row)
        elif kind == "ul": texts.extend(val)
        else: texts.append(val)
    texts += [m.TITLE, m.DESC, m.H1, m.CTA_P, m.CTA_BTN]
    for lang in ("fr", "es"):
        n = 0
        for t in texts:
            v = t[lang] if isinstance(t, dict) else t
            for mm in re.finditer(r"[\u4e00-\u9fff]+", v):
                n += 1
                print(mod, lang, "|", mm.group(0), "|", v[max(0,mm.start()-20):mm.end()+20])
        print(mod, lang, "CJK 命中", n)
