#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
⚔️ H4kckP1c COMMAND DIRECTORY & RUNBOOK HELPER (help_H4kckP1c.py) ⚔️
Hệ thống quản lý & tra cứu danh mục toàn bộ câu lệnh trong dự án:
Autonomous Cyber Ninja & Samurai AI Content Engine (@NeithOd_7)
=============================================================================
"""

import sys
import os
import argparse
from pathlib import Path

# Đảm bảo in tiếng Việt chuẩn trên Windows Command Prompt & PowerShell
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
MAGENTA = "\033[95m"
BOLD = "\033[1m"
RESET = "\033[0m"

COMMAND_GROUPS = [
    {
        "group_id": "x_poster",
        "title": "1. ĐĂNG BÀI X.COM & QUẢN LÝ PHIÊN (Opera GX / Twitter)",
        "keywords": ["x", "twitter", "post", "login", "tweet", "opera"],
        "color": CYAN,
        "commands": [
            {
                "cmd": "python x_poster.py --login",
                "desc": "Mở Opera GX để đăng nhập X.com (@NeithOd_7) và lưu phiên vào x_session.json",
                "scope": "Laptop"
            },
            {
                "cmd": "python x_poster.py --post-id 1",
                "desc": "Đăng bài cụ thể theo ID (1-5), kèm ảnh tương ứng và tự đổi hình nền Windows",
                "scope": "Laptop"
            },
            {
                "cmd": "python x_poster.py --post-all",
                "desc": "Đăng toàn bộ 5 bài trong ngày lên X (tự động giãn cách 5 phút mỗi bài)",
                "scope": "Laptop"
            },
            {
                "cmd": "python x_poster.py --dry-run",
                "desc": "Chạy thử nghiệm xem trước nội dung và ảnh bài đăng, KHÔNG gửi lên X",
                "scope": "Laptop"
            },
            {
                "cmd": "python x_poster.py --method api",
                "desc": "Đăng bài bằng Twitter Official API v2 (nếu tài khoản có sẵn credit)",
                "scope": "Laptop"
            }
        ]
    },
    {
        "group_id": "wallpaper_scheduler",
        "title": "2. ĐỔI HÌNH NỀN DESKTOP & CANH GIỜ TỰ ĐỘNG (~1H25 / 85 PHÚT)",
        "keywords": ["wallpaper", "schedule", "hinhnen", "bg", "background", "silent", "loop", "animation"],
        "color": GREEN,
        "commands": [
            {
                "cmd": "python x_poster.py --set-wallpaper-id <1-6>",
                "desc": "Đổi ngay hình nền Windows sang ảnh bài 1-6 mà KHÔNG đăng bài (ví dụ: --set-wallpaper-id 1)",
                "scope": "Laptop"
            },
            {
                "cmd": "python run_daily_all.py --schedule",
                "desc": "Khởi chạy vòng lặp canh giờ (mỗi ~1h25 đăng bài + đổi hình nền) hiển thị log console",
                "scope": "Laptop"
            },
            {
                "cmd": "python x_poster.py --schedule --interval-hours 1.42",
                "desc": "Chạy lịch đăng bài tự động canh giờ mỗi ~1h25 (85 phút), tự động luân phiên Ảnh động và Ảnh 4K",
                "scope": "Laptop"
            },
            {
                "cmd": "python x_poster.py --post-id 1 --animation",
                "desc": "Đăng bài kèm hình ảnh động Animation (Looping Cinemagraph GIF) lập tức",
                "scope": "Laptop"
            },
            {
                "cmd": "wscript start_silent.vbs",
                "desc": "Khởi động toàn bộ hệ sinh thái chạy ngầm 100% tàng hình trong nền (No popup/No splash)",
                "scope": "Laptop"
            },
            {
                "cmd": "stop_silent.bat",
                "desc": "Dừng khẩn cấp mọi tiến trình chạy ngầm của bot trên Laptop",
                "scope": "Laptop"
            }
        ]
    },
    {
        "group_id": "image_generator",
        "title": "3. SINH ẢNH, ANIMATION & STATUS THƠ AI (Pollinations + 4K + Animation Engine)",
        "keywords": ["image", "anh", "generate", "flux", "pollinations", "generator", "ai", "caption", "tho", "status", "animation", "gif"],
        "color": RED,
        "commands": [
            {
                "cmd": "python daily_cyber_generator.py",
                "desc": "Tạo trọn bộ 6 ảnh Cyber Ninja / Samurai 16:9 Widescreen (100% có kiếm) kèm status độc bản",
                "scope": "Laptop"
            },
            {
                "cmd": "python upscaler_engine.py",
                "desc": "Tự động AI Super-Resolution nâng ảnh lên chuẩn True 4K 16:9 (4096x2300) bằng Real-ESRGAN Vulkan",
                "scope": "Laptop"
            },
            {
                "cmd": "python animation_engine.py",
                "desc": "Tự động tạo hình ảnh động Animation (Looping GIF) với kiếm quang đỏ nhấp nháy, mưa neon và zoom 2.5D",
                "scope": "Laptop"
            },
            {
                "cmd": "python caption_engine.py",
                "desc": "Kiểm tra động cơ sinh status thơ độc bản 100% không trùng lặp (Gemini AI + RapidFuzz)",
                "scope": "Laptop"
            }
        ]
    },
    {
        "group_id": "tab_sync",
        "title": "4. ĐỒNG BỘ SONG KIẾM SAMSUNG GALAXY TAB A9 (Wi-Fi Local Sync)",
        "keywords": ["tab", "tablet", "samsung", "sync", "dongbo", "termux", "wifi"],
        "color": MAGENTA,
        "commands": [
            {
                "cmd": "python -m http.server 8080 --directory \"d:\\\"",
                "desc": "Khởi động máy chủ phát sóng hình nền nội bộ cổng 8080 cho Tablet tải ngầm",
                "scope": "Laptop"
            },
            {
                "cmd": "python sync_tab_wallpaper.py",
                "desc": "Chạy ngầm trên Termux Tab A9: tự kéo ảnh về Samsung Gallery và đổi hình nền Tablet ngầm",
                "scope": "Samsung Tab A9"
            }
        ]
    },
    {
        "group_id": "backup_gdrive",
        "title": "5. SAO LƯU DỮ LIỆU GOOGLE DRIVE",
        "keywords": ["gdrive", "drive", "google", "backup", "upload", "cloud"],
        "color": YELLOW,
        "commands": [
            {
                "cmd": "python gdrive_uploader.py",
                "desc": "Upload toàn bộ ảnh và dữ liệu ngày hôm nay lên Google Drive (Thư mục c1DKck4h)",
                "scope": "Laptop"
            },
            {
                "cmd": "login_gdrive.bat",
                "desc": "Đăng nhập và cấp quyền truy cập tài khoản Google Drive OAuth 2.0",
                "scope": "Laptop"
            }
        ]
    },
    {
        "group_id": "testing_skill",
        "title": "6. KIỂM THỬ TOÀN DIỆN & XÁC THỰC SKILL (Testing & Verification)",
        "keywords": ["test", "verify", "skill", "kiemthu", "check"],
        "color": CYAN,
        "commands": [
            {
                "cmd": "python verify_skill.py",
                "desc": "Kiểm tra 7 thành phần cốt lõi của Skill cyber-ninja-poster (Đạt 100% PASS)",
                "scope": "Laptop"
            },
            {
                "cmd": "python test_5_runs.py",
                "desc": "Kiểm thử chuỗi 5 lần liên tiếp: tạo 5 ảnh FLUX, đổi hình nền Windows và đồng bộ Tab A9",
                "scope": "Laptop"
            }
        ]
    },
    {
        "group_id": "asus_hokage",
        "title": "7. TIỆN ÍCH ASUS ROG / TUF HOKAGE SLEEP FIX (Bảo vệ pin máy)",
        "keywords": ["asus", "sleep", "hibernate", "hokage", "power", "pin", "acpi"],
        "color": YELLOW,
        "commands": [
            {
                "cmd": "ENABLE_HIBERNATE_HOKAGE.bat",
                "desc": "Kích hoạt chế độ Hibernate chuẩn cho ASUS Laptop (Chạy Run as Administrator)",
                "scope": "Laptop (Admin)"
            },
            {
                "cmd": "2_Instant_EcoLock_DisplayOff.bat",
                "desc": "Khóa máy & tắt màn hình ngay lập tức nhưng bot vẫn chạy ngầm mượt mà",
                "scope": "Laptop"
            },
            {
                "cmd": "7_Check_HControl_Status.bat",
                "desc": "Kiểm tra trạng thái dịch vụ ASUS HControl / ACPI",
                "scope": "Laptop"
            }
        ]
    }
]

def print_banner():
    banner = f"""{RED}{BOLD}
