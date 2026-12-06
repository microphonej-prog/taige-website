# -*- coding: utf-8 -*-
"""生成 2026-12-06 周报 HTML（数据均来自本周实际命令输出）。"""
import os, re, subprocess, html as H

os.chdir(r"C:\Users\micro\taige-website")
OUT = r"F:\hermes\cache\scratch\weekly_summary.html"

# ---- 真实数据：新增文章标题 ----
out = subprocess.run(['git', 'log', '--since=7 days ago', '--diff-filter=A', '--name-only', '--format=', '--', 'blog/*.html'],
                     capture_output=True, text=True, encoding='utf-8').stdout
files = sorted({l.strip() for l in out.splitlines() if l.strip().endswith('.html') and 'index' not in os.path.basename(l)})
posts = []
for f in files:
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<title[^>]*data-zh="([^"]*)"', s)
    t = m.group(1) if m else os.path.basename(f)
    t = t.replace('｜TAGE', '').replace(' | TAGE', '').strip()
    posts.append(t)

th = 'style="text-align:left;padding:9px 10px;background:#0f172a;color:#ffffff;font-size:12px;font-weight:600;border:1px solid #e2e8f0;"'
td = 'style="padding:8px 10px;font-size:13px;color:#1e293b;border:1px solid #e2e8f0;vertical-align:top;"'
tdc = 'style="padding:8px 10px;font-size:13px;color:#1e293b;border:1px solid #e2e8f0;text-align:center;vertical-align:top;"'
num = 'style="padding:8px 10px;font-size:13px;color:#f59e0b;font-weight:700;border:1px solid #e2e8f0;text-align:center;width:34px;"'
h2 = 'style="margin:26px 0 10px 0;font-size:15px;color:#0f172a;font-weight:700;border-left:3px solid #f59e0b;padding-left:9px;"'
p = 'style="margin:0 0 10px 0;font-size:14px;line-height:1.75;color:#334155;"'

def table(rows, head):
    s = '<table cellpadding="0" cellspacing="0" style="width:100%;border-collapse:collapse;margin:4px 0 6px 0;">'
    s += '<tr>' + ''.join(f'<th {th}>{c}</th>' for c in head) + '</tr>'
    s += ''.join(rows) + '</table>'
    return s

body = []

body.append(f'<p {p}><strong>周期：2026-11-29 ~ 2026-12-06</strong>　本周共 <strong>46 次提交</strong>，'
            '主线是三件事：按 SEO 整改方案把六个英文品类落地页建起来、把全站 MOQ 与交期口径统一、'
            '并对零展示薄页做了止血收缩（sitemap 3108→2992）。同时保持每日环保×辅料专题更新（30 篇新稿），'
            '另完成 CTR 优化 33 个页面、内链优化 10 篇 hub（带出 30 篇孤岛）、2 篇老文章升级。</p>')
body.append(f'<p style="margin:0 0 10px 0;font-size:13px;line-height:1.7;color:#b45309;background:#fffbeb;border:1px solid #fde68a;border-radius:6px;padding:10px 12px;">'
            '⚠️ 本周发现一项需下周优先处理的问题：12-04 止血批次把 <strong>30 篇本周新增文章的英文版</strong>也纳入了 noindex，'
            '英文主稿目前对英文搜索不可见（其中 24 篇仍留在 sitemap，信号互相冲突）。本报告最后一节给出处理建议。</p>')

