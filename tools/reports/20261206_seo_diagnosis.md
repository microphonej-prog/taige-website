# taigetag.com 海外 SEO 诊断报告（Phase 1）

生成 2026-12-06 ｜ 数据源：GSC API（sc-domain:taigetag.com）、线上页面实测、仓库全量扫描
对应《TAGE 海外 SEO 与 Google 自然流量增长整改方案》阶段 1「诊断」交付物

---

## 一、结论（先看这 6 条）

1. **不是技术故障**：60 页随机抽样全部 200、canonical 全自指、0 个 sitemap 内 noindex、JSON-LD 100% 存在、hreflang 六语互指完整、http/www/无斜杠三种入口全部单跳 301 到 `https://taigetag.com`。
2. **是站级排名塌陷**：11-27 起展示从 1,271 掉到 42，平均排名 8.9 → 30，六个语种、六个主要国家同步下跌，975 个有展示页降到 170 个。URL Inspection 显示首页/内页仍为 `Submitted and indexed`。
3. **时间点对得上 2026 年 11 月核心更新（11-10 ～ 11-24）的滞后处罚**：SEJ 将该更新定性为 "Panda-style"，主要压掉"没有超出答案引擎所能生成的通用内容"与模板化的规模化页面。本站 2,992 页里有 1,432 页 90 天零展示，且长期以每天 2 篇 × 6 语种 = 12 页的节奏批量上稿——这是最吻合的风险特征。
4. **美国市场已被清零**：11-25 ～ 12-05 美国点击 0（上一窗口 15），美国展示 351（上一窗口 1,465）。方案把美国定为主战场，目前该市场自然搜索为零。
5. **方案里要求的转化基础设施完全不存在**：全站 0 处 GA4 / GTM 代码，询盘表单无任何事件埋点，`form_submit` / `whatsapp_click` / `quote_click` 一个都测不到。
6. **方案第三章设想的页面结构一个都不存在**：`/en/products/`、`/en/hang-tags/`、`/en/woven-labels/`、`/en/care-labels/`、`/en/apparel-packaging-bags/`、`/en/custom-paper-bags/`、`/en/production-capabilities/`、`/en/quality-control/`、`/en/case-studies/` 等 12 个规划 URL 全部 404。现有是扁平结构：`/en/products.html`、`/en/about.html`、`/en/contact.html`，六大品类没有独立落地页（11-27 建过三个英文品类深页，当天即回滚）。

---

## 二、流量数据（三窗口对比，按方案第五章口径）

| 窗口 | 点击 | 展示 | CTR | 美国点击 | 美国展示 |
|---|---|---|---|---|---|
| A 更新前 11-03～11-09 | 123 | 6,149 | 2.00% | 9 | 539 |
| B 更新期 11-10～11-24 | 255 | 15,624 | 1.63% | 15 | 1,465 |
| C 更新后 11-25～12-05 | 54 | 3,363 | 1.61% | **0** | 351 |

窗口 C 的 54 次点击里 44 次发生在 11-25、11-26 两天。**11-27 之后的 9 天合计：约 10 次点击、727 次展示。**

### 断崖日线（展示）

| 日期 | 11-24 | 11-25 | 11-26 | **11-27** | **11-28** | 11-29 | 11-30 | 12-01 | 12-02 | 12-03 | 12-04 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 展示 | 1,305 | 1,365 | 1,271 | **357** | **42** | 48 | 67 | 66 | 46 | 60 | 41 |
| 点击 | 31 | 23 | 21 | 8 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |

### 结构分布变化（上周 11-21～27 → 本周 11-28～12-04）

| 维度 | 上周 | 本周 |
|---|---|---|
| 有展示的页面 | 975 | 170 |
| 有展示的查询词 | 452 | 62 |
| 有展示的国家 | 147 | 55 |
| 语种展示占比 | en 2,128 / blog 1,722 / es 1,138 / ko 922 / ja 795 / fr 727 | 同比例同步萎缩 |

**判断依据**：展示与平均排名同时恶化 + 全语种全国家同步 + 页面仍被收录 → 排名信号问题，不是抓取/索引/CTR 问题。

---

## 三、技术 SEO 审计（方案第九章 11 项）

