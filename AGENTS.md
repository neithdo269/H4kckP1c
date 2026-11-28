# AGENTS.md — Mission & Architecture Context for AI Agents

Welcome to `2. H4kckP1c`. This file provides instant context and instructions for AI agents operating in this workspace.

## 🚀 Quick Overview
- **Repository**: Autonomous Cyber Ninja & Samurai AI Content Engine for X.com (@NeithOd_7).
- **Core Character**: High-tech **Cyber Ninja / Cyber Shinobi** in obsidian armor with glowing crimson red neon accents.
- **Core Themes to Always Remember**:
  1. **Trà (Tea)**: Zen serenity amid cyber chaos, crimson steam, Wudang straight sword.
  2. **Cà phê (Coffee)**: Bitter black coffee, neon rain, solitude and razor-sharp focus.
  3. **Kiếm Võ Đang (Wudang Sword)**: Flowing Taoist energy, crimson plasma Jian, inner stillness.
  4. **Kiếm Samurai Katana**: Razor-sharp crimson Katana, holographic sakura petals, Bushido honor.
  5. **Bát Quái (Bagua & Taiji)**: Crimson holographic Eight Trigrams floor matrix, yin-yang balance.
  6. **Ninja (Cyber Shinobi)**: Shadow stealth, crimson energy shurikens, digital ninjutsu matrix.

## 🤖 Image Generation Engine & Eternal Rotation
- **Core Directive 1**: **LUÔN LUÔN VẼ ẢNH MỚI MỖI NGÀY VÀ XOAY VÒNG LIÊN TỤC**.
- **Core Directive 2 (QUY TẮC BẮT BUỘC)**: **100% MỖI ẢNH ĐỀU PHẢI CÓ MỘT THANH KIẾM** (Katana, Kiếm Võ Đang Jian thẳng, Ninjato, Kiếm plasma năng lượng đỏ thẫm). Tuyệt đối không sinh ảnh chỉ có tách trà, ly cà phê hay đồ hình Bát Quái trơ trọi mà thiếu kiếm.
- **Engine**: Free multi-model Pollinations API with zero authentication requirements.
- **Model Waterfall**: `flux` (Primary) -> `flux-realism` -> `flux-3d` -> `flux-anime` -> `default`.
- **Rate Limit Pacing**: 45-second spacing per image to strictly comply with free IP tier.
- **Resolution & Aspect Ratio**: Chuẩn **16:9 Widescreen** (`1366x768` tối ưu cho laptop ASUS GL552VX, và các laptop `1920x1080` Full HD), không watermark (`nologo=true`).
- **Clean Directory Architecture (Quy hoạch thư mục gọn gàng)**:
  - Ảnh hoạt động hiện tại & ảnh động: `images/` (`cyber_ninja_XX.jpg`, `cyber_ninja_XX_animated.gif`).
  - Hình nền phụ & tài nguyên tĩnh: `images/assets/`.
  - Ảnh gỡ lỗi & kiểm thử: `test_output/`.
  - Kho lưu trữ lịch sử theo ngày: `daily_archive/YYYY_MM_DD/`.
  - Tuyệt đối không lưu file ảnh lẻ trực tiếp ở thư mục gốc `d:\2. H4kckP1c`.
- **Daily Fresh Batch**: Bắt buộc tạo mới 100% ảnh cho ngày hôm nay qua AI Pollinations; tuyệt đối không tái sử dụng ảnh tĩnh của ngày cũ.
- **Continuous Rotation**: Khi đăng hết chu kỳ 5-6 chủ đề (hoặc sang ngày mới), hệ thống tự động sinh đợt ảnh mới toanh và xoay vòng lại từ Bài #1.
- **Stale Batch Auto-Heal**: Nếu `daily_posts.json` chứa ảnh từ ngày cũ, scheduler tự động nhận diện và gọi `generate_daily_batch(force_regenerate=True)` trước khi đăng.

