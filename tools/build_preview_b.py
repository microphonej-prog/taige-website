# -*- coding: utf-8 -*-
"""生成 B 方案首页在线预览：/preview/b-home.html
做法：复制 en/index.html（真实文案 + 真实图片），加 <base href="/en/">（相对路径全部沿用），
注入 css/theme-b.css 与 noindex，hero 改为左文右图两栏。
"""
import pathlib, re

ROOT = pathlib.Path(r"C:\Users\micro\taige-website")
src = (ROOT / "en/index.html").read_text(encoding="utf-8")
s = src

# 1) base + noindex（预览页不进索引、不跟随）
s = s.replace("<head>", '<head>\n<base href="/en/">\n<meta name="robots" content="noindex,nofollow">', 1)

# 2) 去掉 canonical 自指（避免预览页与正式页争抢规范化信号）
s = re.sub(r'\n<link rel="canonical"[^>]*>', '', s, count=1)

# 3) 挂主题
s = s.replace('<link rel="stylesheet" href="../css/style.css?v=16">',
              '<link rel="stylesheet" href="../css/style.css?v=16">\n'
              '<link rel="stylesheet" href="../css/theme-b.css?v=2">', 1)

# 4) body 标记
s = s.replace("<body>", '<body class="theme-b">', 1)

# 5) hero 保持站内原结构（背景图由 theme-b.css 做浅色洗白），不插入额外图片

# 6) 预览角标
s = s.replace("</body>", '<div class="pv-badge">配色方案 <b>B</b> · 极简石墨（预览页，不参与收录）</div>\n</body>', 1)

out = ROOT / "preview/b-home.html"
out.parent.mkdir(exist_ok=True)
out.write_text(s, encoding="utf-8")
print("写入", out, len(s), "字节")
print("检查:", {"base": '<base href="/en/">' in s, "noindex": 'noindex,nofollow' in s,
                "theme": "theme-b.css" in s, "body": '<body class="theme-b">' in s,
                "hero2col": 'hero-visual' in s, "canonical": 'rel="canonical"' in s})
