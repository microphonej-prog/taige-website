import re, subprocess, os
SLUGS = ["japan-plastic-recycling-law-garment-packaging-bags.html", "bpa-free-thermal-price-ticket-guide.html"]
PRE = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]
OUT = "F:/hermes/cache/scratch"
for s in SLUGS:
    for p in PRE:
        url = "https://taigetag.com/%s%s" % (p, s)
        f = os.path.join(OUT, "v_%s_%s.html" % (p.strip("/").replace("/", "_"), s))
        r = subprocess.run(["curl", "-s", "--compressed", "-o", f, "-w", "%{http_code} %{size_download}",
                            url + "?cb=%d" % __import__("random").randint(10000, 99999)],
                           capture_output=True, text=True)
        code, size = (r.stdout or "0 0").split()[:2]
        title = ""
        if os.path.exists(f):
            s2 = open(f, encoding="utf-8", errors="ignore").read()
            m = re.search(r"<title[^>]*>(.*?)</title>", s2, re.S)
            title = (m.group(1).strip()[:60] if m else "NO TITLE")
            ni = "noindex" in s2
        else:
            ni = "?"
        print("%-4s %-6s %7s bytes noindex=%-5s %s" % (code, size, size, ni, title))