## 💎 4K AI Super-Resolution Engine (upscaler_engine.py)
- **Engine**: `Real-ESRGAN NCNN Vulkan` (`xinntao/Real-ESRGAN`) chạy trực tiếp trên GPU rời NVIDIA GeForce GTX 950M.
- **Model**: `realesrgan-x4plus-anime` chuyên biệt cho viền kiếm, giáp obsidian, và hiệu ứng ánh sáng neon đỏ.
- **Scale 4X (Chuẩn 4K 16:9 Widescreen)**: Tự động khử vỡ hạt JPEG, phóng to từ 1024x575 (1366x768 base) lên **4096x2300 (True 4K 16:9)** chuẩn nét căng (Quality 95).
- **Trải nghiệm Wallpaper hoàn hảo**: Vừa khít 100% màn hình Laptop ASUS GL552VX (1366x768) và laptop Full HD 1920x1080 với chế độ Fill: Không bị cắt cụt đầu/chân, không mất thanh kiếm, không bị méo ảnh, không có viền đen.
- **Auto-Pipeline**: Tích hợp trực tiếp vào `daily_cyber_generator.py` — cứ tải xong ảnh là tự động upscale 4K ngay lập tức.

## 🎬 Cyber Cinemagraph & Animation Engine (animation_engine.py)
- **Engine**: Local Cyber Cinemagraph Engine (Pillow + NumPy + ImageIO) chạy 100% ngoại tuyến, xử lý ~8s/animation.
- **Hiệu ứng động**:
  1. **Crimson Sword Plasma Pulse**: Nhịp thở kiếm quang đỏ tuần hoàn dao động theo hàm `sin(t)`.
  2. **Cyber Neon Rain**: Các vệt mưa laser chéo đỏ nhạt rơi lấp lánh trong đêm ma trận.
  3. **Drifting Sakura & Embers**: Đốm sáng tro tàn và cánh hoa anh đào số lơ lửng, nhấp nháy chuyển động.
  4. **Ken Burns 2.5D Parallax Zoom**: Chuyển động thu phóng chiều sâu điện ảnh êm ái.
- **Định dạng**: Looping GIF (<15MB, chuẩn Twitter/X tự động phát lặp vô tận trên feed) và MP4.
- **Tần suất đăng**: Canh giờ tự động **khoảng mỗi 1h25 (85 phút = 1.42 giờ)** đăng 1 bài (xoay tua ngẫu nhiên giữa Ảnh động GIF và Bộ ảnh tĩnh 4K).

## 🎯 Semantic Co-Director & Visual Stability Engine (semantic_sync_engine.py)
- **100% Semantic Synchronization**: Loại bỏ hoàn toàn độ lệch giữa thơ và ảnh. Gọi Gemini tạo kịch bản JSON đồng thời gồm bài thơ tiếng Việt và prompt tiếng Anh cho Flux: Mọi chi tiết trong thơ (chén gốm thô, gươm tựa góc bàn mộc, vách kính mưa neon) đều được ánh xạ trực tiếp thành từ khóa trong prompt.
- **Character Identity Anchor**: Cố định ngoại hình kiếm khách (`matte obsidian carbon-fiber nanotech armor, crimson red circuit seams, half-face visor HUD, flowing crimson scarf`).
- **Weapon Stability**: Định hình chuẩn xác lưỡi kiếm (Wudang Jian thẳng, Katana cong, Ninjato thẳng) và giải phẫu bàn tay (`anatomically correct hands, perfect sword geometry`), triệt tiêu méo mó hoặc đa kiếm.
- **Top Ecosystem Repos**:
  - `HVision-NKU/StoryDiffusion`: Consistent Self-Attention cho nhân vật xuyên suốt nhiều khung cảnh.
  - `lllyasviel/Fooocus`: Mở rộng prompt, CPDS & FaceSwap chống biến dạng cơ thể.
  - `tencent-ailab/IP-Adapter`: Giữ nguyên chất liệu giáp & kiếm qua image prompt.
  - `adieyal/sd-dynamic-prompts`: Đồng bộ biến số giữa câu chữ thơ và prompt Diffusion.
  - `Mikubill/sd-webui-controlnet`: Khóa góc đặt kiếm và tư thế võ thuật chuẩn xác.

