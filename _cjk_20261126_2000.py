import re, sys
ALLOW = ["江磊", "吳文潘", "吴文潘", "陳清港", "陈清港", "Lei Jiang", "Wenpan Wu", "Chen Qinggang"]
for f in sys.argv[1:]:
    s = open(f, encoding="utf-8").read()
    s = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", " ", s, flags=re.S)
    hits = []
    for m in re.finditer(r">([^<>]+)<", s):
        t = m.group(1)
        if re.search(r"[\u4e00-\u9fff]", t):
            t2 = t
            for a in ALLOW:
                t2 = t2.replace(a, "")
            if re.search(r"[\u4e00-\u9fff]", t2):
                hits.append(t.strip()[:40])
    print(f, "可见中文残留:", len(hits))
    for h in hits[:5]:
        print("   ", h)
