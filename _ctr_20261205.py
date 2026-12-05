# -*- coding: utf-8 -*-
"""CTR 优化 2026-12-05：重写 5 个高展示低点击页的 <title> 与 meta description（各 6 语）。
只动 head 里的这两个元素，不碰正文 / H1 / CSS / JS / hreflang。
数据来源：GSC 页面级导出（F:\\hermes\\seo\\gsc_ctr_20261201.json + ctr_todo.csv）
        + 按页查询明细（searchanalytics dimensionFilter page=equals，2026-08-01~12-03）
用法：python _ctr_20261205.py            # 预演（只打印长度与差异摘要）
      python _ctr_20261205.py --apply    # 落盘
      python _ctr_20261205.py --sitemap  # 把这 30 个 URL 的 lastmod 刷到 2026-12-05
"""
import re, sys

TODAY = '2026-12-05'
LANGS = ['zh', 'en', 'ja', 'ko', 'fr', 'es']

PAGES = {
 'blog/poly-bag-seal-types.html': {
  'why': 'es 版 26 展示 pos 5.7 零点击；相关查询 봉투 밀봉 / type de fermeture sac / 封口袋尺寸；意图=封口方式选型对比',
  'title': {
    'zh': '膠袋封口方式：自封、平口、拉鍊袋怎麼選',
    'en': 'Poly Bag Seal Types: Self-Seal vs Zipper vs Flat',
    'ja': 'ポリ袋の封口6方式：セルフシール・平袋・チャック袋',
    'ko': '비닐봉투 밀봉 6방식: 자체 접착·평대·지퍼백 선택법',
    'fr': 'Types de fermeture de sacs plastique : lequel choisir',
    'es': 'Cierre de bolsas de plástico: 6 tipos y cuál elegir',
  },
  'desc': {
    'zh': '服裝膠袋六種封口方式對比：自封袋、平口袋、貼骨袋、拉鍊袋與防靜電袋，從保護性、複用性到包裝線效率逐項比較，附按服裝品類的選型建議、印刷與打孔注意事項及打樣驗收要點。',
    'en': 'Six poly bag closures for garments — self-seal, flat, bone, zipper and antistatic — compared on protection, reuse and packing speed, with category tips.',
    'ja': '衣料用ポリ袋の封口6方式（セルフシール・平袋・粘着チャック・チャック・帯電防止）を保護性・再利用性・包装効率で比較。衣料カテゴリー別の選び方と印刷・穴あけの注意点も解説します。',
    'ko': '의류 비닐봉투 밀봉 6방식(자체 접착·평대·점착 지퍼·지퍼·정전기 방지)을 보호성·재사용성·포장 효율로 비교하고, 의류 카테고리별 선택과 인쇄·타공 주의점을 정리했습니다.',
    'fr': "Six fermetures de sacs pour vêtements — autosellable, plat, soudé, zip et antistatique — comparées sur la protection, la réutilisation et la vitesse d'ensachage.",
    'es': 'Seis cierres para bolsas de ropa —autosellable, plano, termosellado, cremallera y antiestático— comparados en protección, reutilización y velocidad de envasado.',
  },
 },
 'blog/clothing-label-compliance-china.html': {
  'why': 'ja 版查询「中国 洗濯表示」13 展示 pos 10.1、「洗濯表示 中国」11 展示 pos 9.8 零点击；en 版 gb18401 / gb/t 8685；意图=中国标签强制项清单',
  'title': {
    'zh': '中國服裝標籤：GB 5296.4 標註項目與洗滌符號',
    'en': 'China Clothing Labels: GB 5296.4 Checklist & Care Symbols',
    'ja': '中国 洗濯表示の必須項目：GB 5296.4・GB 18401 早見表',
    'ko': '중국 의류 라벨: GB 5296.4 표시 항목과 세탁 기호',
    'fr': 'Vendre en Chine : étiquettes GB 5296.4 et GB 18401',
    'es': 'Etiquetas para vender en China: GB 5296.4 y GB 18401',
  },
  'desc': {
    'zh': '在中國銷售或進口的服裝，標籤該標什麼？GB 5296.4、GB 18401、GB/T 8685 逐條清單：號型、纖維成分、安全類別 A／B／C 與洗滌符號寫法，附吊牌與洗水標分工。',
    'en': 'What China requires on garment labels: GB 5296.4, GB 18401 and GB/T 8685 clause by clause — sizing codes, fibre content, safety class and care symbols.',
    'ja': '中国で販売する衣料に必要な洗濯表示とラベル：GB 5296.4・GB 18401・GB/T 8685 の必須項目をチェックリスト化。号型・繊維組成・安全区分・洗濯記号の書き方と印字位置を解説します。',
    'ko': '중국에서 판매하는 의류의 세탁 표시와 라벨: GB 5296.4·GB 18401·GB/T 8685 필수 항목을 체크리스트로 정리했습니다. 호수·섬유 조성·안전 등급·세탁 기호 표기법과 인쇄 위치를 설명합니다.',
    'fr': "Vendre en Chine : ce qu'imposent GB 5296.4, GB 18401 et GB/T 8685 sur les étiquettes — tailles, composition, classe de sécurité et symboles d'entretien.",
    'es': 'Vender en China: qué exigen GB 5296.4, GB 18401 y GB/T 8685 en las etiquetas — tallas, composición, clase de seguridad y símbolos de cuidado.',
  },
 },
 'blog/zdhc-mrsl-apparel-trims-guide.html': {
  'why': 'es 版 25 展示 pos 16.8 零点击；查询 zdhc mrsl (pos 6)、zdhc mrsl v3.1 (pos 7)、zdhc mrsl testing (pos 58.5)、mrsl是什麼；意图=是什么+要哪些文件',
  'title': {
    'zh': 'ZDHC MRSL 是什麼：v3.1 要求與客戶索要文件',
    'en': 'ZDHC MRSL v3.1: What It Is & Documents Brands Ask',
    'ja': 'ZDHC MRSL とは：v3.1 の要求事項と提出書類',
    'ko': 'ZDHC MRSL이란: v3.1 요건과 제출 서류',
    'fr': 'ZDHC MRSL v3.1 : ce qu’exige une marque, documents',
    'es': 'ZDHC MRSL v3.1: qué exige la marca y qué documentos',
  },
  'desc': {
    'zh': 'ZDHC MRSL 與品牌 RSL 有何不同？v3.1 受限物質清單、輔料哪些工序會碰到化學品、Gateway 符合等級與 Higg FEM 的關係，以及客戶最常索要的四份文件與一年內能落地的六件事。',
    'en': 'ZDHC MRSL v3.1 explained: how MRSL differs from a brand RSL, which trims processes touch restricted chemicals, Gateway levels and the four files brands ask for.',
    'ja': 'ZDHC MRSL とブランド RSL の違い、制限物質に触れる工程、ZDHC Gateway の適合等級、Higg FEM との関係、顧客が求める4つの書類と1年で実行できる6項目を解説します。',
    'ko': 'ZDHC MRSL과 브랜드 RSL의 차이, 제한 물질에 닿는 공정, ZDHC Gateway 적합 등급, Higg FEM과의 관계, 고객이 요구하는 네 가지 서류와 1년 내 실행할 여섯 가지를 정리했습니다.',
    'fr': "MRSL ou RSL de marque ? Guide ZDHC MRSL v3.1 : procédés concernés, niveaux de conformité du Gateway, Higg FEM et les quatre dossiers réclamés par les marques.",
    'es': '¿MRSL o RSL de marca? Guía ZDHC MRSL v3.1: procesos implicados, niveles de conformidad del Gateway, Higg FEM y los cuatro documentos que piden las marcas.',
  },
 },
 'blog/hang-tag-plastic-fastener-guide.html': {
  'why': 'fr 版 25 展示 pos 8.1 零点击；查询 attache plastique pour etiquette (6 展示 pos 7)、attache etiquette plastique (pos 7)、marquage connecteur plastique；ja 一番短いタグピン (pos 12)；意图=类型+长度',
  'title': {
    'zh': '吊牌膠針：T 型針、環形針與孔徑怎麼選',
    'en': 'Hang Tag Fasteners: T-Pins vs Loop Pins, Length & Hole',
    'ja': 'タグピンの長さと種類：最短ピン・穴径・タグガン',
    'ko': '행택 핀 길이와 종류: 최단 핀·구멍 지름·태깅건',
    'fr': 'Attache plastique pour étiquette : types et longueurs',
    'es': 'Fijaciones para etiquetas: pincho T, presilla y taladro',
  },
  'desc': {
    'zh': '吊牌膠針怎麼選：T 型針與環形針的差異、針長按「吊牌長度＋面料厚度＋餘量」推算、孔心距邊至少 6 mm，以及可降解膠針替代方案與吊牌槍驗收要點，避免斷針與脫落。',
    'en': 'Choose plastic hang tag fasteners: T-pins vs loop pins, how to size pin length, the 6 mm hole-to-edge rule, tagging-gun tips and biodegradable options.',
    'ja': 'タグ用ピンの選び方：T型ピンとループピンの違い、ピン長の算出方法、穴中心から端まで最低6 mmの目安、生分解性ピンなどの代替案とタグガンの要点を解説します。',
    'ko': '행택 핀 선택법: T형 핀과 루프 핀의 차이, 핀 길이 계산법, 구멍 중심에서 가장자리까지 최소 6 mm 기준, 생분해성 핀 대안과 태깅건 요점을 정리했습니다.',
    'fr': "Attache plastique pour étiquette : T ou boucle, calcul de la longueur de pointe, la règle des 6 mm au bord, pistolet et alternatives biodégradables.",
    'es': 'Fijaciones plásticas para etiquetas: pincho T o presilla, cómo calcular la longitud, la regla de 6 mm al borde, pistola y alternativas biodegradables.',
  },
 },
 'blog/ribbon-trims-guide.html': {
  'why': 'es 版 24 展示 pos 7.4 零点击；查询 tipos de cintas para lazos (pos 7)、cinta para lazos como se llama (pos 10)；fr rubans spécifiques；意图=丝带种类叫什么、怎么选',
  'title': {
    'zh': '服裝絲帶緞帶：五種材質、寬度與印字怎麼選',
    'en': 'Ribbon Trims: Satin, Grosgrain, Organza & Width Guide',
    'ja': 'リボン・テープ副資材：素材5種と幅・印刷の選び方',
    'ko': '리본·테이프 부자재: 소재 5종과 폭·인쇄 선택법',
    'fr': 'Types de rubans et galons : satin, gros-grain, organza',
    'es': 'Tipos de cintas para lazos: satén, grosgrain, organza',
  },
  'desc': {
    'zh': '服裝絲帶與緞帶指南：四種用途各自的驗收指標、緞帶與羅紋帶等五種材質對比、寬度與洗後縮水換算、印字工藝與耐洗要求，附可直接複製的詢價清單與打樣、收邊驗收要點，詢價可一次問清。',
    'en': 'Ribbon trims guide: four use cases and their own acceptance criteria, five weaves compared, width and wash shrinkage, printing and a ready-to-copy enquiry list.',
    'ja': '衣料用リボン・テープの副資材ガイド。4つの用途別の検収指標、5素材の織り方比較、幅と洗濯収縮の換算、印刷方法と耐洗濯性、そのまま使える見積り依頼リストをまとめました。',
    'ko': '의류 리본·테이프 부자재 가이드. 용도별 검수 지표, 다섯 소재의 직조 비교, 폭과 세탁 수축 환산, 인쇄 방식과 내세탁성, 바로 쓰는 견적 요청 리스트를 정리했습니다.',
    'fr': "Rubans et galons : critères d'acceptation par usage, cinq matières comparées, largeur et retrait au lavage, impression et liste de demande de prix prête à copier.",
    'es': 'Lazos y cintas: criterios de aceptación por uso, cinco materiales comparados, ancho y encogimiento tras lavado, impresión y lista de cotización lista para copiar.',
  },
 },
}


