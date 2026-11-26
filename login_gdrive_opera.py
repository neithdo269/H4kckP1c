import os
import sys
import time
import subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE_DIR = Path(__file__).parent.resolve()
OPERA_PATH = r"C:\Users\Do Cong Minh Thien\AppData\Local\Programs\Opera GX\opera.exe"
GDRIVE_CMD = r"C:\Users\Do Cong Minh Thien\.gemini\antigravity\bin\gdrive.cmd"
TARGET_IMG = BASE_DIR / "images" / "cyber_ninja_01.jpg"
if not TARGET_IMG.exists():
    TARGET_IMG = BASE_DIR / "images" / "assets" / "cyber_wudang_sword_tea.jpg"
if not TARGET_IMG.exists():
    TARGET_IMG = BASE_DIR / "cyber_ninja_01.jpg"

def login_and_upload():
    print("=================================================================")
    print("   KHỞI ĐỘNG CẤP QUYỀN GOOGLE DRIVE TRỰC TIẾP TRÊN OPERA GX      ")
    print("=================================================================")

    # 1. Khởi chạy tiến trình gdrive auth login với stdin PIPE
    print("[*] Đang khởi tạo phiên xác thực Google Drive...")
    proc = subprocess.Popen(
        [GDRIVE_CMD, "auth", "login"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        bufsize=1
    )

    auth_url = None
    for line in iter(proc.stdout.readline, ""):
        line_clean = line.strip()
        print("[gdrive]:", line_clean)
        if "https://accounts.google.com" in line_clean:
            auth_url = line_clean
            break

    if not auth_url:
        print("[-] Không tìm thấy URL xác thực.")
        proc.kill()
        return False

    print(f"[*] Đang trực tiếp mở Opera GX với link cấp quyền...")

    # 2. Sử dụng Playwright mở Opera GX
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=OPERA_PATH,
            headless=False,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--no-first-run",
                "--no-default-browser-check",
                "--start-maximized"
            ]
        )
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        page.goto(auth_url)
        page.bring_to_front()

        print("\n=======================================================")
        print("👉 OPERA GX ĐÃ MỞ!")
        print("1. Chọn tài khoản Google của bạn.")
        print("2. (Nếu hiện thông báo chưa xác minh: Bấm Nâng cao -> Đi tới ...)")
        print("3. Tích chọn quyền Google Drive và bấm Cho phép (Allow).")
        print("=======================================================\n")

        # 3. Theo dõi tự động URL chuyển hướng chứa code= hoặc 127.0.0.1
        code_submitted = False
        start_time = time.time()
        while time.time() - start_time < 300: # 5 phút tối đa
            if proc.poll() is not None:
                # Tiến trình đã tự hoàn thành (qua localhost redirect)
                break

            current_url = page.url
            # Chỉ bắt URL khi Google đã chuyển hướng về localhost/127.0.0.1 và có mã code
            if (current_url.startswith("http://127.0.0.1") or current_url.startswith("http://localhost")) and "code=" in current_url and not code_submitted:
                print(f"[*] Phát hiện URL chuyển hướng thành công: {current_url[:60]}...")
                try:
                    proc.stdin.write(current_url + "\n")
                    proc.stdin.flush()
                    code_submitted = True
                    print("[+] Đã tự động chuyển mã xác thực vào gdrive CLI!")
                except Exception as e:
                    print(f"[!] Gửi mã thất bại: {e}")
                break

            time.sleep(1)

        # Chờ tiến trình gdrive kết thúc
        proc.wait(timeout=30)
        ret = proc.returncode
        time.sleep(2)
        browser.close()

    if ret == 0:
        print("\n=======================================================")
        print("[THÀNH CÔNG] Đăng nhập Google Drive thành công!")
        print("=======================================================\n")

        # 4. Tự động gọi gdrive_uploader để tạo thư mục 'c1DKck4h' và upload ảnh
        print(f"[*] Đang tiến hành tạo thư mục 'c1DKck4h' và upload ảnh '{TARGET_IMG.name}'...")
        try:
            from gdrive_uploader import upload_via_gdrive_cli
            upload_via_gdrive_cli(str(TARGET_IMG), "c1DKck4h")
        except Exception as e:
            print(f"[-] Lỗi khi upload: {e}")
        return True
    else:
        print(f"[-] Tiến trình xác thực kết thúc với mã lỗi: {ret}")
        return False

if __name__ == "__main__":
    login_and_upload()
