# -*- coding: utf-8 -*-
"""复制现成的直连发信脚本，只替换摘要 HTML 路径与邮件主题（不触碰密钥行）。"""
src = "_send_direct_1129.py"
s = open(src, encoding="utf-8").read()
s = s.replace("F:/hermes/cache/scratch/summary_20261129_1400.html",
              "F:/hermes/cache/scratch/summary_1129_2000.html")
s = s.replace("TAGE 官网工作摘要 · 2026-11-29 · 每日FAQ（韩国包装EPR / 可重复使用寄件袋）",
              "TAGE 官网工作摘要 · 2026-11-29 · 每日FAQ（Scope 2 碳数据 / 绿色溢价拆解）")
assert "summary_1129_2000.html" in s and "Scope 2" in s
open("F:/hermes/cache/scratch/_send_direct_1129_2000.py", "w", encoding="utf-8", newline="").write(s)
print("written; changed paths only")