| 项目 | 审计方法 | 结果 |
|---|---|---|
| HTTPS / 主域名 | 实测 4 个入口 | ✅ http→https、www→non-www、无斜杠→斜杠，全部 301 单跳 |
| robots.txt | 实读 | ✅ `Allow: /`，声明两个 sitemap，无 Disallow |
| XML Sitemap | 解析 | ⚠️ 2,992 条有效（ja 516 / ko 512 / fr 497 / en 488 / blog 487 / es 486 / 其他 6），但 GSC 里「最后提交」仍是 2026-08-17，之后的增删未走 GSC 提交，只靠 IndexNow |
| Canonical | 60 页抽样 | ✅ 100% 自指，无跨语言错误 canonical |
| Hreflang | 六语首页互指校验 | ✅ 双向完整（改前 x-default 指向繁中根页，已按方案改为指向 `/en/`） |
| 301 重定向链 | 抽查 | ✅ 未见多跳 |
| 404 / 5xx | sitemap 随机 60 页 + 12 个规划 URL | ✅ sitemap 内 0 个非 200；规划 URL 全 404（属"未建"，非"失效"） |
| Mobile | 2026-11 Lighthouse 基线 | ✅ 首页移动端性能 0.89、LCP 2.9s、CLS 0 |
| Core Web Vitals | 同上 | ✅ TBT 0ms；背景图已 WebP 化（1,687KB → 951KB） |
| Structured Data | 抽样解析 @type | ✅ 60/60 页有 JSON-LD（Organization / Article / FAQPage / Breadcrumb 等） |
| 图片优化 | 历史执行记录 | ✅ 已批量 WebP + 移动端小图；本次未重复审计 |
| **Title 长度** | 60 页抽样 | ❌ **25/60（42%）超过 65 字符**，SERP 会被截断 |
| **Meta Description** | 60 页抽样 | ❌ **8/60（13%）缺失** |
| **分析埋点** | 全站源码 | ❌ **0 处 GA4 / GTM**，无转化追踪 |

---

## 四、与整改方案的差距表

| 方案要求 | 现状 | 差距 | 优先级 |
|---|---|---|---|
| 英文首页 title / description（§2） | 原 title 114 字符、description 无 CTA | **已于 12-06 按方案重写并上线**（见第五节） | 已完成 |
| H1 = "Your Apparel Brand's Supply Partner"（§2） | H1 = "Every garment carries the TAGE detail"（品牌口号，不含品类词） | 属视觉/文案决策，等你定 | P1 |
| 六大品类独立落地页（§3） | 仅 `/en/products.html` 单页；`/en/hang-tags.html`、`/en/woven-labels.html` 于 11-27 建后回滚 | **最大结构缺口**，需新建 6 页 | P0 |
| 信任页：生产能力 / 质量控制 / 案例（§3、§8） | 无独立页；关于我们页内含品控与品牌区块 | 需新建 3 页（真实照片/记录为前提） | P0 |
| URL 目录化（`/en/hang-tags/`） | 现有全部为 `.html` 扁平结构 | 建议**新建页沿用 `.html`**，不做全站目录迁移（迁移=301 大工程 + 更新期高风险） | 决策项 |
| MOQ / MOV 口径统一（§10） | 39 个页面出现 MOQ，数字 1,000 / 2,000 / 3,000 / 8,000 四种混用 | 需你给真实口径后统一 | P0（阻塞内容写作） |
| 询盘表单字段与转化事件（§11） | 有联系页，无 GA4/GTM、无事件 | 需 GA4 属性 + 埋点 | P1 |
| 90 天 20 篇高质量英文内容（§7） | 现有 487 篇繁中 + 各语种博客，但为批量 AI 稿 | 需改为"少而深"，并处理已失效的批量页 | P0 |
| 中文语言代码（§9 示例用 zh-CN） | 站点中文为繁体 `zh-Hant`，无 `/zh-cn/` | 需确认目标：保留繁中 or 新增简中 | 决策项 |
| 外链 / LinkedIn / YouTube（§12） | 无系统动作 | 与内容同步启动 | P2 |

---

## 五、今日已执行（可验证）

