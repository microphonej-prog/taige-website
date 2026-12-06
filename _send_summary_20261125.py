# -*- coding: utf-8 -*-
"""临时把 mihomo 切到 direct 发每日摘要，发完立刻恢复原 mode。"""
import json
import os
import subprocess
import sys

import pywintypes
import win32file

PY = sys.executable
SUMMARY = r"F:/hermes/cache/scratch/summary_20261125_1038.html"
SUBJECT = "TAGE 官网工作摘要 · 2026-11-25 · 环保×辅料：永续纽扣 + 可回收吊牌脱墨"

pipes = [n for n in os.listdir("\\\\.\\pipe\\") if n.startswith("verge-mihomo-production")]
if not pipes:
    print("未找到 mihomo 命名管道，放弃切换")
    sys.exit(2)
pipe = "\\\\.\\pipe\\" + pipes[0]
secret = "set-your-secret"


def call(method, path, body=None):
    h = win32file.CreateFile(pipe, win32file.GENERIC_READ | win32file.GENERIC_WRITE,
                             0, None, win32file.OPEN_EXISTING, 0, None)
    payload = json.dumps(body).encode() if body is not None else b""
    req = ("%s %s HTTP/1.1\r\nHost: localhost\r\nAuthorization: Bearer %s\r\n" % (method, path, secret)).encode()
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
    return out.partition(b"\r\n\r\n")[2]


mode = json.loads(call("GET", "/configs").decode())["mode"]
print("当前 mode:", mode)
resp = call("PATCH", "/configs", {"mode": "direct"})
print("切换 direct 返回:", resp[:60])
print("切换后 mode:", json.loads(call("GET", "/configs").decode())["mode"])
try:
    with open(SUMMARY, "rb") as f:
        r = subprocess.run([PY, r"F:/hermes/scripts/send_summary.py", "--daily", SUBJECT],
                           stdin=f, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("send rc=", r.returncode)
    print((r.stdout or "")[-500:])
    print((r.stderr or "")[-400:])
finally:
    back = call("PATCH", "/configs", {"mode": mode})
    print("恢复 mode 返回:", back[:60])
    print("恢复后 mode:", json.loads(call("GET", "/configs").decode())["mode"])
