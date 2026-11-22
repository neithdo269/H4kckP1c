#!/usr/bin/env python3
"""
HỆ THỐNG TỰ ĐỘNG HÓA CYBER NINJA & SAMURAI CHO SAMSUNG GALAXY TAB A9
- Chạy ngầm 24/7 trên môi trường Termux (Android).
- Tự động sinh 6 cặp ảnh Cyber Ninja chất lượng cao (FLUX Multi-Model).
- Tự động đổi hình nền Samsung Tab A9 sang ảnh Cyber Ninja mới nhất.
- Tự động đăng bài lên X.com (@NeithOd_7).
- Tự động giữ kết nối chống ngủ (Wake-lock) để máy tính bảng không bị tắt ngầm khi khóa màn hình.
"""

import os
import sys
import time
import json
import subprocess
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent.resolve()
sys.path.append(str(BASE_DIR))

# Đảm bảo Termux không bị Android tắt tiến trình khi tắt màn hình
def enable_termux_wake_lock():
    try:
        subprocess.run(["termux-wake-lock"], check=False)
        print("[*] [WAKE-LOCK] Đã kích hoạt chế độ chống ngủ cho Termux trên Tab A9.")
    except Exception:
        pass

# Đổi hình nền màn hình chính của Samsung Tab A9
def set_android_wallpaper(image_path: str):
    try:
        abs_path = str(Path(image_path).resolve())
        # Thử đổi qua termux-wallpaper nếu đã cài Termux:API
        res = subprocess.run(["termux-wallpaper", "-f", abs_path], capture_output=True, text=True)
        if res.returncode == 0:
            print(f"[WALLPAPER] >>> Đã đổi hình nền Samsung Tab A9 sang: {Path(image_path).name} <<<")
            return True
    except Exception as e:
        print(f"[-] Bỏ qua đổi wallpaper Android: {e}")
    return False

# Mở Intent chia sẻ ảnh + Caption thẳng sang ứng dụng X trên Samsung Tab A9
def post_via_android_intent(image_path: str, caption: str):
    try:
        abs_path = str(Path(image_path).resolve())
        # Sao chép ảnh ra thư mục công khai của máy tính bảng nếu cần
        public_dir = Path("/sdcard/Pictures/CyberNinja")
        public_dir.mkdir(parents=True, exist_ok=True)
        target_file = public_dir / Path(image_path).name
        
        with open(abs_path, "rb") as sf, open(target_file, "wb") as df:
            df.write(sf.read())
            
        print(f"[*] Đã xuất ảnh ra thư mục ảnh Tab A9: {target_file}")
        
        # Mở app X với ảnh và caption được điền sẵn
        cmd = [
            "am", "start",
            "-a", "android.intent.action.SEND",
            "-t", "image/jpeg",
            "--eu", "android.intent.extra.STREAM", f"file://{target_file}",
            "-e", "android.intent.extra.TEXT", caption,
            "com.twitter.android"
        ]
        subprocess.run(cmd, check=False)
        print(f"[✓] Đã kích hoạt chia sẻ ảnh và status sang App X trên Samsung Tab A9!")
        return True
    except Exception as e:
        print(f"[-] Lỗi kích hoạt Android Intent: {e}")
        return False

def main():
    enable_termux_wake_lock()
    print("=====================================================================")
    print("   H4kckP1c CHO SAMSUNG GALAXY TAB A9 - CHẾ ĐỘ TỰ ĐỘNG HÓA 24/7      ")
    print("=====================================================================")
    
    from daily_cyber_generator import generate_daily_batch
    from x_poster import load_daily_state, save_daily_state, tweepy_post_tweet
    
    interval_hours = 2.5
    interval_seconds = int(interval_hours * 3600)
    
    while True:
        now = datetime.now()
        now_ts = time.time()
        today_str = now.strftime("%Y-%m-%d")
        
        state = load_daily_state()
        posts_file = BASE_DIR / "daily_posts.json"
        
        posts = []
        if posts_file.exists():
            try:
                with open(posts_file, "r", encoding="utf-8") as f:
                    posts = json.load(f)
            except Exception:
                posts = []
                
        unposted = [p for p in posts if p["id"] not in state.get("posted_ids", [])]
        
        # Nếu đã đăng hết hoặc chưa có bài nào, sinh đợt mới
        if not unposted:
            print(f"\n[*] Đang khởi tạo đợt ảnh & status mới trên Tab A9 cho ngày {today_str}...")
            posts = generate_daily_batch(force_regenerate=True)
            state["date"] = today_str
            state["posted_ids"] = []
            save_daily_state(state)
            unposted = posts

        last_post_time = state.get("last_post_time")
        time_to_post = False
        
        if last_post_time is None:
            time_to_post = True
        else:
            elapsed = now_ts - last_post_time
            if elapsed >= interval_seconds:
                time_to_post = True
            else:
                remaining = interval_seconds - elapsed
                print(f"[*] [CANH GIỜ: {now.strftime('%H:%M:%S')}] Bài tiếp theo sẽ đăng sau {remaining/60:.1f} phút nữa...")
                
        if time_to_post and unposted:
            next_post = unposted[0]
            print(f"\n=====================================================================")
            print(f"[*] ĐẾN GIỜ ĐĂNG BÀI #{next_post['id']}: {next_post['theme_title']}")
            print(f"=====================================================================")
            
            post_imgs = next_post.get("image_paths") or [next_post["image_path"]]
            caption = next_post["caption"]
            
            # 1. Đổi hình nền Samsung Tab A9
            set_android_wallpaper(post_imgs[0])
            
            # 2. Đăng bài lên X: Thử qua API trước, nếu không có API thì chia sẻ qua App X
            has_api = os.getenv("X_API_KEY") and os.getenv("X_ACCESS_TOKEN")
            success = False
            if has_api:
                print("[*] Đang đăng bài qua Twitter API v2...")
                success = tweepy_post_tweet(post_imgs, caption)
            else:
                print("[*] Đang đẩy bài đăng sang ứng dụng X trên Samsung Tab A9...")
                success = post_via_android_intent(post_imgs[0], caption)
                
            if success:
                posted_ids = state.get("posted_ids", [])
                if next_post["id"] not in posted_ids:
                    posted_ids.append(next_post["id"])
                state["posted_ids"] = posted_ids
                state["last_post_time"] = time.time()
                state["last_post_datetime"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                save_daily_state(state)
                print(f"[✓] Đã xử lý xong bài #{next_post['id']} thành công!")

        # Nghỉ 60 giây trước lần kiểm tra đồng hồ tiếp theo
        time.sleep(60)

if __name__ == "__main__":
    main()
