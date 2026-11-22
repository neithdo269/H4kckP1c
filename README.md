# HỆ THỐNG TỰ ĐỘNG TẠO ẢNH CYBER NINJA & ĐĂNG LÊN X.COM (@NeithOd_7)

Hệ thống hoàn chỉnh tự động:
1. **Mỗi ngày tạo 5 ảnh mới**: Phong cách **Cyber Ninja**, **Võ Đang Kiếm**, **Samurai Red Theme**.
2. **Kèm 5 status tâm trạng, triết lý kiếm hiệp / cyberpunk** theo 5 chủ đề:
   - **Trà**: Tĩnh lặng giữa hỗn mang kiếm đạo, lấy nhu thắng cương.
   - **Coffee**: Cà phê đắng, mưa đêm neon lạnh lùng và sự cô độc của kiếm khách.
   - **Kiếm**: Võ Đang kiếm pháp, kiếm tâm thanh tịnh, dĩ tĩnh chế động.
   - **Kiếm Samurai**: Lưỡi Katana rực đỏ, danh dự và linh hồn võ sĩ đạo.
   - **Bát Quái**: Âm dương luân chuyển, biến ảo vô thường giữa ma trận dữ liệu số.
3. **Tự động đăng lên X.com**: Tài khoản https://x.com/NeithOd_7.

---

## 📁 DANH SÁCH 5 TẤM ẢNH & LỊCH TRÌNH ĐĂNG BÀI (MỖI 2.5 GIỜ 1 LẦN)

Hệ thống hoạt động theo chu kỳ: **Cứ mỗi 2.5 giờ (150 phút) đăng 1 bài viết kèm ảnh và tự động đổi hình nền Windows Desktop**.

| STT | Khoảng Cách | File Ảnh | Chủ Đề | Nội Dung Tóm Tắt |
|:---:|:---:|---|---|---|
| **1** | **Mỗi 2.5 giờ** | `cyber_ninja_01.jpg` | **Trà & Kiếm Đạo Võ Đang** | Rót tuần trà ấm giữa đêm mưa neon đỏ rực, lấy tĩnh chế động. |
| **2** | **Mỗi 2.5 giờ** | `cyber_ninja_02.jpg` | **Cà Phê Đắng & Kiếm Khách** | Tách cà phê đen không đường, thanh tỉnh giữa đêm mưa lạnh. |
| **3** | **Mỗi 2.5 giờ** | `cyber_ninja_03.jpg` | **Võ Đang Kiếm** | Kiếm đạo như nước, ngưng tụ chân khí đỏ rực giữa ma trận số. |
| **4** | **Mỗi 2.5 giờ** | `cyber_ninja_04.jpg` | **Kiếm Samurai (Katana)** | Lưỡi Katana tuốt vỏ, cánh hoa anh đào holographic đỏ thẫm. |
| **5** | **Mỗi 2.5 giờ** | `cyber_ninja_05.jpg` | **Bát Quái & Luân Hồi Số** | Đồ hình Bát Quái - Thái Cực đỏ rực dưới chân, nhìn thấu hư vô. |

*Sau khi đăng hết 5 bài của đợt hiện tại, hệ thống tự động sinh 5 ảnh + status mới, upload lên Google Drive thư mục `c1DKck4h` và tiếp tục chu kỳ mỗi 2.5 giờ một bài.*

---

## 🖼️ TÍNH NĂNG TỰ ĐỘNG ĐỔI HÌNH NỀN WINDOWS (WALLPAPER)

1. **Tự động đổi khi đăng bài**: Mỗi khi một bài được đăng thành công lên X, hình nền máy tính của bạn sẽ ngay lập tức chuyển sang bức ảnh của bài đó (được tự động căn chỉnh phủ kín màn hình `Fill`).
2. **Đổi hình nền ngay lập tức theo ý muốn**:
   ```bash
   # Đổi sang ảnh bài 1 (Trà):
   python x_poster.py --set-wallpaper-id 1

   # Đổi sang ảnh bài 3 (Võ Đang Kiếm):
   python x_poster.py --set-wallpaper-id 3

   # Đổi sang ảnh bài 5 (Bát Quái):
   python x_poster.py --set-wallpaper-id 5
   ```
3. **Bật chế độ tự động canh giờ (Cứ mỗi 2.5 giờ đăng bài + Đổi Wallpaper)**:
   - Click đúp vào file `start_silent.vbs` hoặc gõ:
     ```bash
     python x_poster.py --schedule
     ```
   - Tool sẽ chạy ngầm, cứ cách **2.5 giờ (150 phút)** sẽ tự động đăng bài tiếp theo lên X (@NeithOd_7) và đổi Wallpaper desktop tương ứng!
   - Muốn điều chỉnh khoảng thời gian tùy thích (ví dụ 1 giờ hay 3 giờ):
     ```bash
     python x_poster.py --schedule --interval-hours 1.5
     ```