| 动作 | 详情 | 验证 |
|---|---|---|
| 英文首页 title 重写 | `Custom Hang Tags, Labels & Packaging Manufacturer \| TAGE`（56 字符，方案原案 67 字符会被截断，已压缩但保留 custom / hang tags / labels / packaging / manufacturer 全部高价值词） | 线上已生效（curl 实测） |
| 英文首页 description 重写 | 方案原文，141 字符，含 OEM/ODM、sampling、global shipping | 线上已生效 |
| 根页 data-en 同步 | 语言切换时标题描述与英文首页一致 | 已提交 |
| x-default 统一下沉英文 | 六语首页 `x-default` 由繁中根页改为 `/en/`（方案 §9 多语言原则） | 线上已生效 |
| IndexNow 提交 | 6 个首页 URL | HTTP 200 |
| GSC 基线导出（方案 §16 要求） | `tools/reports/20261206_baseline_{date,query,page,country}.csv`（11-03～12-05，共 2,768 行） | 已落盘 |
| 技术审计产物 | `tools/reports/20261206_tech_audit.json` | 已落盘 |

提交：`0da61534c`

---

## 六、执行顺序（修正后的 90 天）

### 阶段 1（第 1–7 天）✅ 基本完成
- ✅ 三窗口对比、断崖定位、技术审计、基线导出
- ⬜ 待你确认：GSC「手动操作」页是否有处罚（算法降权 vs 人工处罚决定后续路径）
- ⬜ 待你确认：GA4 属性是否存在

### 阶段 2（第 8–21 天）
1. **MOQ/MOV 口径统一**（拿到真实数字后，逐品类改为一句带条件的表述，全站 39 页一次性对齐）
2. **首页 H1 与首屏**（等你定文案）
3. **补 8 个缺失 description + 缩短 25 个超长 title**（按页逐个，不做批量正则）
4. **建 3 个信任页**：Production Capabilities / Quality Control / Case Studies（需要真实产线照片与质检记录）
5. **GA4 + GTM + 询盘事件埋点**

### 阶段 3（第 22–45 天）
6. **六大品类落地页**，按方案 §5 模板，每页 900–1,400 词英文 + 真实图 + 规格表 + MOQ + FAQ + 内链 + Request a Quote
7. 顺序建议：Hang Tags → Woven Labels → Care Labels → Apparel Packaging Bags → Paper Bags → Brochures（搜索意图强度 + 现有博客素材覆盖度）
8. 每个品类页上线后从 3–5 篇相关博客加内链（已有 487 篇存量，不缺内容缺口）

### 阶段 4（第 46–90 天）
9. 每周 1–2 篇采购向英文稿（不追数量，追一手经验：实拍、参数、真实交期）
10. 收缩：把 12-04 已开始的薄页 noindex / 合并做完（116 + 37 页），不再新增同源多语薄页
11. LinkedIn / YouTube 同步内容

### 风险控制（方案 §17 已认同）
- 核心更新未开始（12 月更新已预告、未落地），期间只做**可追踪的小改动**，不做 URL 迁移、不改模板
- 六大品类页走**新建**而非迁移，避免 301 工程量与排名波动的叠加

---

## 七、需要你确认的事实（阻塞项）

> **12-06 已确认**：① MOQ/MOV 全站统一 **1,000 件/款（per design）+ MOV USD 100**；② 打样 **7–10 工作日**、大货 **15–25 工作日**（已据此改五语 products 页 12 处/页）；③ GA4 暂不做，靠 GSC 看数据。

1. **MOQ / MOV 真实口径**：已定 1,000 件/款 + USD 100。⚠️ 但 39 篇既有文章里仍写着 3,000–5,000 / 2,000 / 8,000，且六语 `data-*` 属性各有一份，需逐句改（不能正则硬替，见下节待办）。
2. **打样 / 大货交期**：已定 7–10 / 15–25 工作日，products 五语页已统一。
3. **GA4**：暂不埋点。这意味着询盘转化率（方案 §11 的 form_submit / quote_click）在 GA4 里无数据，只能用邮件与 WhatsApp 记录人工统计。
4. **六大品类页的产地表述**：沿用现站"生产团队/合作产线"口径，未声明自有工厂。

---

## 八、12-06 第二批执行记录

