# PROJECT MEMORY & COPILOT INSTRUCTIONS: 2. H4kckP1c
> Hệ thống Tự Động Hóa Sinh Ảnh Cyber Ninja & Samurai, Đăng Bài Lên X.com (@NeithOd_7) và Đổi Hình Nền Windows

## 🎯 Sứ Mệnh & Mục Tiêu Cốt Lõi (Core Mission)
Thư mục dự án `2. H4kckP1c` là hệ thống chạy ngầm tự động 24/7 hoàn chỉnh:
1. **Sinh nội dung mỗi ngày**:
   - 5 chủ đề kiếm hiệp / cyberpunk thẩm mỹ cao (Trà Đạo Võ Đang, Cà Phê Đắng Kiếm Khách, Võ Đang Kiếm Pháp, Kiếm Samurai Katana Đỏ, Bát Quái Luân Hồi).
   - Mỗi chủ đề tạo 2 ảnh: **1 Ảnh Cảnh Chính** + **1 Ảnh Suy Tưởng Trừu Tượng**.
   - Kèm caption triết lý kiếm hiệp / cyberpunk bằng tiếng Việt và hashtag tương ứng.
2. **Lịch đăng bài tự động (X.com - @NeithOd_7)**:
   - Đăng bài tuần tự cứ mỗi **2.5 giờ (150 phút)** một bài.
   - Sử dụng trình duyệt **Opera GX** tự động hóa qua Playwright (đã lưu session tại `x_session.json`) hoặc Twitter API v2.
3. **Tự động đổi hình nền Windows (Wallpaper)**:
   - Mỗi lần đăng bài thành công, tự động đổi hình nền desktop sang ảnh của bài vừa đăng.
4. **Tự động sao lưu lên Google Drive**:
   - Toàn bộ ảnh được lưu trữ tại `daily_archive/YYYY_MM_DD/` và tự động upload lên Google Drive thư mục **`c1DKck4h`** qua `gdrive_uploader.py`.

---

## 🎨 Quy Tắc Tạo Ảnh AI (Image Generation Rules)
- **Mô hình**: Sử dụng engine Multi-Model Fallback **100% Miễn Phí**:
  - Ưu tiên: `flux` (Chất lượng 8k đỉnh cao, cực kỳ chi tiết, ổn định).
  - Dự phòng: `flux-realism`, `flux-3d`, `flux-anime`, default.
- **Phong cách visual**: Obsidian black armor, glowing crimson red neon accents, rainy neo-Tokyo/Wudang temple, holographic bagua/sakura, cinematic atmospheric lighting.
- **Tạo mới (Anti-Stale)**: Mỗi ngày hoặc mỗi chu kỳ mới PHẢI tạo ảnh mới (`force_regenerate=True`), không dùng lại ảnh cũ nếu hệ thống yêu cầu sinh đợt bài mới.
- **An toàn API**: Luôn giữ khoảng nghỉ 2-3 giây giữa các lượt gọi API để tránh bị rate-limit.

---

## 📁 Kiến Trúc & Trách Nhiệm Từng File
- `daily_cyber_generator.py`: Module cốt lõi sinh 5 cặp ảnh và status theo 5 chủ đề.
- `x_poster.py`: Module điều phối đăng bài lên X.com qua Opera GX, đổi hình nền Windows, và vòng lặp canh giờ `--schedule`.
- `gdrive_uploader.py`: Module upload ảnh lên thư mục `c1DKck4h` của Google Drive.
- `run_daily_all.py`: File chạy toàn bộ quy trình tổng hợp một chạm.
- `start_silent.vbs`: VBScript kích hoạt bot chạy ngầm không hiện cửa sổ console đen.
- `stop_silent.bat`: Dừng tiến trình chạy ngầm khi cần bảo trì.
- `daily_state.json`: Lưu trạng thái các bài đã đăng trong ngày và mốc thời gian đăng gần nhất.
- `daily_posts.json`: Danh sách dữ liệu 5 bài đăng trong ngày (đường dẫn ảnh, caption).

---

## 🔒 Quy Tắc Bảo Mật & Code Quality
- **Tuyệt đối không commit**: `.env`, `x_session.json`, `daily_bot.log`.
- **Giữ tính ổn định cao**: Luôn có fallback xử lý lỗi mạng để bot không bị crash khi chạy ngầm 24/7.
