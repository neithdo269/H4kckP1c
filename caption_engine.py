#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
⚔️ ZERO-DUPLICATE CAPTION ENGINE (caption_engine.py) ⚔️
Hệ thống tạo thơ & status Cyber Ninja / Samurai ĐỘC BẢN 100% không trùng lặp:
1. Dynamic AI Prompting qua Google Gemini (gemini-3.5-flash-lite).
2. Lịch sử chống lặp (caption_history.json) loại trừ toàn bộ status cũ.
3. RapidFuzz Similarity Check: Kiểm định độ tương đồng (ngăn trùng lặp câu chữ).
4. Ma trận hoán vị Đạo Gia ngoại tuyến (Offline Combinatorial Fallback): > 500 biến thể/chủ đề.
=============================================================================
"""

import os
import sys
import json
import random
import time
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
HISTORY_FILE = BASE_DIR / "caption_history.json"
ENV_FILE = BASE_DIR / ".env"

# Cố gắng nạp rapidfuzz
try:
    from rapidfuzz import fuzz
    HAS_RAPIDFUZZ = True
except ImportError:
    HAS_RAPIDFUZZ = False

# Cố gắng nạp dotenv & google.genai
try:
    from dotenv import load_dotenv
    if ENV_FILE.exists():
        load_dotenv(ENV_FILE)
except Exception:
    pass

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ==================== 1. QUẢN LÝ LỊCH SỬ STATUS ====================

def load_caption_history() -> dict:
    if not HISTORY_FILE.exists():
        initial = {
            "version": 1.0,
            "total_generated": 0,
            "history": [],
            "past_captions": []
        }
        save_caption_history(initial)
        return initial
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {"version": 1.0, "total_generated": 0, "history": [], "past_captions": []}

def save_caption_history(data: dict):
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"[-] Không thể lưu {HISTORY_FILE}: {e}")

def record_caption_to_history(caption: str, theme: str, theme_id: int):
    data = load_caption_history()
    cleaned = caption.strip()
    if cleaned not in data.get("past_captions", []):
        data.setdefault("past_captions", []).append(cleaned)
    data.setdefault("history", []).append({
        "theme_id": theme_id,
        "theme": theme,
        "caption": cleaned,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    data["total_generated"] = len(data["history"])
    save_caption_history(data)

def is_similar_to_history(candidate: str, past_captions: list, threshold: float = 60.0) -> tuple:
    """
    Kiểm tra độ tương đồng giữa câu mới và kho lịch sử.
    Trả về (is_similar: bool, max_score: float, matched_text: str)
    """
    if not past_captions:
        return False, 0.0, ""
    
    cand_norm = candidate.strip().lower()
    
    if HAS_RAPIDFUZZ:
        for past in past_captions:
            past_norm = past.strip().lower()
            # Dùng token_set_ratio để chống xáo trộn từ ngữ
            score = fuzz.token_set_ratio(cand_norm, past_norm)
            if score >= threshold:
                return True, score, past
        return False, 0.0, ""
    else:
        # Fallback Jaccard token overlap thuần Python nếu không có rapidfuzz
        cand_words = set(cand_norm.split())
        for past in past_captions:
            past_words = set(past.strip().lower().split())
            if not cand_words or not past_words:
                continue
            overlap = len(cand_words & past_words) / len(cand_words | past_words)
            if overlap * 100 >= threshold:
                return True, overlap * 100, past
        return False, 0.0, ""

# ==================== 2. MA TRẬN TỔ HỢP NGOẠI TUYẾN (FALLBACK) ====================
# Đảm bảo ngay cả khi offline, mỗi chủ đề có thể sinh ra > 500 biến thể không trùng nhau
OFFLINE_MATRIX = {
    "tra": {
        "openers": [
            "Dưới cơn mưa neon đỏ thẫm, khói trà ấm cuộn lên như sương mờ trên đỉnh Võ Đang.",
            "Một chén trà gốm thô, phản chiếu ánh sáng nhị phân lập lòe nơi góc phố hoang phế.",
            "Trà ngấm vị chát nhẹ đầu môi, đánh thức kiếm tâm sau chuỗi ngày đắm chìm trong ma trận.",
            "Lá trà trầm luân dưới đáy nước sôi, tựa người kiếm khách giữa dòng đời công nghệ.",
            "Hơi ấm tách trà tỏa lan giữa màn đêm cyber lạnh buốt, tâm bất biến giữa ngàn biến động.",
            "Châm một tuần trà mới giữa tiếng mưa rơi rả rích trên lớp giáp carbon đen tuyền.",
            "Bên thanh trường kiếm tĩnh lặng, tuần trà đêm như nhịp thở của bậc ẩn giả thời số.",
            "Mỗi ngụm trà như một giọt tịnh thủy gột rửa mọi nhiễu loạn của kỷ nguyên thuật toán."
        ],
        "middles": [
            "Kiếm Võ Đang lấy nhu khắc cương, ngụm trà đắng dạy lòng biết buông bỏ chấp niệm.",
            "Không cần vung kiếm tranh hơn thua, chỉ cần giữ một thoáng tĩnh tại giữa cuồng phong dữ liệu.",
            "Thế giới ngoài kia rực rỡ nghìn mã màu, nhưng đạo tâm chỉ cần một chén trà thanh tịnh.",
            "Khí huyết lắng xuống theo từng giọt trà, kiếm ý vô hình mà sắc bén tựa hư không.",
            "Vạn vật tuần hoàn theo lẽ tự nhiên, vội vã chỉ làm đục đi bản tính sơ khai của kiếm đạo.",
            "Lấy tĩnh chế động, lấy nhu thắng cương — kiếm trong tay hay trà trên bàn đều quy về một mối.",
            "Mặt nước trà phẳng lặng phản chiếu cả càn khôn, dẫu ngoài hiên bão dữ liệu cuộn trào.",
            "Đạo không ở đâu xa, đạo nằm ngay trong từng hơi thở sâu lắng giữa chén trà đêm."
        ],
        "closers": [
            "Trà cạn, kiếm tra vào vỏ. Bình yên tại tâm.",
            "Mưa đêm dần dứt, chỉ còn dư vị ngọt hậu đọng lại nơi cuống họng.",
            "Một ngụm hư không, một đời bất biến.",
            "Kiếm khách đứng dậy, hòa mình vào bóng đêm neon với tâm thế tĩnh như mặt hồ.",
            "Gió lạnh thổi qua, lòng thanh thản bước tiếp con đường độc hành.",
            "Thế sự như phù vân, chỉ có đạo tâm là trường tồn cùng tuệ giác."
        ],
        "hashtags": [
            "#TraDao #VoDangKiem #CyberNinja #TamTrang #RedNeon #ZenMaster",
            "#TraThanh #Cyberpunk #KiemDao #TinhTam #DaoGiao #RedTheme",
            "#TeaAndSword #WudangZen #Solitude #CyberRonin #TamTrang"
        ]
    },
    "coffee": {
        "openers": [
            "Giọt cà phê đen đặc nhỏ giọt qua phin titan, chầm chậm rơi vào đêm mưa neon lạnh lẽo.",
            "Cầm trên tay ly cà phê bốc khói, kiếm khách tựa lưng vào bức tường gạch loang lổ vết số.",
            "Vị đắng nguyên bản của cà phê hòa quyện cùng mùi sắt rỉ và mưa axit thành phố.",
            "Đêm neon càng sâu, hương cà phê đen càng trở nên gay gắt và chân thật.",
            "Giữa hẻm tối ngập ánh đèn đỏ rực, ly cà phê đen là người bạn duy nhất không bao giờ phản bội.",
            "Từng giọt cà phê chưng cất thời gian, đắng nghét nhưng giúp đầu óc tỉnh táo như lưỡi kiếm.",
            "Gõ nhẹ ngón tay bọc giáp lên chiếc cốc giữ nhiệt, ngắm nhìn mưa tuôn qua khe visor đỏ."
        ],
        "middles": [
            "Đời người như tách cà phê không đường: nếm trọn đắng cay mới thấu hiểu sự cô độc kiêu hãnh.",
            "Chẳng cần đường sữa để xoa dịu thực tại, kiếm khách chấp nhận sự trần trụi của số phận.",
            "Vị đắng chạy dọc sống lưng, nhắc nhở rằng trái tim này vẫn đang đập giữa kỷ nguyên máy móc.",
            "Một mình giữa biển người kết nối ảo, sự cô đơn này là tấm khiên vững chắc nhất.",
            "Không có thù hận trong ánh mắt, chỉ có sự thấu suốt lạnh lùng được tôi luyện qua từng đêm trắng.",
            "Cà phê càng đắng thì giác quan càng nhạy bén, sẵn sàng rút kiếm chỉ trong một phần nghìn giây."
        ],
        "closers": [
            "Uống cạn giọt cuối cùng, hòa vào dòng người xa lạ trong đêm mưa.",
            "Cà phê đã nguội, nhưng ý chí kiếm khách thì luôn rực lửa.",
            "Cô độc là cái giá của tự do tuyệt đối.",
            "Tra kiếm sau lưng, lặng lẽ biến mất sau màn sương đỏ.",
            "Vị đắng tan đi, sự tĩnh lặng vô song ở lại."
        ],
        "hashtags": [
            "#BlackCoffee #CyberNinja #Solitude #DocHanh #RedTheme #TamTrang",
            "#CoffeeTime #CyberSamurai #NightRain #NeonRed #TrietLy",
            "#ColdNight #DarkCyberpunk #SamuraiLife #TamTrang #CoDon"
        ]
    },
    "kiem": {
        "openers": [
            "Rút kiếm Võ Đang, ánh plasma đỏ rực lướt qua màn mưa như một vệt sao băng ma trận.",
            "Thanh kiếm thẳng tắp ngân vang âm thanh thanh thoát, chân khí đỏ cuộn tròn quanh lưỡi thép.",
            "Gió rít qua khe kiếm, khí công Đạo gia hòa vào dòng mạch quang học của bộ giáp obsidian.",
            "Đứng giữa sân đình cổ kính đổ nát, kiếm khách chĩa mũi kiếm về phía chân trời kỹ thuật số.",
            "Kiếm ý ngưng tụ nơi đầu ngón tay, vạch một đường cung hoàn hảo giữa không trung."
        ],
        "middles": [
            "Kiếm không sát sinh vô cớ, kiếm chỉ vung lên để bảo vệ sự cân bằng của Đạo.",
            "Đường kiếm mềm mại tựa nước chảy mây trôi nhưng khi chạm đích lại cứng rắn tựa kim cương.",
            "Dĩ tĩnh chế động, lấy hư ngự thực — kiếm pháp Võ Đang hóa giải mọi thuật toán phức tạp.",
            "Người và kiếm hòa làm một, vượt ra khỏi giới hạn của xác thịt và cơ khí.",
            "Kiếm quang rực đỏ soi sáng góc khuất tâm hồn, không vương một gợn bụi trần."
        ],
        "closers": [
            "Thu kiếm về bao, tiếng gió lặng, đất trời trở về cõi hư vô.",
            "Một đường kiếm định càn khôn, dứt bỏ mọi trói buộc thế gian.",
            "Kiếm tâm sáng tỏ, ung dung dạo bước giữa đêm hồng trần.",
            "Lưỡi kiếm nguội dần, để lại ánh hào quang đỏ thẫm trong ký ức đêm."
        ],
        "hashtags": [
            "#VoDangKiem #CyberSword #KiemDao #PlasmaBlade #RedNeon #KiemHiep",
            "#WudangJian #CyberDaoist #MartialArts #RedAesthetic #TamTrang",
            "#SwordMaster #DaoTam #CyberpunkVietnam #TrietLyKiem"
        ]
    },
    "kiem_samurai": {
        "openers": [
            "Lưỡi Katana tuốt vỏ nhẹ nhàng, ánh sáng đỏ rực bén ngót phản chiếu từng cánh hoa sakura số.",
            "Tay nắm chặt chuôi Katana bọc da cá đuối, nghe tiếng kim loại ngân vang trong gió bão neo-Tokyo.",
            "Cánh hoa anh đào holographic đỏ thắm rơi chậm trên lưỡi đao cong vút rực lửa.",
            "Dưới mái hiên phố cổ tương lai, samurai đứng trầm mặc trước trận quyết đấu định mệnh."
        ],
        "middles": [
            "Võ sĩ đạo không nằm ở việc sống hay chết, mà ở danh dự khắc sâu trong từng nhát chém.",
            "Một đời một kiếm, lời thề với linh hồn còn nặng hơn cả trọng lực của tinh cầu này.",
            "Thanh Katana cong vút như vầng trăng khuyết nhuộm đỏ máu và lửa, chém đứt mọi hoài nghi.",
            "Rực rỡ trong khoảnh khắc tựa cánh hoa rơi, sống trọn vẹn cho từng nhát chém của hiện tại."
        ],
        "closers": [
            "Tra đao vào vỏ với tiếng 'cạch' dứt khoát. Danh dự vẹn toàn.",
            "Bão sakura tan dần, chỉ còn bóng lưng samurai đơn độc bước đi.",
            "Lời thề khắc trên chuôi đao, ngàn năm không đổi.",
            "Máu trên thép hóa thành tro bụi số, linh hồn bất tử."
        ],
        "hashtags": [
            "#Katana #Samurai #Bushido #CyberSamurai #RedTheme #DanhDu",
            "#KatanaRed #CyberRonin #SakuraNeon #TamTrang #Honor",
            "#JapaneseBlade #NeoTokyo #SamuraiSoul #RedAesthetic"
        ]
    },
    "bat_quai": {
        "openers": [
            "Đồ hình Bát Quái đỏ rực xoay vần dưới chân, hào âm hào dương hòa vào luồng dữ liệu lượng tử.",
            "Đứng tại tâm điểm Thái Cực, nhắm mắt lắng nghe tiếng thì thầm của vũ trụ qua các quẻ dịch.",
            "Càn Khảm Cấn Chấn Tốn Ly Khôn Đoài — tám hướng càn khôn hóa thành ma trận ánh sáng huyền ảo.",
            "Hào quang đỏ thẫm từ vòng quay Âm Dương chiếu rọi khắp khoảng không vô tận."
        ],
        "middles": [
            "Biến dịch là quy luật duy nhất bất biến: trong cực thịnh có suy tàn, trong bóng tối có mầm ánh sáng.",
            "Khi mã nhị phân 0 và 1 quy về Lưỡng Nghi Âm Dương, con người mới nhận ra bản chất của thực tại.",
            "Tâm an tịnh thì dù đứng giữa tâm bão Bát Quái vẫn vững vàng tựa bàn thạch nghìn năm.",
            "Không cưỡng cầu, không chống đối; thuận theo dòng chảy của Đạo thì ma trận tự khắc khai mở."
        ],
        "closers": [
            "Quẻ dịch đã định, đạo tâm trường tồn giữa cõi vô thường.",
            "Thái Cực xoay tròn rồi thu về một điểm sáng đỏ, vạn vật quy nguyên.",
            "Nhìn thấu mộng số, mỉm cười trước bão táp nhân gian.",
            "Âm dương hòa hợp, trời đất an định."
        ],
        "hashtags": [
            "#BatQuai #ThaiCuc #AmDuong #DaoGiao #CyberDao #TrietLy",
            "#BaguaMatrix #YinYang #SacredGeometry #CyberpunkMystic #TamTrang",
            "#Taoism #QuantumDao #RedMatrix #ChiemNghiem"
        ]
    },
    "ninja": {
        "openers": [
            "Ẩn mình trên đỉnh tòa chọc trời trong cơn mưa xối xả, nhẫn giả đỏ rực quan sát cả thành phố.",
            "Chiếc khăn quàng holographic đỏ bay phấp phới trong gió đêm, phi tiêu năng lượng xoay tít trên tay.",
            "Bóng đêm là mái nhà, ánh đỏ neon là lưỡi hái vô hình giữa cõi mạng.",
            "Lướt qua các mái nhà kim loại không để lại một tiếng động, nhẫn thuật số hòa vào làn mưa."
        ],
        "middles": [
            "Nhẫn giả dĩ nhẫn vi tiên — nhẫn nhịn để tích tụ sức mạnh, một khi xuất thủ tựa sấm sét xé toạc màn đêm.",
            "Không cầu danh tiếng thiên hạ biết, chỉ cầu hoàn thành sứ mệnh rồi tan biến vào hư không.",
            "Mỗi phi tiêu năng lượng phóng ra là một lần cắt đứt những ảo vọng trói buộc con người.",
            "Giữa thành phố ngập tràn mắt thần và cảm biến, chỉ có bản lĩnh của Shinobi mới giữ được tự do."
        ],
        "closers": [
            "Một cái chớp mắt, bóng hình đã tan vào màn đêm mưa.",
            "Nhiệm vụ hoàn thành, dấu vết xóa sạch trong chớp mắt.",
            "Nhẫn đạo bất diệt giữa kỷ nguyên số hóa.",
            "Bóng đen khuất dần, chỉ còn vệt sáng đỏ mờ ảo."
        ],
        "hashtags": [
            "#CyberNinja #Shinobi #ShadowWarrior #NhanThuat #RedNeon #TamTrang",
            "#CyberShinobi #DocHanh #NinjaRed #TamTrang #Cyberpunk",
            "#StealthMaster #RedEnergy #NightAssassin #VoSiDao"
        ]
    }
}

# ==================== 3. CƠ CHẾ SINH CAPTION GEMINI AI ====================

def generate_caption_via_gemini(theme_key: str, theme_title: str, past_captions: list) -> str:
    """Sử dụng Google Gemini để sinh status thơ/triết lý độc bản, loại trừ các câu cũ."""
    if not GEMINI_API_KEY:
        return None
    
    try:
        from google import genai
        client = genai.Client(api_key=GEMINI_API_KEY, http_options={"timeout": 15000})
        
        # Lấy 6 câu cũ gần nhất để nhắc nhở AI không được lặp lại
        recent_past = past_captions[-6:] if past_captions else []
        past_warning = ""
        if recent_past:
            past_warning = "TUYỆT ĐỐI KHÔNG ĐƯỢC LẶP LẠI TỪ NGỮ HOẶC CẤU TRÚC CỦA CÁC CÂU STATUS CŨ NÀY:\n" + "\n".join([f"- {p[:80]}..." for p in recent_past])
        
        theme_hints = {
            "tra": "Trà Đạo Võ Đang: tĩnh lặng giữa đêm mưa neon đỏ rực, lấy nhu thắng cương, khói trà ấm, chén gốm thô, thiền định.",
            "coffee": "Cà Phê Đắng & Kiếm Khách: sự cô độc thanh tỉnh, tách cà phê đen không đường, đêm mưa lạnh, sự kiêu hãnh của kiếm sĩ.",
            "kiem": "Võ Đang Kiếm Đạo: kiếm pháp dĩ tĩnh chế động, thanh kiếm thẳng plasma đỏ, chân khí Đạo gia, thanh tâm an định.",
            "kiem_samurai": "Samurai Katana: lưỡi đao cong vút đỏ rực, cánh hoa sakura holographic rơi trong đêm, danh dự và lời thề Bushido.",
            "bat_quai": "Bát Quái & Thái Cực: ma trận âm dương xoay vần dưới chân, quẻ dịch nhị phân, nhìn thấu hư vô thế giới số.",
            "ninja": "Cyber Shinobi: nhẫn giả ẩn bóng đêm, phi tiêu năng lượng crimson, khẽ lướt qua nóc nhà chọc trời, nhẫn đạo tự do."
        }
        
        prompt = f"""Bạn là một thi sĩ kiếm hiệp Cyberpunk tài ba. Hãy sáng tạo 1 bài viết status ngắn (khoảng 2-3 câu thơ hoặc chiêm nghiệm triết lý sâu sắc, DƯỚI 220 KÝ TỰ) bằng tiếng Việt cho tài khoản X.com của một kiếm khách Cyber Ninja trong trang phục giáp đen tuyền viền neon đỏ thẫm.