| 动作 | 详情 | 验证 |
|---|---|---|
| 新建 `/en/hang-tags.html` | 1,207 词英文品类落地页：6 类吊牌 / 材料与工艺表 / 规格表 / 六步下单流程 / 品控（AQL 2.5、ΔE≤2）/ 5 组采购问答 / 6 条内链 / Request a Quote | 线上 200，19,806 B，title 60 字符 |
| 结构化数据 | Organization + WebPage + BreadcrumbList + FAQPage（6 问） | JSON-LD 解析通过 |
| 参数落地 | MOQ 1,000 pcs/design、MOV USD 100、打样 7–10、大货 15–25、打样费可退 | 页面 terms-strip 实测 |
| 五语 products 页交期统一 | en/ja/ko/fr/es + 根页，打样 3-5、5-7 → 7-10；大货 10-15、15-20 → 15-25 | 线上 en/products.html：6×7-10、6×15-25，旧值 0 |
| 内链 | en/products.html 吊牌区块 + 页脚指向新品类页 | 已上线 |
| sitemap | 2,992 → 2,993，新增 `en/hang-tags.html` | 线上核对 |
| IndexNow | 7 个 URL 提交 | HTTP 200 |

提交：`da1707a8a`

### 下一批（未执行，按优先级）
1. ~~五大品类页~~ ✅ 12-06 已完成（见第九节）
2. 39 篇文章的 MOQ 表述逐句统一（需先出逐句清单再改，含六语 data-* 属性）
3. 25 个超长 title + 8 个缺 description 页
4. 3 个信任页（Production Capabilities / Quality Control / Case Studies）——需真实产线照片
5. 首页 H1 是否改为 "Your Apparel Brand's Supply Partner"（等你定）

---

## 九、12-06 第三批执行记录：六大品类页全部落地

| 页面 | 词数 | 主论点（避免同模板复制） | 线上 |
|---|---|---|---|
| `/en/hang-tags.html` | 1,207 | 纸张开数与工艺决定老化的方式；六步下单；AQL 2.5 / ΔE≤2 | 200 |
| `/en/woven-labels.html` | 962 | 织法（damask/satin/taffeta）决定可读性；边切与折法决定穿着体感 | 200 |
| `/en/care-labels.html` | 965 | 法律内容与品牌内容分开；多语种与洗水牢度是材料问题不是设计问题 | 200 |
| `/en/apparel-packaging-bags.html` | 949 | 厚度按成衣重量与搬运次数选；油墨不能进封口区 | 200 |
| `/en/custom-paper-bags.html` | 950 | 覆膜与可回收声明冲突；手提与纸张克重必须匹配 | 200 |
| `/en/brochure-printing.html` | 904 | 页数须为 4 的倍数；骑马订 vs 胶装决定翻阅体验 | 200 |

每页统一具备：`Organization + WebPage + BreadcrumbList + FAQPage`（5–6 问）、规格表、六步/五步流程、术语条（MOQ 1,000 / MOV 100 / 打样 7–10 / 大货 15–25 / 打样费可退）、4–6 条指向既有英文博客的内链、Request a Quote。

配套：`en/products.html` 十个内链（每品类 2 处：正文 + 页脚）、sitemap 2,992 → 2,998、IndexNow 8 个 URL 提交 200。

提交：`7bcc7d766`

**注意**：6 个品类页目前只有英文版，因此未声明 hreflang（避免指向不存在的外语版）；待 ja/ko/fr/es/繁中 版本建好后再统一加 hreflang 组。

---

## 十、12-06 第四批执行记录：MOQ / 交期全站统一

| 项 | 处理 |
|---|---|
| 扫描范围 | 全站 3,000 个 HTML，1,213 个「含 MOQ 表述 + 数字」的片段，933 个模板 |
| 判定 | 只改**第一人称/政策式**表述（"我们的起订量…"、"Our minimum is…"、"当社の下げ札は…"），不改行业描述（"多数供应商…"）与客户建议（"首次下单建议 2,000 张"） |
| 改动 | 105 个页面、208 处：起订量统一 **1,000 件/款**；打样 3–7/5–7 → **7–10 工作日**；大货 10–15/10–25/15–20 → **15–25 工作日**；织唛"1,000 米起"→ 1,000 件起 |
| 保留的真实例外 | 客制刀模贴纸 5,000（刀模成本）、木竹吊牌板材下限——均改为"1,000 起 + 例外说明"，不再出现与主口径冲突的档位 |
| 校验 | 全部 105 个文件 HTML 标签闭合 0 错误；政策式旧档位残留 **0**；线上抽查 zh/en/fr 三语已生效 |
| IndexNow | 105 个 URL 一次提交，HTTP 200 |

