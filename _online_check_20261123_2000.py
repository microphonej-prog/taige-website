import urllib.request, ssl, re, gzip, io
ctx = ssl.create_default_context()
def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept-Encoding": "gzip"})
    r = urllib.request.urlopen(req, timeout=45, context=ctx)
    data = r.read()
    if r.headers.get("Content-Encoding") == "gzip":
        data = gzip.decompress(data)
    return r.status, data.decode("utf-8", "ignore")
SLUGS = ["seam-sealing-tape-waterproof-guide.html", "hang-tag-printing-defect-troubleshooting-guide.html"]
PRE = ["blog/", "en/blog/", "fr/blog/", "es/blog/", "ja/blog/", "ko/blog/"]
for s in SLUGS:
    for p in PRE:
        u = "https://taigetag.com/%s%s" % (p, s)
        try:
            st, body = get(u + "?cb=%d" % __import__("random").randint(1000, 99999))
            t = re.search(r"<title>([^<]*)", body)
            print("%d %-78s %s" % (st, u, (t.group(1)[:60] if t else "NO TITLE")))
        except Exception as e:
            print("ERR", u, type(e).__name__, e)
st, sm = get("https://taigetag.com/sitemap.xml?cb=1")
print("sitemap", st, "bytes", len(sm))
for s in SLUGS:
    print("sitemap hits", s, sm.count(s))
print("sitemap de/pt loc:", len(re.findall(r"<loc>https://taigetag\.com/(?:de|pt)/", sm)))
