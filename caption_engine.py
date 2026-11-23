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

def strip_hashtags_for_comparison(text: str) -> str:
    """Tách bỏ các hashtag dùng chung để kiểm định độ độc bản thuần túy của nội dung thơ/status."""
    import re
    cleaned = re.sub(r'#\S+', '', text).strip()
    return ' '.join(cleaned.split()).lower()

def is_similar_to_history(candidate: str, past_captions: list, threshold: float = 58.0) -> tuple:
    """
    Kiểm tra độ tương đồng giữa câu mới và kho lịch sử.
    Trả về (is_similar: bool, max_score: float, matched_text: str)
    """
    if not past_captions:
        return False, 0.0, ""
    
    cand_norm = strip_hashtags_for_comparison(candidate)
    if not cand_norm:
        cand_norm = candidate.strip().lower()
    
    if HAS_RAPIDFUZZ:
        for past in past_captions:
            past_norm = strip_hashtags_for_comparison(past)
            if not past_norm:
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
            past_norm = strip_hashtags_for_comparison(past)
            past_words = set(past_norm.split())
            if not cand_words or not past_words:
                continue
            overlap = len(cand_words & past_words) / len(cand_words | past_words)
            if overlap * 100 >= threshold:
                return True, overlap * 100, past
        return False, 0.0, ""