提交：`11f595132`

### 一个必须记住的教训
`git add -A` 会把 `tools/client_secret.json`、`tools/token.json`、`tools/shots/*.png`、`tools/lighthouse/*.json` 一起带上——前两个触发 GitHub push protection 直接拒绝整次推送，后两个让仓库一次多出 40 万行。**以后只 add 具体路径**；`.gitignore` 已补 `tools/client_secret.json`、`tools/token.json`、`tools/*token*.json`。经查，这两个凭据文件从未进入过历史提交。

---

## 十一、12-06 第五批：方案 B「英文权重倾斜」（不迁移 URL 的前提下）

| 动作 | 详情 | 线上验证 |
|---|---|---|
| 根页英文入口 | `/` hero 三个按钮改为「获取报价 / 浏览产品 / **English site →**」，指向 `/en/` | 截图确认三按钮间距正常、不换行 |
| 英文博客反向内链 | 185 篇 `en/blog/*.html` 正文末补「Related product page → 对应品类页」；16 篇原本已有链接跳过 | 抽查 3 篇，链接指向正确品类页 |
| 映射规则 | care-label/wash-care→care-labels；woven-label→woven-labels；paper-bag→custom-paper-bags；brochure/catalogue→brochure-printing；hang-tag/hangtag→hang-tags；poly-bag/packaging/mailer/sticker→apparel-packaging-bags | — |
| sitemap 权重 | 英文页 `priority` 0.7 → 0.9（481 条），与日韩持平，不再低于其他语种 | 线上 489 条 en 页为 0.9 |
| 顺带修掉 | 3 个英文博客页重复 `</main>` 的模板缺陷（内链被插到 main 外） | 186 个改动文件标签闭合 0 错误 |
| IndexNow | 186 个 URL，HTTP 200 | — |

提交：`99d8a9387`

**需要如实说明的一点**：sitemap 的 `priority` Google 早已公开表示基本忽略，这条属于"补齐信号一致性"，真正起作用的是**反向内链**（把 488 篇英文博客的权重导向 6 个品类页）和**入口位置**。

---

## 十二、12-06 第六批：产品详情页入口（用户反馈）

问题：产品介绍页只有一行文字链接（"Full hang tag specification →"）和指向品类区块的锚点，没有明确的"进入详情页"按钮；首页产品卡片的 "Learn more" 也只跳到 `products.html#锚点`。

| 文件 | 改动 | 线上验证 |
|---|---|---|
| `en/products.html` | 六个品类区块各补 `<a class="btn btn-ghost">View Full Details</a>`，与 "Ask for … Quote" 并排 | 6/6 存在；1440px 下同一行（y=208，宽 236+178，父容器 507px 容得下） |
| `products.html` / `ja` / `ko` / `fr` / `es` products | 同样补按钮，指向 `../en/<slug>.html`，按钮文字带「（英文）」提示（详情页目前只有英文版） | 繁中页 6/6 存在 |
| 六个 `index.html` | 首页产品卡片 "Learn more" + 页脚品类列表，共 12 处/页，由 `products.html#锚点` 改为**直达六个详情页** | en 首页卡片实测指向 `hang-tags.html` 等 |

首次部署 `bfc479570`，卡片/页脚 `6db1d3965`；IndexNow 12 个 URL 提交。

**遗留**：其他语种产品页的详情按钮会跳到英文页。要彻底解决需建 ja/ko/fr/es/繁中 的六个详情页（真翻译，工作量大，建议排在下一阶段）。

---

## 十三、12-06 第七批：30 个多语产品详情页上线（方案 B 第二项）

| 语种 | 目录 | 页数 | 说明 |
|---|---|---|---|
| 繁中 | 根 `/` | 6 | `hang-tags.html`…（与 `/en/` 同级结构） |
| 日本語 | `/ja/` | 6 | サンプル 7〜10営業日、1デザイン1,000枚 |
| 한국어 | `/ko/` | 6 | 디자인당 1,000개, 7~10영업일 |
| Français | `/fr/` | 6 | 1 000 pièces par modèle, 7 à 10 jours ouvrés |
| Español | `/es/` | 6 | 1.000 unidades por modelo, 7 a 10 días laborables |

