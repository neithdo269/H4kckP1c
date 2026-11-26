import os
import sys
import time
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).parent.resolve()
OPERA_PATH = r"C:\Users\Do Cong Minh Thien\AppData\Local\Programs\Opera GX\opera.exe"
GDRIVE_CMD = r"C:\Users\Do Cong Minh Thien\.gemini\antigravity\bin\gdrive.cmd"
TARGET_IMG = BASE_DIR / "images" / "cyber_ninja_01.jpg"
if not TARGET_IMG.exists():
    TARGET_IMG = BASE_DIR / "images" / "assets" / "cyber_wudang_sword_tea.jpg"
if not TARGET_IMG.exists():
    TARGET_IMG = BASE_DIR / "cyber_ninja_01.jpg"

def main():
    print("=================================================================")
    print("      CẤP QUYỀN GOOGLE DRIVE TRỰC TIẾP TRÊN OPERA GX             ")
    print("=================================================================")

    print("[*] Đang khởi động Google Drive CLI...")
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
        if "https://accounts.google.com" in line_clean:
            auth_url = line_clean
            break

    if not auth_url:
        print("[-] Không lấy được link xác thực từ gdrive CLI.")
        proc.kill()
        return

    print("\n[+] ĐÃ TẠO LINK XÁC THỰC THÀNH CÔNG!")
    print(f"\n👉 LINK ĐĂNG NHẬP:\n{auth_url}\n")
    print("[*] Đang gửi lệnh mở tab mới trên trình duyệt Opera GX của bạn...")

    # Mở trực tiếp tab mới trên Opera GX qua lệnh start
    if os.path.exists(OPERA_PATH):
        os.system(f'start "" "{OPERA_PATH}" "{auth_url}"')
    else:
        os.system(f'start "" "{auth_url}"')

    print("\n=================================================================")
    print("👉 HÃY KIỂM TRA TRÌNH DUYỆT OPERA GX VỪA BẬT LÊN:")
    print("   1. Chọn tài khoản Google.")
    print("   2. Bấm 'Nâng cao' -> 'Đi tới...' (nếu có thông báo bảo mật).")
    print("   3. Tích chọn quyền Google Drive và bấm 'Cho phép (Allow)'.")
    print("=================================================================")
    print("[*] Đang chờ xác nhận từ Opera GX... (hoặc nếu trang web báo lỗi không kết nối, hãy dán link trên thanh địa chỉ vào bên dưới):")

    # Đợi người dùng hoàn tất
    while proc.poll() is None:
        time.sleep(1)

    if proc.returncode == 0:
        print("\n=================================================================")
        print("[THÀNH CÔNG] Đăng nhập Google Drive hoàn tất!")
        print("=================================================================")
        print(f"[*] Đang tự động tạo thư mục 'c1DKck4h' và upload '{TARGET_IMG.name}'...")
        try:
            from gdrive_uploader import upload_via_gdrive_cli
            upload_via_gdrive_cli(str(TARGET_IMG), "c1DKck4h")
        except Exception as e:
            print(f"[-] Lỗi upload: {e}")
    else:
        print(f"\n[-] Tiến trình kết thúc với mã: {proc.returncode}")

if __name__ == "__main__":
    main()