# 1 完成的工作
body.append(f'<h2 {h2}>一、本周完成的工作</h2>')
rows = [
    ('品类落地页', '新建 6 个英文品类页：吊牌 /en/hang-tags.html（1,207 词）、织唛、洗水标、包装袋、纸袋、宣传册（各 900–1,000 词），均带 FAQPage 结构化数据', '6 页线上 200，sitemap 收录 6 条'),
    ('SEO 整改执行', '英文首页 title/description 按方案重写（56/141 字符）；六语 x-default 统一下沉到英文页', '英文首页摘要重写完成'),
    ('报价口径统一', '全站 MOQ 统一为每款 1,000 件（105 个页面、208 处表述）；交期统一打样 7–10 天 / 大货 15–25 天，仅保留有成本依据的例外（刀模贴纸 5,000、木竹板材下限）', '105 页一致，询盘口径不再矛盾'),
    ('薄页止血', '116 个零展示薄页加 noindex,follow 并移出 sitemap', 'sitemap 3108 → 2992'),
    ('每日内容', '环保×辅助辅料专题新增 30 篇中文主稿，fr/es/ja/ko 本地化闸门全 PASS；多语升级 ja/ko/es 各 1 篇', '30 篇 × 6 语'),
    ('CTR 优化', '33 个 GSC 高展示低点击页 title/description 重写（六语同步）', '7 个批次'),
    ('内链优化', '10 篇 hub 文章各补 3 条同主题内链', '30 篇孤岛文章获得首个入链'),
    ('老文章升级', '纸袋类型、吊牌纸张两篇补对比表 + 尺寸表 + 检查清单 + FAQ + FAQPage', '六语同步'),
    ('性能优化', 'hero/cta 背景与内页 banner 全部转 WebP + 移动端 900w 专用图 + hero preload；随机背景图改 JS 探测 WebP', 'banner 330–394KB → 45–96KB'),
    ('新页面', '新增 /videos.html（6 语种）：6 段产线实拍 + 文字说明 + VideoObject 结构化数据，about 页加入口', '线上可用'),
    ('修复', 'VideoObject 结构化数据（GSC 报 7 条缺失）、语言目录 poster 路径 404、移动端首屏品牌名韩文断行、x-default 指向', '见第六节'),
    ('文案合规', '英文全站移除 factory 归属表述（factory → production team，6 语种）', '对外口径与资质一致'),
]
body.append(table(['<tr>' + f'<td {tdc}>{H.escape(a)}</td><td {td}>{H.escape(b)}</td><td {tdc}>{H.escape(c)}</td></tr>' for a, b, c in rows],
                   ['类别', '内容', '结果']))

# 2 数据看板
body.append(f'<h2 {h2}>二、数据看板</h2>')
rows = [
    ('本周提交次数', '46 次', '—'),
    ('本周新增文章', '30 篇（中文主稿）', '中文文章累计 513 篇'),
    ('文章总数（各语种）', 'zh 513 / en·ja·ko·fr·es 各 511', '六语对齐'),
    ('sitemap URL 数', '2,998', '周初 3,108 → 止血 2,992 → 新增品类页 2,998'),
    ('已发布页数 en', '494 / 524', 'noindex 30 页'),
    ('已发布页数 ja', '516 / 518', 'noindex 2 页'),
    ('已发布页数 ko', '512 / 518', 'noindex 6 页'),
    ('已发布页数 fr', '497 / 518', 'noindex 21 页'),
    ('已发布页数 es', '486 / 518', 'noindex 32 页'),
    ('全站死链', '0 处（扫描 3,116 个页面）', '—'),
    ('线上可用性', '/、/en/、/ja/、/es/、/sitemap.xml 均 200；/de/ 为跳转桩 200', '无 5xx'),
]
body.append(table(['<tr>' + f'<td {td}>{H.escape(a)}</td><td {tdc}>{H.escape(b)}</td><td {tdc}>{H.escape(c)}</td></tr>' for a, b, c in rows],
                   ['指标', '本周数值', '备注 / 累计']))

# 3 内容产出
body.append(f'<h2 {h2}>三、本周内容产出（30 篇，专题：环保 × 辅料）</h2>')
prs = []
for i, t in enumerate(posts, 1):
    prs.append(f'<tr><td {num}>{i}</td><td {td}>{H.escape(t)}</td></tr>')
body.append(table(prs, ['#', '文章标题（繁中主稿）']))