工程化做法：译文写成结构化 JSON（`tools/i18n/<lang>.json`），由 `tools/build_i18n_products.py` 渲染成页面 —— 每语的导航/页脚直接取自该语种既有 `products.html`，语言切换与菜单天然一致；术语条（MOQ/MOV/打样/大货/打样费）按语种词典注入，杜绝各页自相矛盾。

| 校验项 | 结果 |
|---|---|
| 36 页（6 语 × 6 品类）HTML 标签闭合 | 0 错误 |
| hreflang 互指组 | 每页 7 条（zh-Hant/en/ja/ko/fr/es + x-default→en），逐页比对 URL 全部命中 |
| 站内链接 | 0 死链（含各语种博客文章链接） |
| title / description | 全部在目标长度内 |
| 语种纯度 | ko/fr 无汉字残留；zh 无简体字；均无"自有工厂"表述 |
| sitemap | 2,998 → **3,028**（+30） |
| 上线 | 30 页全部 200；各语种 products 页详情链接已本地化（不再跳英文） |
| IndexNow | 42 个 URL，HTTP 200 |

提交：`600f2f42e`

**过程记录**：4 个子代理并行翻译，韩/法/繁中三份交付合格（结构与 `ja.json` 键集完全一致），西班牙语那个返回 idle 未执行 —— 已由我自己补齐 `es.json`。教训：fan-out 后必须逐份校验落盘产物，不能只看批量状态。

---

## 十四、12-06 事故与修复：多语产品页"无法加载"

**现象**：用户反馈其他语种产品页打不开；实际上 HTTP 全是 200，但页面**没有样式**（浏览器里呈现无格式裸文本），且 HTML 头被破坏。

**根因（我的脚本 bug）**：收尾脚本里写了

```python
for old, new in OLD_LABEL.items():   # OLD_LABEL = {"ja": "詳細仕様を見る（英語）", "es": "Ver ficha completa (inglés)", ...}
    s = s.replace(old, new)          # ← 把「语言代码」当成了待替换字符串
```

结果全页面的 `ja` / `ko` / `fr` / `es` / `zh` 字母串被替换成整句按钮文案：

| 原内容 | 被污染成 |
|---|---|
| `<html lang="ja">` | `<html lang="詳細仕様を見る（英語）">` |
| `rel="stylesheet"` | `styl` + `Ver ficha completa (inglés)` + `heet` |
| `name="description"` | `d` + `Ver ficha completa (inglés)` + `cription` |
| `/images/` | `/imag` + `Ver ficha completa (inglés)` + `/` |

影响 10 个文件（五语 × products/index），线上持续约 40 分钟。

**修复**：
1. `git checkout fd0a8df39 --` 回滚这 10 个文件到污染前版本
2. 重写 `tools/fix_i18n_links.py`：只用**完整短语**做替换 key，并在写盘前断言 `<html lang>` 合法、`rel="stylesheet"` 仍在
3. 全站扫描四语按钮文案，确认无残留污染（根页多语 `data-*` 里 24 处「（英文）」标注一并清掉）

**同时按用户要求改按钮颜色**：`View Full Details` 等详情按钮由 `.btn-ghost`（透明+白边，在浅色背景上几乎不可见）改为站内黄色 `.btn-amber`（`var(--amber)`，计算值 `rgb(211,164,72)`，深色文字 `rgb(19,32,45)`），与既有的"Ask for … Quote"深色按钮形成对比。

**回归验证（线上实测）**：

| 检查 | 结果 |
|---|---|
| `<html lang>` | ja/ko/fr/es/zh-Hant/en 全部正确 |
| `rel="stylesheet"` | 每页 1 条，`/css/style.css` 200 |
| 详情按钮 | 六语 products 页各 6/6 为 `btn-amber` |
| 浏览器计算样式 | 按钮背景 `rgb(211,164,72)`、文字 `rgb(19,32,45)`、尺寸 159×56，非透明 |
| 视觉 | 截图确认：样式正常、双按钮（深色报价 + 黄色详情）清晰、无排版错乱 |
| IndexNow | 11 个 URL，HTTP 200 |

提交：`c865c9cd0`。已把该事故写进 `tage-site-toolkit` 技能（禁止用语言代码做替换 key；改完多语页必做三项回归）。
