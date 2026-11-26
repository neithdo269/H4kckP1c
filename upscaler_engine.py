#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
⚔️ 4K AI SUPER-RESOLUTION ENGINE (upscaler_engine.py) ⚔️
Tự động nâng cấp ảnh Cyber Ninja lên chuẩn 4K Ultra HD sắc nét 100%:
1. Sử dụng Real-ESRGAN NCNN Vulkan chạy trên GPU rời (NVIDIA GeForce GTX 950M).
2. Model: realesrgan-x4plus-anime (chuyên biệt cho Cyberpunk, nét viền và ánh sáng neon).
3. Scale 4x: Nâng ảnh 768x768 -> 3072x3072 (hoặc 1015x580 -> 4060x2320 chuẩn 4K).
4. Khử hoàn toàn vỡ hạt JPEG, khối nén, tăng độ nét viền cực hạn.
=============================================================================
"""

import os
import sys
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).parent.resolve()
TOOLS_DIR = BASE_DIR / "tools" / "realesrgan"
REALESRGAN_EXE = TOOLS_DIR / "realesrgan-ncnn-vulkan.exe"

def is_upscaler_available() -> bool:
    """Kiểm tra xem công cụ Real-ESRGAN đã sẵn sàng chưa."""
    return REALESRGAN_EXE.exists()

def upscale_image_4k(input_path: Path, output_path: Path = None, scale: int = 4, model_name: str = "realesrgan-x4plus-anime") -> bool:
    """
    Nâng cấp 1 file ảnh lên chuẩn 4K bằng Real-ESRGAN Vulkan.
    - input_path: File ảnh gốc đầu vào
    - output_path: File ảnh 4K đầu ra (nếu None sẽ ghi đè lên input_path)
    - scale: Tỷ lệ phóng to (mặc định 4x)
    """
    input_path = Path(input_path).resolve()
    if not input_path.exists():
        print(f"[-] Không tìm thấy ảnh đầu vào: {input_path}")
        return False

    if not is_upscaler_available():
        print(f"[-] Real-ESRGAN chưa sẵn sàng tại: {REALESRGAN_EXE}")
        return False

    final_output = Path(output_path).resolve() if output_path else input_path
    temp_output = input_path.parent / f"temp_4k_{input_path.stem}.png"

    cmd = [
        str(REALESRGAN_EXE),
        "-i", str(input_path),
        "-o", str(temp_output),
        "-n", model_name,
        "-s", str(scale)
    ]

    try:
        startupinfo = None
        if os.name == 'nt':
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW

        res = subprocess.run(cmd, capture_output=True, text=True, startupinfo=startupinfo, timeout=120)
        
        if res.returncode == 0 and temp_output.exists() and temp_output.stat().st_size > 10000:
            # Chuyển đổi thành định dạng đầu ra mong muốn
            if final_output.suffix.lower() in [".jpg", ".jpeg"]:
                from PIL import Image
                with Image.open(temp_output) as img:
                    img.convert("RGB").save(final_output, "JPEG", quality=95, optimize=True)
                temp_output.unlink(missing_ok=True)
            else:
                if temp_output != final_output:
                    if final_output.exists():
                        final_output.unlink()
                    temp_output.rename(final_output)

            size_mb = final_output.stat().st_size / (1024 * 1024)
            print(f"        [★] Đã AI Super-Resolution 4K thành công: {final_output.name} ({size_mb:.2f} MB)")
            return True
        else:
            print(f"        [-] Real-ESRGAN thất bại: {res.stderr.strip()[:100]}")
            if temp_output.exists():
                temp_output.unlink()
            return False
    except Exception as e:
        print(f"        [-] Lỗi trong quá trình upscale: {e}")
        if temp_output.exists():
            temp_output.unlink()
        return False

if __name__ == "__main__":
    test_img = BASE_DIR / "images" / "cyber_ninja_01.jpg"
    if not test_img.exists():
        test_img = BASE_DIR / "cyber_ninja_01.jpg"
    if test_img.exists():
        print(f"[*] Đang chạy thử nghiệm 4K Super-Resolution trên: {test_img.name}...")
        upscale_image_4k(test_img, scale=4)
