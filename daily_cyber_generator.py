import os
import sys
import re
import json
import time
import random
import urllib.parse
import urllib.request
import urllib.error
from datetime import datetime
from pathlib import Path

# Cấu hình thư mục
BASE_DIR = Path(__file__).parent.resolve()
IMAGES_DIR = BASE_DIR / "images"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR = BASE_DIR / "daily_archive" / datetime.now().strftime("%Y_%m_%d")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Danh sách model FLUX miễn phí (ưu tiên flux)
FREE_IMAGE_MODELS = [
    "flux",
    "flux-realism",
    "flux-3d",
    "flux-anime",
    None
]

# Kích thước chuẩn 16:9 Widescreen cho Laptop ASUS GL552VX (1366x768) và Full HD (1920x1080)
# Khi upscale 4X qua Real-ESRGAN Vulkan sẽ đạt chuẩn True 4K 16:9 (4096x2300)
DEFAULT_WIDTH = 1366
DEFAULT_HEIGHT = 768

# 5 chủ đề chính: Mỗi chủ đề gồm 1 ảnh cảnh chính và 1 ảnh suy tưởng kèm caption
# QUY TẮC BẮT BUỘC: 100% MỖI ẢNH ĐỀU PHẢI CÓ MỘT THANH KIẾM (Katana / Kiếm Võ Đang / Plasma Blade)
THEMES_CONFIG = [
    {
        "id": 1,
        "theme": "tra",
        "theme_title": "Trà & Tĩnh Lặng Giữa Hỗn Mang",
        "prompt_main": "Masterpiece, cinematic 16:9 widescreen, an unsheathed razor-sharp cyber Wudang Jian straight sword with glowing crimson red plasma blade resting prominently across the foreground dark wood table, vibrant red neon plasma radiating along the polished steel edge, solitary cyber ninja in obsidian armor sipping hot tea from a ceramic cup right beside the glowing sword, steam rising, rainy cyberpunk tea house ruins, red neon reflections on wet surface, atmospheric, 8k resolution",
        "prompt_extra": "Masterpiece, cinematic 16:9 widescreen composition, macro view of an unsheathed cyber Wudang Jian straight sword lying horizontally beside a steaming ceramic tea cup on wet lacquer wood table, glowing crimson plasma edge illuminating raindrops and liquid tea with vibrant red light, holographic Bagua reflection, razor-sharp steel details, cyberpunk zen atmosphere, 8k resolution",
        "captions": [
            "Rót tuần trà ấm giữa đêm mưa neon đỏ rực.\nKiếm Võ Đang dĩ tĩnh chế động, lấy nhu thắng cương. Một ngụm trà đắng, lòng bất động thì vạn dặm sóng gió công nghệ cũng hóa hư không.\n#CyberNinja #VoDangKiem #TraDao #TamTrang",
            "Trà ngấm vị đắng trước ngọt sau, tựa như kiếp nhân sinh giữa chốn hồng trần ma trận.\nMột chén trà thanh, một thanh trường kiếm Võ Đang. Giữ cho tâm lặng giữa thế sự đảo điên.\n#TraDao #VoDang #CyberSamurai #TamTrang",
            "Mỗi giọt trà rơi vào chén như giọt thời gian vào cõi hư vô.\nLưỡi kiếm rực đỏ đã mỏi mệt sau những trận chiến. Nâng chén trà lên, nhận ra vạn vật quy về một chữ 'Tĩnh'.\n#CyberNinja #ThanhTinh #TraDao #KiemDao #TamTrang"
        ]
    },
    {
        "id": 2,
        "theme": "coffee",
        "theme_title": "Cà Phê Đắng & Kiếm Khách Cô Độc",
        "prompt_main": "Masterpiece, cinematic 16:9 widescreen, a long razor-sharp cyber Katana sword with glowing crimson red energy blade held firmly in mechanical cybernetic hand, resting on knee, lone cyber ninja sitting in a dark rainy cyberpunk alleyway holding a steaming black coffee mug in the other hand, glowing red visor, sleek obsidian carbon-fiber armor, puddles reflecting neon red signs, atmospheric, 8k",
        "prompt_extra": "Masterpiece, cinematic 16:9 widescreen composition, a razor-sharp cyber Katana stabbed vertically into a metallic balcony table, glowing crimson energy humming along the entire length of the blade, next to a glass mug of dripping dark black coffee, steam mixing with cold neon rain, dark neo-city skyline background, hyper-detailed, 8k",
        "captions": [
            "Mưa lạnh trên giáp thép, chỉ ly cà phê đen giữ lại chút hơi ấm.\nCà phê càng đắng, tâm trí càng thanh tỉnh. Rút kiếm giữa đêm không vì thù hận, mà để nhắc mình vẫn đang tồn tại.\n#CyberSamurai #BlackCoffee #DocHanh #TamTrang",
            "Một ngụm cà phê đen đặc sánh, góc phố mưa rơi rỉ rả không ngớt.\nGiữa triệu ánh đèn neon đỏ rực, kiếm khách cô độc bầu bạn cùng vị đắng và bóng hình của chính mình.\n#CoffeeTime #Cyberpunk #Solitude #SamuraiRed #TamTrang",
            "Cà phê nguội dần theo hơi thở đêm mưa.\nĐời người tựa như tách cà phê không đường: nếm hết đắng cay mới hiểu vị cô đơn. Khi kiếm còn lạnh, mong giọt cà phê sưởi ấm linh hồn.\n#BlackCoffee #CyberNinja #RedLight #TamTrang #CoDon"
        ]
    },
    {
        "id": 3,
        "theme": "kiem",
        "theme_title": "Võ Đang Kiếm Đạo & Thanh Tịnh",
        "prompt_main": "Masterpiece, epic 16:9 widescreen concept art, Wudang Cyber Swordmaster wielding an elegant glowing crimson plasma Jian straight sword, dual-edged energy blade blazing with vibrant red light, digital Qi swirling like crimson ribbons around the sword, flowing futuristic Taoist silk robes over crimson cybernetic armor, dynamic sword stance, dark mystical cyberpunk temple, 8k",
        "prompt_extra": "Masterpiece, cinematic 16:9 widescreen detailed macro view, full horizontal length of the Wudang Cyber Jian straight sword resting on ancient wet stone, ancient Taoist Bagua glyphs etched into obsidian steel with glowing red fiber-optic circuitry, radiant crimson plasma energy humming along the straight double-edged blade, digital cherry blossom particles, razor-sharp focus, 8k",
        "captions": [
            "Kiếm không phân thiện ác, chỉ phản chiếu tâm can.\nKiếm Võ Đang uốn lượn như nước, ngưng tụ chân khí đỏ rực giữa ma trận vô tận. Người và kiếm hợp nhất, đất trời tự khắc lặng im.\n#KiemDao #VoDang #CyberSword #TamTrang",
            "Dĩ nhu khắc cương, dĩ tĩnh chế động — yếu chỉ của Võ Đang kiếm pháp ngàn đời bất biến.\nDù thời thế chuyển sang AI hay cơ khí, khí phách kiếm hiệp vẫn vẹn nguyên trong từng đường kiếm.\n#VoDangKiem #KiemHiep #CyberDaoist #RedAesthetic #TamTrang",
            "Một nhát kiếm vung lên, đoạn tuyệt tạp niệm.\nThân kiếm như gương soi tỏ lòng dạ nhân gian. Giữa vạn dặm công nghệ, chỉ có đường kiếm thẳng tắp mới dẫn lối về với chân tâm.\n#KiemDao #ThanhTam #CyberNinja #VoDang #TamTrang"
        ]
    },
    {
        "id": 4,
        "theme": "kiem_samurai",
        "theme_title": "Kiếm Samurai & Lời Thề Danh Dự",
        "prompt_main": "Masterpiece, cinematic 16:9 widescreen visual, futuristic cyber samurai warrior in mechanical kabuto helmet slowly unsheathing a razor-sharp Katana emitting vibrant crimson energy glow, gleaming red plasma edge cutting through the dark, floating holographic red sakura petals, dark neo-Tokyo city skyline in background, dramatic lighting, 8k digital art",
        "prompt_extra": "Masterpiece, cinematic 16:9 widescreen split-second macro action: glowing crimson Katana razor blade slicing through a glowing digital red sakura petal in mid-air, particle trails of red neon sparks, dark rain droplets suspended in slow motion, reflections of neo-Tokyo neon signs along the polished steel blade, 8k digital art",
        "captions": [
            "Lưỡi Katana tuốt vỏ, ánh đỏ lóe lên như giọt máu giữa tàn tro công nghệ.\nSống như một cánh hoa anh đào số: rực rỡ trong khoảnh khắc, trọn vẹn cho nhát kiếm hiện tại.\n#Katana #Samurai #CyberRonin #DanhDu #RedTheme",
            "Thanh Katana cong vút như trăng khuyết nhuộm đỏ lửa.\nNgười kiếm khách không cần vinh hoa, chỉ cần một lời hứa trọn đời khắc trên chuôi kiếm rực đỏ trong đêm neon.\n#SamuraiSoul #Katana #CyberSamurai #RedTheme #TamTrang",
            "Mỗi vết chém là một câu chuyện, mỗi lần tra kiếm là một lần buông bỏ sinh tử.\nLưỡi Katana đỏ rực thiêu đốt mọi hoài nghi, bước tiếp trong ánh bình minh rực đỏ.\n#KatanaRed #Bushido #CyberRonin #TamTrang #Samurai"
        ]
    },
    {
        "id": 5,
        "theme": "bat_quai",
        "theme_title": "Bát Quái & Luân Hồi Công Nghệ",
        "prompt_main": "Masterpiece, cinematic 16:9 widescreen dark sci-fi art, cyber ninja martial artist brandishing dual glowing crimson energy Jian swords crossed in ready combat stance, standing at the center of an immense glowing red holographic Bagua Eight Trigrams floor diagram, rotating Taiji Yin-Yang matrix of crimson and black digital glyphs, mystical, ethereal, profound atmosphere, 8k",
        "prompt_extra": "Masterpiece, cinematic 16:9 widescreen composition, legendary cyber Wudang Jian straight sword hovering horizontally through the center of a gigantic glowing crimson holographic Taiji Yin-Yang and Bagua Eight Trigrams matrix, razor-sharp crimson plasma blade radiating sacred digital Qi, flowing red circuit runes etched along the steel, dark cosmic void background, mystical 8k art",
        "captions": [
            "Càn, Khảm, Cấn, Chấn, Tốn, Ly, Khôn, Đoài.\nĐồ hình Bát Quái xoay vần dưới chân, hào âm dương hòa trong biển dữ liệu đỏ thẫm. Hiểu được lẽ biến dịch chính là nhìn thấu cõi hư vô.\n#BatQuai #ThaiCuc #AmDuong #TrietLy #CyberDao",
            "Âm cực sinh Dương, Dương cực sinh Âm. Trong ánh đỏ rực có mầm mống bóng tối, trong bóng tối lại ẩn chứa bình minh.\nTâm an tịnh thì đứng giữa tâm bão Bát Quái vẫn vững như bàn thạch.\n#BatQuai #AmDuong #DaoGiao #CyberNinja #TrietLy",
            "Trà ngấm vị đắng trước ngọt sau, nhận ra vạn vật biến ảo vô thường.\nKhi quẻ dịch hóa thành mã nhị phân đỏ thẫm, nhận ra: thế giới là mộng số, chỉ có đạo tâm trường tồn.\n#BatQuai #TrietLy #ThaiCuc #DaoTam #CyberpunkMystic"
        ]
    },
    {
        "id": 6,
        "theme": "ninja",
        "theme_title": "Cyber Ninja & Nhẫn Thuật Ma Trận",
        "prompt_main": "Masterpiece, cinematic 16:9 widescreen dark art, elite cyber shinobi ninja perched on high-tech skyscraper in heavy rain, wielding a razor-sharp crimson plasma Ninjato sword in right hand, blade blazing with red neon energy, holding glowing energy shuriken in left hand, flowing red holographic tactical scarf in the wind, lightning illuminating dark neo-Tokyo skyline, hyper-detailed, 8k resolution",
        "prompt_extra": "Masterpiece, cinematic 16:9 widescreen high-speed action shot: a razor-sharp cyber Ninjato sword blade deflecting a spinning glowing crimson energy shuriken in mid-air with explosive red plasma sparks, reflection of neon city lights on the polished obsidian steel blade, rain droplets suspended in slow motion, razor-sharp focus, 8k",
        "captions": [
            "Bóng đêm là nơi nhẫn giả sinh ra, ánh sáng đỏ là nơi nhẫn đạo ngự trị.\nẨn mình giữa ma trận số, ra đòn trong chớp mắt. Kiếm khách có thể lưu danh thiên hạ, nhưng Ninja chỉ cần một lần xuất thủ định đoạt cõi hư vô.\n#CyberNinja #Shinobi #NhanThuat #ShadowWarrior #RedTheme",
            "Bước đi không để lại dấu vết, ra chiêu không để lại tiếng phong thanh.\nGiữa thành phố ngập tràn camera và cảm biến, chỉ có bản lĩnh của một Cyber Ninja mới giữ được sự tự do tuyệt đối.\n#CyberShinobi #DocHanh #NinjaRed #TamTrang #Cyberpunk",
            "Nhẫn giả dĩ nhẫn vi tiên — nhẫn nhịn để tích lũy sức mạnh, một khi bộc phát tựa sấm sét xé toạc màn đêm.\nMỗi phi tiêu năng lượng đỏ phóng ra là một lần chấm dứt những trói buộc của thế giới ảo.\n#CyberNinja #NhanGia #VoSiDao #TamTrang #RedNeon"
        ]
    }
]

