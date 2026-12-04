# -*- coding: utf-8 -*-
"""A 层排名 9-11 三页提质：加 §FAQ（3 条，按 GSC 真实长尾词设计）+ FAQPage 结构化数据。
页面：luxury-hang-tag-guide / rib-knit-collar-cuff-guide / poly-bag-thickness-guide
"""
import json
import os

ROOT = r"C:\Users\micro\taige-website"
ANCHOR = "<h2>Related Articles</h2>"

PAGES = {
    "en/blog/luxury-hang-tag-guide.html": {
        "num": "10",
        "h2": "Frequently Asked Questions",
        "qa": [
            ("What paper weight (GSM) should a luxury hang tag use?",
             "For a tag with a presence in the hand, 400–600 gsm cotton or woodfree stock is the working range. Below 350 gsm a tag larger than roughly 5 cm starts to feel like packaging filler rather than a brand object, and above 700 gsm you begin paying for stiffness nobody perceives once the tag is strung. If the design carries foil over a large area, move to the upper half of the range: thin stock buckles under heat and the foil edge telegraphs the grain."),
            ("Does adding more foil and embossing make a tag look more expensive?",
             "Almost never. The tags that read as luxury use one dominant effect and then stop, usually hot foil on a single line of type or a blind emboss with no ink. Layering foil, spot UV and emboss on the same 4 cm area produces misregistration that the eye catches immediately, and it also doubles the reject rate at the die-cutter. What actually reads expensive is edge quality, consistent colour across the run, and a hole punched cleanly on centre."),
            ("What is the minimum order for custom luxury hang tags?",
             "Full custom work starts at 3,000–5,000 pieces per design, because foil dies, emboss plates and painted-edge jigs are one-off costs that only amortise at that volume. Sampling runs 5–7 days from artwork approval, mass production 12–18 days after sample sign-off. Sample fees are credited against the bulk order, so a test run is not money lost if you proceed."),
        ],
    },
    "en/blog/rib-knit-collar-cuff-guide.html": {
        "num": "6",
        "h2": "Frequently Asked Questions",
        "qa": [
            ("Ribbed or plain knit: which one holds its shape?",
             "Ribbed, and the gap widens with wear. Plain jersey stretches under load but has little memory, so a plain-knit neckline that fits on day one tends to sit open by the tenth wash. Rib recovers because the knit-and-purl columns pull back toward each other, which is why cuffs, collars and hems are almost always rib even when the body is jersey."),
            ("What is a 2x2 rib collar, and when should I specify it?",
             "2x2 means two knit stitches then two purl stitches, which makes a denser, stiffer fabric than 1x1 by a visible margin at the same yarn count. Specify 2x2 for heavyweight jersey, sweatshirt fleece and anything above roughly 240 gsm, where a 1x1 collar looks thin against the body. For lightweight tees, 1x1 gives a cleaner line and better drape."),
            ("How do I check rib recovery after washing?",
             "Mark 10 cm on the unstretched cuff, run five home-laundry cycles at 40 °C with tumble-dry low, then re-measure flat. Growth of 5% or less reads as acceptable in most European acceptance specs; above 8% the cuff is done. Keep one unwashed control sample from the same lot so you are measuring the fabric, not the measurement."),
        ],
    },
    "en/blog/poly-bag-thickness-guide.html": {
        "num": "6",
        "h2": "Frequently Asked Questions",
        "qa": [
            ("How do I choose poly bag thickness?",
             "Work back from what the bag has to survive, not from the cheapest option on the quote. Folded tees sit comfortably at 30–35 µm; denim and outerwear in the 40–50 µm range; anything above roughly 1.5 kg, or a bag that ships as the outer pack, wants 60 µm and up. Add one step if the goods travel by air, where pressure changes make thin film balloon and crease."),
            ("What does polybag gauge mean, and how does it convert to micron?",
             "Gauge in this trade usually means the Asian unit si, where 1 si = 10 µm = 0.01 mm; the Western mil is 25.4 µm. So a 4 si bag is 40 µm, and a 2 mil bag is about 50 µm. When a supplier quotes a number without a unit, ask which one they mean before comparing prices, because the same numeral can describe films almost 40% apart in thickness."),
            ("Why does the same micron feel different from two suppliers?",
             "Resin density, slip additives and the amount of regrind change how stiff and clear a film feels at identical thickness. A high-slip bag slides but looks dull; a low-density film at 40 µm can feel heavier than another supplier's 50 µm. Measure with a micrometer at three points per bag, and judge clarity against a printed sheet rather than against the bag itself."),
        ],
    },
}

for rel, cfg in PAGES.items():
    p = os.path.join(ROOT, rel.replace("/", os.sep))
    html = open(p, encoding="utf-8").read()
    if "FAQPage" in html:
        print("跳过:", rel)
        continue
    assert html.count(ANCHOR) == 1, (rel, "锚点不唯一")
    block = ['      <h2>%s. %s</h2>' % (cfg["num"], cfg["h2"]), ""]
    for q, a in cfg["qa"]:
        block += ["      <h3>%s</h3>" % q, "      <p>%s</p>" % a, ""]
    html = html.replace(ANCHOR, "\n".join(block) + "      " + ANCHOR)

    ld = {"@context": "https://schema.org", "@type": "FAQPage",
          "@id": "https://taigetag.com/%s#faq" % rel,
          "inLanguage": "en",
          "mainEntity": [{"@type": "Question", "name": q,
                          "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in cfg["qa"]]}
    assert html.count("</head>") == 1
    html = html.replace("</head>", '<script type="application/ld+json">\n%s\n</script>\n</head>' % json.dumps(ld, ensure_ascii=False, indent=1))
    open(p, "w", encoding="utf-8", newline="\n").write(html)
    print("写入:", rel, "| h3:", html.count("<h3"), "| FAQPage:", html.count("FAQPage"))