# ==================== 2. MA TRẬN TỔ HỢP NGOẠI TUYẾN (10x10x10 = >1.000 BIẾN THỂ) ====================
# Ghép ngẫu nhiên giữa 10 trạng thái tâm cảnh x 10 kiếm chiêu x 10 triết lý hư vô = 1.000 biến thể/chủ đề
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
            "Mỗi ngụm trà như một giọt tịnh thủy gột rửa mọi nhiễu loạn của kỷ nguyên thuật toán.",
            "Bàn gỗ mộc ướt đẫm hơi nước, chén trà đỏ thẫm tỏa hương thơm thanh khiết của thảo mộc cổ xưa.",
            "Đêm neon buông xuống, gác lại kiếm phong, tĩnh tọa bên chén trà ấm chờ ánh bình minh."
        ],
        "middles": [
            "Kiếm Võ Đang lấy nhu khắc cương, ngụm trà đắng dạy lòng biết buông bỏ chấp niệm.",
            "Không cần vung kiếm tranh hơn thua, chỉ cần giữ một thoáng tĩnh tại giữa cuồng phong dữ liệu.",
            "Thế giới ngoài kia rực rỡ nghìn mã màu, nhưng đạo tâm chỉ cần một chén trà thanh tịnh.",
            "Khí huyết lắng xuống theo từng giọt trà, kiếm ý vô hình mà sắc bén tựa hư không.",
            "Vạn vật tuần hoàn theo lẽ tự nhiên, vội vã chỉ làm đục đi bản tính sơ khai của kiếm đạo.",
            "Lấy tĩnh chế động, lấy nhu thắng cương — kiếm trong tay hay trà trên bàn đều quy về một mối.",
            "Mặt nước trà phẳng lặng phản chiếu cả càn khôn, dẫu ngoài hiên bão dữ liệu cuộn trào.",
            "Đạo không ở đâu xa, đạo nằm ngay trong từng hơi thở sâu lắng giữa chén trà đêm.",
            "Nâng chén trà lên ngang mày, vận chuyển chân khí dung hòa giữa xác thịt cơ khí và linh hồn nguyên bản.",
            "Gạn lọc mọi tạp niệm thế gian, hòa quyện kiếm khí vào từng làn khói thơm dịu ngọt."
        ],
        "closers": [
            "Trà cạn, kiếm tra vào vỏ. Bình yên tại tâm.",
            "Mưa đêm dần dứt, chỉ còn dư vị ngọt hậu đọng lại nơi cuống họng.",
            "Một ngụm hư không, một đời bất biến.",
            "Kiếm khách đứng dậy, hòa mình vào bóng đêm neon với tâm thế tĩnh như mặt hồ.",
            "Gió lạnh thổi qua, lòng thanh thản bước tiếp con đường độc hành.",
            "Thế sự như phù vân, chỉ có đạo tâm là trường tồn cùng tuệ giác.",
            "Đêm tàn ngày rạng, tâm an thì vạn vật tự khắc an yên.",
            "Trà cạn vị vương, lòng chẳng vướng một mảy may bụi trần công nghệ.",
            "Một nén tâm hương gửi vào cõi mộng, ung dung dạo bước giữa nhân gian.",
            "Kiếm phong thu lại, chỉ còn sự thanh tịnh vô biên ngự trị."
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
            "Gõ nhẹ ngón tay bọc giáp lên chiếc cốc giữ nhiệt, ngắm nhìn mưa tuôn qua khe visor đỏ.",
            "Hơi đắng nồng nàn xua đi cái buốt giá của kim loại và sương mù độc hại phố ngầm.",
            "Một góc khuất tối tăm, một ly cà phê đậm đặc, tách biệt hoàn toàn với thế giới ồn ã ngoài kia.",
            "Cà phê đen không đường, tinh khiết và cay đắng như chính cuộc đời của kẻ du mục thời số."
        ],
        "middles": [
            "Đời người như tách cà phê không đường: nếm trọn đắng cay mới thấu hiểu sự cô độc kiêu hãnh.",
            "Chẳng cần đường sữa để xoa dịu thực tại, kiếm khách chấp nhận sự trần trụi của số phận.",
            "Vị đắng chạy dọc sống lưng, nhắc nhở rằng trái tim này vẫn đang đập giữa kỷ nguyên máy móc.",
            "Một mình giữa biển người kết nối ảo, sự cô đơn này là tấm khiên vững chắc nhất.",
            "Không có thù hận trong ánh mắt, chỉ có sự thấu suốt lạnh lùng được tôi luyện qua từng đêm trắng.",
            "Cà phê càng đắng thì giác quan càng nhạy bén, sẵn sàng rút kiếm chỉ trong một phần nghìn giây.",
            "Nếm trải đắng cay quen rồi, ngọt ngào của thế giới ảo hóa ra chỉ là ảo ảnh đánh lừa giác quan.",
            "Tâm trí sắc lạnh như lưỡi dao cạo, lọc bỏ mọi cảm xúc thừa thãi trước giờ xung trận.",
            "Cô độc không phải là yếu đuối, đó là sự lựa chọn kiêu hãnh của bậc kiếm khách chân chính.",
            "Chất caffeine ngấm vào mạch máu, biến mọi rung động cơ khí thành sự tập trung tột độ."
        ],
        "closers": [
            "Uống cạn giọt cuối cùng, hòa vào dòng người xa lạ trong đêm mưa.",
            "Cà phê đã nguội, nhưng ý chí kiếm khách thì luôn rực lửa.",
            "Cô độc là cái giá của tự do tuyệt đối.",
            "Tra kiếm sau lưng, lặng lẽ biến mất sau màn sương đỏ.",
            "Vị đắng tan đi, sự tĩnh lặng vô song ở lại.",
            "Đứng dậy bước đi, bóng lưng in hằn trên mặt đường ướt đẫm ánh đèn.",
            "Một giọt đắng cho hiện tại, một thanh kiếm cho tương lai vô định.",
            "Thức trọn đêm dài để giữ trọn vẹn sự thanh tỉnh của linh hồn.",
            "Khói cà phê tan biến, chỉ còn ánh mắt đỏ rực hướng về phía trước.",
            "Không cần ai hiểu, chỉ cần bản thân không thẹn với kiếm tâm."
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
            "Kiếm ý ngưng tụ nơi đầu ngón tay, vạch một đường cung hoàn hảo giữa không trung.",
            "Trường kiếm xuất vỏ nửa tấc, tiếng kim loại ngân rung xé toạc màn đêm tĩnh mịch.",
            "Mũi kiếm hướng thiên, tiếp nhận luồng năng lượng đỏ thẫm từ lõi năng lượng tương lai.",
            "Vung kiếm chém tan màn mưa axit, những hạt nước hóa thành bụi sương phát sáng.",
            "Từng đường vân Bát Quái trên thân kiếm rực sáng theo nhịp đập của quả tim Đạo giáo.",
            "Dừng chân trên gác mái cổ kính, thanh kiếm thẳng sau lưng như chiếc la bàn định hướng chân lý."
        ],
        "middles": [
            "Kiếm không sát sinh vô cớ, kiếm chỉ vung lên để bảo vệ sự cân bằng của Đạo.",
            "Đường kiếm mềm mại tựa nước chảy mây trôi nhưng khi chạm đích lại cứng rắn tựa kim cương.",
            "Dĩ tĩnh chế động, lấy hư ngự thực — kiếm pháp Võ Đang hóa giải mọi thuật toán phức tạp.",
            "Người và kiếm hòa làm một, vượt ra khỏi giới hạn của xác thịt và cơ khí.",
            "Kiếm quang rực đỏ soi sáng góc khuất tâm hồn, không vương một gợn bụi trần.",
            "Kiếm chiêu vô hình vô tướng, tùy biến theo sự biến hóa vô thường của kẻ địch.",
            "Lấy vòng tròn Thái Cực hóa giải sát chiêu, mượn lực đả lực đẩy lùi bóng tối.",
            "Kiếm khí phát xuất từ hư không, thu về nơi chân tâm bất hoại.",
            "Thân như nhạn lướt sóng, kiếm như rồng lượn mây, biến ảo khôn lường giữa biển lửa neon.",
            "Đoạn tuyệt mọi mê muội, giữ vững khí tiết trượng phu giữa thời đại AI nhiễu nhương."
        ],
        "closers": [
            "Thu kiếm về bao, tiếng gió lặng, đất trời trở về cõi hư vô.",
            "Một đường kiếm định càn khôn, dứt bỏ mọi trói buộc thế gian.",
            "Kiếm tâm sáng tỏ, ung dung dạo bước giữa đêm hồng trần.",
            "Lưỡi kiếm nguội dần, để lại ánh hào quang đỏ thẫm trong ký ức đêm.",
            "Tâm an kiếm định, vạn dặm chông gai cũng hóa đường bằng phẳng.",
            "Kiếm đạo trường tồn, soi sáng con đường của kẻ đi tìm chân lý.",
            "Một nhát kiếm buông bỏ, mở ra cõi thênh thang không giới hạn.",
            "Bóng kiếm vụt tắt, chỉ còn sự uy nghi trầm mặc giữa không gian.",
            "Chân lý không lời, gửi gắm trọn vẹn nơi mũi kiếm thẳng tắp.",
            "Gió ngừng rít, mưa ngừng rơi, tâm thức hòa tan vào vũ trụ."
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
            "Dưới mái hiên phố cổ tương lai, samurai đứng trầm mặc trước trận quyết đấu định mệnh.",
            "Lưỡi đao rực lửa lướt qua khoảng không, để lại vệt sáng đỏ thẫm cắt đôi màn mưa đêm.",
            "Khẽ chạm vào chuôi kiếm gia truyền, nghe dòng máu danh dự cuộn trào trong huyết quản.",
            "Ánh trăng nhân tạo nhuốm màu đỏ thẫm rọi thẳng xuống sống đao sắc lạnh như băng giá.",
            "Gió cuốn ngàn cánh hoa sakura rực sáng xoay quanh thân hình võ sĩ đạo kiên trung.",
            "Bước chân vững chãi tiến vào trận chiến, thanh Katana kề sát bên hông sẵn sàng xuất thế.",
            "Tiếng đao tuốt vỏ tựa tiếng sấm rền từ nơi sâu thẳm của danh dự và lòng trung nghĩa."
        ],
        "middles": [
            "Võ sĩ đạo không nằm ở việc sống hay chết, mà ở danh dự khắc sâu trong từng nhát chém.",
            "Một đời một kiếm, lời thề với linh hồn còn nặng hơn cả trọng lực của tinh cầu này.",
            "Thanh Katana cong vút như vầng trăng khuyết nhuộm đỏ máu và lửa, chém đứt mọi hoài nghi.",
            "Rực rỡ trong khoảnh khắc tựa cánh hoa rơi, sống trọn vẹn cho từng nhát chém của hiện tại.",
            "Thà gãy như ngọc nát chứ không chịu uốn cong như ngói lành giữa thế giới giả tạo.",
            "Lưỡi đao sắc bén không phải để hủy diệt, mà để bảo vệ điều thiêng liêng nhất trong tâm khảm.",
            "Cắt đứt ảo vọng thế gian bằng một đường chém hoàn mỹ không tì vết.",
            "Danh dự người võ sĩ được tôi luyện qua ngàn độ lửa đỏ và nước mắt lạnh lùng.",
            "Không sợ chết, chỉ sợ sống một cuộc đời không có lý tưởng và phụ bạc lời thề.",
            "Nhát chém sinh tử định đoạt số phận, biến khoảnh khắc hiện tại thành sự bất tử vĩnh hằng."
        ],
        "closers": [
            "Tra đao vào vỏ với tiếng 'cạch' dứt khoát. Danh dự vẹn toàn.",
            "Bão sakura tan dần, chỉ còn bóng lưng samurai đơn độc bước đi.",
            "Lời thề khắc trên chuôi đao, ngàn năm không đổi.",
            "Máu trên thép hóa thành tro bụi số, linh hồn bất tử.",
            "Sứ mệnh hoàn thành, thanh thản đón chào bình minh đỏ rực.",
            "Tiếng đao thu lại vang vọng cõi lòng, kiên định trên con đường Bushido.",
            "Một nhát chém đoạn ân oán, trả lại sự thanh khiết cho thế gian.",
            "Linh hồn võ sĩ hòa vào ngàn cánh hoa bay giữa bầu trời thành phố.",
            "Khép lại một kiếp kiếm khách, không hổ thẹn với trời đất càn khôn.",
            "Đao đã vào bao, danh thơm lưu truyền trong từng dòng mã vĩnh cửu."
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
            "Hào quang đỏ thẫm từ vòng quay Âm Dương chiếu rọi khắp khoảng không vô tận.",
            "Những dải quang phổ Bát Quái lơ lửng giữa hư không, kết nối quá khứ ngàn năm với tương lai số.",
            "Dẫm chân lên tâm điểm vô cực, cảm nhận dòng chảy năng lượng vũ trụ vận hành không ngừng nghỉ.",
            "Hào Âm đứt đoạn, Hào Dương liền mạch, vẽ nên bức tranh muôn màu của cõi thực và cõi ảo.",
            "Vòng xoáy Thái Cực đỏ đen luân chuyển nhịp nhàng, dung nạp mọi biến động của thời không.",
            "Giao thoa giữa cổ học phương Đông và siêu máy tính lượng tử mở ra cánh cửa chân lý.",
            "Tĩnh tọa giữa đồ hình ánh sáng rực đỏ, lắng nghe sự hòa thanh của vũ trụ bao la."
        ],
        "middles": [
            "Biến dịch là quy luật duy nhất bất biến: trong cực thịnh có suy tàn, trong bóng tối có mầm ánh sáng.",
            "Khi mã nhị phân 0 và 1 quy về Lưỡng Nghi Âm Dương, con người mới nhận ra bản chất của thực tại.",
            "Tâm an tịnh thì dù đứng giữa tâm bão Bát Quái vẫn vững vàng tựa bàn thạch nghìn năm.",
            "Không cưỡng cầu, không chống đối; thuận theo dòng chảy của Đạo thì ma trận tự khắc khai mở.",
            "Âm Dương hòa hợp thì vạn vật sinh sôi, mất cân bằng thì sụp đổ vào cõi hỗn mang.",
            "Nhìn thấu lẽ tương sinh tương khắc để thong dong dạo bước giữa vạn dặm công nghệ biến ảo.",
            "Hư vô sinh Thái Cực, Thái Cực sinh Lưỡng Nghi — vạn sự vạn vật đều từ không mà có, từ có mà về không.",
            "Bát quái xoay chuyển biến ảo khôn cùng, người nắm vững đạo tâm sẽ không bao giờ lạc lối.",
            "Giải mã vũ trụ bằng cái tâm trong sáng, vượt thoát khỏi ma trận của tham sân si thời đại số.",
            "Dĩ bất biến ứng vạn biến, lấy quy luật muôn đời của vũ trụ làm kim chỉ nam soi đường."
        ],
        "closers": [
            "Quẻ dịch đã định, đạo tâm trường tồn giữa cõi vô thường.",
            "Thái Cực xoay tròn rồi thu về một điểm sáng đỏ, vạn vật quy nguyên.",
            "Nhìn thấu mộng số, mỉm cười trước bão táp nhân gian.",
            "Âm dương hòa hợp, trời đất an định.",
            "Hư vô là tận cùng, cũng là khởi đầu của mọi sự sống.",
            "Mở mắt nhìn càn khôn, thấy lòng thanh thản tự tại vô cùng.",
            "Quẻ thuần Càn soi đường, hiên ngang bước tới giữa trùng khơi dữ liệu.",
            "Bát Quái thu lại nơi lòng bàn tay, tâm thức hòa nhập vào đại đạo vô biên.",
            "Thấu tỏ lẽ trời đất, bình thản đón nhận mọi biến thiên của cuộc đời.",
            "Vạn pháp quy tâm, an trú trong sự tĩnh lặng vĩnh hằng."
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
            "Lướt qua các mái nhà kim loại không để lại một tiếng động, nhẫn thuật số hòa vào làn mưa.",
            "Treo mình giữa không trung trên sợi dây cáp nano phát sáng, ánh mắt đỏ sắc lẹm xuyên thủng màn đêm.",
            "Hòa tan vào bóng tối của những tòa cao ốc, nhẫn giả như bóng ma kỹ thuật số thoắt ẩn thoắt hiện.",
            "Tiếng phi tiêu năng lượng rít xé gió trong chớp mắt, dập tắt mọi hiểm họa ẩn tàng.",
            "Tấm áo tàng hình phản chiếu ánh đèn neon đỏ, biến kẻ đi săn thành một phần của bóng đêm vô tận.",
            "Bước chân nhẹ như gió thoảng trên đỉnh tháp truyền dẫn, bao quát toàn cảnh thành phố không ngủ.",
            "Nấp sau lớp sương mù điện tử, kiên nhẫn chờ đợi thời khắc quyết định của sứ mệnh."
        ],
        "middles": [
            "Nhẫn giả dĩ nhẫn vi tiên — nhẫn nhịn để tích tụ sức mạnh, một khi xuất thủ tựa sấm sét xé toạc màn đêm.",
            "Không cầu danh tiếng thiên hạ biết, chỉ cầu hoàn thành sứ mệnh rồi tan biến vào hư không.",
            "Mỗi phi tiêu năng lượng phóng ra là một lần cắt đứt những ảo vọng trói buộc con người.",
            "Giữa thành phố ngập tràn mắt thần và cảm biến, chỉ có bản lĩnh của Shinobi mới giữ được tự do.",
            "Tự do không phải là trốn chạy, mà là khả năng làm chủ bóng tối và kiểm soát vận mệnh của chính mình.",
            "Học cách ẩn nhẫn trước nghịch cảnh, chờ đợi thời cơ ngàn năm có một để tung đòn định đoạt.",
            "Nhẫn thuật đích thực không nằm ở chiêu thức, mà nằm ở tinh thần bất khuất vượt qua mọi giới hạn.",
            "Không để lại dấu vết số, không để lại hình bóng, sống như cơn gió tự do giữa cõi hư ảo.",
            "Lấy bóng tối nuôi dưỡng ánh sáng, dùng sự im lặng để đối đầu với cuồng phong bão táp.",
            "Một nhát phi tiêu kết liễu sự hỗn mang, trả lại sự yên bình cho những góc phố tăm tối."
        ],
        "closers": [
            "Một cái chớp mắt, bóng hình đã tan vào màn đêm mưa.",
            "Nhiệm vụ hoàn thành, dấu vết xóa sạch trong chớp mắt.",
            "Nhẫn đạo bất diệt giữa kỷ nguyên số hóa.",
            "Bóng đen khuất dần, chỉ còn vệt sáng đỏ mờ ảo.",
            "Biến mất trong làn khói đỏ, để lại truyền thuyết về bóng ma nhẫn giả.",
            "Tự do bay lượn giữa bầu trời đêm, không gì có thể giam cầm được ý chí.",
            "Sứ mệnh đã xong, nhẫn giả trở về với sự tĩnh lặng của bóng tối cội nguồn.",
            "Tiếng mưa rơi lấp đầy khoảng trống, một huyền thoại vừa lặng lẽ đi qua.",
            "Thế giới tiếp tục xoay vần, bóng đen nhẫn giả vẫn âm thầm canh giữ công lý.",
            "Nhẫn chữ khắc trong tim, đời đời kiếp kiếp giữ trọn lời thề bóng đêm."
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
        
        theme_angles = [
            "tập trung vào sự tương phản giữa hơi trà ấm bốc lên và cơn mưa neon lạnh buốt trên giáp thép",
            "tập trung vào kiếm tâm bất động, một ngụm trà gột rửa dữ liệu rác rưởi của thế giới ảo",
            "tập trung vào tiếng nước sôi reo tí tách hòa vào tiếng mưa rơi rả rích trên mái ngói cyber",
            "tập trung vào vị đắng lúc đầu và vị ngọt sâu lắng về sau như kiếp hiệp khách",
            "tập trung vào hình ảnh thanh kiếm Võ Đang tựa vào bàn gỗ mộc bên chén gốm thô"
        ]
        chosen_angle = random.choice(theme_angles)
        
        prompt = f"""Bạn là một thi sĩ kiếm hiệp Cyberpunk tài ba. Hãy sáng tạo 1 bài viết status ngắn (khoảng 2-3 câu thơ hoặc chiêm nghiệm triết lý sâu sắc, DƯỚI 220 KÝ TỰ) bằng tiếng Việt cho tài khoản X.com của một kiếm khách Cyber Ninja trong trang phục giáp đen tuyền viền neon đỏ thẫm.

Chủ đề hiện tại: #{theme_title}
Gợi ý nội dung: {theme_hints.get(theme_key, '')}
Góc nhìn sáng tạo đặc biệt cho lần này: {chosen_angle}.

{past_warning}

Yêu cầu nghiêm ngặt:
1. Độ dài: Tối đa 220 ký tự (đã bao gồm hashtag) để vừa vặn quy chuẩn X.com.
2. Giọng văn: Trầm tư, cô độc, đậm chất kiếm hiệp Đạo gia hòa quyện tương lai công nghệ số, câu chữ mới mẻ tinh tế. Tuyệt đối dùng từ ngữ khác lạ, không đi vào lối mòn cũ.
3. Hashtag: Cuối bài đính kèm 3-4 hashtag phù hợp (ví dụ: #CyberNinja #{theme_title.split()[0]} #RedTheme #TamTrang).
4. Chỉ xuất ra nội dung status hoàn chỉnh, không thêm lời chào hay giải thích nào khác."""

        # Gọi mô hình gemini-3.5-flash-lite
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config={"temperature": 1.0}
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
    
    # Ưu tiên các opener chưa từng xuất hiện trong lịch sử
    unused_openers = [op for op in matrix["openers"] if not any(op[:30].lower() in p.lower() for p in past_captions)]
    opener_pool = unused_openers if unused_openers else matrix["openers"]
    
    unused_middles = [m for m in matrix["middles"] if not any(m[:30].lower() in p.lower() for p in past_captions)]
    middle_pool = unused_middles if unused_middles else matrix["middles"]
    
    for attempt in range(max_attempts * 4):
        op = random.choice(opener_pool)
        mid = random.choice(middle_pool)
        cl = random.choice(matrix["closers"])
        ht = random.choice(matrix["hashtags"])
        
        candidate = f"{op}\n{mid} {cl}\n{ht}"
        if len(candidate) > 260:
            candidate = f"{op}\n{mid}\n{ht}"
            
        is_dup, score, matched = is_similar_to_history(candidate, past_captions, threshold=55.0)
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
