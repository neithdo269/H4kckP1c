#!/usr/bin/env python3
"""
ĐỒNG BỘ HÌNH NỀN CYBER NINJA SONG KIẾM HỢP BÍCH
- Chạy ngầm trên Samsung Galaxy Tab A9 (Termux).
- Cứ mỗi khi Laptop đăng bài và đổi hình nền Windows (mỗi 2.5 tiếng):
  1. Âm thầm tải ảnh mới nhất về thư mục ảnh của Samsung Tab A9 (/sdcard/Pictures/CyberNinja/).
  2. Âm thầm đổi hình nền Samsung Tab A9 theo đúng ảnh của Laptop.
  3. Hoàn toàn KHÔNG mở App X, KHÔNG giật màn hình, KHÔNG ảnh hưởng việc dùng tablet!
"""

import os
import sys
import time
import json
import subprocess
import urllib.request
from pathlib import Path

# Địa chỉ IP của máy chủ nội bộ trên Laptop
SERVER_URL = "http://192.168.0.86:8080"
SAVE_DIR = Path("/sdcard/Pictures/CyberNinja")

def enable_wake_lock():
    try:
        subprocess.run(["termux-wake-lock"], check=False, timeout=3)
        print("[*] [WAKE-LOCK] Đã giữ kết nối ngầm 24/7 cho Termux trên Tab A9.")
    except Exception:
        pass

def set_android_wallpaper(file_path: str):
    try:
        res = subprocess.run(["termux-wallpaper", "-f", str(file_path)], capture_output=True, text=True, timeout=8)
        if res.returncode == 0:
            print(f"[✓] [WALLPAPER] ĐÃ ĐỔI HÌNH NỀN SAMSUNG TAB A9 THÀNH CÔNG!")
            return True
        else:
            print(f"[-] [WALLPAPER] termux-wallpaper trả về mã: {res.returncode}")
    except subprocess.TimeoutExpired:
        print("[-] [WALLPAPER] termux-wallpaper phản hồi chậm (>8s), bỏ qua.")
    except Exception as e:
        print(f"[-] Lỗi đổi wallpaper: {e}")
    return False

def main():
    enable_wake_lock()
    try:
        SAVE_DIR.mkdir(parents=True, exist_ok=True)
    except Exception:
        pass

    print("=====================================================================")
    print("   ⚔️ ĐỒNG BỘ HÌNH NỀN CYBER NINJA TỪ LAPTOP SANG SAMSUNG TAB A9   ")
    print(f"   KẾT NỐI MÁY CHỦ: {SERVER_URL}                                    ")
    print("=====================================================================")
    print("[*] Đang chờ tín hiệu bài đăng mới từ Laptop...")

    last_synced_image = None
    state_file = Path(__file__).parent / "tab_sync_state.txt"
    if state_file.exists():
        try:
            last_synced_image = state_file.read_text(encoding="utf-8").strip()
        except Exception:
            pass

    while True:
        try:
            # 1. Kiểm tra thông tin hình nền hiện tại trên Laptop
            info_url = f"{SERVER_URL}/current_wallpaper_info.json"
            req = urllib.request.Request(info_url, headers={"User-Agent": "SamsungTabA9-Sync/1.0"})
            with urllib.request.urlopen(req, timeout=5) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    img_name = data.get("image_name")
                    updated_at = data.get("updated_at", "")

                    if img_name and img_name != last_synced_image:
                        print(f"\n[🚀 PHÁT HIỆN ẢNH MỚI TỪ LAPTOP: {img_name} ({updated_at})]")
                        
                        # 2. Tải ảnh về thư viện Samsung Gallery
                        dest_file = SAVE_DIR / img_name
                        img_url = f"{SERVER_URL}/current_wallpaper.jpg"
                        print(f"[*] Đang tải ảnh về /sdcard/Pictures/CyberNinja/{img_name}...")
                        urllib.request.urlretrieve(img_url, dest_file)
                        print(f"[✓] Đã lưu vào Thư viện ảnh (Samsung Gallery)!")

                        # 3. Đổi hình nền Samsung Tab A9 đồng bộ với Laptop
                        print("[*] Đang đổi hình nền Samsung Tab A9 theo Laptop...")
                        set_android_wallpaper(str(dest_file))

                        last_synced_image = img_name
                        try:
                            state_file.write_text(img_name, encoding="utf-8")
                        except Exception:
                            pass
                        print(f"[⚔️ ĐỒNG BỘ HOÀN TẤT] Cả Laptop và Tablet đã khoác chung hình nền {img_name}!\n")

        except urllib.error.URLError:
            # Laptop đang ngủ hoặc chưa khởi động server, tiếp tục chờ
            pass
        except Exception as e:
            pass

        # Kiểm tra mỗi 15 giây
        time.sleep(15)

if __name__ == "__main__":
    main()
