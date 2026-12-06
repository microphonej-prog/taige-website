# -*- coding: utf-8 -*-
"""把本轮 5 页写入 F:/hermes/seo/ctr_done.csv（date,url,old_title,new_title）。"""
import csv

P = r'F:/hermes/seo/ctr_done.csv'
ROWS = [
 ('2026-12-06', 'https://taigetag.com/blog/clothing-tagging-gun-swift-tack-guide.html',
  '服裝吊牌槍與膠針：規格、面料安全與斷針管控 | TAGE',
  '吊牌槍與膠針選購：針長、針型與禁用面料 | TAGE'),
 ('2026-12-06', 'https://taigetag.com/blog/garment-label-sewing-defect-troubleshooting.html',
  '服裝標籤車縫缺陷排查：起皺、歪斜、起拱的成因與對策 | TAGE',
  '標籤車縫缺陷：起皺、歪斜、起拱 6 種對策 | TAGE'),
 ('2026-12-06', 'https://taigetag.com/en/blog/clothing-label-compliance-australia.html',
  'Australia & New Zealand Clothing Label Compliance Guide | TAGE',
  'Australia Clothing Labels: AS/NZS 1957 & ACCC Rules'),
 ('2026-12-06', 'https://taigetag.com/en/blog/leather-patch-labels.html',
  'Leather Patch Labels Guide: Real Leather, Faux Leather & PU | TAGE',
  'Leather Patch Labels: Real vs PU Leather, MOQ & Cost'),
 ('2026-12-06', 'https://taigetag.com/en/blog/underwear-label-guide.html',
  'Underwear Label Guide: Soft Satin Woven Labels vs Tagless Prints | TAGE',
  'Underwear Labels: Satin Woven vs Tagless Print'),
]

with open(P, 'a', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh)
    for r in ROWS:
        w.writerow(r)

rows = list(csv.DictReader(open(P, encoding='utf-8-sig')))
print('ctr_done 总行数:', len(rows))
print('本轮 2026-12-06 条数:', sum(1 for r in rows if r['date'] == '2026-12-06'))

todo = list(csv.DictReader(open(r'F:/hermes/seo/ctr_todo.csv', encoding='utf-8-sig')))
done = {r['url'].strip() for r in rows}
rem = [r for r in todo if r['url'].strip() not in done]
print('队列剩余:', len(rem))
for r in rem[:8]:
    print('  ', r['impressions'], r['avg_position'], r['url'])
