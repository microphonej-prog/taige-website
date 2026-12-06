# -*- coding: utf-8 -*-
"""生成本次（14:00）工作摘要 HTML。"""
HTML = """<!DOCTYPE html>
<html><head><meta charset="utf-8"></head>
<body style="margin:0;padding:0;background:#f4f5f7;font-family:-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;">
<table width="100%" cellpadding="0" cellspacing="0" style="background:#f4f5f7;padding:24px 0;">
<tr><td align="center">
<table width="680" cellpadding="0" cellspacing="0" style="background:#ffffff;border-radius:8px;overflow:hidden;">
  <tr><td style="background:#0f172a;padding:22px 28px;">
    <div style="color:#f59e0b;font-size:12px;letter-spacing:2px;">TAGE PACKAGING · DAILY BRIEF</div>
    <div style="color:#ffffff;font-size:20px;font-weight:700;margin-top:6px;">官网工作摘要 · 2026-12-01（14:00 批次）</div>
    <div style="color:#94a3b8;font-size:13px;margin-top:4px;">辅料 FAQ · 绿色环保 × 服装辅料 · 第 2 轮</div>
  </td></tr>
  <tr><td style="padding:24px 28px;">

    <h3 style="color:#0f172a;font-size:15px;margin:0 0 10px;">一、本次新增两篇文章</h3>
    <table width="100%" cellpadding="8" cellspacing="0" style="border-collapse:collapse;font-size:13px;color:#334155;">
      <tr style="background:#f8fafc;">
        <th align="left" style="border:1px solid #e2e8f0;">主题池</th>
        <th align="left" style="border:1px solid #e2e8f0;">英文标题</th>
        <th align="left" style="border:1px solid #e2e8f0;">slug</th>
      </tr>
      <tr>
        <td style="border:1px solid #e2e8f0;">绿色声称与绿色洗白（10%）</td>
        <td style="border:1px solid #e2e8f0;">Green Claims on Custom Hang Tags: Japan, Korea and China Rules</td>
        <td style="border:1px solid #e2e8f0;">green-claims-hang-tags-japan-korea-china</td>
      </tr>
      <tr>
        <td style="border:1px solid #e2e8f0;">环保材料与工艺（40%）</td>
        <td style="border:1px solid #e2e8f0;">Recycled Content in Custom Poly Bags: EN 15343 Traceability Guide</td>
        <td style="border:1px solid #e2e8f0;">pcr-poly-bag-en-15343-recycled-content</td>
      </tr>
    </table>

    <h3 style="color:#0f172a;font-size:15px;margin:22px 0 10px;">二、本地化质检矩阵（check_localization.py）</h3>
    <table width="100%" cellpadding="8" cellspacing="0" style="border-collapse:collapse;font-size:13px;color:#334155;">
      <tr style="background:#f8fafc;">
        <th align="left" style="border:1px solid #e2e8f0;">文章</th>
        <th align="center" style="border:1px solid #e2e8f0;">fr</th>
        <th align="center" style="border:1px solid #e2e8f0;">es</th>
        <th align="center" style="border:1px solid #e2e8f0;">ja</th>
        <th align="center" style="border:1px solid #e2e8f0;">ko</th>
      </tr>
      <tr>
        <td style="border:1px solid #e2e8f0;">日韩中绿色声称</td>
        <td align="center" style="border:1px solid #e2e8f0;color:#15803d;font-weight:700;">PASS</td>
        <td align="center" style="border:1px solid #e2e8f0;color:#15803d;font-weight:700;">PASS</td>
        <td align="center" style="border:1px solid #e2e8f0;color:#15803d;font-weight:700;">PASS</td>
        <td align="center" style="border:1px solid #e2e8f0;color:#15803d;font-weight:700;">PASS</td>
      </tr>
      <tr>
        <td style="border:1px solid #e2e8f0;">再生胶袋 EN 15343</td>
        <td align="center" style="border:1px solid #e2e8f0;color:#15803d;font-weight:700;">PASS</td>
        <td align="center" style="border:1px solid #e2e8f0;color:#15803d;font-weight:700;">PASS</td>
        <td align="center" style="border:1px solid #e2e8f0;color:#15803d;font-weight:700;">PASS</td>
        <td align="center" style="border:1px solid #e2e8f0;color:#15803d;font-weight:700;">PASS</td>
      </tr>
    </table>
    <p style="font-size:12px;color:#64748b;margin:8px 0 0;">de / pt 已于 2026-11 整体下线，本轮不生成、不写回（闸门输出中的 de/pt FAIL 为预期）。</p>

    <h3 style="color:#0f172a;font-size:15px;margin:22px 0 10px;">三、本地化增值落点（每语种实际内容，不是标签）</h3>
    <ul style="font-size:13px;color:#334155;line-height:1.75;margin:0;padding-left:20px;">
      <li><b>fr</b>：Code de la consommation L121-2（误导性商业行为）+ AGEC/Triman；EN 15343 篇补 RGPD 无关、以 Triman 与分类标识为主线，尺寸用 cm/m·g/m²。</li>
      <li><b>es</b>：Ley 3/1991 反不正当竞争法 + Real Decreto 1055/2022 包装标识与登记；Ley 7/2022 塑料税 0,45 €/kg（税基＝非再生塑料重量）。</li>
      <li><b>ja</b>：景品表示法（优良误认、不实证广告规制 15 日举证）+ 家庭用品品质表示法 + JIS L 0001 洗护符号 + プラ法/容器包装回收法标识。</li>
      <li><b>ko</b>：表示广告法（举证责任）+ 电气用品及生活用品安全管理法（混用率、品质表示）+ 资源节约与再生利用促进法 EPR 与分离排放标识。</li>
      <li><b>zh</b>：广告法第 4/28 条 + 反不正当竞争法第 8 条 + GB/T 24021（ISO 14021）+ GB 5296.4 / GB/T 8685 + GB/T 40006 再生塑料。</li>
    </ul>

    <h3 style="color:#0f172a;font-size:15px;margin:22px 0 10px;">四、技术与部署验证（真实命令输出）</h3>
    <table width="100%" cellpadding="8" cellspacing="0" style="border-collapse:collapse;font-size:13px;color:#334155;">
      <tr style="background:#f8fafc;">
        <th align="left" style="border:1px solid #e2e8f0;">检查项</th><th align="left" style="border:1px solid #e2e8f0;">结果</th>
      </tr>
      <tr><td style="border:1px solid #e2e8f0;">属性完整性（data-zh/en/fr/es/ja/ko）</td><td style="border:1px solid #e2e8f0;">文章一 87/87/87/87/87/87；文章二 73×6，无缺失</td></tr>
      <tr><td style="border:1px solid #e2e8f0;">hreflang</td><td style="border:1px solid #e2e8f0;">12 个页面均 7 条（zh-Hant/en/fr/es/ja/ko/x-default）</td></tr>
      <tr><td style="border:1px solid #e2e8f0;">sitemap.xml</td><td style="border:1px solid #e2e8f0;">3000 条，重复 0，新增 12 条全部校验唯一</td></tr>
      <tr><td style="border:1px solid #e2e8f0;">check_html_struct.py</td><td style="border:1px solid #e2e8f0;">扫描 3037 页，结构异常 0</td></tr>
      <tr><td style="border:1px solid #e2e8f0;">site_audit.py</td><td style="border:1px solid #e2e8f0;">8 节全绿，死链 0，TAIGE 残留 0</td></tr>
      <tr><td style="border:1px solid #e2e8f0;">Pages 构建</td><td style="border:1px solid #e2e8f0;">14:12:59 status=built</td></tr>
      <tr><td style="border:1px solid #e2e8f0;">线上抽查（6 页 curl）</td><td style="border:1px solid #e2e8f0;">全部 HTTP 200，标题为各语种真译文（非中文兜底）</td></tr>
      <tr><td style="border:1px solid #e2e8f0;">IndexNow</td><td style="border:1px solid #e2e8f0;">提交 12 个 URL，HTTP 200</td></tr>
    </table>

    <h3 style="color:#0f172a;font-size:15px;margin:22px 0 10px;">五、顺带清理</h3>
    <p style="font-size:13px;color:#334155;line-height:1.75;margin:0;">02:22 遗留的 21 个文件（“工厂归属”能力化改写的剩余页面）此前未提交，本次一并入库；.gitignore 补 tools/service_account.json* 防止密钥再进仓库。</p>

    <h3 style="color:#0f172a;font-size:15px;margin:22px 0 10px;">六、下一步</h3>
    <ul style="font-size:13px;color:#334155;line-height:1.75;margin:0;padding-left:20px;">
      <li>20:00 批次继续：建议选题「PPWR 统一分类标识 2028 倒计时 × 吊牌/胶袋印刷位」或「mono-material 袋型设计 × RecyClass 分级」。</li>
      <li>GSC 侧可在「网址检查」对新 12 个 URL 手动请求编入索引（助手无法代点）。</li>
    </ul>

  </td></tr>
  <tr><td style="background:#0f172a;padding:14px 28px;color:#94a3b8;font-size:12px;">
    泰閣包裝 · taigetag.com · 本邮件由自动化任务生成，数据均来自实际命令输出
  </td></tr>
</table>
</td></tr></table>
</body></html>
"""
open("F:/hermes/cache/scratch/summary_1201_1400.html", "w", encoding="utf-8", newline="").write(HTML)
print("written", len(HTML.encode("utf-8")), "bytes")