def generate_image_free_multimodel(prompt: str, output_path: Path, width: int = DEFAULT_WIDTH, height: int = DEFAULT_HEIGHT, max_attempts: int = 3) -> bool:
    """
    Tạo ảnh AI miễn phí 100% qua Pollinations FLUX với chuẩn 16:9 Widescreen (1366x768 / 1920x1080):
    - Tỷ lệ 16:9 hoàn hảo cho màn hình laptop ASUS GL552VX (1366x768) và laptop Full HD 1920x1080.
    - Tự động nhận diện thời gian chờ Rate Limit (45s/ảnh) từ thông báo lỗi.
    - Tự động chuyển model dự phòng (flux -> flux-realism -> flux-3d -> flux-anime -> default).
    - Mọi ảnh đều được Real-ESRGAN Vulkan tự động upscale 4X lên chuẩn True 4K (4096x2300).
    """
    encoded_prompt = urllib.parse.quote(prompt)

    for attempt in range(1, max_attempts + 1):
        for model_name in FREE_IMAGE_MODELS:
            model_label = model_name if model_name else "default"
            seed = random.randint(1000, 99999999)
            if model_name:
                url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width={width}&height={height}&nologo=true&seed={seed}&model={model_name}"
            else:
                url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width={width}&height={height}&nologo=true&seed={seed}"

            req = urllib.request.Request(
                url,
                headers={
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
                }
            )

            try:
                with urllib.request.urlopen(req, timeout=50) as response:
                    if response.status == 200:
                        content = response.read()
                        if len(content) > 10000:
                            with open(output_path, "wb") as f:
                                f.write(content)
                            print(f"        [✓] Tạo ảnh thành công bằng model [{model_label}] ({len(content) // 1024} KB)")
                            return True
            except urllib.error.HTTPError as e:
                body = e.read().decode("utf-8", errors="ignore")
                
                # Bắt hạn mức IP miễn phí: 1 ảnh mỗi 45 giây
                if e.code == 402 or "FREE_LIMIT" in body:
                    wait_sec = 45
                    match = re.search(r"Retry after (\d+)s", body)
                    if match:
                        wait_sec = int(match.group(1)) + 2
                    print(f"        [*] Đạt hạn mức IP miễn phí (1 ảnh/45s). Đang tự động nghỉ {wait_sec}s rồi tiếp tục...")
                    time.sleep(wait_sec)
                    # Sau khi đợi đủ thời gian thì thử lại với model này
                    continue
                elif e.code == 503:
                    print(f"        [-] Máy chủ bận (503). Đợi 10s trước khi thử model tiếp theo...")
                    time.sleep(10)
                else:
                    print(f"        [-] Model [{model_label}] lỗi HTTP {e.code}. Thử model khác...")
            except Exception as e:
                print(f"        [-] Model [{model_label}] kết nối gián đoạn: {e}")
                time.sleep(3)

        print(f"    [!] Hoàn thành lượt thử {attempt}/{max_attempts}, chuẩn bị thử lại...")
        time.sleep(10)

    return False

