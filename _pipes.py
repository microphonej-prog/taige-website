# -*- coding: utf-8 -*-
import os

NS = r"\\.\pipe\\"
ns = [n for n in os.listdir(NS) if ("mihomo" in n or "clash" in n or "verge" in n)]
print("count", len(ns))
for n in ns[:10]:
    print(repr(n))
