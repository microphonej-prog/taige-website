# -*- coding: utf-8 -*-
import io, re, sys

f = "_eco_b_20261125_1400.py"
s = io.open(f, encoding="utf-8").read()

NEW = {
    "en": "An ESG questionnaire asks three things: facility data, management systems and product carbon footprint. A trims manufacturer explains units and evidence.",
    "fr": "Un questionnaire ESG demande trois choses : données du site, systèmes de management et empreinte carbone produit. Un accessoiriste explique unités et preuves.",
    "es": "Un cuestionario ESG pregunta tres cosas: datos de planta, sistemas de gestión y huella de carbono de producto. Un fabricante explica unidades y pruebas.",
}
for lang, val in NEW.items():
    pat = re.compile(r'"%s": "[^"]*",' % lang)
    m = pat.search(s[s.index('"desc"'):s.index('"crumb"')])
    if not m:
        print("no match", lang); sys.exit(1)
    old = m.group(0)
    s = s.replace(old, '"%s": "%s",' % (lang, val), 1)
    print(lang, "old", len(old), "new desc len", len(val))

io.open(f, "w", encoding="utf-8", newline="").write(s)
