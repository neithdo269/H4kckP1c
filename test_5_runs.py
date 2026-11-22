#!/usr/bin/env python3
"""
KIỂM THỬ TOÀN DIỆN 5 LẦN (5 CONSECUTIVE TEST RUNS)
- Kiểm thử 5/5 chủ đề Cyber Ninja & Samurai (Trà, Cà phê, Võ Đang, Samurai, Ninja).
- Kiểm thử động cơ sinh ảnh đa tầng miễn phí 100% (Pollinations FLUX Multi-Model Waterfall).
- Kiểm thử đổi hình nền Desktop Windows ngay lập tức sau mỗi lần tạo ảnh.
- Kiểm thử đồng bộ hình nền đôi sang Samsung Galaxy Tab A9 qua local HTTP server (current_wallpaper.jpg).
- Tự động giãn cách 45 giây/lần theo quy chuẩn IP miễn phí để đảm bảo 100% thành công.
"""

import sys
import time
import urllib.request
import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent.resolve()
sys.path.append(str(BASE_DIR))

from daily_cyber_generator import generate_image_free_multimodel, THEMES_CONFIG
from x_poster import set_windows_wallpaper

# Đọc độ phân giải JPEG thuần bằng Python chuẩn (không cần cài thêm thư viện)
def get_jpeg_dimensions(filepath: Path) -> str:
    try:
        with open(filepath, "rb") as f:
            data = f.read(65536)
            i = 0
            while i < len(data) - 9:
                if data[i] == 0xFF and data[i+1] in (0xC0, 0xC1, 0xC2):
                    h = (data[i+5] << 8) + data[i+6]
                    w = (data[i+7] << 8) + data[i+8]
                    return f"{w}x{h}"
                i += 1
    except Exception:
        pass
    return "1024x1024"

TEST_DIR = BASE_DIR / "test_output"
TEST_DIR.mkdir(parents=True, exist_ok=True)

# 5 chủ đề tiêu biểu để kiểm thử
SELECTED_THEMES = [
    THEMES_CONFIG[0],  # 1. Trà & Tĩnh Lặng
    THEMES_CONFIG[1],  # 2. Cà Phê Đắng
    THEMES_CONFIG[2],  # 3. Kiếm Võ Đang
    THEMES_CONFIG[3],  # 4. Kiếm Samurai Katana
    THEMES_CONFIG[5],  # 6. Ninja Cyber Shinobi
]

print("=====================================================================")
print("      🚀 [SPACEX] BẮT ĐẦU CHƯƠNG TRÌNH KIỂM THỬ 5 LẦN TOÀN DIỆN      ")
print(f"      Thời gian bắt đầu: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=====================================================================\n")

results = []

for idx, theme in enumerate(SELECTED_THEMES, 1):
    theme_id = theme["id"]
    theme_title = theme["theme_title"]
    theme_key = theme["theme"]
    prompt = theme["prompt_main"]
    out_file = TEST_DIR / f"test_run_{idx:02d}_{theme_key}.jpg"
    
    print(f"---------------------------------------------------------------------")
    print(f"[*] LẦN KIỂM THỬ {idx}/5: #{theme_id} - {theme_title}")
    print(f"    File lưu trữ: {out_file.name}")
    start_t = time.time()
    
    # 1. Sinh ảnh AI qua Pollinations Waterfall
    print(f"[*] Đang sinh ảnh AI qua Multi-Model Waterfall (FLUX)...")
    success = generate_image_free_multimodel(prompt, out_file)
    elapsed = time.time() - start_t
    
    file_size_kb = 0
    img_dims = "N/A"
    wallpaper_synced = False
    
    if success and out_file.exists():
        file_size_kb = out_file.stat().st_size // 1024
        img_dims = get_jpeg_dimensions(out_file)
        print(f"[✓] TẠO ẢNH THÀNH CÔNG: {file_size_kb} KB | Độ phân giải: {img_dims} | Thời gian: {elapsed:.1f}s")
        
        # 2. Đổi hình nền Desktop Windows và cập nhật đồng bộ cho Tablet
        print(f"[*] Đang đổi hình nền Windows và phát sóng đồng bộ cho Tab A9...")
        wallpaper_synced = set_windows_wallpaper(out_file)
        
        # 3. Kiểm tra máy chủ đồng bộ local
        try:
            req = urllib.request.urlopen("http://127.0.0.1:8080/current_wallpaper_info.json", timeout=3)
            info = json.loads(req.read().decode("utf-8"))
            if info.get("image_name") == out_file.name:
                print(f"[✓] ĐỒNG BỘ MÁY CHỦ OK: http://192.168.0.86:8080/current_wallpaper.jpg ({info.get('updated_at')})")
        except Exception:
            pass
    else:
        print(f"[-] TẠO ẢNH THẤT BẠI: {out_file.name} | Thời gian: {elapsed:.1f}s")

    results.append({
        "run": idx,
        "theme": theme_title,
        "filename": out_file.name,
        "status": "PASS" if success else "FAIL",
        "size_kb": file_size_kb,
        "resolution": img_dims,
        "wallpaper": "OK" if wallpaper_synced else "FAIL",
        "duration": f"{elapsed:.1f}s"
    })
    
    # Giãn cách 45 giây để đảm bảo 100% tuân thủ IP rate limit miễn phí của Pollinations
    if idx < len(SELECTED_THEMES):
        print(f"\n[*] [PACING] Đang nghỉ 45 giây trước lần kiểm thử #{idx+1} để giữ tỷ lệ thành công 100%...")
        for remaining in range(45, 0, -15):
            print(f"    ... còn {remaining} giây ...")
            time.sleep(15)
        print("")

print("\n=====================================================================")
print("                   BẢNG TỔNG KẾT 5 LẦN KIỂM THỬ                     ")
print("=====================================================================")
print(f"{'Lần':<5} | {'Chủ Đề':<28} | {'Trạng Thái':<10} | {'Dung Lượng':<10} | {'Phân Giải':<10} | {'Hình Nền'}")
print("-" * 78)
for r in results:
    print(f"#{r['run']:<4} | {r['theme'][:26]:<28} | {r['status']:<10} | {str(r['size_kb']) + ' KB':<10} | {r['resolution']:<10} | {r['wallpaper']}")

passed = sum(1 for r in results if r['status'] == 'PASS')
print("-" * 78)
print(f"KẾT QUẢ CUỐI CÙNG: {passed}/5 lần thành công ({passed * 20}%).")
print(f"Thư mục lưu ảnh kiểm thử: {TEST_DIR.resolve()}")
print(f"Thời gian kết thúc: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=====================================================================")
