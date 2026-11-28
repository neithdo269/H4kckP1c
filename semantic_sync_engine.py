#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
⚔️ SEMANTIC CO-DIRECTOR & VISUAL STABILITY ENGINE (semantic_sync_engine.py) ⚔️
=============================================================================
Hệ thống Đạo Diễn Thị Giác & Đồng Bộ Chi Tiết Trực Quan Tuyệt Đối:
1. Đồng bộ 100% ngữ nghĩa: Mỗi chi tiết trong câu status tiếng Việt (vết mưa,
   chén gốm, tư thế kiếm, bối cảnh) đều được ánh xạ chính xác vào prompt AI FLUX.
2. Neo giữ đặc trưng nhân vật (Character Identity Anchor): Giáp obsidian đen tuyền,
   viền neon đỏ thẫm (crimson red), nửa mặt nạ visor HUD, khăn choàng đỏ tung bay.
3. Độ ổn định thanh kiếm (Weapon Geometry Stability): Đảm bảo kiếm thẳng Võ Đang (Jian),
   Katana Samurai cong vút hay Ninjato thẳng chuẩn xác, không méo mó, không thừa ngón tay.
4. Fallback đồng bộ ngoại tuyến: Nếu mất mạng, hệ thống ghép đôi cặp (thơ - prompt)
   đã được thiết kế ăn khớp 1:1, không bao giờ để ảnh và chữ lệch pha.
