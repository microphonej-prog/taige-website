# -*- coding: utf-8 -*-
"""發 2026-11-25 14:00 批次摘要：先直接試 SMTP，失敗再把 mihomo 切 direct，發完恢復。"""
import json
import os
import subprocess
import sys

PY = sys.executable
SUMMARY = r"F:/hermes/cache/scratch/summary_20261125_1410.html"
SUBJECT = "TAGE 官网工作摘要 · 2026-11-25 14:00 · 环保×辅料：法国纺织品EPR·Triman洗水标 + 辅料厂ESG数据问卷"


def send():
    with open(SUMMARY, "rb") as f:
        return subprocess.run([PY, r"F:/hermes/scripts/send_summary.py", "--daily", SUBJECT],
                              stdin=f, capture_output=True, text=True,
                              encoding="utf-8", errors="replace")


r = send()
print("direct try rc=", r.returncode)
print((r.stdout or "")[-400:])
print((r.stderr or "")[-300:])
if r.returncode == 0:
    sys.exit(0)

# SMTP 被节点封：临时切 direct
try:
    import pywintypes
    import win32file
except ImportError:
    print("缺 pywin32，无法切换 mihomo，放弃")
    sys.exit(2)

pipes = [n for n in os.listdir("\\\\.\\pipe\\") if n.startswith("verge-mihomo-production")]
if not pipes:
    print("未找到 mihomo 命名管道")
    sys.exit(2)
pipe = "\\\\.\\pipe\\" + pipes[0]
secret = "set-your-secret"


def call(method, path, body=None):
    h = win32file.CreateFile(pipe, win32file.GENERIC_READ | win32file.GENERIC_WRITE,
                             0, None, win32file.OPEN_EXISTING, 0, None)
    payload = json.dumps(body).encode() if body is not None else b""
    req = ("%s %s HTTP/1.1\r\nHost: localhost\r\nAuthorization: Bearer %s" % (method, path, secret)).encode()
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
call("PATCH", "/configs", {"mode": "direct"})
print("切换后 mode:", json.loads(call("GET", "/configs").decode())["mode"])
try:
    r = send()
    print("send rc=", r.returncode)
    print((r.stdout or "")[-400:])
    print((r.stderr or "")[-300:])
finally:
    call("PATCH", "/configs", {"mode": mode})
    print("恢复后 mode:", json.loads(call("GET", "/configs").decode())["mode"])
sys.exit(r.returncode)