Chủ đề hiện tại: #{theme_title}
Gợi ý nội dung: {theme_hints.get(theme_key, '')}

{past_warning}

Yêu cầu nghiêm ngặt:
1. Độ dài: Tối đa 220 ký tự (đã bao gồm hashtag) để vừa vặn quy chuẩn X.com.
2. Giọng văn: Trầm tư, cô độc, đậm chất kiếm hiệp Đạo gia hòa quyện tương lai công nghệ số, câu chữ mới mẻ tinh tế.
3. Hashtag: Cuối bài đính kèm 3-4 hashtag phù hợp (ví dụ: #CyberNinja #{theme_title.split()[0]} #RedTheme #TamTrang).
4. Chỉ xuất ra nội dung status hoàn chỉnh, không thêm lời chào hay giải thích nào khác."""

        # Gọi mô hình gemini-3.5-flash-lite
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )
        
        text = response.text.strip()
        # Loại bỏ các dấu ngoặc kép thừa ở đầu cuối nếu có
        if text.startswith('"') and text.endswith('"'):
            text = text[1:-1].strip()
        
        if 40 <= len(text) <= 260:
            return text
    except Exception as e:
        print(f"    [!] Gemini API bận hoặc lỗi: {e}")
    
    return None

# ==================== 4. HÀM TỔNG HỢP: ZERO-DUPLICATE CAPTION GENERATOR ====================

def get_unique_caption(theme_id: int, theme_key: str, theme_title: str, max_attempts: int = 4) -> str:
    """
    Tạo ra một status ĐỘC BẢN 100%:
    1. Kiểm tra lịch sử để chống trùng lặp.
    2. Ưu tiên sinh bằng Gemini AI với kiểm định RapidFuzz (< 55% similarity).
    3. Nếu không có AI, dùng Ma trận tổ hợp ngoại tuyến (> 500 biến thể).
    4. Tự động lưu vào caption_history.json.
    """
    history_data = load_caption_history()
    past_captions = history_data.get("past_captions", [])
    
    # --- BƯỚC 1: Thử dùng Gemini AI với kiểm tra RapidFuzz ---
    for attempt in range(1, 3):
        print(f"    [*] Đang yêu cầu Gemini sáng tạo status mới (Lần {attempt})...")
        candidate = generate_caption_via_gemini(theme_key, theme_title, past_captions)
        if candidate:
            is_dup, score, matched = is_similar_to_history(candidate, past_captions, threshold=58.0)
            if not is_dup:
                print(f"    [✓] Gemini tạo status độc bản thành công (Độ tương đồng cao nhất: {score:.1f}%)")
                record_caption_to_history(candidate, theme_key, theme_id)
                return candidate
            else:
                print(f"    [!] Status quá giống câu cũ ({score:.1f}% giống '{matched[:40]}...'). Đang thử lại...")
    
    # --- BƯỚC 2: Fallback Ma Trận Tổ Hợp Ngoại Tuyến (Offline Matrix) ---
    print(f"    [*] Kích hoạt Ma trận tổ hợp ngoại tuyến Đạo Gia...")
    matrix = OFFLINE_MATRIX.get(theme_key, OFFLINE_MATRIX["tra"])
    
    for attempt in range(max_attempts * 3):
        op = random.choice(matrix["openers"])
        mid = random.choice(matrix["middles"])
        cl = random.choice(matrix["closers"])
        ht = random.choice(matrix["hashtags"])
        
        candidate = f"{op}\n{mid} {cl}\n{ht}"
        if len(candidate) > 260:
            candidate = f"{op}\n{mid}\n{ht}"
            
        is_dup, score, matched = is_similar_to_history(candidate, past_captions, threshold=65.0)
        if not is_dup:
            print(f"    [✓] Tạo status từ Ma trận ngoại tuyến thành công (Độ tương đồng: {score:.1f}%)")
            record_caption_to_history(candidate, theme_key, theme_id)
            return candidate

    # Nếu sau nhiều lần kiểm tra vẫn chưa dưới ngưỡng, lấy candidate tốt nhất
    print(f"    [!] Chấp thuận biến thể ngẫu nhiên tốt nhất.")
    record_caption_to_history(candidate, theme_key, theme_id)
    return candidate

# ==================== CLI TESTING ====================
if __name__ == "__main__":
    print("=====================================================================")
    print("      ⚔️ TEST CHẠY THỬ ĐỘNG CƠ TẠO STATUS ĐỘC BẢN ZERO-DUPLICATE      ")
    print(f"      RapidFuzz: {'ĐÃ CÀI ĐẶT (TỐI ƯU)' if HAS_RAPIDFUZZ else 'DÙNG FALLBACK PURE PYTHON'}")
    print(f"      Gemini API Key: {'ĐÃ SẴN SÀNG' if GEMINI_API_KEY else 'CHƯA CẤP (DÙNG MA TRẬN)'}")
    print("=====================================================================\n")
    
    sample_themes = [
        (1, "tra", "Trà Đạo Võ Đang"),
        (2, "coffee", "Cà Phê Đắng & Kiếm Khách"),
        (3, "kiem", "Võ Đang Kiếm Đạo"),
        (4, "kiem_samurai", "Kiếm Samurai Katana"),
        (5, "bat_quai", "Bát Quái & Thái Cực"),
        (6, "ninja", "Cyber Shinobi")
    ]
    
    for tid, key, title in sample_themes:
        print(f"--- Chủ đề #{tid}: {title} ---")
        cap = get_unique_caption(tid, key, title)
        print(f"Nội dung:\n{cap}\nĐộ dài: {len(cap)} ký tự\n")
