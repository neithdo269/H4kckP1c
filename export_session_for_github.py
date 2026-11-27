#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Công cụ xuất bí mật (Secret Keys) để thiết lập GitHub Actions cho 2. H4kckP1c:
1. Tạo chuỗi Base64 từ x_session.json để nạp vào X_SESSION_JSON_BASE64.
2. Lấy GEMINI_API_KEY từ file .env.
3. Tự động sao chép vào Clipboard (nếu hỗ trợ).
"""

import os
import sys
import base64
from pathlib import Path

BASE_DIR = Path(__file__).parent.resolve()
SESSION_FILE = BASE_DIR / "x_session.json"
ENV_FILE = BASE_DIR / ".env"

print("=====================================================================")
print("   🔑 BỘ HỖ TRỢ CẤU HÌNH GITHUB ACTIONS SECRETS (CLOUDFLOUD POSTER)   ")
print("=====================================================================\n")

if not SESSION_FILE.exists():
    print("[-] Không tìm thấy x_session.json!")
    print("[!] Vui lòng chạy lệnh: python x_poster.py --login để đăng nhập X trên máy trước.")
    sys.exit(1)

with open(SESSION_FILE, "rb") as f:
    session_bytes = f.read()

b64_str = base64.b64encode(session_bytes).decode("utf-8")

# Cố gắng copy vào Windows Clipboard
copied = False
try:
    import subprocess
    cmd = f"Set-Clipboard -Value '{b64_str}'"
    subprocess.run(["powershell", "-NoProfile", "-Command", cmd], check=True, timeout=5)
    copied = True
except Exception:
    pass

print("[1] BÍ MẬT 1: X_SESSION_JSON_BASE64")
if copied:
    print("    >>> [ĐÃ TỰ ĐỘNG COPY VÀO CLIPBOARD CỦA BẠN!] <<<")
    print("    Chỉ cần mở GitHub và nhấn Ctrl + V để dán.")
else:
    print(f"    Chuỗi Base64: {b64_str[:40]}...{b64_str[-20:]}")

gemini_key = ""
if ENV_FILE.exists():
    with open(ENV_FILE, "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("GEMINI_API_KEY="):
                gemini_key = line.split("=", 1)[1].strip().strip('"').strip("'")
                break

print("\n[2] BÍ MẬT 2: GEMINI_API_KEY")
if gemini_key:
    print(f"    Giá trị: {gemini_key[:8]}...{gemini_key[-4:]}")
else:
    print("    [!] Chưa tìm thấy GEMINI_API_KEY trong .env")

print("\n---------------------------------------------------------------------")
print("📋 CÁC BƯỚC NẠP LÊN GITHUB:")
print("1. Vào GitHub repo của bạn -> Bấm mục 'Settings' -> 'Secrets and variables' -> 'Actions'.")
print("2. Bấm 'New repository secret':")
print("   - Name:  X_SESSION_JSON_BASE64")
print("   - Secret: Nhấn Ctrl + V (Dán chuỗi vừa copy)")
print("3. Bấm 'New repository secret' lần 2:")
print("   - Name:  GEMINI_API_KEY")
print(f"   - Secret: {gemini_key}")
print("4. Vào tab 'Actions' -> Chọn workflow 'Cyber Shinobi Autonomous Cloud Poster' -> Bấm 'Run workflow' để test!")
print("=====================================================================\n")
