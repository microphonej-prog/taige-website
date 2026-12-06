# -*- coding: utf-8 -*-
"""定位对齐②：把「美欧独立/成长品牌供应伙伴」表述同步到日/韩/法/西/繁中 的首页、产品页、关于页首屏"""
import pathlib, re, sys

R = pathlib.Path(r"C:\Users\micro\taige-website")
APPLY = "--apply" in sys.argv

HERO = {
 "ja": "ハングタグ、織りネーム、洗濯表示ラベル、梱包袋、印刷を、ひとつの供給パートナーで。初回サンプルからリピート発注まで、米国・欧州の独立系・成長ブランドのために。",
 "ko": "행택, 직조 라벨, 세탁 표시 라벨, 포장 봉투, 인쇄를 하나의 공급 파트너로. 첫 샘플부터 재주문까지, 미국·유럽의 독립·성장 브랜드를 위해.",
 "fr": "Un seul partenaire pour les étiquettes, labels, sacs et imprimés : du premier échantillon à la commande récurrente, pour les marques indépendantes et en croissance aux États-Unis et en Europe.",
 "es": "Etiquetas colgantes, tejidas, de cuidado, bolsas e impresión: un solo socio de suministro, de la primera muestra al pedido recurrente, para marcas independientes y en crecimiento en EE. UU. y Europa.",
 "zh": "吊牌、織嘜、洗水標、包裝袋與印刷，一個供應夥伴搞定——從首次打樣到返單，為美國與歐洲的獨立與成長型品牌而設。",
}
PROD = {
 "ja": "6つの製品ラインを、1社で。各ラインは明細見積、7〜10営業日のサンプル、出荷前検査まで——リピート発注を前提とするブランド向けに。",
 "ko": "6개 제품 라인을 한 곳에서. 항목별 견적, 7~10영업일 샘플, 출하 전 검사까지 — 재주문을 전제로 하는 브랜드에 맞춰.",
 "fr": "Six gammes de produits, un seul partenaire. Chaque gamme est chiffrée en détail, échantillonnée en 7 à 10 jours ouvrés et inspectée avant expédition — pensé pour les marques qui recommandent.",
 "es": "Seis líneas de producto, un solo socio. Cada línea se cotiza desglosada, se muestrea en 7 a 10 días laborables y se inspecciona antes de salir — pensado para marcas que repiten.",
 "zh": "六條產品線，一個夥伴。逐項報價、7–10 個工作日打樣、出貨前檢驗——為會返單的品牌而設。",
}
ABOUT = {
 "ja": "米国・欧州の独立系および成長ブランドに向けた、衣料副資材と包装の統合サプライパートナーです。",
 "ko": "미국·유럽의 독립 및 성장 브랜드를 위한 의류 부자재·포장 통합 공급 파트너입니다.",
 "fr": "Partenaire d'approvisionnement intégré en accessoires vestimentaires et emballages pour les marques indépendantes et en croissance aux États-Unis et en Europe.",
 "es": "Socio integrado de suministro de accesorios de vestir y embalajes para marcas independientes y en crecimiento en EE. UU. y Europa.",
 "zh": "為美國與歐洲的獨立與成長型品牌，提供服裝輔料與包裝的整合供應。",
}

def sub_once(path, pattern, repl, label, flags=re.S):
    p = R / path
    s = p.read_text(encoding="utf-8")
    new, n = re.subn(pattern, repl, s, count=1, flags=flags)
    if n != 1:
        print(f"!! {label}: 未匹配（{path}）"); return False
    if new != s:
        if APPLY: p.write_text(new, encoding="utf-8")
        print(f"OK  {label}"); return True
    print(f"--  {label}: 已是新文案"); return False