def esc(v):
    return v.replace('&', '&amp;').replace('"', '&quot;')


def build_title(d):
    attrs = ' '.join('data-%s="%s"' % (l, esc(d[l])) for l in LANGS)
    return '<title %s>%s</title>' % (attrs, esc(d['zh']))


def build_desc(d):
    lines = ['<meta name="description" data-%s="%s"' % (LANGS[0], esc(d[LANGS[0]]))]
    for l in LANGS[1:]:
        lines.append('      data-%s="%s"' % (l, esc(d[l])))
    lines[-1] += '\n      content="%s">' % esc(d['zh'])
    return '\n'.join(lines)


def check_lengths(spec):
    t, d = spec['title'], spec['desc']
    flags = []
    if len(t['en']) > 60:
        flags.append('EN-TITLE>60(%d)' % len(t['en']))
    if len(t['zh']) > 30:
        flags.append('ZH-TITLE>30(%d)' % len(t['zh']))
    if not (150 <= len(d['en']) <= 160):
        flags.append('EN-DESC=%d' % len(d['en']))
    if not (80 <= len(d['zh']) <= 120):
        flags.append('ZH-DESC=%d' % len(d['zh']))
    return flags


def apply_titles():
    ok = True
    for f, spec in PAGES.items():
        s = open(f, encoding='utf-8', newline='').read()
        old_t = re.search(r'<title\b[^>]*>.*?</title>', s, re.S)
        old_d = re.search(r'<meta name="description"[^>]*>', s, re.S)
        assert old_t and old_d, f
        flags = check_lengths(spec)
        print('%-48s T zh=%2d en=%2d | D zh=%3d en=%3d %s' % (
            f.split('/')[-1], len(spec['title']['zh']), len(spec['title']['en']),
            len(spec['desc']['zh']), len(spec['desc']['en']),
            ('⚠ ' + ','.join(flags)) if flags else 'OK'))
        if flags:
            ok = False
        if not flags and APPLY:
            s2 = s[:old_t.start()] + build_title(spec['title']) + s[old_t.end():]
            m = re.search(r'<meta name="description"[^>]*>', s2, re.S)
            s2 = s2[:m.start()] + build_desc(spec['desc']) + s2[m.end():]
            assert s2.count('data-zh="') == s.count('data-zh="'), f
            assert '<title' in s2 and '</title>' in s2
            open(f, 'w', encoding='utf-8', newline='').write(s2)
    print('length check:', 'PASS' if ok else 'FAIL')
    return ok


def bump_sitemap():
    s = open('sitemap.xml', encoding='utf-8', newline='').read()
    hit = 0
    for f in PAGES:
        slug = f.split('/')[-1]
        for pre in ['', 'en/', 'ja/', 'ko/', 'fr/', 'es/']:
            url = 'https://taigetag.com/%sblog/%s' % (pre, slug)
            pat = re.compile(r'(<loc>%s</loc>\s*<lastmod>)[^<]*(</lastmod>)' % re.escape(url))
            s, n = pat.subn(lambda m: m.group(1) + TODAY + m.group(2), s)
            hit += n
            if n == 0:
                print('  ! 未命中:', url)
    if APPLY:
        open('sitemap.xml', 'w', encoding='utf-8', newline='').write(s)
    print('sitemap lastmod 命中:', hit, '/ 30')


if __name__ == '__main__':
    APPLY = '--apply' in sys.argv
    print('APPLY' if APPLY else 'DRY RUN')
    ok = apply_titles()
    if ok:
        bump_sitemap()
    sys.exit(0 if ok else 1)
