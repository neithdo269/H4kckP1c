#!/usr/bin/env python3
"""
HỆ THỐNG TỰ ĐỘNG HÓA CYBER NINJA & SAMURAI CHO SAMSUNG GALAXY TAB A9
- LỰA CHỌN B: TỰ ĐỘNG HÓA 0Đ MIỄN PHÍ 100% (CHẾ ĐỘ 1 CHẠM QUA APP X).
- Cứ mỗi 2.5 giờ:
  1. Tự động sinh ảnh AI Cyber Shinobi & Samurai chất lượng cao (FLUX Multi-Model).
  2. Tự động đổi hình nền cho Samsung Tab A9 (kèm timeout chống treo).
  3. Tự động bật giao diện soạn bài của App X kèm sẵn Ảnh & Thơ Caption, chỉ cần 1 chạm bấm [Đăng]!
  4. Tự động giữ kết nối chống ngủ (Wake-lock) để chạy 24/7 khi khóa màn hình.
"""

import os
import sys
import time
import json
import argparse
import subprocess
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent.resolve()
sys.path.append(str(BASE_DIR))

# Nạp file cấu hình .env nếu có
ENV_FILE = BASE_DIR / ".env"
if ENV_FILE.exists():
    try:
        from dotenv import load_dotenv
        load_dotenv(ENV_FILE)
    except ImportError:
        with open(ENV_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    os.environ[k.strip()] = v.strip().strip('"').strip("'")

# Kích hoạt Wake-lock để Termux không bị Android tắt khi tắt màn hình
def enable_termux_wake_lock():
    try:
        subprocess.run(["termux-wake-lock"], check=False, timeout=3)
        print("[*] [WAKE-LOCK] Đã kích hoạt chế độ chống ngủ ngầm cho Termux trên Tab A9.")
    except Exception:
        pass

# Đổi hình nền màn hình chính của Samsung Tab A9 (kèm timeout 8s chống treo)
def set_android_wallpaper(image_path: str):
    try:
        abs_path = str(Path(image_path).resolve())
        print(f"[*] Đang cập nhật hình nền Tab A9: {Path(image_path).name}...")
        res = subprocess.run(["termux-wallpaper", "-f", abs_path], capture_output=True, text=True, timeout=8)
        if res.returncode == 0:
            print(f"[✓] [WALLPAPER] ĐÃ ĐỔI HÌNH NỀN SAMSUNG TAB A9 THÀNH CÔNG!")
            return True
        else:
            print(f"[-] [WALLPAPER] termux-wallpaper trả về mã: {res.returncode}")
    except subprocess.TimeoutExpired:
        print("[-] [WALLPAPER] termux-wallpaper phản hồi chậm (>8s), tự động bỏ qua để tiến trình tiếp tục.")
    except Exception as e:
        print(f"[-] [WALLPAPER] Bỏ qua đổi wallpaper: {e}")
    return False

# Mở Intent chia sẻ ảnh + caption sang ứng dụng X (Chế độ 0đ 1-chạm)
def post_via_android_intent(image_path: str, caption: str):
    try:
        abs_path = str(Path(image_path).resolve())
        public_dir = Path("/sdcard/Pictures/CyberNinja")
        
        # 1. Lưu ảnh vào thư mục công khai của Tab A9 (hiển thị ngay trong Samsung Gallery)
        img_to_share = abs_path
        try:
            public_dir.mkdir(parents=True, exist_ok=True)
            target_file = public_dir / Path(image_path).name
            with open(abs_path, "rb") as sf, open(target_file, "wb") as df:
                df.write(sf.read())
            img_to_share = str(target_file)
            print(f"[✓] [GALLERY] Đã xuất ảnh sang Samsung Gallery: {target_file}")
        except Exception as e:
            print(f"[-] Không xuất được vào /sdcard/Pictures: {e}")

        # 2. Tự động sao chép caption vào bộ nhớ tạm (Clipboard) Android
        try:
            p = subprocess.Popen(["termux-clipboard-set"], stdin=subprocess.PIPE, text=True)
            p.communicate(input=caption, timeout=3)
            print("[✓] [CLIPBOARD] Đã sao chép sẵn Caption vào bộ nhớ tạm của máy tính bảng.")
        except Exception:
            pass

        # 3. Kích hoạt Intent mở App X (Twitter) với ảnh và text
        print("[*] Đang khởi động App X trên Samsung Tab A9...")
        cmd_twitter = [
            "am", "start",
            "-a", "android.intent.action.SEND",
            "-t", "image/jpeg",
            "--eu", "android.intent.extra.STREAM", f"file://{img_to_share}",
            "--es", "android.intent.extra.TEXT", caption,
            "com.twitter.android"
        ]
        res = subprocess.run(cmd_twitter, capture_output=True, text=True, check=False)
        
        # Fallback: nếu App X chưa mở được, bật bảng chia sẻ (Share Chooser) của hệ thống
        if res.returncode != 0:
            print("[*] Mở bảng chia sẻ hệ thống Android (Share Chooser)...")
            cmd_chooser = [
                "am", "start",
                "-a", "android.intent.action.SEND",
                "-t", "image/jpeg",
                "--eu", "android.intent.extra.STREAM", f"file://{img_to_share}",
                "--es", "android.intent.extra.TEXT", caption
            ]
            subprocess.run(cmd_chooser, check=False)
            
        print("\n" + "="*65)
        print("  🚀 [SPACEX LAUNCH] MÀN HÌNH TAB A9 ĐÃ BẬT BÀI ĐĂNG!")
        print("  👉 [CHỈ CẦN 1 CHẠM]: Anh chỉ cần bấm nút [Đăng / Post] trên màn hình!")
        print("="*65 + "\n")
        return True
    except Exception as e:
        print(f"[-] Lỗi kích hoạt Android Intent: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Cyber Ninja Engine trên Samsung Galaxy Tab A9")
    parser.add_argument("--mode", choices=["intent", "api"], default="intent",
                        help="Chế độ đăng: 'intent' (Mặc định: Miễn phí 0đ 1-chạm) hoặc 'api' (Twitter API v2)")
    parser.add_argument("--interval-hours", type=float, default=2.5,
                        help="Khoảng cách giữa các bài đăng tính bằng giờ (mặc định: 2.5 giờ)")
    parser.add_argument("--now", action="store_true",
                        help="Kích hoạt đăng bài ngay lập tức mà không cần chờ đồng hồ")
    parser.add_argument("--post-id", type=int, choices=[1, 2, 3, 4, 5, 6],
                        help="Kích hoạt đăng bài theo ID cụ thể (1-6)")
    args = parser.parse_args()

    enable_termux_wake_lock()
    print("=====================================================================")
    print("   H4kckP1c CHO SAMSUNG GALAXY TAB A9 - CHẾ ĐỘ 0Đ MIỄN PHÍ 1 CHẠM   ")
    print(f"   CHẾ ĐỘ: {args.mode.upper()} | CHU KỲ: {args.interval_hours} GIỜ/BÀI")
    print("=====================================================================")
    
    from daily_cyber_generator import generate_daily_batch
    from x_poster import load_daily_state, save_daily_state, tweepy_post_tweet
    
    interval_seconds = int(args.interval_hours * 3600)
    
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
                
        # Nếu chỉ định cụ thể --post-id
        if args.post_id:
            unposted = [p for p in posts if p["id"] == args.post_id]
            if not unposted:
                print(f"[-] Không tìm thấy bài #{args.post_id} trong daily_posts.json.")
                return
        else:
            unposted = [p for p in posts if p["id"] not in state.get("posted_ids", [])]
        
        # Nếu đã đăng hết bài trong đợt, sinh đợt mới
        if not unposted and not args.post_id:
            print(f"\n[*] Đang khởi tạo đợt 6 ảnh & status mới trên Tab A9 cho ngày {today_str}...")
            posts = generate_daily_batch(force_regenerate=True)
            state["date"] = today_str
            state["posted_ids"] = []
            save_daily_state(state)
            unposted = posts

        last_post_time = state.get("last_post_time")
        time_to_post = False
        
        if args.now or args.post_id or last_post_time is None:
            time_to_post = True
        else:
            elapsed = now_ts - last_post_time
            if elapsed >= interval_seconds:
                time_to_post = True
            else:
                remaining = interval_seconds - elapsed
                print(f"[*] [CANH GIỜ: {now.strftime('%H:%M:%S')}] Bài tiếp theo sẽ kích hoạt sau {remaining/60:.1f} phút nữa...")
                
        if time_to_post and unposted:
            next_post = unposted[0]
            print(f"\n=====================================================================")
            print(f"[*] KÍCH HOẠT BÀI #{next_post['id']}: {next_post['theme_title']}")
            print(f"=====================================================================")
            
            post_imgs = next_post.get("image_paths") or [next_post["image_path"]]
            caption = next_post["caption"]
            
            # 1. Tự động đổi hình nền Samsung Tab A9 (kèm timeout chống treo)
            set_android_wallpaper(post_imgs[0])
            
            # 2. Đăng bài lên X
            success = False
            if args.mode == "api":
                print("[*] Đang gửi bài qua Twitter API v2...")
                success = tweepy_post_tweet(post_imgs, caption)
                if not success:
                    print("[-] API thất bại, tự động chuyển sang chế độ Android Intent 1-chạm...")
                    success = post_via_android_intent(post_imgs[0], caption)
            else:
                print("[*] Đang mở bài viết trên App X (Chế độ 0đ 1-chạm)...")
                success = post_via_android_intent(post_imgs[0], caption)
                
            if success:
                posted_ids = state.get("posted_ids", [])
                if next_post["id"] not in posted_ids:
                    posted_ids.append(next_post["id"])
                state["posted_ids"] = posted_ids
                state["last_post_time"] = time.time()
                state["last_post_datetime"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                save_daily_state(state)
                print(f"[✓] ĐÃ HOÀN TẤT BÀI #{next_post['id']} THÀNH CÔNG VÀ LƯU TRẠNG THÁI!")

            # Nếu chạy cờ --now hoặc --post-id, thoát sau 1 lần chạy
            if args.now or args.post_id:
                print("[*] Chế độ chạy thử nghiệm hoàn tất. Để chạy ngầm 24/7, hãy chạy: python run_tab_a9.py")
                break

        # Nghỉ 60 giây trước lần kiểm tra đồng hồ tiếp theo
        time.sleep(60)

if __name__ == "__main__":
    main()
