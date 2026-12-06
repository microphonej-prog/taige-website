import re
LANGS = ["en", "fr", "es", "ja", "ko"]
SLUGS = ["seam-sealing-tape-waterproof-guide", "hang-tag-printing-defect-troubleshooting-guide"]
ALLOW = ["江磊", "吳文潘", "吴文潘", "陳清港", "陈清港", "Lei Jiang", "Wenpan Wu", "Chen Qinggang", "泰閣", "东莞", "東莞", "中国", "중국", "広東", "虎門", "虎门"]
for slug in SLUGS:
    for l in LANGS:
        f = "%s/blog/%s.html" % (l, slug)
        s = open(f, encoding="utf-8").read()
        s2 = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", " ", s, flags=re.S)
        bad = []
        for m in re.finditer(r">([^<>]+)<", s2):
            t = m.group(1)
            if re.search(r"[\u4e00-\u9fff]", t):
                if any(a in t for a in ALLOW):
                    continue
                bad.append(t.strip()[:60])
        # hreflang de/pt 不得出现
        dp = re.findall(r'hreflang="(de|pt)[^"]*"', s)
        print("%-6s %-52s 中文残留=%d %s  hreflang(de/pt)=%d" % (l, slug, len(bad), bad[:3], len(dp)))