=============================================================================
"""

import os
import sys
import json
import random
import re
from datetime import datetime
from pathlib import Path

# Đảm bảo in tiếng Việt chuẩn
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

BASE_DIR = Path(__file__).parent.resolve()
ENV_FILE = BASE_DIR / ".env"

try:
    from dotenv import load_dotenv
    if ENV_FILE.exists():
        load_dotenv(ENV_FILE)
except Exception:
    pass

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ==================== 1. CÁC HẰNG SỐ NEO GIỮ ỔN ĐỊNH HÌNH ẢNH ====================

# Neo giữ nhận diện nhân vật (Character Identity Anchor)
CHARACTER_IDENTITY_ANCHOR = (
    "solitary elite cyber shinobi ninja, sleek matte obsidian carbon-fiber nanotech armor, "
    "subtle glowing crimson red circuit seams, half-face cybernetic visor with faint glowing crimson HUD, "
    "flowing crimson red holographic scarf"
)

# Neo giữ chất lượng đồ họa & độ ổn định giải phẫu (Quality & Stability Anchor)
QUALITY_AND_STABILITY_ANCHOR = (
    "masterpiece, cinematic 16:9 widescreen composition, photorealistic 8k, volumetric moody lighting, "
    "ray-traced crimson neon reflections on wet surfaces, sharp focus, anatomically correct hands, "
    "perfect weapon geometry, depth of field"
)

# Từ khóa loại trừ lỗi hình ảnh thường gặp ở Diffusion (Negative Tokens / Anti-distortion)
STABILITY_CLEANUP_PROMPT = (
    "no duplicate weapons, no extra fingers, no deformed hands, no floating limbs, no crooked blade, "
    "no blurry details, no cartoon saturation, no western text, no watermark"
)

# ==================== 2. MA TRẬN ĐỒNG BỘ NGOẠI TUYẾN (OFFLINE PAIRED MATRIX) ====================
# Khi ngoại tuyến hoặc API bận, cặp (Status Tiếng Việt + Prompt FLUX Chi Tiết) được ghép đôi 1:1 chuẩn xác
OFFLINE_PAIRED_SYNC = {
    1: [  # TRÀ ĐẠO
        {
            "caption": "Mưa neon gầm rú ngoài vách kính; gươm báu Võ Đang tựa lạnh lùng góc bàn mộc. Nâng chén gốm thô, thu hết bão giông nhân gian vào vị đắng tĩnh lặng.\n#CyberNinja #TraDao #VoDangKiem #TamTrang",
            "prompt_main": (
                f"{QUALITY_AND_STABILITY_ANCHOR}, an unsheathed razor-sharp cyber Wudang Jian straight sword "
                "with glowing crimson red plasma blade leaning cold against the corner of a rustic dark wood table, "
                f"{CHARACTER_IDENTITY_ANCHOR} sitting calmly holding a rough dark ceramic tea cup, steam gently rising, "
                "heavy neon rain beating against a dark glass window pane in the background with blurry neon city reflections, "
                "cyberpunk tea sanctuary ruins"
            ),
            "prompt_extra": (
                f"{QUALITY_AND_STABILITY_ANCHOR}, macro cinematic close-up, the glowing crimson plasma edge of a cyber Wudang Jian "
                "straight sword resting horizontally beside a steaming rough dark stoneware tea cup on wet lacquer wood, "
                "raindrops sliding down window glass, crimson neon light refraction"
            )
        },
        {
            "caption": "Rót tuần trà ấm ngắm sương mù đỏ cuộn quanh nóc tháp. Kiếm Võ Đang cắm thẳng trên gạch phủ rêu, dĩ tĩnh chế động giữa biển dữ liệu cuộn trào.\n#TraDao #VoDang #CyberpunkZen #TamTrang",
            "prompt_main": (
                f"{QUALITY_AND_STABILITY_ANCHOR}, an unsheathed glowing crimson plasma cyber Wudang Jian straight sword "
                "stabbed vertically into mossy rooftop stone tiles, "
                f"{CHARACTER_IDENTITY_ANCHOR} kneeling in tea meditation pouring steaming amber tea from an ancient iron kettle, "
                "overlooking a misty cyberpunk megacity with crimson holographic clouds, serene atmospheric mood"
            ),
            "prompt_extra": (
                f"{QUALITY_AND_STABILITY_ANCHOR}, dramatic low-angle detail shot, the hilt and glowing crimson blade of the cyber Wudang Jian "
                "planted upright in ancient wet stone, steam from a small ceramic tea cup swirling around the blade, misty neon horizon"
            )
        }
    ],
    2: [  # CÀ PHÊ ĐẮNG
        {
            "caption": "Giọt cà phê đen đặc nhỏ giọt qua phin titan, chầm chậm rơi vào đêm mưa neon lạnh lẽo. Lưỡi Katana đỏ rực đặt ngang gối, gột rửa tạp niệm.\n#BlackCoffee #CyberSamurai #DocHanh #TamTrang",
            "prompt_main": (
                f"{QUALITY_AND_STABILITY_ANCHOR}, a razor-sharp cyber Katana with humming crimson red energy blade resting horizontally across the knees, "
                f"{CHARACTER_IDENTITY_ANCHOR} sitting in a dark sheltered cyber alleyway watching black coffee dripping through a titanium coffee filter mug, "
                "cold neon rain splashing on asphalt, moody crimson reflections"
            ),
            "prompt_extra": (
                f"{QUALITY_AND_STABILITY_ANCHOR}, macro focus shot, gleaming crimson Katana edge in foreground, "
                "a dark glass mug of rich black coffee with steam rising beside it on a wet metallic crate, neon rain ripples"
            )
        },
        {
            "caption": "Một góc khuất tối tăm, một ly cà phê đậm đặc, tách biệt hoàn toàn với thế giới ồn ã ngoài kia. Chuôi kiếm đỏ thẫm sẵn sàng trong bóng tối.\n#CoffeeTime #CyberNinja #RedNeon #TamTrang",
            "prompt_main": (
                f"{QUALITY_AND_STABILITY_ANCHOR}, solitary scene, {CHARACTER_IDENTITY_ANCHOR} leaning against a graffiti-covered brick wall in a rainy back-alley, "
                "holding a steaming dark insulated coffee tumbler with cybernetic gauntlet, an unsheathed crimson plasma Katana sheathed on hip glowing with red energy, "
                "rain puddle reflections"
            ),
            "prompt_extra": (
                f"{QUALITY_AND_STABILITY_ANCHOR}, tight macro composition, armored cybernetic hand holding a steaming dark coffee mug, "
                "the hilt of a glowing crimson plasma Katana visible right beside it, neon red bokeh in rain"
            )
        }
    ],
    3: [  # KIẾM VÕ ĐANG
        {
            "caption": "Rút kiếm Võ Đang, ánh plasma đỏ rực lướt qua màn mưa như một vệt sao băng ma trận. Thân kiếm thẳng tắp ngân vang âm thanh thanh thoát.\n#VoDangKiem #CyberSword #KiemDao #TamTrang",
            "prompt_main": (
                f"{QUALITY_AND_STABILITY_ANCHOR}, dynamic sword stance, {CHARACTER_IDENTITY_ANCHOR} wielding an unsheathed straight double-edged cyber Wudang Jian, "
                "the blade blazing with radiant crimson red plasma energy cutting through heavy neon rainfall, flowing cybernetic robes over armor, "
                "cyberpunk temple pagoda courtyard"
            ),
            "prompt_extra": (
                f"{QUALITY_AND_STABILITY_ANCHOR}, macro horizontal length view, the straight polished steel blade of the Wudang Jian "
                "radiating intense crimson plasma ribbons, ancient Taoist runes etched along the spine glowing in neon red, sharp steel texture"
            )
        }
    ],
    4: [  # KIẾM SAMURAI KATANA
        {
            "caption": "Lưỡi Katana tuốt vỏ, ánh đỏ lóe lên như giọt máu giữa tàn tro công nghệ. Sống như một cánh hoa anh đào số: rực rỡ trọn vẹn cho nhát kiếm hiện tại.\n#Katana #Samurai #Bushido #RedTheme",
            "prompt_main": (
                f"{QUALITY_AND_STABILITY_ANCHOR}, {CHARACTER_IDENTITY_ANCHOR} in mechanical kabuto helmet slowly drawing a razor-sharp curved Katana from its scabbard, "
                "gleaming crimson red energy blade illuminating floating digital holographic red sakura petals, misty neo-Tokyo rooftop background, dramatic lighting"
            ),
            "prompt_extra": (
                f"{QUALITY_AND_STABILITY_ANCHOR}, split-second macro action, the razor-sharp curved edge of the crimson Katana cutting cleanly through a glowing red holographic sakura petal, "
                "sparkling crimson neon embers suspended in mid-air, razor-sharp focus"
            )
        }
    ],
    5: [  # BÁT QUÁI THÁI CỰC
        {
            "caption": "Càn, Khảm, Cấn, Chấn, Tốn, Ly, Khôn, Đoài. Đồ hình Bát Quái xoay vần dưới chân, song kiếm plasma đỏ thẫm trấn giữ trung tâm ma trận âm dương.\n#BatQuai #ThaiCuc #AmDuong #CyberDao",
            "prompt_main": (
                f"{QUALITY_AND_STABILITY_ANCHOR}, {CHARACTER_IDENTITY_ANCHOR} standing in balanced martial posture holding crossed dual glowing crimson plasma Jian swords, "
                "standing directly at the focal center of a massive glowing crimson holographic Bagua Eight Trigrams floor matrix, "
                "rotating digital Taiji yin-yang energy floor, dark cosmic cyber temple"
            ),
            "prompt_extra": (
                f"{QUALITY_AND_STABILITY_ANCHOR}, wide low-angle macro view, the tip of a glowing crimson Wudang Jian touching the center point "
                "of the glowing red holographic Taiji Bagua floor diagram, ripples of crimson digital energy expanding across the floor"
            )
        }
    ],
    6: [  # CYBER SHINOBI
        {
            "caption": "Bóng đêm là nơi nhẫn giả sinh ra, ánh sáng đỏ là nơi nhẫn đạo ngự trị. Lưỡi Ninjato thẳng tắp lóe sáng, phi tiêu năng lượng xé toạc màn mưa.\n#CyberNinja #Shinobi #ShadowWarrior #RedTheme",
            "prompt_main": (
                f"{QUALITY_AND_STABILITY_ANCHOR}, {CHARACTER_IDENTITY_ANCHOR} crouched perched on the edge of a rainy skyscraper ledge, "
                "wielding a sleek straight-bladed crimson plasma Ninjato sword in right hand, left hand forming a ninjutsu hand sign with a spinning glowing red energy shuriken, "
                "heavy rain, neon lightning flashing over vast cyberpunk metropolis"
            ),
            "prompt_extra": (
                f"{QUALITY_AND_STABILITY_ANCHOR}, macro high-speed freeze-frame, the straight obsidian blade of the cyber Ninjato deflecting a spinning crimson energy shuriken, "
                "burst of red neon sparks and frozen rain droplets, reflections of city lights on the polished steel"
            )
        }
    ]
}

# ==================== 3. CƠ CHẾ GEMINI AI CO-DIRECTOR (TỔNG HỢP TRỰC QUAN 100%) ====================

def generate_synchronized_scene_gemini(theme_id: int, theme_key: str, theme_title: str, past_captions: list = None) -> dict:
    """
    Sử dụng Google Gemini như một Đạo Diễn Hình Ảnh & Thi Sĩ Kiếm Hiệp hợp nhất:
    Tạo ra đồng thời bài thơ tiếng Việt và các prompt mô tả chi tiết bằng tiếng Anh,
    cam kết 100% mọi sự vật/động tác/đạo cụ trong thơ đều có mặt trong ảnh.
    """
    if not GEMINI_API_KEY:
        return None

    try:
        from google import genai
        client = genai.Client(api_key=GEMINI_API_KEY, http_options={"timeout": 20000})

        theme_descriptions = {
            1: "Trà Đạo Võ Đang: tĩnh lặng thiền định giữa hỗn mang, gươm Võ Đang Jian thẳng phát quang plasma đỏ, hơi trà ấm bốc lên, chén gốm thô, mưa neon ngoài vách kính.",
            2: "Cà Phê Đắng & Kiếm Khách: sự cô độc và thanh tỉnh, kiếm Katana/Jian đỏ rực, ly cà phê đen sánh bốc khói trong con hẻm mưa neon, sự tĩnh lặng kiêu hãnh.",
            3: "Võ Đang Kiếm Đạo: kiếm pháp dĩ tĩnh chế động, thanh kiếm thẳng Jian plasma đỏ thẫm hai lưỡi, khí công Đạo gia, động tác kiếm pháp thanh tao.",
            4: "Kiếm Samurai Katana: thanh Katana cong vút rực lửa đỏ, cánh hoa anh đào holographic đỏ bay lượn, tinh thần võ sĩ đạo Bushido.",
            5: "Bát Quái & Thái Cực: đồ hình Bát Quái và Thái Cực ma trận nhị phân đỏ thẫm phát sáng dưới sàn, kiếm phong dung hòa âm dương.",
            6: "Cyber Shinobi Nhẫn Giả: nhẫn giả ẩn bóng đêm trên đỉnh tháp cao, kiếm Ninjato thẳng phát quang đỏ, phi tiêu shuriken năng lượng, mưa dông ma trận."
        }

        # Tránh lặp lại câu cũ
        recent_past = past_captions[-6:] if past_captions else []
        past_warning = ""
        if recent_past:
            past_warning = "TUYỆT ĐỐI KHÔNG LẶP LẠI Ý TỨ HOẶC CÂU CHỮ TỪ CÁC CÂU CŨ:\n" + "\n".join([f"- {p[:80]}..." for p in recent_past])

        system_instruction = f"""You are the Master Visual Art Director and Vietnamese Poet for an autonomous Cyberpunk Martial Arts engine (@NeithOd_7).