def generate_daily_batch(force_regenerate: bool = True):
    """
    Tạo 5 bài đăng trong ngày, mỗi bài gồm 2 ảnh (Ảnh cảnh chính + Ảnh suy tưởng) và status.
    force_regenerate: Nếu True, luôn sinh ảnh mới cho ngày hôm nay để nội dung phong phú và mới mẻ.
    """
    today_str = datetime.now().strftime("%Y-%m-%d")
    print(f"\n=====================================================================")
    print(f"   [START] BẮT ĐẦU TẠO 5 BỘ ẢNH CYBER NINJA MỚI CHO NGÀY {today_str}   ")
    print(f"=====================================================================")
    
    daily_posts = []
    
    for item in THEMES_CONFIG:
        theme_id = item["id"]
        theme_name = item["theme"]
        theme_title = item["theme_title"]
        
        # 1. Gọi hệ thống Semantic Co-Director để tạo kịch bản đồng bộ 100% giữa Thơ và Chi tiết hình ảnh
        sync_summary = "Đồng bộ chi tiết trực quan"
        try:
            from semantic_sync_engine import get_synchronized_scene
            from caption_engine import load_caption_history, record_caption_to_history
            
            history_data = load_caption_history()
            past_captions = history_data.get("past_captions", [])
            
            sync_scene = get_synchronized_scene(theme_id, theme_name, theme_title, past_captions)
            caption = sync_scene["caption"]
            prompt_main = sync_scene["prompt_main"]
            prompt_extra = sync_scene["prompt_extra"]
            sync_summary = sync_scene.get("sync_summary", "")
            
            # Lưu caption vào lịch sử
            record_caption_to_history(caption, theme_title, theme_id)
        except Exception as e:
            print(f"    [!] Fallback sang cấu hình tĩnh do: {e}")
            prompt_main = item["prompt_main"]
            prompt_extra = item["prompt_extra"]
            try:
                from caption_engine import get_unique_caption
                caption = get_unique_caption(theme_id, theme_name, theme_title)
            except Exception:
                caption = random.choice(item["captions"])
        
        # Đường dẫn file ảnh 1 (Cảnh chính)
        filename_main = f"cyber_ninja_{theme_id:02d}.jpg"
        dest_main = IMAGES_DIR / filename_main
        archive_main = OUTPUT_DIR / f"{theme_name}_{filename_main}"
        
        # Đường dẫn file ảnh 2 (Ảnh suy tưởng tưởng tượng thêm)
        filename_extra = f"cyber_ninja_{theme_id:02d}_extra.jpg"
        dest_extra = IMAGES_DIR / filename_extra
        archive_extra = OUTPUT_DIR / f"{theme_name}_{filename_extra}"
        
        print(f"\n[+] Đang xử lý #{theme_id}: {theme_title}...")
        
        # 1. Sinh ảnh cảnh chính
        need_main = force_regenerate or not archive_main.exists()
        if need_main:
            print(f"    [1/2] Đang tạo ảnh cảnh chính mới: {filename_main}...")
            ok_main = generate_image_free_multimodel(prompt_main, archive_main)
            if ok_main:
                # Tự động AI Super-Resolution nâng lên chuẩn 4K sắc nét bằng Real-ESRGAN
                try:
                    from upscaler_engine import upscale_image_4k
                    upscale_image_4k(archive_main, scale=4)
                except Exception as e:
                    print(f"    [!] Bỏ qua upscale 4K: {e}")

                with open(archive_main, "rb") as s, open(dest_main, "wb") as d:
                    d.write(s.read())
                print(f"    -> Đã lưu ảnh chính mới: {filename_main}")
                
                # Tự hoàn thiện & Tiến hóa nghệ thuật qua Feedback Loop
                try:
                    from self_improving_engine import critique_and_learn_from_image
                    eval_res = critique_and_learn_from_image(dest_main, theme_name, prompt_main)
                    print(f"    [🧠 TỰ TIẾN HÓA] Đã học hỏi từ ảnh (Cấp độ: {eval_res['evolution_level']} | Điểm: {eval_res['score']}/10)")
                except Exception as e_learn:
                    pass
            elif dest_main.exists():
                print(f"    [!] Giữ lại ảnh cảnh chính hiện có làm fallback: {filename_main}")
        else:
            print(f"    [1/2] Ảnh cảnh chính ngày hôm nay đã có sẵn: {archive_main.name}")
        
        # Giãn cách 45 giây theo quy định IP miễn phí để ảnh thứ 2 luôn thành công ngay lập tức
        print("    [*] Đợi 45s để nạp hạn mức tạo ảnh suy tưởng tiếp theo...")
        time.sleep(45)

        # 2. Sinh ảnh suy tưởng tưởng tượng thêm
        need_extra = force_regenerate or not archive_extra.exists()
        if need_extra:
            print(f"    [2/2] Đang tưởng tượng thêm ảnh suy tưởng mới: {filename_extra}...")
            ok_extra = generate_image_free_multimodel(prompt_extra, archive_extra)
            if ok_extra:
                # Tự động AI Super-Resolution nâng lên chuẩn 4K sắc nét bằng Real-ESRGAN
                try:
                    from upscaler_engine import upscale_image_4k
                    upscale_image_4k(archive_extra, scale=4)
                except Exception as e:
                    print(f"    [!] Bỏ qua upscale 4K: {e}")

                with open(archive_extra, "rb") as s, open(dest_extra, "wb") as d:
                    d.write(s.read())
                print(f"    -> Đã lưu ảnh suy tưởng mới: {filename_extra}")
                
                # Tự hoàn thiện & Tiến hóa nghệ thuật qua Feedback Loop
                try:
                    from self_improving_engine import critique_and_learn_from_image
                    eval_res = critique_and_learn_from_image(dest_extra, theme_name, prompt_extra)
                    print(f"    [🧠 TỰ TIẾN HÓA] Đã học hỏi từ ảnh phụ (Cấp độ: {eval_res['evolution_level']} | Điểm: {eval_res['score']}/10)")
                except Exception as e_learn:
                    pass
            elif dest_extra.exists():
                print(f"    [!] Giữ lại ảnh suy tưởng hiện có làm fallback: {filename_extra}")
        else:
            print(f"    [2/2] Ảnh suy tưởng ngày hôm nay đã có sẵn: {archive_extra.name}")
        
        # Gom danh sách đường dẫn ảnh cho bài đăng này
        image_paths = []
        if dest_main.exists():
            image_paths.append(str(dest_main.resolve()))
        if dest_extra.exists():
            image_paths.append(str(dest_extra.resolve()))
            
        archive_paths = []
        if archive_main.exists():
            archive_paths.append(str(archive_main.resolve()))
        if archive_extra.exists():
            archive_paths.append(str(archive_extra.resolve()))

        # 3. Tự động tạo ảnh động Animation (Looping Cinemagraph GIF) cho bài đăng
        anim_filename = f"cyber_ninja_{theme_id:02d}_animated.gif"
        dest_anim = IMAGES_DIR / anim_filename
        archive_anim = OUTPUT_DIR / f"{theme_name}_{anim_filename}"
        if dest_main.exists() and (force_regenerate or not dest_anim.exists()):
            try:
                from animation_engine import create_cyber_animation
                print(f"    [3/3] Đang tạo ảnh động Animation (Looping GIF): {anim_filename}...")
                create_cyber_animation(dest_main, dest_anim)
                if dest_anim.exists():
                    import shutil
                    shutil.copy2(dest_anim, archive_anim)
            except Exception as e_anim:
                print(f"    [!] Bỏ qua tạo animation: {e_anim}")
        
        daily_posts.append({
            "id": theme_id,
            "theme": theme_name,
            "theme_title": theme_title,
            "image_path": str(dest_main.resolve()),
            "image_paths": image_paths,
            "animation_path": str(dest_anim.resolve()) if dest_anim.exists() else None,
            "archive_paths": archive_paths,
            "caption": caption,
            "prompt_main": prompt_main,
            "prompt_extra": prompt_extra,
            "sync_summary": sync_summary,
            "created_at": datetime.now().isoformat()
        })
        
        # Giãn cách 45s trước chủ đề tiếp theo
        print("    [*] Đợi 45s để nạp hạn mức cho chủ đề tiếp theo...")
        time.sleep(45)

    # Lưu cấu trúc chuẩn hóa vào daily_posts.json
    json_path = BASE_DIR / "daily_posts.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(daily_posts, f, ensure_ascii=False, indent=2)
    print(f"\n[OK] Đã cập nhật toàn bộ bài đăng chuẩn hóa vào: {json_path}")
    return daily_posts

if __name__ == "__main__":
    generate_daily_batch(force_regenerate=True)
