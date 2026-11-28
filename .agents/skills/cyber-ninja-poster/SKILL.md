---
name: cyber-ninja-poster
description: >-
  Autonomous Cyber Ninja & Samurai AI image generation, resilient X.com (Twitter) posting,
  dual-device wallpaper synchronization (Laptop + Samsung Galaxy Tab A9), and Twitter UI
  change resilience for 2. H4kckP1c (@NeithOd_7). Use whenever managing, maintaining,
  debugging, or extending the autonomous posting bot, image pipeline, or cross-device sync.
---

# Cyber Ninja & Samurai Autonomous Content Engine (@NeithOd_7)

Chuyên mục hướng dẫn vận hành, kiến trúc và các cơ chế phòng thủ thích ứng cho hệ thống đăng bài tự động **Cyber Ninja & Samurai** (`2. H4kckP1c`) trên tài khoản **X.com (@NeithOd_7)**.

---

## 1. Hệ Thống 6 Chủ Đề Cốt Lõi (Core Themes)

Tất cả hình ảnh và bài thơ caption tiếng Việt đều xoay quanh kiếm khách Cyber Shinobi mặc giáp Obsidian đen tuyền với viền Neon đỏ thẫm (Crimson Red):

| ID | Chủ Đề | Nội Dung Trực Quan & Triết Lý |
|:---|:---|:---|
| **#1** | **Trà Đạo (Tea & Zen)** | Thưởng tuần trà ấm giữa đêm mưa neon đỏ rực, kiếm Võ Đang dĩ tĩnh chế động. |
| **#2** | **Cà Phê Đắng (Coffee & Solitude)** | Tách cà phê đen không đường, kiếm khách cô độc đứng trong hẻm mưa neon. |
| **#3** | **Kiếm Võ Đang (Wudang Energy Jian)** | Khí công Đạo gia, thanh kiếm plasma đỏ thẫm, lấy nhu thắng cương giữa ma trận số. |
| **#4** | **Kiếm Samurai Katana (Bushido Honor)** | Katana cong vút rực lửa, cánh hoa sakura holographic đỏ rơi giữa phố cyber. |
| **#5** | **Bát Quái & Thái Cực (Bagua Matrix)** | Đồ hình Bát Quái ma trận ánh sáng đỏ dưới sàn, cân bằng âm dương trong kỷ nguyên AI. |
| **#6** | **Cyber Ninja (Shinobi Shadow)** | Nhẫn giả lướt bóng đêm, phi tiêu năng lượng crimson, digital ninjutsu. |

---

## 2. Động Cơ Sinh Ảnh & Status Thơ Độc Bản (Image & Zero-Duplicate Caption Engine)

- **Nguyên tắc cốt lõi**:
  - **LUÔN LUÔN VẼ ẢNH MỚI MỖI NGÀY VÀ XOAY VÒNG LIÊN TỤC**: Bắt buộc mỗi ngày hệ thống phải gọi AI Pollinations FLUX để vẽ mới hoàn toàn 100% tất cả các ảnh (`force_regenerate=True`). Tuyệt đối không tái sử dụng ảnh tĩnh cũ từ ngày trước.
  - **QUY TẮC BẮT BUỘC: 100% MỖI ẢNH ĐỀU PHẢI CÓ MỘT THANH KIẾM**: Dù là ảnh cảnh chính hay ảnh suy tưởng (Trà Đạo, Cà Phê Đắng, Bát Quái, Shinobi), **bắt buộc phải xuất hiện một thanh kiếm** (Katana, Kiếm Võ Đang Jian thẳng, Ninjato, hoặc kiếm plasma năng lượng đỏ thẫm). Tuyệt đối không sinh ảnh trơ trọi chỉ có cốc chén hay máy móc mà không có kiếm.
  - **TỶ LỆ 16:9 WIDESCREEN CHUẨN MÀN HÌNH LAPTOP**: Thiết lập kích thước tạo ảnh gốc `width=1366&height=768` (tối ưu tuyệt đối cho laptop ASUS ROG GL552VX 1366×768 và các laptop Full HD 1920×1080, 2K, 4K). Khi đặt hình nền Windows (Fill): Tràn viền 100%, không mất đầu/chân, không mất kiếm, không viền đen.
  - **Xoay vòng vô tận (Infinite Rotation)**: Đăng tuần tự các chủ đề (Trà ➔ Cà phê ➔ Kiếm Võ Đang ➔ Katana ➔ Bát Quái ➔ Shinobi). Khi kết thúc đợt (hoặc sang ngày mới), hệ thống tự động sinh đợt ảnh và thơ mới toanh rồi xoay vòng tiếp tục 24/7.
  - **Tự động nhận diện ảnh cũ (Stale Image Auto-Heal)**: Nếu phát hiện ảnh trong `daily_posts.json` có ngày tạo cũ hơn ngày hiện tại, scheduler tự động kích hoạt `generate_daily_batch(force_regenerate=True)` ngay lập tức trước khi đăng bài.

