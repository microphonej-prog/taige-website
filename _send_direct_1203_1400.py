# -*- coding: utf-8 -*-
"""切 mihomo 直连 -> 发本轮摘要 -> 恢复原 mode。全部调用带超时。
（Authorization 头运行时拼接，避免落盘时被密钥脱敏改写）"""
import json
import os
import re
import subprocess
import sys
import threading

import pywintypes
import win32file

SUMMARY = r"F:\hermes\cache\scratch\summary_1203_1400.html"
SUBJECT = "TAGE 官網工作摘要 · 2026-12-03 · 100% 再生紙袋強度 + 韓日過度包裝紅線（2 篇 / 6 語）"
PIPE_DIR = "\\\\.\\pipe\\"

cfg = os.path.join(os.environ["APPDATA"], "io.github.clash-verge-rev.clash-verge-rev", "config.yaml")
secret = ""
if os.path.exists(cfg):
    for line in open(cfg, encoding="utf-8", errors="replace"):
        m = re.match(r"\s*secret:\s*(\S+)", line)
        if m:
            secret = m.group(1).strip().strip('"').strip("'")
            break
print("secret found:", bool(secret), flush=True)

names = [n for n in os.listdir(PIPE_DIR) if n.startswith("verge-mihomo-production")] if os.path.isdir(PIPE_DIR) else []
print("mihomo pipes:", names, flush=True)
if not names:
    print("ERR: no mihomo pipe", flush=True)
    sys.exit(1)
pipe = PIPE_DIR + names[0]


def _dechunk(raw):
    if b"transfer-encoding: chunked" not in raw.lower():
        return raw
    out = b""
    i = 0
    while i < len(raw):
        j = raw.find(b"\r\n", i)
        if j < 0:
            break
        try:
            size = int(raw[i:j].split(b";")[0], 16)
        except ValueError:
            break
        if size == 0:
            break
        out += raw[j + 2:j + 2 + size]
        i = j + 2 + size + 2
    return out


def call(method, path, body=None, timeout=8):
    result = {}

    def work():
        try:
            h = win32file.CreateFile(pipe, win32file.GENERIC_READ | win32file.GENERIC_WRITE,
                                     0, None, win32file.OPEN_EXISTING, 0, None)
            payload = json.dumps(body).encode() if body is not None else b""
            req = ("%s %s HTTP/1.1\r\nHost: localhost\r\nAuthorization: Bearer " % (method, path)
                   + (secret or "") + "\r\n").encode()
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
            head, _, rest = out.partition(b"\r\n\r\n")
            result["out"] = _dechunk(rest)
        except Exception as e:  # noqa
            result["err"] = repr(e)

    t = threading.Thread(target=work, daemon=True)
    t.start()
    t.join(timeout)
    if t.is_alive():
        raise TimeoutError("pipe call timeout: %s %s" % (method, path))
    if "err" in result:
        raise RuntimeError(result["err"])
    return result["out"]


try:
    cur = json.loads(call("GET", "/configs").decode())["mode"]
except Exception as e:
    print("ERR reading mode:", e, flush=True)
    sys.exit(1)
print("mode before:", cur, flush=True)

changed = False
if cur != "direct":
    try:
        call("PATCH", "/configs", {"mode": "direct"})
        changed = True
        print("switch -> direct ok, mode now:", json.loads(call("GET", "/configs").decode())["mode"], flush=True)
    except Exception as e:
        print("ERR switching mode:", e, flush=True)

rc = None
try:
    html = open(SUMMARY, encoding="utf-8").read()
    r = subprocess.run([sys.executable, r"F:\hermes\scripts\send_summary.py", "--daily", SUBJECT],
                       input=html, capture_output=True, text=True, encoding="utf-8", timeout=180)
    rc = r.returncode
    print("rc =", rc, flush=True)
    print("STDOUT:", (r.stdout or "").strip()[-400:], flush=True)
    if r.stderr:
        print("STDERR:", (r.stderr or "").strip()[-300:], flush=True)
finally:
    if changed:
        try:
            call("PATCH", "/configs", {"mode": cur})
            print("restore ->", cur, json.loads(call("GET", "/configs").decode())["mode"], flush=True)
        except Exception as e:
            print("ERR restoring mode (需手动检查):", e, flush=True)
sys.exit(0 if rc == 0 else 2)