# 4 语种覆盖
body.append(f'<h2 {h2}>四、各语种覆盖</h2>')
rows = [
    ('en', '494 / 524', '30 页 noindex（含本周新增英文主稿，见第六节）'),
    ('ja', '516 / 518', '新增 1 篇多语升级'),
    ('ko', '512 / 518', '新增 1 篇多语升级'),
    ('fr', '497 / 518', '每日 FAQ 同步更新'),
    ('es', '486 / 518', '新增 1 篇多语升级'),
]
body.append(table(['<tr>' + f'<td {tdc}>{a}</td><td {tdc}>{b}</td><td {td}>{c}</td></tr>' for a, b, c in rows],
                   ['语种', '已发布 / 总页数', '本轮情况']))
body.append(f'<p style="margin:6px 0 0 0;font-size:12px;color:#64748b;">de / pt 已于 2026-11-11 整体下线，现仅保留 10 个跳转桩，不再计入语种覆盖。</p>')

# 5 修复
body.append(f'<h2 {h2}>五、本周发现并修复的问题</h2>')
rows = [
    ('GSC 结构化数据建议', 'VideoObject 缺 name/uploadDate/thumbnailUrl，ItemList 内含空存根', '改 @id 引用、补 uploadDate 时区（+08:00）', '已修复'),
    ('语言目录 404', '/videos.html 在语言目录下 poster 路径失效', '修正相对路径', '已修复'),
    ('移动端版式', '韩文品牌名在 390px 首屏被拆行', 'hero h1 的 em 加 white-space:nowrap', '已修复'),
    ('索引信号', 'x-default 指向中文根页', '六语统一下沉英文页', '已修复'),
    ('抓取预算', '「已发现-尚未被索引」占比过高', '116 个零展示薄页 noindex 并移出 sitemap', '已执行（有副作用，见第六节）'),
]
body.append(table(['<tr>' + f'<td {td}>{H.escape(a)}</td><td {td}>{H.escape(b)}</td><td {td}>{H.escape(c)}</td><td {tdc}>{H.escape(d)}</td></tr>' for a, b, c, d in rows],
                   ['问题', '现象', '处理', '状态']))

# 6 下一步
body.append(f'<h2 {h2}>六、需关注与下周重点</h2>')
body.append('<ol style="margin:0 0 8px 18px;padding:0;font-size:14px;line-height:1.85;color:#334155;">'
            '<li><strong>【优先】恢复 30 篇新增文章的英文索引</strong>：12-04 止血批次以「零展示」为标准筛薄页，'
            '把刚上线 1–3 天、GSC 还没积累展示的英文主稿一并纳入。现状：30 篇英文页全部 noindex，其中 24 篇仍在 sitemap（指令冲突）、6 篇已被移出。'
            '处理：去掉这 30 页的 noindex、把 6 篇补回 sitemap，并把止血筛选口径改成「上线 ≥30 天且零展示」，避免下一批新稿重蹈。</li>'
            '<li><strong>新品类落地页的收录与排名观察</strong>：6 个英文品类页刚上线，下周看 GSC 收录状态与首轮展示（IndexNow 已提交）。</li>'
            '<li><strong>A 层 30 页提质继续</strong>：已有 EUDR 包装页 + 吊牌质感/罗纹领口/胶袋厚度 4 个样板，按「展示高、排名 9–20、字数偏低」继续推进。</li>'
            '<li><strong>CTR 优化收尾</strong>：本周已改 33 页，下周先复盘 CTR 变化再决定是否继续，避免同一页重复改。</li>'
            '<li><strong>de / pt 跳转桩到期决策</strong>：2026-11-11 下线，若按 1–2 个月保留，12 月中下旬到期，需确认是否物理删除。</li>'
            '<li><strong>内链继续</strong>：本周消灭 30 篇孤岛，仍有部分文章正文内链为 0。</li>'
            '</ol>')

html = '\n'.join(body)
open(OUT, 'w', encoding='utf-8', newline='\n').write(html)
print('written', OUT, len(html), 'chars; posts', len(posts))