- **Sinh ảnh AI**: `daily_cyber_generator.py`
  - Cơ chế Waterfall: `flux` (chính) ➔ `flux-realism` ➔ `flux-3d` ➔ `flux-anime` ➔ `default`.
  - IP Pacing: Giãn cách tối thiểu 45 giây/ảnh để tuân thủ hạn mức IP miễn phí (tránh HTTP 402 `FREE_LIMIT`).
  - Batch 1 ngày: Tự động sinh 5-6 bài (mỗi bài gồm 2 ảnh: Cảnh chính + Ảnh góc nhìn suy tưởng, cả 2 đều có kiếm).
  - Quy hoạch thư mục gọn gàng (Clean Directory Architecture):
    * Ảnh hoạt động hiện tại & animation GIF: `images/` (`cyber_ninja_XX.jpg`, `cyber_ninja_XX_animated.gif`).
    * Tài nguyên tĩnh & hình nền phụ: `images/assets/`.
    * Ảnh gỡ lỗi và kiểm thử: `test_output/`.
    * Lưu trữ lịch sử theo ngày: `daily_archive/YYYY_MM_DD/` và tự động backup lên Google Drive thư mục **`c1DKck4h`**.
    * Thư mục gốc `d:\2. H4kckP1c` luôn giữ sạch sẽ tuyệt đối, không có file ảnh lẻ.

- **Động Cơ Tự Hoàn Thiện & Tiến Hóa Nghệ Thuật (`self_improving_engine.py`)**:
  - **Triết lý "Càng tạo ảnh nhiều - Càng vẽ đẹp & chuẩn xác hơn"**: Hệ thống không sinh ảnh mù quáng mà có **Bộ Nhớ Nghệ Thuật Tích Lũy (`artistic_memory.json`)**. Cứ sau mỗi tác phẩm được tạo ra, một Giám khảo Thị Giác (Art Critic) sẽ tự động chấm điểm (độ sắc nét của kiếm, giải phẫu bàn tay, độ tương phản ánh sáng neon đỏ) và ghi nhận điểm số.
  - **Cơ chế Tích lũy Bộ Gen Từ Khóa (Winning Traits & Flaw Registry)**: Các cụm từ mô tả đem lại bức ảnh điểm cao (như `volumetric crimson ray-traced lighting`, `anatomically correct gauntlet fingers`, `impeccably straight Wudang Jian`) được gắn nhãn là "Gen Ưu Tú" và tự động tiêm vào các thế hệ ảnh kế tiếp; ngược lại các từ khóa gây lỗi bàn tay hay méo kiếm sẽ bị đào thải.
  - **Cấp độ Tiến hóa (Artistic Evolution Level)**: Tăng cấp dần theo số lượng tác phẩm đã qua đào tạo (`LVL 1` ➔ `LVL 2` ➔ `LVL 10`...), giúp chất lượng tranh ở bài thứ 100 luôn vượt trội, chi tiết và mượt mà hơn hẳn bài đầu tiên.