Your mission is to produce a 100% SEMANTICALLY SYNCHRONIZED scene manifest for FLUX image generation and X.com posting.

THEME #{theme_id}: {theme_title}
THEME CORE DETAILS: {theme_descriptions.get(theme_id, '')}

CRITICAL RULES:
1. MANDATORY SWORD: Every scene MUST feature a prominent glowing crimson red plasma sword (Wudang Jian for themes 1/3/5, Katana for 2/4, Ninjato for 6).
2. 100% SEMANTIC SYNCHRONIZATION: Every visual detail, prop, weather condition, and action mentioned in the Vietnamese status poem MUST be explicitly translated into the English Flux prompt (prompt_main and prompt_extra).
   - If the poem mentions a rough ceramic tea bowl, prompt_main MUST include "rough dark ceramic tea cup".
   - If the poem mentions raindrops on glass, prompt_main MUST include "raindrops running down glass window".
   - If the poem mentions the sword leaning against a wood table, prompt_main MUST include "sword leaning against corner of weathered wood table".
3. CHARACTER IDENTITY: The character is always "{CHARACTER_IDENTITY_ANCHOR}".
4. VISUAL QUALITY: Incorporate "{QUALITY_AND_STABILITY_ANCHOR}".
5. VIETNAMESE CAPTION: 2-3 poetic, philosophical sentences in Vietnamese (under 220 characters including 3-4 hashtags). Deep, solitary, Taoist cyberpunk vibe.

