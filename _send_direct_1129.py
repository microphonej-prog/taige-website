# -*- coding: utf-8 -*-
"""Clash 节点封 SMTP 时：临时切 mihomo 直连发摘要，再切回原模式。"""
import json
import os
import subprocess
import sys
import win32file
import pywintypes

CFG = os.path.join(os.environ["APPDATA"], "io.github.clash-verge-rev.clash-verge-rev", "config.yaml")
secret = None
for line in open(CFG, encoding="utf-8", errors="ignore"):
    if line.strip().startswith("secret:"):
        secret = line.split(":", 1)[1].strip().strip('"').strip("'")
        break
print("secret found:", bool(secret))

name = [n for n in os.listdir("\\\\.\\pipe\\") if n.startswith("verge-mihomo-production")][0]
pipe = "\\\\.\\pipe\\" + name


def call(method, path, body=None):
    h = win32file.CreateFile(pipe, win32file.GENERIC_READ | win32file.GENERIC_WRITE, 0, None,
                             win32file.OPEN_EXISTING, 0, None)
    payload = json.dumps(body).encode() if body is not None else b""
    req = f"{method} {path} HTTP/1.1\r\nHost: localhost\r\nAuthorization: Bearer {secret}\r\n".encode()
    if payload:
        req += b"Content-Type: application/json\r\nContent-Length: " + str(len(payload)).encode() + b"\r\n"
    win32file.WriteFile(h, req + b"Connection: close\r\n\r\n" + payload)
    out = b""
    while True:
        try:
            _, c = win32file.ReadFile(h, 65536)
        except pywintypes.error:
            break
        if not c:
            break
        out += c
    win32file.CloseHandle(h)
    return out


head, _, body = call("GET", "/configs").partition(b"\r\n\r\n")
mode = json.loads(body.decode())["mode"]
print("current mode:", mode)
resp = call("PATCH", "/configs", {"mode": "direct"})
print("switch -> direct:", resp.split(b"\r\n")[0])

html = open("F:/hermes/cache/scratch/summary_20261129_1400.html", "rb").read()
try:
    r = subprocess.run([sys.executable, "F:/hermes/scripts/send_summary.py", "--daily",
                        "TAGE 官网工作摘要 · 2026-11-29 · 每日FAQ（韩国包装EPR / 可重复使用寄件袋）"],
                       input=html, capture_output=True, timeout=180)
    print("rc =", r.returncode)
    print(r.stdout.decode("utf-8", "replace")[-500:])
    print(r.stderr.decode("utf-8", "replace")[-500:])
finally:
    resp = call("PATCH", "/configs", {"mode": mode})
    print("restore ->", mode, resp.split(b"\r\n")[0])
    head, _, body = call("GET", "/configs").partition(b"\r\n\r\n")
    print("mode now:", json.loads(body.decode())["mode"])