---

## 🚀 HƯỚNG DẪN KÍCH HOẠT ĐĂNG LÊN X.COM

### Cách 1: Sử dụng Trình duyệt Opera GX tự động (Mặc định - Miễn phí 100%)
Hệ thống hiện tại đã được cấu hình **mặc định sử dụng trình duyệt Opera GX** đã cài sẵn trên máy của bạn (`C:\Users\Do Cong Minh Thien\AppData\Local\Programs\Opera GX\opera.exe`).

1. **Đăng nhập 1 lần duy nhất để lưu phiên**:
   Mở terminal / PowerShell tại thư mục này và gõ:
   ```bash
   python x_poster.py --login
   ```
   - Cửa sổ **Opera GX** sẽ tự động mở ra trang đăng nhập X.com.
   - Bạn đăng nhập tài khoản `@NeithOd_7`.
   - Sau khi vào trang chủ X.com thành công, quay lại cửa sổ dòng lệnh nhấn phím **ENTER**.
   - Phiên đăng nhập sẽ được lưu tự động vào `x_session.json` để dùng cho mọi lần sau mà không cần đăng nhập lại.

2. **Chạy thử đăng bài bằng Opera GX**:
   - Chạy thử không đăng (xem trước):
     ```bash
     python x_poster.py --dry-run
     ```
   - Đăng thử 1 bài (ví dụ bài số 1):
     ```bash
     python x_poster.py --post-id 1
     ```
   - Đăng toàn bộ 5 bài trong ngày (tự giãn cách 5 phút mỗi bài):
     ```bash
     python x_poster.py --post-all
     ```

---

### Cách 2: Sử dụng Official Twitter API (Nếu đã có API Key)
1. Đổi tên file `.env.example` thành `.env`.
2. Điền các khóa API của bạn:
   ```env
   X_API_KEY="your_api_key"
   X_API_SECRET="your_api_secret"
   X_ACCESS_TOKEN="your_access_token"
   X_ACCESS_TOKEN_SECRET="your_access_token_secret"
   ```
3. Chạy với cờ `--method api`:
   ```bash
   python x_poster.py --post-all --method api
   ```

---

## ⏰ HƯỚNG DẪN TỰ ĐỘNG HÓA CHẠY HÀNG NGÀY

### Bước 1: Kiểm tra chạy thủ công
Bạn có thể nhấp đúp chuột vào file:
`run_daily.bat`
File này sẽ tự động:
1. Sinh 5 ảnh Cyber Ninja mới và 5 status mới.
2. Lưu trữ ảnh vào thư mục `daily_archive/YYYY_MM_DD/`.
3. Đăng tuần tự lên X.com.

### Bước 2: Thiết lập Windows tự chạy mỗi ngày lúc 9:00 sáng
Mở PowerShell dưới quyền Administrator và chạy lệnh:
```powershell
powershell -ExecutionPolicy Bypass -File .\setup_scheduler.ps1
```

---

## ☁️ TỰ ĐỘNG UPLOAD LÊN GOOGLE DRIVE (THƯ MỤC 'c1DKck4h')

Hệ thống đã tích hợp trực tiếp với Plugin chính thức Google Drive:
1. **Đăng nhập Google Drive 1 lần duy nhất**:
   - Nhấp đúp vào file: **`login_gdrive.bat`**
   - Trình duyệt sẽ mở ra trang xác thực Google $\rightarrow$ Bạn chọn tài khoản và bấm **Cho phép (Allow)**.
2. **Tự động tạo folder & Upload**:
   - Sau khi đăng nhập xong, mỗi khi tạo ảnh mới (bao gồm ảnh suy tưởng tuyệt phẩm `cyber_wudang_sword_tea.jpg`), hệ thống sẽ:
     - Tự động kiểm tra và tạo mới thư mục tên **`c1DKck4h`** trên Google Drive.
     - Upload toàn bộ ảnh vào trong thư mục đó.
   - Bạn cũng có thể kích hoạt upload thủ công bất cứ lúc nào bằng lệnh:
     ```bash
     python gdrive_uploader.py
     ```
Lúc này Windows Task Scheduler sẽ tự động đánh thức và chạy quy trình mỗi ngày mà bạn không cần phải thao tác thủ công!