================================================================================
  ⚔️ H4kckP1c AUTONOMOUS CYBER NINJA & SAMURAI ENGINE (@NeithOd_7) ⚔️
             DANH MỤC CÁC CÂU LỆNH ĐÃ THIẾT KẾ VÀ KHỞI TẠO
================================================================================{RESET}"""
    print(banner)

def display_commands(filter_group=None):
    print_banner()
    count = 0
    filter_kw = filter_group.lower().strip() if filter_group else None
    for group in COMMAND_GROUPS:
        match_group = False
        if filter_kw:
            # Kiểm tra từ khóa chính xác
            keywords = group.get("keywords", [])
            group_id = group["group_id"]
            if filter_kw in keywords or filter_kw == group_id or any(filter_kw == w for w in group_id.split("_")):
                match_group = True
            elif len(filter_kw) > 2 and (filter_kw in group["title"].lower() or any(filter_kw in k for k in keywords)):
                match_group = True
            if not match_group:
                continue
        
        g_color = group["color"]
        print(f"\n{BOLD}{g_color}▶ {group['title']}{RESET}")
        print("─" * 80)
        
        for item in group["commands"]:
            count += 1
            cmd_text = f"{YELLOW}{BOLD}{item['cmd']}{RESET}"
            scope_badge = f"{CYAN}[{item['scope']}]{RESET}"
            print(f"  • {cmd_text}  {scope_badge}")
            print(f"    └─ {item['desc']}\n")
            
    print("═" * 80)
    print(f"{GREEN}{BOLD}✔ Tổng cộng:{RESET} {count} câu lệnh đã được đóng gói & sẵn sàng hoạt động.")
    print(f"{CYAN}💡 Mẹo:{RESET} Bạn có thể gõ {YELLOW}python help_H4kckP1c.py --help{RESET} để xem các tùy chọn lọc.")
    print("═" * 80)

def main():
    parser = argparse.ArgumentParser(
        description="Tra cứu danh mục toàn bộ câu lệnh trong dự án 2. H4kckP1c"
    )
    parser.add_argument(
        "--category", "-c",
        type=str,
        default=None,
        help="Lọc câu lệnh theo nhóm (ví dụ: x, wallpaper, image, tab, gdrive, test, asus)"
    )
    args = parser.parse_args()
    display_commands(filter_group=args.category)

if __name__ == "__main__":
    main()
