import urllib.request, ssl, re, gzip, random
ctx = ssl.create_default_context()
def get(u):
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0", "Accept-Encoding": "gzip"})
    r = urllib.request.urlopen(req, timeout=45, context=ctx)
    d = r.read()
    if r.headers.get("Content-Encoding") == "gzip": d = gzip.decompress(d)
    return d.decode("utf-8", "ignore")
for u in ["https://taigetag.com/blog/seam-sealing-tape-waterproof-guide.html",
          "https://taigetag.com/blog/hang-tag-printing-defect-troubleshooting-guide.html"]:
    s = get(u + "?cb=%d" % random.randint(1000, 99999))
    t = re.search(r"<title[^>]*>(.*?)</title>", s, re.S)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
    hl = re.findall(r'hreflang="([^"]+)"', s)
    print(u.split("/")[-1])
    print("   title:", t.group(1).strip()[:80])
    print("   h1   :", re.sub(r"<[^>]+>", "", h1.group(1)).strip()[:60])
    print("   hreflang:", hl)
    print("   cards/links:", s.count("blog/index.html"))