for lang in ("ja", "ko", "fr", "es"):
    d = f"{lang}/"
    # 首页 hero 副标题（hero section 内的第一个 <p>）
    sub_once(f"{d}index.html", r'(<section class="hero".*?<h1.*?</h1>\s*)<p[^>]*>.*?</p>',
             lambda m: m.group(1) + "<p>" + HERO[lang] + "</p>", f"{d}index.html hero")
    # 产品页开场
    sub_once(f"{d}products.html", r'(<h1>[^<]*</h1>\s*)<p[^>]*>.*?</p>',
             lambda m: m.group(1) + "<p>" + PROD[lang] + "</p>", f"{d}products.html opener")
    # 关于页首屏
    sub_once(f"{d}about.html", r'(<h1>[^<]*</h1>\s*)<p[^>]*>.*?</p>',
             lambda m: m.group(1) + "<p>" + ABOUT[lang] + "</p>", f"{d}about.html hero")

# 根目录（繁中，多语 data-*）：整块重建 <p>，避免只改中英造成语言切换后文案回退
DE = {"hero": "Ein Lieferpartner für Anhänger, Webetiketten, Pflegeetiketten, Beutel und Druck — vom ersten Muster bis zur Nachbestellung, für unabhängige und wachsende Modemarken in den USA und Europa.",
      "prod": "Sechs Produktlinien, ein Partner. Jede Linie wird einzeln kalkuliert, in 7–10 Werktagen gemustert und vor dem Versand geprüft — für Marken, die nachbestellen.",
      "about": "Integrierter Lieferpartner für Bekleidungszutaten und Verpackung für unabhängige und wachsende Marken in den USA und Europa."}
PT = {"hero": "Um parceiro de fornecimento para etiquetas, rótulos, sacos e impressos — do primeiro protótipo à recompra, para marcas independentes e em crescimento nos EUA e na Europa.",
      "prod": "Seis linhas de produto, um parceiro. Cada linha é cotada item a item, amostrada em 7 a 10 dias úteis e inspecionada antes do envio — pensada para marcas que recompram.",
      "about": "Parceiro integrado de fornecimento de aviamentos e embalagens para marcas independentes e em crescimento nos EUA e na Europa."}
EN = {"prod": "Six product lines, one partner. Every line is quoted line by line, sampled in 7–10 working days and inspected before it ships — built for brands that reorder.",
      "about": "An integrated garment trims and packaging supply partner for independent and growing brands in the US and Europe."}

BLOCKS = [
 ("index.html", "專注服裝吊牌、織嘜、洗水標、包裝袋、環保紙袋與宣傳手冊，整合從設計打樣到批量交付的完整配套，服務全球市場。",
  {"zh": HERO["zh"], "en": ("One supply partner for hang tags, woven labels, care labels, bags and print — "
                            "from first sample to repeat order, for independent and growing apparel brands in the US and Europe."),
   "ja": HERO["ja"], "ko": HERO["ko"], "fr": HERO["fr"], "es": HERO["es"], "de": DE["hero"], "pt": PT["hero"]}),
 ("products.html", "六大核心產品線，全部支持按需定製。",
  {"zh": PROD["zh"], "en": EN["prod"], "ja": PROD["ja"], "ko": PROD["ko"], "fr": PROD["fr"], "es": PROD["es"],
   "de": DE["prod"], "pt": PT["prod"]}),
 ("about.html", "一家專注於服裝輔料與包裝配套的整合服務企業。",
  {"zh": ABOUT["zh"], "en": EN["about"], "ja": ABOUT["ja"], "ko": ABOUT["ko"], "fr": ABOUT["fr"], "es": ABOUT["es"],
   "de": DE["about"], "pt": PT["about"]}),
]

for fn, old_zh, texts in BLOCKS:
    p = R / fn
    s = p.read_text(encoding="utf-8")
    pat = re.compile(r'<p data-zh="' + re.escape(old_zh) + r'"[^>]*>.*?</p>', re.S)
    if not pat.search(s):
        print(f"--  {fn}: 已是新文案或无 data-* 结构"); continue
    attrs = " ".join(f'data-{k}="{v}"' for k, v in texts.items())
    repl = f'<p {attrs}>{texts["zh"]}</p>'
    s2, n = pat.subn(repl, s, count=1)
    if APPLY: p.write_text(s2, encoding="utf-8")
    print(f"{'OK ' if APPLY else '将改'} {fn}: 重建 <p>（{len(texts)} 语）")
