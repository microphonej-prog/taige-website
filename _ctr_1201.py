# -*- coding: utf-8 -*-
"""CTR 优化 2026-12-01：重写 5 个高展示低点击页的 <title> 与 meta description（各 6 语）。
只动 head 里的这两个元素，不碰正文/H1/CSS/JS/hreflang。
数据来源：GSC 2026-11-02~11-29 页面级导出（F:\\hermes\\seo\\gsc_ctr_20261201.json）
        + 查询×页面（F:\\hermes\\seo\\gsc_performance.csv）
"""
import re, html, sys

LANGS = ['zh', 'en', 'ja', 'ko', 'fr', 'es']

# 每页：{file: {'title': {lang: str}, 'desc': {lang: str}, 'why': str}}
PAGES = {
 'blog/garment-belly-band-guide.html': {
  'why': '查询「腰封」「腰封是什么」(pos 9-14)、paper band for packaging；意图=定义+选型',
  'title': {
    'zh': '腰封是什麼？服裝紙腰封尺寸、材質與印刷工藝',
    'en': 'Belly Band Labels: Sizes, Paper & Custom Printing',
    'ja': 'ベルトバンドとは？衣料用紙帯のサイズ・材質・印刷',
    'ko': '벨리 밴드란? 의류 종이 밴드 사이즈·소재·인쇄',
    'fr': 'Bande de ceinture : dimensions, papier et impression',
    'es': 'Banda de embalaje: medidas, papel e impresión',
  },
  'desc': {
    'zh': '腰封（紙束帶）是環繞摺疊成衣的包裝紙帶，能固定衣物並展示品牌。本文給出尺寸計算、紙張克重、印刷與環保選項，以及打樣、起訂量與驗收要點，幫服裝品牌與電商一次選對包裝腰條。',
    'en': 'A belly band wraps folded clothing and shows your brand. Size calculation, paper weight, printing and eco options, plus sampling and MOQ tips for brands.',
    'ja': '腰封（紙帯）は畳んだ衣料に巻く包装紙帯。サイズ計算、坪量の選び方、印刷加工、エコ素材、サンプル作成と最小ロットの要点を解説します。',
    'ko': '벨리 밴드(종이 밴드)는 접힌 의류를 감싸는 포장 띠입니다. 사이즈 계산, 평량 선택, 인쇄 가공, 친환경 소재, 샘플과 최소 주문량 요점을 정리했습니다.',
    'fr': 'La bande de ceinture entoure le vêtement plié et affiche la marque. Calcul des dimensions, grammage, impression, options éco, échantillons et MOQ.',
    'es': 'La banda de embalaje envuelve la prenda plegada y muestra la marca. Cálculo de medidas, gramaje, impresión, opciones eco, muestras y pedido mínimo.',
  },
 },
 'blog/hang-tag-size-guide.html': {
  'why': '「吊牌尺寸」pos 2.7/46 展示 CT4.3%；행택 사이즈 pos 3.5；タグ サイズ pos 10；意图=要具体尺寸数字',
  'title': {
    'zh': '吊牌尺寸表：90×50、70×30mm 規格與孔位',
    'en': 'Hang Tag Sizes: 90×50 & 70×30 mm Chart, Hole Punch',
    'ja': 'タグサイズ表：90×50mm・70×30mm と穴位置',
    'ko': '행택 사이즈표: 90×50mm·70×30mm 규격과 구멍 위치',
    'fr': "Taille d’étiquette : formats standard en cm et mm",
    'es': 'Medidas de etiqueta colgante: tabla en cm y mm',
  },
  'desc': {
    'zh': '吊牌尺寸怎麼選：90×50mm、70×30mm、50×50mm 常用規格表（cm／inch 對照）、克重搭配、打孔位置與安全邊距、異形模切與出血設定，附打樣建議。',
    'en': 'Hang tag size chart in cm and inches: 90×50, 70×30 and 50×50 mm, paper weight pairings, hole punch position, bleed margins, die-cut shapes and sampling.',
    'ja': 'タグの標準サイズ表（90×50mm、70×30mm、50×50mm、cm・インチ併記）、坪量との組み合わせ、穴位置と安全余白、異形型抜きの要点を解説します。',
    'ko': '행택 표준 사이즈표(90×50mm, 70×30mm, 50×50mm, cm·인치 병기), 평량 조합, 구멍 위치와 안전 여백, 이형 다이컷 요점을 정리했습니다.',
    'fr': "Tableau des formats d’étiquettes suspendues en cm et pouces : 90×50, 70×30, 50×50 mm, grammage, position du trou, fonds perdus et découpe à la forme.",
    'es': 'Tabla de medidas de etiquetas colgantes en cm y pulgadas: 90×50, 70×30, 50×50 mm, gramaje, posición del agujero, sangrado y troquel.',
  },
 },
 'blog/lining-fabric-selection-guide.html': {
  'why': 'es 版 44 展示 pos 7 零点击；查询 acetate / doublure taffetas；意图=材质对比怎么选',
  'title': {
    'zh': '里布怎麼選：滌塔夫、醋酸、銅氨與針織六類對比',
    'en': 'Lining Fabric: Taffeta vs Acetate vs Cupro Compared',
    'ja': '裏地の選び方：タフタ・アセテート・キュプラを比較',
    'ko': '안감 선택: 태피터·아세테이트·큐프라 비교',
    'fr': 'Doublure : taffetas, acétate ou cupro ?',
    'es': 'Forro: tafetán, acetato o cupro, ¿cuál elegir?',
  },
  'desc': {
    'zh': '里布選型：對比滌塔夫、尼龍塔夫、醋酸、銅氨、針織與色丁六類材質的手感、透氣、靜電與洗後表現，按西裝、風衣、裙裝、童裝倒推選型，給出克重與縮水率驗收口徑，附打樣建議。',
    'en': 'Compare taffeta, nylon, acetate, cupro, knit and satin linings: hand feel, breathability, static and washing behavior, plus weight and shrinkage specs.',
    'ja': 'タフタ・ナイロン・アセテート・キュプラ・ニット・サテンの裏地6種を、風合い・通気性・静電気・洗濯後の挙動で比較。用途別の選び方と目付・収縮率の基準。',
    'ko': '태피터·나일론·아세테이트·큐프라·니트·새틴 안감 6종을 촉감·통기성·정전기·세탁 후 상태로 비교하고, 용도별 선택과 평량·수축률 기준을 정리했습니다.',
    'fr': 'Comparatif des doublures taffetas, nylon, acétate, cupro, maille et satin : toucher, respirabilité, statique, lavage, choix par type de vêtement et retrait.',
    'es': 'Comparativa de forros tafetán, nailon, acetato, cupro, punto y satén: tacto, transpirabilidad, estática, lavado, elección por prenda y encogimiento.',
  },
 },
 'blog/apparel-trims-payment-terms-guide.html': {
  'why': 'en 版 36 展示 pos 10.2；查询「paper bag import payment terms」「0定金，出分付款」；意图=海外买家想知道定金/尾款怎么付',
  'title': {
    'zh': '輔料付款條件：30% 定金、T/T 與 Incoterms',
    'en': 'Trims Payment Terms: 30% Deposit, T/T & Incoterms',
    'ja': '副資材の支払条件：手付金 30%・T/T・Incoterms',
    'ko': '부자재 결제 조건: 계약금 30%·T/T·Incoterms',
    'fr': 'Paiement accessoires : acompte 30 %, T/T, Incoterms',
    'es': 'Pago de accesorios: anticipo 30%, T/T e Incoterms',
  },
  'desc': {
    'zh': '輔料付款條件怎麼談：定金 30% 起與尾款比例、T/T 與信用證對比、EXW／FOB／CIF／DDP 責任劃分、驗貨放款與匯率稅費，附合同條款清單，一次寫清楚避免扯皮。',
    'en': 'Trims order payment: 30% deposit, T/T vs L/C, EXW, FOB, CIF and DDP responsibility, inspection-based payment release, FX and duty costs, and contract checklist.',
    'ja': '副資材発注の支払条件：手付金30%と残金の比率、T/Tと信用状の比較、EXW／FOB／CIF／DDPの責任分担、検品後の支払いと為替・関税まで解説します。',
    'ko': '부자재 발주 결제 조건: 계약금 30%와 잔금, T/T와 신용장 비교, EXW／FOB／CIF／DDP 책임 구분, 검품 후 지급과 환율·관세까지 정리했습니다.',
    'fr': "Paiement des commandes d’accessoires : acompte de 30 %, T/T ou L/C, responsabilités EXW, FOB, CIF et DDP, paiement après inspection, change et droits.",
    'es': 'Pago de pedidos de accesorios: anticipo del 30 %, T/T o carta de crédito, EXW, FOB, CIF y DDP, pago tras inspección, divisas y aranceles.',
  },
 },
 'blog/textile-phenolic-yellowing-guide.html': {
  'why': '34 展示 pos 5.5 零点击；原标题偏学术（Phenolic Yellowing），改成「白标为什么发黄」的口语意图 + ISO 105-X18',
  'title': {
    'zh': '白色織嘜為何發黃？BHT 酚黃變與 ISO 105-X18',
    'en': 'White Labels Turning Yellow: BHT & ISO 105-X18',
    'ja': '白い織りラベルが黄ばむ原因：BHT と ISO 105-X18',
    'ko': '흰색 직조 라벨이 노래지는 이유: BHT·ISO 105-X18',
    'fr': 'Étiquettes blanches qui jaunissent : BHT et ISO 105-X18',
    'es': 'Etiquetas blancas que amarillean: BHT e ISO 105-X18',
  },
  'desc': {
    'zh': '白色織嘜、洗水標在倉庫放幾週就發黃？拆解 BHT 與 NOx 造成的酚黃變、無酚膠袋與紙包裝怎麼選、倉儲溫溼度控制，以及 ISO 105-X18 測試與 4 級驗收。',
    'en': 'Why white woven and care labels yellow in storage: BHT from packaging film plus NOx, BHT-free bags, storage control, and ISO 105-X18 testing to grade 4.',
    'ja': '白い織りラベルや洗濯表示ラベルが倉庫で黄ばむ原因を解説。包装フィルムのBHTとNOxの反応、BHTフリー袋と紙包装、温湿度管理、ISO 105-X18試験の4級目安。',
    'ko': '흰색 직조 라벨과 세탁 표시 라벨이 창고에서 노래지는 이유. 포장 필름의 BHT와 NOx 반응, BHT-free 비닐과 종이 포장, 온습도 관리, ISO 105-X18 시험 4급 기준.',
    'fr': 'Pourquoi les étiquettes blanches jaunissent en stock : BHT des films et NOx, sacs sans BHT, contrôle du stockage et essai ISO 105-X18 au niveau 4.',
    'es': 'Por qué amarillean las etiquetas blancas en almacén: BHT del film y NOx, bolsas sin BHT, control del almacenaje y ensayo ISO 105-X18 grado 4.',
  },
 },
}