- **Kho Repo & Nghiên Cứu Đỉnh Cao Về Tự Hoàn Thiện Prompt Ảnh (Self-Improving AI Art)**:
  - **[THUDM/ImageReward (zai-org/ImageReward)](https://github.com/THUDM/ImageReward)**: Mô hình phần thưởng (Reward Model) đầu tiên dựa trên sở thích con người cho Text-to-Image, đóng vai trò giám khảo khách quan chấm điểm bức ảnh đạt chuẩn thẩm mỹ và khớp chữ hay không.
  - **[google-research/promptbreeder](https://github.com/google-research/promptbreeder)**: Động cơ tiến hóa prompt của Google DeepMind sử dụng thuật toán di truyền (Genetic Algorithm) để tự động đột biến và lai tạo các thế hệ prompt ngày càng hoàn thiện.
  - **[LAION-AI/aesthetic-predictor](https://github.com/LAION-AI/aesthetic-predictor)**: Mô hình mạng nơ-ron CLIP chấm điểm thẩm mỹ (Aesthetic Score 1-10) dự đoán trực tiếp mức độ hấp dẫn của bức tranh.
  - **[m-bain/dpo-diffusion (Diffusion-DPO)](https://github.com/m-bain/dpo-diffusion)**: Công nghệ Direct Preference Optimization huấn luyện mô hình khuếch tán nghiêng về các bức ảnh đẹp hơn dựa trên dữ liệu đánh giá lịch sử.
  - **[stanfordnlp/dspy](https://github.com/stanfordnlp/dspy)**: Khung lập trình tối ưu hóa prompt tự động qua các teleprompter dựa trên phản hồi của hệ thống đánh giá.

- **Động cơ Đồng Bộ Chi Tiết Ngữ Nghĩa & Ổn Định Trực Quan (`semantic_sync_engine.py`)**:
  - **Đạo diễn Thị Giác Song Ngữ (Gemini Co-Director)**: Thay vì sinh caption và prompt ảnh rời rạc, hệ thống gọi Gemini tạo **Scene Manifest đồng bộ 100%**: Mọi chi tiết trong bài thơ (chén gốm thô, mưa gõ vách kính, thanh gươm tựa góc bàn mộc, tuyết phủ vai áo) đều được dịch chính xác thành các token mô tả cụ thể trong prompt sinh ảnh FLUX.
  - **Neo giữ đặc trưng nhân vật (Character Identity Anchor)**: Khóa cứng ngoại hình kiếm khách qua chuỗi token chuẩn: giáp nanotech obsidian đen mờ (`sleek matte obsidian nanotech armor`), rãnh viền neon đỏ thẫm (`crimson red circuit seams`), nửa mặt nạ visor hiển thị HUD đỏ (`half-face cyber visor with crimson HUD`), khăn choàng holographic đỏ tung bay.
  - **Độ ổn định hình học thanh kiếm (Weapon Geometry Stability)**: Định danh chuẩn xác từng loại kiếm (Kiếm thẳng hai lưỡi Võ Đang Jian, Katana cong Samurai, Ninjato thẳng), bổ sung token kiểm soát bàn tay (`anatomically correct hands, perfect sword geometry`) và loại trừ biến dạng (`no duplicate weapons, no crooked blade, no deformed fingers`).
  - **Ma trận ghép đôi ngoại tuyến (Offline Paired Matrix)**: Khi mất mạng hoặc không dùng API, hệ thống kích hoạt kho cặp (Status Tiếng Việt + Prompt FLUX Chi Tiết) được ghép đôi 1:1, đảm bảo dù chạy offline thì chữ và ảnh vẫn ăn khớp tuyệt đối.

- **Kho Repo, Add-on & Codebase Chuyên Dụng Hỗ Trợ Đồng Bộ & Ổn Định Chi Tiết**:
  - **[HVision-NKU/StoryDiffusion](https://github.com/HVision-NKU/StoryDiffusion)**: Công nghệ *Consistent Self-Attention* duy trì nhất quán 100% khuôn mặt, trang phục và đạo cụ của nhân vật xuyên suốt nhiều khung cảnh truyện/storyboard dài tập.
  - **[lllyasviel/Fooocus](https://github.com/lllyasviel/Fooocus)**: Bộ công cụ sinh ảnh Stable Diffusion XL đỉnh cao với động cơ mở rộng prompt tự động (*Fooocus-Prompt-Expansion*), chế độ *Image Prompt (CPDS)* và *FaceSwap* giúp cố định dáng vẻ nhân vật mà không bị biến dạng cơ thể hay lỗi bàn tay.
  - **[tencent-ailab/IP-Adapter](https://github.com/tencent-ailab/IP-Adapter)**: Bộ giải mã hình ảnh tham chiếu (Image Prompt Adapter) giúp "ghim" thiết kế giáp Obsidian và thanh kiếm đỏ thẫm vào mọi prompt mới mà không làm mất chất riêng.
  - **[adieyal/sd-dynamic-prompts](https://github.com/adieyal/sd-dynamic-prompts)**: Động cơ tạo prompt động và template Jinja2, cho phép đồng bộ biến số giữa câu chữ status và chi tiết tạo ảnh trong Diffusion.
  - **[Mikubill/sd-webui-controlnet](https://github.com/Mikubill/sd-webui-controlnet)**: Kiểm soát tư thế cầm kiếm (OpenPose), phối cảnh 3D (Depth) và đường viền lưỡi kiếm (Canny/LineArt) chống cong vênh méo mó.

- **Động cơ sinh status thơ độc bản 100% không trùng lặp (`caption_engine.py`)**:
  - **Tầng 1 (Gemini AI)**: Tự động dùng `GEMINI_API_KEY` (đã có sẵn trong file `.env`) để viết thơ/status độc bản mỗi ngày theo tâm trạng thực tế qua mô hình `gemini-3.5-flash-lite`.
  - **Tầng 2 (Lịch sử chống lặp & RapidFuzz)**: Lưu toàn bộ lịch sử vào `caption_history.json` và kiểm tra độ tương đồng bằng `rapidfuzz` (ngưỡng 58%) trước khi chốt status; nếu trùng lặp tự động yêu cầu AI sinh câu khác.
  - **Tầng 3 (Fallback Ngoại tuyến)**: Nếu mất mạng hoặc API bận, hệ thống chuyển sang **Ma trận hoán vị Đạo Gia** (ghép ngẫu nhiên giữa 10 trạng thái tâm cảnh × 10 kiếm chiêu × 10 triết lý hư vô = hơn 1.000 biến thể không trùng nhau cho mỗi chủ đề).

- **Động cơ nâng cấp ảnh 4K sắc nét (`upscaler_engine.py`)**:
  - **Công nghệ**: Tích hợp mô hình AI Super-Resolution **Real-ESRGAN NCNN Vulkan** (`xinntao/Real-ESRGAN`), tận dụng GPU rời NVIDIA GeForce GTX 950M với tốc độ xử lý ~15-20s/ảnh.
  - **Model**: `realesrgan-x4plus-anime` tối ưu chuyên sâu cho tranh nghệ thuật số, viền kiếm rực sáng, giáp hắc thiết obsidian và các hạt ánh sáng neon đỏ.
  - **Scale 4X Ultra HD (16:9 Widescreen)**: Phóng to 4 lần từ 1024x575 (1366x768 base) lên **4096x2300 (True 4K 16:9)**, khử sạch hoàn toàn hiện tượng vỡ hạt JPEG hay mờ nhòe.
  - **Chất lượng đầu ra**: Lưu ở chuẩn JPEG Quality 95 hoặc PNG, dung lượng đạt chuẩn nét căng trên màn hình Laptop ASUS GL552VX, laptop 1080p/4K, Tablet Tab A9 và X.com.

- **Động cơ tạo hình ảnh động Animation (`animation_engine.py`)**:
  - **Công nghệ**: Động cơ Cyber Cinemagraph Animation Engine (Pillow + NumPy + ImageIO) xử lý cục bộ 100% không phụ thuộc mạng, hoàn tất 1 ảnh động chỉ trong 8-10 giây.
  - **Hiệu ứng độc quyền Cyber Ninja**:
    1. **Crimson Sword Plasma Pulse**: Nhịp thở kiếm quang đỏ tuần hoàn dao động theo hàm `sin(2*pi*t)`.
    2. **Cyber Neon Rain**: Các vệt mưa laser chéo phản chiếu ánh sáng neon rơi lấp lánh trong màn đêm.
    3. **Drifting Sakura & Embers**: Đốm sáng tro tàn và cánh hoa anh đào số lơ lửng, nhấp nháy chuyển động.
    4. **Ken Burns 2.5D Parallax Zoom**: Thu phóng chiều sâu điện ảnh mượt mà tạo cảm giác 3D.
  - **Định dạng tối ưu**: Looping GIF (<15MB, tự động phát vòng lặp vĩnh viễn trên X.com) và MP4.
  - **Lịch trình đăng bài**: Canh giờ tự động **mỗi ~1h25 (85 phút = 1.42 giờ)** đăng 1 bài, tự động luân phiên ngẫu nhiên giữa Ảnh động GIF và Bộ ảnh tĩnh 4K.

- **Các Skill & Repo hỗ trợ mở rộng Animation / Video**:
  - **Skill `gemini-omni-flash-api`**: Tích hợp sẵn trong plugin Gemini API, cho phép dùng mô hình `gemini-omni-1.2-flash` để sinh video 3s-10s từ prompt hoặc từ ảnh bắt đầu (`--first-frame`).
  - **Skill `gemini-api-cli`**: Gọi Gemini CLI tạo video, ảnh, audio trực tiếp từ terminal.
  - **Repo [guoyww/AnimateDiff](https://github.com/guoyww/AnimateDiff)**: Dự án mã nguồn mở hàng đầu tạo animation/GIF chuyển động mượt mà từ Stable Diffusion.
  - **Repo [deforum-art/deforum-stable-diffusion](https://github.com/deforum-art/deforum-stable-diffusion)**: Công cụ tạo hoạt cảnh zoom 2D/3D camera lượn quanh kiếm khách Cyberpunk.

---

## 3. Kiến Trúc "Song Kiếm Hợp Bích" (Laptop + Tablet Sync)

```
[LAPTOP - Trung Tâm Chỉ Huy]
   │
   ├── 1. Sinh ảnh AI & tạo status mỗi 2.5 giờ (daily_cyber_generator.py)
   ├── 2. Đăng bài ngầm lên X.com qua Opera GX Playwright (x_poster.py)
   ├── 3. Đổi hình nền Desktop Windows (SystemParametersInfoW)
   ├── 4. Upload ảnh lên Google Drive (gdrive_uploader.py)
   └── 5. Bắn tín hiệu sang máy chủ nội bộ (http://192.168.0.86:8080/current_wallpaper.jpg)
               │
               ▼ (Wi-Fi Local Network)
[SAMSUNG GALAXY TAB A9 - Bệ Phóng Hiển Thị]
   ├── 1. Chạy ngầm sync_tab_wallpaper.py trong Termux (Wake-lock)
   ├── 2. Tự động tải ảnh mới vào Samsung Gallery (/sdcard/Pictures/CyberNinja/)
   └── 3. Tự động đổi hình nền Tablet đồng bộ cùng Laptop (termux-wallpaper)
          * Hoàn toàn KHÔNG gián đoạn, KHÔNG mở App X, tablet dùng việc khác 100% tự do!
```

---

## 4. Bộ Giáp Thích Ứng Khi Twitter Thay Đổi (Resilience Suite)

File `x_poster.py` được trang bị 5 tầng phòng thủ chủ động:

### 1. Chuỗi Selector Đa Tầng (Adaptive Selectors)
Dù Twitter có đổi mã DOM hay class thì bot vẫn tìm thấy:
- **Khung soạn bài**: `[data-testid="tweetTextarea_0"]` ➔ `div[role="textbox"][contenteditable="true"]` ➔ `[data-testid="tweetTextarea_0_label"]` ➔ `[aria-label="Post text"]` ➔ `[aria-label="Soạn bài viết"]` ➔ `div.public-DraftEditor-content`.
- **Nút đính kèm ảnh**: `input[data-testid="fileInput"]` ➔ `input[type="file"][accept*="image"]` ➔ `input[type="file"]`.
- **Nút Đăng bài**: `[data-testid="tweetButton"]` ➔ `[data-testid="tweetButtonInline"]` ➔ `button:has-text("Post")` ➔ `button:has-text("Đăng")`.

### 2. URL Fallback
Nếu trang soạn thảo popup `https://x.com/compose/post` bị lỗi hoặc bị chặn, bot **tự động chuyển sang Trang chủ `https://x.com/home`** để đăng bài trực tiếp ở khung đầu bảng tin feed.

### 3. Phát Hiện Hết Hạn Cookies (Session Expiry)
Nếu bị Twitter đẩy về trang `/login` hoặc `/i/flow/login`:
- Lập tức đóng trình duyệt an toàn (không chờ timeout).
- Bắn **Windows Toast Notification** nhắc nhở: `"Cyber Ninja Bot: Cần đăng nhập lại X.com (python x_poster.py --login)"`.
- Chụp ảnh màn hình lưu vào `error_debug.png`.

### 4. Đăng Bài Bằng Phím Tắt Chuẩn (`Ctrl + Enter`)
Twitter có thể ẩn hoặc đổi tên nút bấm, nhưng phím tắt `Ctrl + Enter` là quy chuẩn bất biến. Bot luôn focus khung bài viết và gửi lệnh `Control+Enter` trước.

### 5. Giới Hạn Thử Lại (Chống Treo Tiến Trình)
- Nếu lỗi mạng hoặc Twitter bảo trì: Thử lại tối đa 3 lần.
- Sau 3 lần: **Vẫn đổi hình nền Laptop & Tablet, vẫn lưu Google Drive**, và chuyển sang chu kỳ 2.5 giờ tiếp theo, đảm bảo hệ thống không bao giờ bị nghẽn.

### 6. Tự Động Chuyển Ngày & Tái Khởi Tạo Ảnh Hàng Ngày (New Day Transition)
- **Cơ chế**: Vòng lặp canh giờ luôn so sánh `state["date"] != today_str`.
- **Hành vi**: Cứ bước qua 00:00 của ngày mới, dù ngày hôm trước đã đăng hết bài hay chưa, hệ thống luôn tự động reset `posted_ids = []` và gọi `generate_daily_batch(force_regenerate=True)` để đảm bảo mỗi ngày luôn có bộ 5-6 ảnh Cyber Ninja mới toanh trong `daily_archive/YYYY_MM_DD/`, không bao giờ bị kẹt lại ở ngày cũ.

### 7. Triệt Tiêu Splash Screen & Giảm Tải Opera GX
- Dùng các cờ `--disable-features=OperaGxSplash,OperaGxIntro` và `--no-startup-window` để triệt tiêu hoàn toàn khung load app / intro animation của Opera GX khi chạy ngầm.

---

## 5. Sổ Tay Lệnh Vận Hành (Runbook)

Tra cứu nhanh toàn bộ danh mục câu lệnh bằng công cụ:
```powershell
python help_H4kckP1c.py
# Hoặc lọc theo chuyên mục:
python help_H4kckP1c.py -c x         # Lọc lệnh X.com
python help_H4kckP1c.py -c tab       # Lọc lệnh Samsung Tab A9
python help_H4kckP1c.py -c wallpaper # Lọc lệnh hình nền
```

| Thao Tác | Câu Lệnh | Nơi Chạy |
|:---|:---|:---|
| **Tra cứu toàn bộ lệnh** | `python help_H4kckP1c.py` | Laptop |
| **Đăng nhập lưu phiên Opera GX** | `python x_poster.py --login` | Laptop |
| **Đăng thử 1 bài cụ thể** | `python x_poster.py --post-id 1` | Laptop |
| **Đổi thử hình nền cụ thể** | `python x_poster.py --set-wallpaper-id 1` | Laptop |
| **Chạy lịch 2.5h có màn hình log** | `python run_daily_all.py --schedule` | Laptop |
| **Chạy lịch 2.5h tàng hình 100%** | Nhấp đúp `start_silent.vbs` | Laptop |
| **Khởi động đồng bộ hình nền Tablet** | `python sync_tab_wallpaper.py` | Termux (Tab A9) |
| **Sao lưu Google Drive thủ công** | `python gdrive_uploader.py` | Laptop |

---

## 6. Quy Trình Kiểm Thử Chuẩn (Skill Verification Protocol)

Để kiểm chứng tính toàn vẹn 100% của bộ skill và toàn bộ hệ sinh thái:

1. **Kiểm tra tính toàn vẹn 7 thành phần của Skill**:
   ```powershell
   python verify_skill.py
   ```
   *(Kiểm tra: SKILL.md, 6 chủ đề cốt lõi, 6 file mã nguồn, Win32 Wallpaper API, Máy chủ Port 8080, Thư mục lưu trữ ngày, Bộ giáp thích ứng Resilience).*

2. **Kiểm thử 5 lần sinh ảnh AI & Đổi hình nền song kiếm**:
   ```powershell
   python test_5_runs.py
   ```
   *(Chạy 5 chủ đề tiêu biểu với Multi-Model Waterfall, giãn cách 45s, đổi hình nền Windows và phát sóng sang Tab A9).*

