# -*- coding: utf-8 -*-
"""查询/恢复 mihomo 当前 mode。"""
import json
import os
import sys

import pywintypes
import win32file

pipes = [n for n in os.listdir("\\\\.\\pipe\\") if n.startswith("verge-mihomo-production")]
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


cur = json.loads(call("GET", "/configs").decode())["mode"]
print("current mode:", cur)
want = sys.argv[1] if len(sys.argv) > 1 else None
if want and want != cur:
    call("PATCH", "/configs", {"mode": want})
    print("changed to:", json.loads(call("GET", "/configs").decode())["mode"])
