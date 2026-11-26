#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
⚔️ CYBER NINJA CINEMAGRAPH & ANIMATION ENGINE (animation_engine.py) ⚔️
=============================================================================
Tự động biến ảnh tĩnh Cyber Ninja 4K 16:9 thành hình ảnh động (Animation / Looping GIF):
1. Hiệu ứng kiếm quang đỏ (Crimson Plasma Pulse): Thanh kiếm nhấp nháy phát sáng năng lượng.
2. Hiệu ứng mưa neon Cyberpunk (Cyber Neon Rain): Các vệt mưa laser chéo rơi lấp lánh trong đêm.
3. Hạt tro tàn & hoa anh đào số (Drifting Sakura / Embers): Các đốm sáng đỏ bay lơ lửng.
4. Chuyển động máy quay 2.5D Ken Burns: Thu phóng góc nhìn điện ảnh mượt mà.
5. Xuất định dạng: Looping GIF (<15MB, tự động phát vòng lặp vĩnh viễn trên X.com).
=============================================================================
"""

import os
import sys
import math
import random
from pathlib import Path
from PIL import Image, ImageEnhance, ImageDraw, ImageFilter
import numpy as np
import imageio

BASE_DIR = Path(__file__).parent.resolve()

def create_cyber_animation(
    image_path: Path,
    output_path: Path = None,
    num_frames: int = 24,
    fps: int = 12,
    target_width: int = 960,
    target_height: int = 540,
    pulse_intensity: float = 0.35,
    rain_density: int = 45,
    particles_count: int = 25
) -> Path:
    """
    Tạo ảnh động Cyber Ninja loop vô tận từ ảnh tĩnh 16:9.
    - image_path: Đường dẫn ảnh gốc
    - output_path: Đường dẫn file GIF đầu ra (mặc định _animated.gif)
    - num_frames: Số khung hình (24 frames @ 12fps = loop 2 giây hoàn hảo)
    - target_width, target_height: Chuẩn 16:9 Widescreen tối ưu dung lượng cho X.com (<15MB)
    """
    image_path = Path(image_path).resolve()
    if not image_path.exists():
        raise FileNotFoundError(f"Không tìm thấy ảnh: {image_path}")

    if output_path is None:
        output_path = image_path.parent / f"{image_path.stem}_animated.gif"
    else:
        output_path = Path(output_path).resolve()

    # Mở ảnh gốc và chỉnh về chuẩn 16:9 kích thước target
    base_img = Image.open(image_path).convert("RGB")
    base_img = base_img.resize((target_width, target_height), Image.Resampling.LANCZOS)
    base_np = np.array(base_img, dtype=np.float32)

    # 1. Nhận diện vùng ánh sáng đỏ (Crimson glow mask - nơi có kiếm và neon đỏ)
    r = base_np[:, :, 0]
    g = base_np[:, :, 1]
    b = base_np[:, :, 2]
    # Mặt nạ đỏ: Kênh đỏ vượt trội so với xanh lục và lam
    red_dominance = np.clip(r - (g + b) / 2.0, 0, 255)
    red_mask = (red_dominance / 255.0) ** 1.5

    # 2. Khởi tạo hạt mưa neon (Cyber Rain)
    rain_drops = []
    for _ in range(rain_density):
        x = random.randint(0, target_width)
        y = random.randint(0, target_height)
        speed = random.uniform(18, 30)
        length = random.randint(12, 28)
        alpha = random.uniform(0.3, 0.7)
        rain_drops.append({"x": x, "y": y, "speed": speed, "length": length, "alpha": alpha})

    # 3. Khởi tạo đốm sáng đỏ bay lơ lửng (Floating crimson embers / Sakura)
    particles = []
    for _ in range(particles_count):
        x = random.uniform(0, target_width)
        y = random.uniform(0, target_height)
        radius = random.uniform(1.5, 3.5)
        vx = random.uniform(-0.8, -0.2)
        vy = random.uniform(-1.5, -0.5)
        alpha = random.uniform(0.4, 0.9)
        particles.append({"x": x, "y": y, "r": radius, "vx": vx, "vy": vy, "alpha": alpha})

    frames = []

    for frame_idx in range(num_frames):
        t = frame_idx / num_frames
        # Nhịp thở kiếm quang tuần hoàn sin(2*pi*t)
        pulse = math.sin(2 * math.pi * t) * pulse_intensity

        # Biến đổi màu đỏ của thanh kiếm
        frame_np = base_np.copy()
        # Tăng/giảm độ rực của các pixel màu đỏ
        glow_factor = 1.0 + pulse
        frame_np[:, :, 0] = np.clip(frame_np[:, :, 0] + (red_mask * pulse * 80), 0, 255)
        frame_np[:, :, 1] = np.clip(frame_np[:, :, 1] - (red_mask * pulse * 20), 0, 255)
        frame_np[:, :, 2] = np.clip(frame_np[:, :, 2] - (red_mask * pulse * 20), 0, 255)

        # Chuyển sang PIL Image để vẽ hạt mưa và tia sáng
        frame_img = Image.fromarray(np.uint8(frame_np)).convert("RGBA")
        draw_layer = Image.new("RGBA", (target_width, target_height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(draw_layer)

        # Vẽ mưa neon rơi chéo
        for drop in rain_drops:
            cur_y = (drop["y"] + drop["speed"] * frame_idx) % target_height
            cur_x = (drop["x"] - (drop["speed"] * 0.3 * frame_idx)) % target_width
            x2 = cur_x - drop["length"] * 0.3
            y2 = cur_y + drop["length"]
            # Tia mưa màu đỏ nhạt / hồng neon
            alpha_int = int(drop["alpha"] * 255 * (0.8 + 0.2 * math.sin(2 * math.pi * t)))
            draw.line([(cur_x, cur_y), (x2, y2)], fill=(255, 60, 80, alpha_int), width=1)

        # Vẽ đốm sáng đỏ trôi nổi (Floating embers)
        for p in particles:
            cur_x = (p["x"] + p["vx"] * frame_idx * 1.5) % target_width
            cur_y = (p["y"] + p["vy"] * frame_idx * 1.5) % target_height
            # Nhấp nháy nhẹ
            p_alpha = int(p["alpha"] * 255 * (0.7 + 0.3 * math.sin(2 * math.pi * (t + p["x"] / 100.0))))
            rad = p["r"]
            draw.ellipse([cur_x - rad, cur_y - rad, cur_x + rad, cur_y + rad], fill=(255, 80, 80, p_alpha))

        # Hợp nhất layer vẽ hạt với ảnh nền
        combined = Image.alpha_composite(frame_img, draw_layer).convert("RGB")

        # 4. Hiệu ứng Ken Burns Zoom nhẹ (thu phóng 1.0 -> 1.03 -> 1.0 tạo chiều sâu 2.5D)
        zoom = 1.0 + 0.03 * math.sin(math.pi * t)
        zw = int(target_width * zoom)
        zh = int(target_height * zoom)
        zoomed = combined.resize((zw, zh), Image.Resampling.BILINEAR)
        crop_x = (zw - target_width) // 2
        crop_y = (zh - target_height) // 2
        final_frame = zoomed.crop((crop_x, crop_y, crop_x + target_width, crop_y + target_height))

        frames.append(final_frame)

    # Lưu animation dạng GIF tối ưu loop vĩnh viễn (loop=0)
    frames[0].save(
        output_path,
        save_all=True,
        append_images=frames[1:],
        duration=int(1000 / fps),
        loop=0,
        optimize=True
    )
    
    file_size_mb = output_path.stat().st_size / (1024 * 1024)
    print(f"[★] Đã tạo thành công hình ảnh động Animation: {output_path.name} ({file_size_mb:.2f} MB, {num_frames} frames @ {fps}fps)")
    return output_path

if __name__ == "__main__":
    test_img = BASE_DIR / "images" / "cyber_ninja_01.jpg"
    if not test_img.exists():
        test_img = BASE_DIR / "cyber_ninja_01.jpg"
    if test_img.exists():
        create_cyber_animation(test_img)
