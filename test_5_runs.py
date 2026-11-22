import time
import os
from datetime import datetime
from pathlib import Path
from daily_cyber_generator import generate_image_free_multimodel, THEMES_CONFIG

# Không cần PIL - đọc độ phân giải JPEG thuần bằng Python chuẩn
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

TEST_DIR = Path(__file__).parent / "test_output"
TEST_DIR.mkdir(parents=True, exist_ok=True)

# Chọn 5 chủ đề tiêu biểu để kiểm thử
SELECTED_THEMES = [
    THEMES_CONFIG[0],  # 1. Trà
    THEMES_CONFIG[1],  # 2. Cà phê
    THEMES_CONFIG[2],  # 3. Kiếm Võ Đang
    THEMES_CONFIG[3],  # 4. Kiếm Samurai Katana
    THEMES_CONFIG[5],  # 6. Ninja Cyber Shinobi
]

print("=====================================================================")
print(f"   [KIỂM THỬ] BẮT ĐẦU CHẠY 5 LẦN TẠO ẢNH (ZERO DEPENDENCIES)       ")
print(f"   Thời gian bắt đầu: {datetime.now().strftime('%H:%M:%S')}")
print("=====================================================================\n")

results = []

for idx, theme in enumerate(SELECTED_THEMES, 1):
    theme_id = theme["id"]
    theme_title = theme["theme_title"]
    prompt = theme["prompt_main"]
    out_file = TEST_DIR / f"test_run_{idx:02d}_{theme['theme']}.jpg"
    
    print(f"---------------------------------------------------------------------")
    print(f"[*] LẦN KIỂM THỬ {idx}/5: #{theme_id} - {theme_title}")
    print(f"    File đích: {out_file.name}")
    start_t = time.time()
    
    success = generate_image_free_multimodel(prompt, out_file)
    elapsed = time.time() - start_t
    
    file_size_kb = 0
    img_dims = "N/A"
    if success and out_file.exists():
        file_size_kb = out_file.stat().st_size // 1024
        img_dims = get_jpeg_dimensions(out_file)
        print(f"[✓] THÀNH CÔNG: {out_file.name} | Kích thước: {file_size_kb} KB | Độ phân giải: {img_dims} | Thời gian: {elapsed:.1f}s")
    else:
        print(f"[-] THẤT BẠI: {out_file.name} | Thời gian: {elapsed:.1f}s")

    results.append({
        "run": idx,
        "theme": theme_title,
        "filename": out_file.name,
        "status": "PASS" if success else "FAIL",
        "size_kb": file_size_kb,
        "resolution": img_dims,
        "duration": f"{elapsed:.1f}s"
    })
    
    if idx < len(SELECTED_THEMES):
        print(f"[*] Đang nghỉ 45 giây theo quy chuẩn IP miễn phí trước lần thử tiếp theo...")
        time.sleep(45)

print("\n=====================================================================")
print("                   BẢNG TỔNG KẾT 5 LẦN KIỂM THỬ                     ")
print("=====================================================================")
print(f"{'Lần':<5} | {'Chủ Đề':<32} | {'Trạng Thái':<10} | {'Dung Lượng':<10} | {'Độ Phân Giải':<12}")
print("-" * 75)
for r in results:
    print(f"#{r['run']:<4} | {r['theme'][:30]:<32} | {r['status']:<10} | {str(r['size_kb']) + ' KB':<10} | {r['resolution']:<12}")

passed = sum(1 for r in results if r['status'] == 'PASS')
print("-" * 75)
print(f"TỔNG KẾT: {passed}/5 lần thành công ({passed * 20}%).")
print(f"Thư mục lưu ảnh kiểm thử: {TEST_DIR.resolve()}")
print("=====================================================================")
