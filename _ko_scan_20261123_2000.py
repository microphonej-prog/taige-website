import re, importlib
for mod in ("body_20261123_2000_a", "body_20261123_2000_b"):
    m = importlib.import_module(mod)
    texts = []
    for kind, val in m.BLOCKS:
        if kind == "table":
            for th in val["head"]:
                texts.append(th)
            for row in val["rows"]:
                texts.extend(row)
        elif kind == "ul":
            texts.extend(val)
        else:
            texts.append(val)
    texts.append(m.TITLE); texts.append(m.DESC); texts.append(m.H1); texts.append(m.CTA_P); texts.append(m.CTA_BTN)
    seen = set()
    for t in texts:
        v = t["ko"] if isinstance(t, dict) else t
        for mm in re.finditer(r"[\u4e00-\u9fff]+", v):
            ctx = v[max(0, mm.start()-25):mm.end()+25]
            if ctx in seen: continue
            seen.add(ctx)
            print(mod, "|", mm.group(0), "|", ctx.replace("\n"," "))
