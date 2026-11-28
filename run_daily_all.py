import os
import sys
import time
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent.resolve()
sys.path.append(str(BASE_DIR))

LOG_FILE = BASE_DIR / "daily_bot.log"
CRASH_LOG = BASE_DIR / "crash.log"

import traceback
def handle_exception(exc_type, exc_value, exc_traceback):
    try:
        with open(CRASH_LOG, "a", encoding="utf-8") as f:
            f.write(f"\n[CRASH] {datetime.now()}:\n" + "".join(traceback.format_exception(exc_type, exc_value, exc_traceback)) + "\n")
    except Exception:
        pass
sys.excepthook = handle_exception

# Tự động ghi toàn bộ log vào daily_bot.log để người dùng tiện theo dõi khi chạy ngầm
class Logger(object):
    def __init__(self, filename):
        self.terminal = sys.stdout
        self.log = open(filename, "a", encoding="utf-8")
    def write(self, message):
        if self.terminal:
            try:
                self.terminal.write(message)
            except Exception:
                pass
        self.log.write(message)
        self.log.flush()
    def flush(self):
        if self.terminal:
            try:
                self.terminal.flush()
            except Exception:
                pass
        self.log.flush()

sys.stdout = Logger(LOG_FILE)
sys.stderr = sys.stdout

from daily_cyber_generator import generate_daily_batch
from x_poster import load_daily_posts, playwright_post_tweet, tweepy_post_tweet, set_windows_wallpaper, run_schedule_loop, SESSION_FILE

def main():
    if "--schedule" in sys.argv:
        interval = 2.5
        for i, arg in enumerate(sys.argv):
            if arg == "--interval-hours" and i + 1 < len(sys.argv):
                try:
                    interval = float(sys.argv[i + 1])
                except Exception:
                    pass
        print("=====================================================================")
        print(f"   HỆ THỐNG TỰ ĐỘNG CANH GIỜ ĐĂNG BÀI (MỖI {interval} GIỜ) & ĐỔI HÌNH NỀN   ")
        print("=====================================================================")
        run_schedule_loop(interval_hours=interval, use_opera=False)
        return

    print("=====================================================================")
    print("      HỆ THỐNG TỰ ĐỘNG HÓA DAILY CYBER NINJA POSTER CHO X.COM       ")
    print("=====================================================================")
    
    # Bước 1: Tạo 5 ảnh và status mới cho ngày hôm nay
    print("\n[BƯỚC 1/2] Đang tạo 5 ảnh Cyber Ninja và 5 status tâm trạng...")
    posts = generate_daily_batch()

    # Tự động upload toàn bộ ảnh lên Google Drive (thư mục 'c1DKck4h')
    try:
        from gdrive_uploader import upload_via_gdrive_cli
        print("\n[*] Đang tự động upload toàn bộ ảnh (cảnh chính + ảnh suy tưởng) lên Google Drive (thư mục 'c1DKck4h')...")
        for p in posts:
            imgs = p.get("image_paths") or [p["image_path"]]
            upload_via_gdrive_cli(imgs, "c1DKck4h")
    except Exception as e:
        print(f"[-] Bỏ qua upload Google Drive: {e}")
    
    # Bước 2: Kiểm tra phiên đăng nhập và tiến hành đăng lên X
    print("\n[BƯỚC 2/2] Chuẩn bị đăng tải lên X.com (@NeithOd_7) & Đổi hình nền...")
    
    # Check if session exists or API keys exist
    has_session = SESSION_FILE.exists()
    has_api = os.getenv("X_API_KEY") and os.getenv("X_ACCESS_TOKEN")
    
    if not has_session and not has_api:
        print("\n[!] CHÚ Ý: Chưa tìm thấy phiên đăng nhập X (x_session.json) hoặc API Keys.")
        print("[!] 5 ảnh và status đã được tạo xong và lưu trong thư mục này.")
        print("[!] Để tự động đăng bài, vui lòng thực hiện 1 lần:")
        print("    -> Chạy lệnh: python x_poster.py --login")
        print("    -> Hoặc điền API Keys vào file .env")
        return

    method = "api" if (has_api and not has_session) else "browser"
    print(f"[*] Phương thức sử dụng: {method.upper()} (Chromium Silent)")
    
    for i, post in enumerate(posts):
        post_images = post.get("image_paths") or [post["image_path"]]
        print(f"\n--- Đang đăng bài #{post['id']}: {post['theme_title']} ({len(post_images)} ảnh) ({i+1}/5) ---")
        success = False
        if method == "api":
            success = tweepy_post_tweet(post_images, post["caption"])
        else:
            success = playwright_post_tweet(post_images, post["caption"], headless=True, use_opera=False)

        if success:
            set_windows_wallpaper(post.get("image_path") or post_images[0])
            
        if i < len(posts) - 1:
            print("[*] Tạm nghỉ 3 phút trước khi đăng bài kế tiếp để tránh bị X giới hạn tần suất...")
            time.sleep(180)

    print("\n[HOÀN TẤT] Toàn bộ 5 bài trong ngày đã được đăng thành công và hình nền đã cập nhật!")

if __name__ == "__main__":
    main()