def esc(v):
    return v.replace('&', '&amp;').replace('"', '&quot;')


def build_title(d):
    attrs = ' '.join('data-%s="%s"' % (l, esc(d[l])) for l in LANGS)
    return '<title %s>%s</title>' % (attrs, esc(d['zh']).replace('&amp;', '&amp;'))


def build_desc(d):
    lines = ['<meta name="description" data-%s="%s"' % (LANGS[0], esc(d[LANGS[0]]))]
    for l in LANGS[1:]:
        lines.append('      data-%s="%s"' % (l, esc(d[l])))
    lines[-1] = lines[-1] + '>'
    # 把 content 追加到最后一行
    lines[-1] = lines[-1][:-1] + '\n      content="%s">' % esc(d['zh'])
    return '\n'.join(lines)


def main(dry=True):
    ok = True
    for f, spec in PAGES.items():
        s = open(f, encoding='utf-8', newline='').read()
        old_t = re.search(r'<title\b[^>]*>.*?</title>', s, re.S)
        old_d = re.search(r'<meta name="description"[^>]*>', s, re.S)
        assert old_t and old_d, f
        new_t = build_title(spec['title'])
        new_d = build_desc(spec['desc'])
        # 长度校验（按未转义可见字符计）
        t_en = len(spec['title']['en']); t_zh = len(spec['title']['zh'])
        d_en = len(spec['desc']['en']); d_zh = len(spec['desc']['zh'])
        flags = []
        if t_en > 60: flags.append('EN-TITLE>60(%d)' % t_en)
        if t_zh > 30: flags.append('ZH-TITLE>30(%d)' % t_zh)
        if not (150 <= d_en <= 160): flags.append('EN-DESC=%d' % d_en)
        if not (80 <= d_zh <= 120): flags.append('ZH-DESC=%d' % d_zh)
        print('%-52s T zh=%2d en=%2d | D zh=%3d en=%3d %s' % (
            f.split('/')[-1], t_zh, t_en, d_zh, d_en, ('⚠ ' + ','.join(flags)) if flags else ''))
        if flags: ok = False
        if not dry:
            s2 = s[:old_t.start()] + new_t + s[old_t.end():]
            m = re.search(r'<meta name="description"[^>]*>', s2, re.S)
            s2 = s2[:m.start()] + new_d + s2[m.end():]
            assert s2.count('data-zh="') == s.count('data-zh="'), f
            open(f, 'w', encoding='utf-8', newline='').write(s2)
    print('length check:', 'PASS' if ok else 'FAIL')
    return ok


if __name__ == '__main__':
    dry = '--apply' not in sys.argv
    print('DRY RUN' if dry else 'APPLY')
    ok = main(dry)
    sys.exit(0 if ok else 1)