{past_warning}

Output MUST be a strict, valid JSON object with these EXACT keys:
{{
  "caption": "Vietnamese status poem (under 220 chars with hashtags)",
  "prompt_main": "Detailed English Flux prompt for the 16:9 widescreen master shot",
  "prompt_extra": "Detailed English Flux prompt for the 16:9 widescreen macro/detail close-up shot",
  "sync_summary": "1 sentence in Vietnamese explaining how the image details match the status"
}}
Do NOT wrap in markdown backticks other than raw json if required."""

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=system_instruction,
            config={"response_mime_type": "application/json"}
        )

        res_text = response.text.strip()
        # Parse JSON
        data = json.loads(res_text)
        if "caption" in data and "prompt_main" in data and "prompt_extra" in data:
            # Làm sạch caption
            cap = data["caption"].strip()
            if cap.startswith('"') and cap.endswith('"'):
                cap = cap[1:-1].strip()
            data["caption"] = cap
            return data

    except Exception as e:
        print(f"    [!] Lỗi Gemini Co-Director: {e}")

    return None

# ==================== 4. HÀM TỔNG HỢP: GET SYNCHRONIZED SCENE ====================

def get_synchronized_scene(theme_id: int, theme_key: str, theme_title: str, past_captions: list = None) -> dict:
    """
    Lấy bộ đồng bộ hoàn chỉnh gồm:
    - caption: Thơ tiếng Việt độc bản.
    - prompt_main: Prompt ảnh cảnh chính 16:9 ăn khớp 100% với caption.
    - prompt_extra: Prompt ảnh cận cảnh suy tưởng 16:9 ăn khớp 100%.
    - sync_summary: Giải thích ngắn gọn cơ chế đồng bộ.
    """
    # 1. Thử dùng Gemini AI Co-Director để sáng tạo độc bản
    print(f"    [*] Đang gọi Gemini Visual Co-Director cho #{theme_id} ({theme_title})...")
    scene_ai = generate_synchronized_scene_gemini(theme_id, theme_key, theme_title, past_captions)
    if scene_ai:
        print("    [✓] Gemini Co-Director đã tạo kịch bản đồng bộ ngữ nghĩa 100%!")
        # Kế thừa các 'gen' từ khóa tiến hóa từ Artistic Memory Bank
        try:
            from self_improving_engine import get_evolved_prompt_modifiers
            evolved_mods = get_evolved_prompt_modifiers(theme_key)
            if evolved_mods:
                scene_ai["prompt_main"] = f"{scene_ai['prompt_main']}, {evolved_mods}"
                scene_ai["prompt_extra"] = f"{scene_ai['prompt_extra']}, {evolved_mods}"
                scene_ai["sync_summary"] += f" | Gen tiến hóa: {evolved_mods[:50]}..."
        except Exception:
            pass
        return scene_ai

    # 2. Fallback ngoại tuyến: Lấy từ ma trận đồng bộ 1:1 có sẵn
    print("    [!] Chuyển sang Ma trận Đồng Bộ Ngoại Tuyến (Offline Paired Matrix)...")
    options = OFFLINE_PAIRED_SYNC.get(theme_id, OFFLINE_PAIRED_SYNC[1])
    chosen = random.choice(options)
    
    p_main = chosen["prompt_main"]
    p_extra = chosen["prompt_extra"]
    try:
        from self_improving_engine import get_evolved_prompt_modifiers
        evolved_mods = get_evolved_prompt_modifiers(theme_key)
        if evolved_mods:
            p_main = f"{p_main}, {evolved_mods}"
            p_extra = f"{p_extra}, {evolved_mods}"
    except Exception:
        pass

    return {
        "caption": chosen["caption"],
        "prompt_main": p_main,
        "prompt_extra": p_extra,
        "sync_summary": "Đồng bộ ngoại tuyến 1:1 qua Ma trận Đạo Gia & Gen tiến hóa"
    }

# ==================== 5. KIỂM THỬ ĐƠN VỊ ====================
if __name__ == "__main__":
    print("\n--- KIỂM TRA HỆ THỐNG ĐỒNG BỘ NGỮ NGHĨA SEMANTIC CO-DIRECTOR ---")
    result = get_synchronized_scene(1, "tra", "Trà & Tĩnh Lặng Giữa Hỗn Mang")
    print("\n[CAPTION TIẾNG VIỆT]:\n", result["caption"])
    print("\n[PROMPT MAIN FLUX (16:9)]:\n", result["prompt_main"])
    print("\n[PROMPT EXTRA FLUX (16:9)]:\n", result["prompt_extra"])
    print("\n[CƠ CHẾ ĐỒNG BỘ]:\n", result.get("sync_summary", ""))
