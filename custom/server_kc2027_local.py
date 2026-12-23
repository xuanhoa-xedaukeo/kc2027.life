#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Máy chủ cục bộ 1 chạm cho KC2027.life
Tác giả & chữ ký duy nhất: XUÂN HOÀ XE ĐẦU KÉO
- Cổng mặc định: 127.0.0.1:8207
- Endpoint kiểm tra sức khỏe: /api/health -> HTTP 200 OK
- Hỗ trợ phím dừng khẩn cấp: Ctrl + Shift + Q
- Không chạm Chrome User Data, Cookies, Login Data hay API key thật.
"""

from __future__ import annotations

import ctypes
import functools
import json
import os
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
CUSTOM_DIR = Path(__file__).resolve().parent
CONFIG_PATH = CUSTOM_DIR / "config_ca_nhan.json"
CUSTOM_INDEX_PATH = CUSTOM_DIR / "index_xuan_hoa.html"
HOST = "127.0.0.1"
PORT = int(os.environ.get("KC2027_PORT", "8207"))
STOP_EVENT = threading.Event()


def _load_config() -> dict:
    try:
        return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    except Exception:
        return {"author": "XUÂN HOÀ XE ĐẦU KÉO", "brand": "XUÂN HOÀ XE ĐẦU KÉO"}


def _hotkey_watcher() -> None:
    if os.name != "nt":
        return
    try:
        user32 = ctypes.windll.user32
        while not STOP_EVENT.is_set():
            ctrl = (user32.GetAsyncKeyState(0x11) & 0x8000) != 0
            shift = (user32.GetAsyncKeyState(0x10) & 0x8000) != 0
            key_q = (user32.GetAsyncKeyState(0x51) & 0x8000) != 0
            if ctrl and shift and key_q:
                STOP_EVENT.set()
                print("\n[DUNG KHAN CAP] Ctrl + Shift + Q — Dang dung may chu KC2027.life!", flush=True)
                os._exit(0)
            time.sleep(0.1)
    except Exception:
        return


class KC2027Handler(SimpleHTTPRequestHandler):
    def _send_bytes(self, body: bytes, content_type: str, status: int = 200) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        clean_path = self.path.split("?", 1)[0]
        if clean_path == "/api/health":
            cfg = _load_config()
            payload = json.dumps(
                {
                    "status": "ok",
                    "service": "kc2027.life-local",
                    "author": cfg.get("author", "XUÂN HOÀ XE ĐẦU KÉO"),
                    "brand": cfg.get("brand", "XUÂN HOÀ XE ĐẦU KÉO"),
                    "override_index": "custom/index_xuan_hoa.html" if CUSTOM_INDEX_PATH.exists() else None,
                    "port": PORT,
                    "emergency_stop": "Ctrl + Shift + Q",
                },
                ensure_ascii=False,
            ).encode("utf-8")
            self._send_bytes(payload, "application/json; charset=utf-8")
            return
        if clean_path in ("/", "/index.html") and CUSTOM_INDEX_PATH.exists():
            self._send_bytes(CUSTOM_INDEX_PATH.read_bytes(), "text/html; charset=utf-8")
            return
        super().do_GET()

    def log_message(self, format: str, *args) -> None:
        print(f"[KC2027:{PORT}] {self.address_string()} - {format % args}", flush=True)


def main() -> int:
    threading.Thread(target=_hotkey_watcher, daemon=True, name="KC2027CtrlShiftQ").start()
    handler = functools.partial(KC2027Handler, directory=str(ROOT_DIR))
    server = ThreadingHTTPServer((HOST, PORT), handler)
    print(f"====================================================================", flush=True)
    print(f"  KC2027.life LOCAL SERVER — XUÂN HOÀ XE ĐẦU KÉO", flush=True)
    print(f"  Dia chi mo 1 chạm: http://{HOST}:{PORT}/", flush=True)
    print(f"  Kiem tra health  : http://{HOST}:{PORT}/api/health", flush=True)
    print(f"  Dung khan cap    : Ctrl + Shift + Q (hoac Ctrl + C)", flush=True)
    print(f"====================================================================", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[THONG BAO] Da dung may chu an toan.", flush=True)
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