## ✍️ Zero-Duplicate Caption Engine (caption_engine.py)
- **Tầng 1 (Gemini AI)**: Tự động dùng `GEMINI_API_KEY` (từ `.env`) sinh thơ/status độc bản mỗi ngày theo tâm trạng thực tế qua `gemini-3.5-flash-lite`.
- **Tầng 2 (Lịch sử chống lặp & RapidFuzz)**: Lưu toàn bộ lịch sử vào `caption_history.json`, kiểm tra độ tương đồng bằng `rapidfuzz` (threshold 58%) trước khi chốt bài đăng.
- **Tầng 3 (Fallback Ngoại tuyến)**: Khi mất mạng hoặc API bận, chuyển sang Ma trận hoán vị Đạo Gia (10 trạng thái tâm cảnh × 10 kiếm chiêu × 10 triết lý hư vô = >1.000 biến thể độc bản/chủ đề).

## 🧠 Self-Improving Artistic Engine (self_improving_engine.py)
- **Càng Vẽ Nhiều Càng Đẹp (RLAIF Loop)**: Động cơ tự học hỏi và tiến hóa prompt. Mỗi ảnh sau khi sinh đều được chấm điểm (Aesthetic & Weapon Score 1-10) và lưu vào `artistic_memory.json`.
- **Winning Traits & Flaw Registry**: Tự động tích lũy các cụm token tạo hiệu ứng ánh sáng đỏ và bàn tay cầm kiếm chuẩn xác nhất để tiêm vào các đợt vẽ tiếp theo, đồng thời đào thải các token gây dị tật.
- **Top Research Repos**: `THUDM/ImageReward`, `google-research/promptbreeder`, `LAION-AI/aesthetic-predictor`, `m-bain/dpo-diffusion`, `stanfordnlp/dspy`.

## 🛠️ Key CLI Commands
- Refresh Opera GX Login: `python x_poster.py --login`
- Check Artistic Evolution Status: `python self_improving_engine.py`
- Test Semantic Sync (Co-Director): `python semantic_sync_engine.py`
- Test Image Generation: `python daily_cyber_generator.py`
- Test Manual Posting (Single Post): `python x_poster.py --post-id 1`
- Test Wallpaper Switch: `python x_poster.py --set-wallpaper-id 1`
- Run 2.5-hour Scheduler in Background: `wscript start_silent.vbs`
- Sync Wallpaper on Samsung Tab A9: `python sync_tab_wallpaper.py`
- Manual Google Drive Upload: `python gdrive_uploader.py`

## 🛡️ Twitter UI Resilience Suite
- Adaptive Selector Chain: Multi-layer fallbacks for editor, file input, and post button.
- URL Fallback: Auto-redirects `/compose/post` -> `/home` inline composer.
- Session Expiry Detection: Instant exit + Windows Toast Notification upon reaching `/login`.
- Shortcut-First: Prioritizes `Ctrl + Enter` keyboard shortcut.
- Retry Limiter: Max 3 retries, then auto-advances to maintain 24/7 background operation.
- New Day Auto-Transition: Automatically generates a fresh 5-6 image batch on 00:00 every day without getting stuck on previous day.
- Opera Splash Suppression: Uses `--disable-features=OperaGxSplash,OperaGxIntro` to prevent popups.
- Dual Sync: Local HTTP server on `192.168.0.86:8080` syncs wallpaper silently to Samsung Tab A9.

## 🔒 Security Conventions
- Do NOT expose or commit credentials (`.env`, `x_session.json`).
- Ensure all subprocess calls in `start_silent.vbs` and `x_poster.py` remain headless.
