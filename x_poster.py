import os
import sys
import json
import time
import argparse
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent.resolve()
DAILY_POSTS_FILE = BASE_DIR / "daily_posts.json"
SESSION_FILE = BASE_DIR / "x_session.json"
STATE_FILE = BASE_DIR / "daily_state.json"
ENV_FILE = BASE_DIR / ".env"
IMAGES_DIR = BASE_DIR / "images"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)

# Mặc định: Mỗi ~1 giờ 25 phút đăng 1 bài (85 phút = 1.42 giờ) và tự động đổi hình nền Desktop Windows
DEFAULT_INTERVAL_HOURS = 1.42

def notify_windows(title: str, message: str):
    """Gửi thông báo Windows Toast Notification khi có cảnh báo quan trọng."""
    try:
        ps_cmd = f"""
        [reflection.assembly]::loadwithpartialname('System.Windows.Forms') | Out-Null
        $notify = New-Object System.Windows.Forms.NotifyIcon
        $notify.Icon = [System.Drawing.SystemIcons]::Information
        $notify.Visible = $True
        $notify.ShowBalloonTip(5000, '{title}', '{message}', [System.Windows.Forms.ToolTipIcon]::Warning)
        """
        import subprocess
        subprocess.run(["powershell", "-NoProfile", "-Command", ps_cmd], check=False, timeout=5)
    except Exception:
        pass

def set_windows_wallpaper(image_path) -> bool:
    """Tự động đổi hình nền Desktop Windows sang tấm ảnh tương ứng."""
    if sys.platform != "win32":
        return True
    try:
        import ctypes
        import winreg

        if isinstance(image_path, (list, tuple)):
            image_path = image_path[0]

        abs_path = str(Path(image_path).resolve())
        if not os.path.exists(abs_path):
            print(f"[-] Không tìm thấy ảnh để đổi wallpaper: {abs_path}")
            return False

        # Thiết lập style wallpaper là Fill (phủ đầy màn hình) và không lặp (No Tile)
        try:
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Control Panel\Desktop", 0, winreg.KEY_SET_VALUE)
            winreg.SetValueEx(key, "WallpaperStyle", 0, winreg.REG_SZ, "10") # 10 = Fill
            winreg.SetValueEx(key, "TileWallpaper", 0, winreg.REG_SZ, "0")
            winreg.CloseKey(key)
        except Exception:
            pass

        # Gọi Win32 API SystemParametersInfoW để thay đổi hình nền ngay lập tức
        SPI_SETDESKWALLPAPER = 20
        SPIF_UPDATEINIFILE = 0x01
        SPIF_SENDCHANGE = 0x02
        res = ctypes.windll.user32.SystemParametersInfoW(
            SPI_SETDESKWALLPAPER, 0, abs_path, SPIF_UPDATEINIFILE | SPIF_SENDCHANGE
        )
        if res:
            print(f"[WALLPAPER] >>> Đã đổi hình nền Windows sang: {Path(image_path).name} <<<")
            # Đồng bộ ảnh sang d:\current_wallpaper.jpg để Samsung Tab A9 kéo về
            try:
                import shutil
                shutil.copy2(abs_path, r"d:\current_wallpaper.jpg")
                info = {
                    "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "image_name": Path(image_path).name,
                    "image_path": str(abs_path)
                }
                with open(r"d:\current_wallpaper_info.json", "w", encoding="utf-8") as inf:
                    json.dump(info, inf, ensure_ascii=False, indent=2)
                print(f"[SYNC] >>> Đã cập nhật ảnh đồng bộ cho Samsung Tab A9 (current_wallpaper.jpg) <<<")
            except Exception as e_sync:
                print(f"[-] Lỗi cập nhật ảnh đồng bộ cho Tablet: {e_sync}")
            return True
        else:
            print(f"[-] Lỗi khi gọi SystemParametersInfoW để đổi wallpaper.")
            return False
    except Exception as e:
        print(f"[-] Lỗi khi đổi hình nền Windows: {e}")
        return False

# Load .env if exists
if ENV_FILE.exists():
    with open(ENV_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ[k.strip()] = v.strip().strip('"').strip("'")

def neutralize_opera_splash():
    """Tự động vô hiệu hóa opera_gx_splash.exe để triệt tiêu hoàn toàn màn hình chờ Opera GX."""
    try:
        local_app_data = os.environ.get("LOCALAPPDATA", "")
        if not local_app_data:
            return
        opera_dir = Path(local_app_data) / "Programs" / "Opera GX"
        if not opera_dir.exists():
            return
        for splash_file in opera_dir.glob("**/opera_gx_splash.exe"):
            try:
                disabled_name = splash_file.with_name("opera_gx_splash.exe.disabled")
                if not disabled_name.exists():
                    splash_file.rename(disabled_name)
                else:
                    splash_file.unlink()
            except Exception:
                pass
    except Exception:
        pass

# Triệt tiêu màn hình splash ngay khi nạp module
neutralize_opera_splash()

def get_opera_gx_path() -> str:
    """Tự động tìm đường dẫn file thực thi của trình duyệt Opera GX trên Windows."""
    # 1. Kiểm tra từ biến môi trường nếu có cấu hình thủ công
    env_path = os.getenv("OPERA_GX_PATH")
    if env_path and os.path.exists(env_path):
        return env_path
    
    # 2. Đường dẫn mặc định trong Local AppData (Cài đặt cho người dùng hiện tại)
    local_app_data = os.environ.get("LOCALAPPDATA", "")
    default_user_path = os.path.join(local_app_data, "Programs", "Opera GX", "opera.exe")
    if os.path.exists(default_user_path):
        return default_user_path

    # 3. Đường dẫn Program Files
    program_files = os.environ.get("ProgramFiles", r"C:\Program Files")
    pf_path = os.path.join(program_files, "Opera GX", "opera.exe")
    if os.path.exists(pf_path):
        return pf_path

    # 4. Đường dẫn Program Files (x86)
    pf86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
    pf86_path = os.path.join(pf86, "Opera GX", "opera.exe")
    if os.path.exists(pf86_path):
        return pf86_path

    return None

def load_daily_posts():
    if not DAILY_POSTS_FILE.exists():
        print(f"[-] Không tìm thấy file {DAILY_POSTS_FILE}. Hãy chạy `python daily_cyber_generator.py` trước.")
        return []
    with open(DAILY_POSTS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

# ==================== METHOD 1: OPERA GX (PLAYWRIGHT) AUTOMATION ====================
def playwright_login(use_opera: bool = True):
    """Mở trình duyệt Opera GX để bạn đăng nhập tài khoản @NeithOd_7 trên X.com một lần duy nhất."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("[-] Vui lòng cài đặt playwright: pip install playwright")
        return False

    opera_path = get_opera_gx_path() if use_opera else None
    browser_name = "Opera GX" if opera_path else "Chromium"

    print("\n=======================================================")
    print(f"[*] ĐANG MỞ TRÌNH DUYỆT [{browser_name.upper()}] ĐỂ ĐĂNG NHẬP X.COM (@NeithOd_7)...")
    if opera_path:
        print(f"[*] Đường dẫn: {opera_path}")
    print("[*] Vui lòng đăng nhập vào tài khoản của bạn trên cửa sổ vừa mở.")
    print("[*] Sau khi đăng nhập thành công vào trang chủ X.com, quay lại đây nhấn phím ENTER.")
    print("=======================================================\n")

    with sync_playwright() as p:
        launch_kwargs = {
            "headless": False,
            "args": [
                "--disable-blink-features=AutomationControlled",
                "--no-first-run",
                "--no-default-browser-check",
                "--start-maximized"
            ]
        }
        if opera_path:
            launch_kwargs["executable_path"] = opera_path

        browser = p.chromium.launch(**launch_kwargs)
        context = browser.new_context(
            no_viewport=True,
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36 OPR/115.0.0.0"
        )
        page = context.new_page()
        page.goto("https://x.com/login")
        page.bring_to_front()

        # Đóng các tab/cửa sổ trống (about:blank) nếu Opera GX tự mở thêm
        time.sleep(1)
        for stray_page in context.pages:
            if stray_page != page and ("about:blank" in stray_page.url or not stray_page.url):
                try:
                    stray_page.close()
                except Exception:
                    pass
        page.bring_to_front()
        
        input(">>> Nhấn ENTER sau khi bạn đã hoàn tất đăng nhập trên Opera GX... <<<")
        
        # Save storage state
        context.storage_state(path=str(SESSION_FILE))
        print(f"[OK] Đã lưu phiên đăng nhập thành công vào: {SESSION_FILE}")
        browser.close()
    return True

def playwright_post_tweet(images, caption: str, headless: bool = True, use_opera: bool = False):
    """Đăng ảnh + status lên X.com bằng trình duyệt Opera GX và phiên đã lưu.
    Tham số `images` có thể là đường dẫn 1 ảnh (str) hoặc danh sách nhiều ảnh (list[str]).
    """
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("[-] Vui lòng cài đặt playwright: pip install playwright")
        return False

    if not SESSION_FILE.exists():
        print(f"[-] Chưa tìm thấy file phiên đăng nhập {SESSION_FILE}.")
        print("[!] Hãy chạy: python x_poster.py --login để đăng nhập một lần bằng Opera GX.")
        return False

    # Chuẩn hóa danh sách đường dẫn ảnh
    if isinstance(images, (list, tuple)):
        abs_images = [Path(p).resolve() for p in images if Path(p).exists()]
    else:
        p = Path(images).resolve()
        abs_images = [p] if p.exists() else []

    if not abs_images:
        print(f"[-] Không tìm thấy file ảnh hợp lệ nào để đăng: {images}")
        return False

    total_images = len(abs_images)
    img_names = ", ".join([img.name for img in abs_images])

    opera_path = get_opera_gx_path() if use_opera else None
    browser_name = "Opera GX" if opera_path else "Chromium"

    print(f"\n[*] Đang mở [{browser_name}] để đăng bài lên X.com...")
    print(f"    - Đính kèm {total_images} ảnh: {img_names}")
    print(f"    - Caption: {caption[:60]}...")

    # Giới hạn ký tự Twitter cho tài khoản thường
    if len(caption) > 260:
        caption = caption[:257] + "..."

    with sync_playwright() as p:
        launch_kwargs = {
            "headless": headless,
            "args": [
                "--disable-blink-features=AutomationControlled",
                "--no-first-run",
                "--no-default-browser-check",
                "--disable-background-networking",
                "--disable-features=OperaGxSplash,OperaGxIntro",
                "--no-startup-window"
            ]
        }
        if opera_path:
            launch_kwargs["executable_path"] = opera_path

        browser = p.chromium.launch(**launch_kwargs)
        context = browser.new_context(
            storage_state=str(SESSION_FILE),
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36 OPR/115.0.0.0"
        )
        page = context.new_page()

        # Đóng các tab/cửa sổ phụ about:blank nếu Opera GX tự mở thêm
        for stray in context.pages:
            if stray != page and ("about:blank" in stray.url or not stray.url):
                try:
                    stray.close()
                except Exception:
                    pass

        upload_status = {
            "finalized_count": 0,
            "total_expected": total_images,
            "posted": False,
            "error": None
        }

        def on_response(res):
            url = res.url.lower()
            if "upload.json" in url and "finalize" in url and res.status in (200, 201):
                upload_status["finalized_count"] += 1
            elif "createtweet" in url:
                if res.status in (200, 201):
                    upload_status["posted"] = True
                else:
                    upload_status["error"] = f"HTTP {res.status}"

        page.on("response", on_response)
        
        try:
            # Danh sách Selector Đa Tầng (Adaptive Selectors) phòng trường hợp X thay đổi cấu trúc DOM
            EDITOR_SELECTORS = [
                '[data-testid="tweetTextarea_0"]',
                'div[role="textbox"][contenteditable="true"]',
                'div[data-testid="tweetTextarea_0_label"]',
                'div[aria-label="Post text"]',
                'div[aria-label="Soạn bài viết"]',
                'div.public-DraftEditor-content'
            ]
            FILE_SELECTORS = [
                'input[data-testid="fileInput"]',
                'input[type="file"][accept*="image"]',
                'input[type="file"]'
            ]
            BUTTON_SELECTORS = [
                '[data-testid="tweetButton"]',
                '[data-testid="tweetButtonInline"]',
                'button:has-text("Post")',
                'button:has-text("Đăng")',
                'button[role="button"][data-testid*="tweet"]'
            ]

            def find_first_element(selectors, timeout_sec=8):
                end_time = time.time() + timeout_sec
                while time.time() < end_time:
                    for sel in selectors:
                        try:
                            el = page.query_selector(sel)
                            if el and el.is_visible():
                                return el
                        except Exception:
                            pass
                    time.sleep(0.4)
                return None

            page.goto("https://x.com/compose/post", wait_until="domcontentloaded", timeout=45000)
            time.sleep(2)

            # Use Case 1: Kiểm tra xem phiên làm việc có bị Twitter đẩy về trang Login không
            current_url = page.url.lower()
            if "login" in current_url or "i/flow/login" in current_url:
                print("\n[!] =====================================================================")
                print("[!] CẢNH BÁO: Phiên đăng nhập X.com đã hết hạn (Twitter yêu cầu đăng nhập lại).")
                print("[!] Vui lòng mở terminal chạy: python x_poster.py --login để làm mới phiên!")
                print("[!] =====================================================================\n")
                notify_windows("Cyber Ninja Bot: Cần đăng nhập lại X.com", "Phiên đăng nhập đã hết hạn. Vui lòng chạy: python x_poster.py --login")
                debug_shot = BASE_DIR / "error_debug.png"
                page.screenshot(path=str(debug_shot))
                browser.close()
                return False

            # Use Case 2: Tìm khung soạn bài (Hỗ trợ chuyển sang https://x.com/home nếu /compose/post đổi UI)
            editor = find_first_element(EDITOR_SELECTORS, timeout_sec=8)
            if not editor:
                print("[*] Không tìm thấy khung soạn bài tại /compose/post. Đang chuyển sang trang chủ https://x.com/home...")
                page.goto("https://x.com/home", wait_until="domcontentloaded", timeout=30000)
                time.sleep(2)
                editor = find_first_element(EDITOR_SELECTORS, timeout_sec=8)

            if not editor:
                raise Exception("Không tìm thấy khung nhập bài viết (Twitter có thể đã cập nhật giao diện mới)")

            # 1. Nhập Caption vào editor
            editor.click()
            time.sleep(0.3)
            page.keyboard.type(caption)
            time.sleep(1)

            # 2. Đính kèm danh sách file ảnh (hỗ trợ nhiều ảnh + fallback selector)
            file_input = None
            for f_sel in FILE_SELECTORS:
                try:
                    file_input = page.wait_for_selector(f_sel, timeout=5000)
                    if file_input:
                        break
                except Exception:
                    pass

            if file_input:
                file_input.set_input_files([str(p) for p in abs_images])
                print(f"[*] Đã chọn {total_images} file ảnh. Đang tải toàn bộ ảnh lên X...")
            else:
                print("[-] Không tìm thấy nút tải ảnh, tiếp tục thử đăng bằng text...")

            # Chờ quá trình upload của tất cả các ảnh hoàn tất
            # Nhận biết qua upload.json FINALIZE HOẶC nút Đăng chuyển sang trạng thái sẵn sàng (enabled)
            for _ in range(45):
                time.sleep(1)
                if upload_status["finalized_count"] >= total_images:
                    print(f"[+] Toàn bộ {total_images} ảnh đã được upload hoàn tất lên hệ thống X!")
                    break
                # Kiểm tra xem nút Đăng đã enabled chưa
                btn_ready = False
                for b_sel in BUTTON_SELECTORS:
                    try:
                        loc = page.locator(b_sel).first
                        if loc.is_visible(timeout=300) and loc.is_enabled(timeout=300):
                            btn_ready = True
                            break
                    except Exception:
                        pass
                if btn_ready:
                    print(f"[+] Nút Đăng đã sẵn sàng (ảnh đã xử lý xong)!")
                    break

            time.sleep(2)  # Chờ UI ổn định nhãn phát hiện AI

            # 3. Gửi bài đăng: Tránh click đúp gây trùng bài (Duplicate Post Prevention)
            posted = False
            print("[*] Đang kích hoạt gửi bài đăng...")
            
            # Ưu tiên tìm nút Đăng chính xác và click một lần duy nhất
            clicked = False
            for b_sel in BUTTON_SELECTORS:
                try:
                    loc = page.locator(b_sel).first
                    if loc.is_visible(timeout=1000) and loc.is_enabled(timeout=1000):
                        loc.click(force=True, timeout=3000)
                        clicked = True
                        print("[+] Đã click nút Đăng. Đang chờ X xác nhận đăng bài...")
                        break
                except Exception:
                    pass

            # Nếu không click được bằng chuột, dùng phím tắt Control+Enter
            if not clicked:
                try:
                    for e_sel in EDITOR_SELECTORS:
                        try:
                            loc = page.locator(e_sel).first
                            if loc.is_visible(timeout=500):
                                loc.focus(timeout=1000)
                                page.keyboard.press("Control+Enter")
                                clicked = True
                                print("[+] Đã gửi lệnh bằng phím tắt Control+Enter. Đang chờ X xác nhận...")
                                break
                        except Exception:
                            pass
                except Exception:
                    pass

            # Chờ xác nhận hoàn tất (tối đa 20 giây để xử lý ảnh & mạng, tránh submit đúp)
            for wait_sec in range(20):
                time.sleep(1)
                if upload_status["posted"]:
                    posted = True
                    break
                # Nếu modal soạn thảo đã biến mất hoàn toàn, bài viết đã được gửi đi thành công
                try:
                    ed = find_first_element(EDITOR_SELECTORS, timeout_sec=1)
                    if not ed:
                        posted = True
                        break
                except Exception:
                    pass

            # Nếu sau 20s mà khung soạn thảo vẫn còn và chưa đăng, thử lại lần cuối duy nhất
            if not posted:
                ed = find_first_element(EDITOR_SELECTORS, timeout_sec=2)
                if ed:
                    print("[!] Chưa nhận được phản hồi sau 20s, thử nhấn phím tắt Control+Enter lần cuối...")
                    try:
                        ed.focus()
                        page.keyboard.press("Control+Enter")
                        for _ in range(10):
                            time.sleep(1)
                            if upload_status["posted"] or not find_first_element(EDITOR_SELECTORS, timeout_sec=1):
                                posted = True
                                break
                    except Exception:
                        pass

            # Kiểm tra thêm nếu modal soạn thảo đã đóng
            if not posted and not find_first_element(EDITOR_SELECTORS, timeout_sec=2):
                posted = True

            if posted:
                time.sleep(3)  # Chờ 3s để hoàn tất các kết nối mạng trước khi đóng trình duyệt
                print(f"[OK] Đăng bài thành công lên @NeithOd_7! (Gồm {total_images} ảnh: {img_names})")
                try:
                    context.storage_state(path=str(SESSION_FILE))  # Cập nhật cookies mới
                except Exception:
                    pass
                browser.close()
                return True
            else:
                err_msg = upload_status["error"] if upload_status["error"] else "Không nhận được phản hồi đăng thành công từ X"
                print(f"[-] Đăng bài thất bại: {err_msg}")
                debug_shot = BASE_DIR / "error_debug.png"
                try:
                    page.screenshot(path=str(debug_shot))
                except Exception:
                    pass
                browser.close()
                return False

        except Exception as e:
            print(f"[-] Lỗi khi tương tác trình duyệt: {e}")
            debug_shot = BASE_DIR / "error_debug.png"
            try:
                page.screenshot(path=str(debug_shot))
                print(f"    [i] Đã lưu ảnh chụp màn hình lỗi tại: {debug_shot}")
            except Exception:
                pass
            browser.close()
            return False

# ==================== METHOD 2: OFFICIAL X API (TWEEPY) ====================
def tweepy_post_tweet(images, caption: str):
    """Đăng bài qua Official X API (nếu người dùng có API Key và Access Token)."""
    try:
        import tweepy
    except ImportError:
        print("[-] Vui lòng cài đặt tweepy: pip install tweepy")
        return False

    api_key = os.getenv("X_API_KEY")
    api_secret = os.getenv("X_API_SECRET")
    access_token = os.getenv("X_ACCESS_TOKEN")
    access_token_secret = os.getenv("X_ACCESS_TOKEN_SECRET")

    if not all([api_key, api_secret, access_token, access_token_secret]):
        print("[-] Chưa cấu hình đủ API Keys trong file .env hoặc biến môi trường.")
        print("    Cần: X_API_KEY, X_API_SECRET, X_ACCESS_TOKEN, X_ACCESS_TOKEN_SECRET")
        return False

    if isinstance(images, (list, tuple)):
        abs_images = [Path(p).resolve() for p in images if Path(p).exists()]
    else:
        p = Path(images).resolve()
        abs_images = [p] if p.exists() else []

    try:
        auth = tweepy.OAuth1UserHandler(api_key, api_secret, access_token, access_token_secret)
        api_v1 = tweepy.API(auth)
        
        client_v2 = tweepy.Client(
            consumer_key=api_key,
            consumer_secret=api_secret,
            access_token=access_token,
            access_token_secret=access_token_secret
        )

        media_ids = []
        for img in abs_images:
            print(f"[*] Đang tải ảnh lên X qua API: {img.name}...")
            media = api_v1.media_upload(filename=str(img))
            media_ids.append(media.media_id)

        print(f"[*] Đang tạo bài đăng...")
        response = client_v2.create_tweet(text=caption, media_ids=media_ids if media_ids else None)
        print(f"[OK] Đăng thành công qua API! Tweet ID: {response.data['id']}")
        return True
    except Exception as e:
        print(f"[-] Lỗi Tweepy API: {e}")
        return False

def ensure_unique_caption(item):
    """Đảm bảo caption độc bản, không trùng lặp với bất kỳ bài nào trong lịch sử."""
    try:
        from caption_engine import get_unique_caption, is_similar_to_history, save_caption_to_history
        cap = item.get("caption", "").strip()
        # Nếu caption rỗng hoặc tương đồng với lịch sử (hoặc bài cũ)
        if not cap or is_similar_to_history(cap):
            print(f"[*] Caption bài #{item.get('id')} có độ tương đồng cao với bài cũ trong lịch sử. Đang tạo caption độc bản mới...")
            theme_key = item.get("theme", "kiem")
            theme_title = item.get("theme_title", "Võ Đang Kiếm")
            new_cap = get_unique_caption(theme_key, theme_title)
            if new_cap:
                item["caption"] = new_cap
                return new_cap
        else:
            save_caption_to_history(item.get("id", 1), item.get("theme", "kiem"), cap)
    except Exception as e:
        pass
    return item.get("caption", "")

def load_daily_state():
    """Tải trạng thái các bài đã đăng và thời gian gần nhất."""
    from datetime import datetime
    today = datetime.now().strftime("%Y-%m-%d")
    default_state = {
        "date": today,
        "posted_ids": [],
        "last_post_time": None,
        "last_post_datetime": None,
        "interval_hours": DEFAULT_INTERVAL_HOURS
    }
    if STATE_FILE.exists():
        try:
            with open(STATE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                # Đảm bảo các trường cần thiết luôn có
                for k, v in default_state.items():
                    if k not in data:
                        data[k] = v
                return data
        except Exception:
            pass
    return default_state

def save_daily_state(state):
    """Lưu lại bài đã đăng và mốc thời gian."""
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

def run_schedule_loop(use_opera: bool = False, method: str = "browser", interval_hours: float = DEFAULT_INTERVAL_HOURS, check_interval_sec: int = 30):
    """Vòng lặp tự động canh thời gian: Cứ mỗi 2.5 giờ đăng 1 bài và tự động thay đổi hình nền Windows."""
    from datetime import datetime
    interval_seconds = int(interval_hours * 3600)

    print("\n=================================================================")
    print(f"  CHẾ ĐỘ TỰ ĐỘNG ĐĂNG BÀI & ĐỔI HÌNH NỀN WINDOWS (MỖI {interval_hours} GIỜ 1 LẦN)  ")
    print("=================================================================")
    print(f"Khoảng cách giữa các bài đăng: {interval_hours} giờ ({interval_hours * 60:.1f} phút)")
    print("[*] Đang chạy nền... Bấm Ctrl+C để dừng.\n")

    last_status_report = 0
    fail_count = 0

    while True:
        try:
            now = datetime.now()
            now_ts = time.time()
            today_str = now.strftime("%Y-%m-%d")

            # Tự động kiểm tra bắn Windows Notification nhắc Quiz 13:00 hàng ngày
            try:
                import glob
                ai_docs = glob.glob(r"D:\*li*u\1. A.I Document")
                if ai_docs:
                    notifier_path = Path(ai_docs[0]) / "quiz_notifier.py"
                    if notifier_path.exists():
                        import subprocess
                        no_win = subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
                        subprocess.run(["python", str(notifier_path)], capture_output=True, text=True, timeout=5, creationflags=no_win)
            except Exception:
                pass

            state = load_daily_state()
            if "interval_hours" in state:
                try:
                    interval_hours = float(state["interval_hours"])
                    interval_seconds = int(interval_hours * 3600)
                except Exception:
                    pass
            posts = load_daily_posts()

            # Lọc danh sách bài chưa đăng
            unposted = [p for p in posts if p["id"] not in state.get("posted_ids", [])]

            # Kiểm tra xem batch trong daily_posts.json có phải từ ngày cũ không
            is_stale_batch = False
            if posts and "created_at" in posts[0]:
                created_date = posts[0]["created_at"][:10]
                if created_date != today_str:
                    is_stale_batch = True

            # Kiểm tra tự động sinh bài mới: Nếu sang ngày mới HOẶC đã đăng hết các bài HOẶC batch ảnh đã cũ
            is_new_day = state.get("date") != today_str
            if is_new_day or not unposted or is_stale_batch:
                if is_new_day:
                    reason = f"Phát hiện sang ngày mới ({today_str})"
                elif is_stale_batch:
                    reason = f"Phát hiện ảnh trong kho là ảnh cũ ({posts[0].get('created_at', '')[:10]} != {today_str})"
                else:
                    reason = "Đã đăng hết các bài trong đợt - Xoay vòng sang đợt ảnh mới"
                print(f"\n[*] [{reason}]. Đang khởi tạo đợt ảnh & status Cyber Ninja mới...")
                try:
                    from daily_cyber_generator import generate_daily_batch
                    posts = generate_daily_batch(force_regenerate=True)
                    
                    # Tự động upload ảnh mới lên Google Drive folder c1DKck4h
                    try:
                        from gdrive_uploader import upload_via_gdrive_cli
                        for p in posts:
                            imgs = p.get("image_paths") or [p["image_path"]]
                            upload_via_gdrive_cli(imgs, "c1DKck4h")
                    except Exception as e:
                        print(f"[-] Bỏ qua upload Google Drive: {e}")

                    state["date"] = today_str
                    state["posted_ids"] = []
                    save_daily_state(state)
                    unposted = posts
                except Exception as e:
                    print(f"[-] Lỗi sinh đợt bài mới: {e}")

            # Kiểm tra thời gian kể từ bài đăng gần nhất
            last_post_time = state.get("last_post_time")
            time_to_post = False

            if last_post_time is None:
                # Nếu chưa có bài đăng nào được ghi nhận, đăng bài đầu tiên ngay
                time_to_post = True
            else:
                elapsed = now_ts - last_post_time
                if elapsed >= interval_seconds:
                    time_to_post = True
                else:
                    remaining = interval_seconds - elapsed
                    rem_minutes = remaining / 60
                    # Báo cáo tiến trình mỗi 5 phút hoặc lần đầu chạy
                    if now_ts - last_status_report >= 300 or last_status_report == 0:
                        next_time_str = datetime.fromtimestamp(last_post_time + interval_seconds).strftime("%H:%M:%S")
                        next_title = unposted[0]['theme_title'] if unposted else "Bài mới"
                        next_id = unposted[0]['id'] if unposted else "?"
                        print(f"[*] [CANH GIỜ: {now.strftime('%H:%M:%S')}] Bài tiếp theo (#{next_id}: {next_title}) sẽ đăng lúc {next_time_str} (còn ~{rem_minutes:.1f} phút nữa)...")
                        last_status_report = now_ts

            if time_to_post and unposted:
                item = unposted[0]
                pid = item["id"]
                ensure_unique_caption(item)

                # Quyết định ngẫu nhiên: ~50% đăng hình ảnh động Animation (Looping GIF), ~50% đăng ảnh tĩnh 4K 16:9
                anim_path = item.get("animation_path")
                if not anim_path or not Path(anim_path).exists():
                    cand_gif = IMAGES_DIR / f"cyber_ninja_{pid:02d}_animated.gif"
                    if not cand_gif.exists():
                        cand_gif = BASE_DIR / f"cyber_ninja_{pid:02d}_animated.gif"
                    if cand_gif.exists():
                        anim_path = str(cand_gif.resolve())
                    elif item.get("image_path") and Path(item["image_path"]).exists():
                        try:
                            from animation_engine import create_cyber_animation
                            gen_gif = IMAGES_DIR / f"cyber_ninja_{pid:02d}_animated.gif"
                            create_cyber_animation(item["image_path"], gen_gif)
                            if gen_gif.exists():
                                anim_path = str(gen_gif.resolve())
                        except Exception:
                            pass

                import random
                post_as_anim = False
                if anim_path and Path(anim_path).exists():
                    post_as_anim = random.choice([True, False])

                if post_as_anim and anim_path:
                    post_images = [anim_path]
                    print(f"\n[*] [ĐÃ ĐỦ {interval_hours} GIỜ (~1h25) - {now.strftime('%H:%M:%S')}]")
                    print(f"    -> Đang đăng bài #{pid} [HÌNH ẢNH ĐỘNG ANIMATION]: {item['theme_title']} ({Path(anim_path).name})...")
                else:
                    post_images = item.get("image_paths") or [item["image_path"]]
                    print(f"\n[*] [ĐÃ ĐỦ {interval_hours} GIỜ (~1h25) - {now.strftime('%H:%M:%S')}]")
                    print(f"    -> Đang đăng bài #{pid} [ẢNH TĨNH 4K 16:9]: {item['theme_title']} ({len(post_images)} ảnh)...")
                
                success = False
                if method == "api":
                    success = tweepy_post_tweet(post_images, item["caption"])
                else:
                    success = playwright_post_tweet(post_images, item["caption"], headless=True, use_opera=use_opera)

                if success:
                    # Đổi hình nền Windows ngay lập tức
                    set_windows_wallpaper(item.get("image_path") or post_images[0])
                    
                    if "posted_ids" not in state:
                        state["posted_ids"] = []
                    state["posted_ids"].append(pid)
                    state["last_post_time"] = time.time()
                    state["last_post_datetime"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    state["interval_hours"] = interval_hours
                    state["date"] = today_str
                    save_daily_state(state)

                    next_post_ts = state["last_post_time"] + interval_seconds
                    next_post_str = datetime.fromtimestamp(next_post_ts).strftime("%H:%M:%S")
                    print(f"[OK] Đã đăng bài #{pid} và cập nhật hình nền desktop thành công!")
                    print(f"[*] Bài tiếp theo sẽ được đăng sau {interval_hours} giờ (dự kiến lúc: {next_post_str}).\n")
                    fail_count = 0
                    last_status_report = time.time()
                else:
                    fail_count += 1
                    print(f"[-] Đăng bài #{pid} chưa thành công (lần thử {fail_count}/3)...")
                    if fail_count >= 3:
                        print(f"[!] Đã thử 3 lần không thành công do Twitter thay đổi hoặc lỗi mạng.")
                        print(f"[*] Đánh dấu hoàn thành bài #{pid} để tránh đăng trùng lặp, cập nhật hình nền và tiếp tục chu kỳ {interval_hours} giờ.")
                        set_windows_wallpaper(item.get("image_path") or post_images[0])
                        if "posted_ids" not in state:
                            state["posted_ids"] = []
                        if pid not in state["posted_ids"]:
                            state["posted_ids"].append(pid)
                        state["last_post_time"] = time.time()
                        state["last_post_datetime"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        save_daily_state(state)
                        fail_count = 0
                    else:
                        print(f"[*] Sẽ thử lại sau 2 phút...")
                        time.sleep(120)
                        continue

            time.sleep(check_interval_sec)
        except KeyboardInterrupt:
            print("\n[*] Đã dừng chế độ canh giờ tự động.")
            break
        except Exception as e:
            print(f"[-] Lỗi trong vòng lặp canh giờ: {e}")
            time.sleep(30)

# ==================== CLI DISPATCHER ====================
def main():
    parser = argparse.ArgumentParser(description="Tool tự động đăng bài Cyber Ninja lên X.com (@NeithOd_7) mặc định bằng Opera GX")
    parser.add_argument("--login", action="store_true", help="Mở Opera GX để đăng nhập X.com và lưu phiên")
    parser.add_argument("--post-next", action="store_true", help="Tự động tìm và đăng bài tiếp theo trong vòng xoay (dùng cho GitHub Actions / Cloud Cron)")
    parser.add_argument("--post-id", type=int, choices=[1, 2, 3, 4, 5, 6], help="Đăng bài theo ID cụ thể (1-6) và đổi wallpaper")
    parser.add_argument("--post-all", action="store_true", help="Đăng toàn bộ các bài trong ngày (cách nhau một khoảng delay)")
    parser.add_argument("--delay-minutes", type=int, default=5, help="Số phút chờ giữa các bài đăng khi dùng --post-all (mặc định: 5 phút)")
    parser.add_argument("--schedule", action="store_true", help="Bật chế độ canh giờ tự động (mỗi ~1h25 đăng 1 bài) để đăng bài và đổi wallpaper")
    parser.add_argument("--interval-hours", type=float, default=DEFAULT_INTERVAL_HOURS, help="Khoảng cách giữa các lần đăng bài tính theo giờ (mặc định: 1.42 giờ = ~1h25)")
    parser.add_argument("--animation", action="store_true", help="Ưu tiên đăng hình ảnh động Animation (Looping GIF) thay vì ảnh tĩnh")
    parser.add_argument("--set-wallpaper-id", type=int, choices=[1, 2, 3, 4, 5, 6], help="Đổi hình nền Windows sang ảnh tương ứng (1-6) ngay lập tức mà không đăng bài")
    parser.add_argument("--force", action="store_true", help="Bắt buộc đăng lại bài dù đã có trong danh sách đã đăng hôm nay")
    parser.add_argument("--no-wallpaper", action="store_true", help="Không tự động đổi hình nền Windows khi đăng bài")
    parser.add_argument("--method", choices=["browser", "api"], default="browser", help="Phương thức đăng: 'browser' (Mặc định: Opera GX) hoặc 'api' (Tweepy)")
    parser.add_argument("--headless", action="store_true", help="Chạy browser ở chế độ ẩn (headless)")
    parser.add_argument("--use-opera", action="store_true", help="Ưu tiên dùng Opera GX thay vì Chromium mặc định")
    parser.add_argument("--no-opera", action="store_true", help="Không dùng Opera GX, dùng Chromium mặc định của Playwright")
    parser.add_argument("--dry-run", action="store_true", help="Chỉ hiển thị nội dung sẽ đăng, không gửi lên X")

    args = parser.parse_args()

    if args.login:
        use_opera = not args.no_opera
        playwright_login(use_opera=use_opera)
        return

    # Đối với các tác vụ chạy tự động/nền (--schedule, --post-id, --post-next, --post-all),
    # mặc định sử dụng Chromium siêu êm ái, KHÔNG mở bất kỳ màn hình khởi động/splash nào.
    use_opera = args.use_opera and not args.no_opera

    posts = load_daily_posts()
    if not posts:
        return

    # Nếu chỉ muốn đổi hình nền ngay lập tức
    if args.set_wallpaper_id:
        target = next((p for p in posts if p["id"] == args.set_wallpaper_id), None)
        if target:
            set_windows_wallpaper(target["image_path"])
        else:
            print(f"[-] Không tìm thấy ảnh #{args.set_wallpaper_id}")
        return

    if args.schedule:
        run_schedule_loop(use_opera=use_opera, method=args.method, interval_hours=args.interval_hours)
        return

    if args.dry_run:
        opera_path = get_opera_gx_path() if use_opera else None
        print(f"\n=== [DRY RUN] DANH SÁCH 5 BÀI ĐĂNG HÔM NAY (MẶC ĐỊNH TRÌNH DUYỆT: { 'OPERA GX (' + str(opera_path) + ')' if opera_path else 'CHROMIUM' }) ===")
        print(f"Lịch trình: Cứ mỗi {args.interval_hours} giờ đăng 1 bài (gồm 2 ảnh: Cảnh chính + Ảnh suy tưởng) và tự động đổi hình nền Windows.")
        for p in posts:
            imgs = p.get("image_paths") or [p["image_path"]]
            print(f"\n--- [Bài #{p['id']}: {p['theme_title']} - Khoảng cách: Mỗi {args.interval_hours} giờ ({len(imgs)} ảnh)] ---")
            for idx, img in enumerate(imgs, 1):
                label = "Cảnh chính" if idx == 1 else "Ảnh suy tưởng"
                print(f"  + Ảnh {idx} ({label}): {img}")
            print(f"Nội dung:\n{p['caption']}")
        print("\n[OK] Chế độ chạy thử hoàn tất. Không có dữ liệu nào được đăng lên mạng.")
        return

    def execute_post(item):
        success = False
        ensure_unique_caption(item)
        post_images = item.get("image_paths") or [item["image_path"]]
        
        # Nếu chỉ định cờ --animation, tìm hoặc tạo hình ảnh động Animation (GIF)
        if getattr(args, "animation", False):
            anim = item.get("animation_path") or (IMAGES_DIR / f"cyber_ninja_{item['id']:02d}_animated.gif")
            if not Path(anim).exists():
                anim = BASE_DIR / f"cyber_ninja_{item['id']:02d}_animated.gif"
            if not Path(anim).exists() and item.get("image_path") and Path(item["image_path"]).exists():
                try:
                    from animation_engine import create_cyber_animation
                    create_cyber_animation(item["image_path"], IMAGES_DIR / f"cyber_ninja_{item['id']:02d}_animated.gif")
                    anim = IMAGES_DIR / f"cyber_ninja_{item['id']:02d}_animated.gif"
                except Exception:
                    pass
            if Path(anim).exists():
                post_images = [str(Path(anim).resolve())]
                print(f"    [🎬 HÌNH ẢNH ĐỘNG] Sử dụng file Animation Looping GIF: {Path(anim).name}")

        if args.method == "api":
            success = tweepy_post_tweet(post_images, item["caption"])
        else:
            success = playwright_post_tweet(post_images, item["caption"], headless=args.headless, use_opera=use_opera)
        
        if success:
            if not args.no_wallpaper:
                set_windows_wallpaper(item.get("image_path") or post_images[0])
            # Ghi nhận trạng thái đã đăng
            try:
                state = load_daily_state()
                if "posted_ids" not in state:
                    state["posted_ids"] = []
                if item["id"] not in state["posted_ids"]:
                    state["posted_ids"].append(item["id"])
                state["last_post_time"] = time.time()
                state["last_post_datetime"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                state["date"] = datetime.now().strftime("%Y-%m-%d")
                save_daily_state(state)
            except Exception:
                pass
        return success

    if args.post_next:
        state = load_daily_state()
        today_str = datetime.now().strftime("%Y-%m-%d")
        is_new_day = state.get("date") != today_str
        unposted = [p for p in posts if p["id"] not in state.get("posted_ids", [])]

        if is_new_day or not unposted:
            print(f"[*] [{'Phát hiện ngày mới' if is_new_day else 'Đã đăng hết vòng lặp'}] - Đang tạo đợt ảnh & status mới...")
            try:
                from daily_cyber_generator import generate_daily_batch
                posts = generate_daily_batch(force_regenerate=True)
                state["date"] = today_str
                state["posted_ids"] = []
                save_daily_state(state)
                unposted = posts
            except Exception as e:
                print(f"[-] Lỗi sinh đợt mới: {e}")
                unposted = posts

        if unposted:
            target = unposted[0]
            print(f"\n[POST-NEXT] >>> Tiến hành đăng bài tiếp theo: #{target['id']} ({target['theme_title']}) <<<")
            if random.random() < 0.5:
                args.animation = True
            ok = execute_post(target)
            sys.exit(0 if ok else 1)
        else:
            print("[-] Không có bài nào cần đăng.")
            sys.exit(0)

    if args.post_id:
        target = next((p for p in posts if p["id"] == args.post_id), None)
        if target:
            state = load_daily_state()
            today_str = datetime.now().strftime("%Y-%m-%d")
            is_today = state.get("date") == today_str
            if is_today and target["id"] in state.get("posted_ids", []) and not args.force:
                print(f"\n[!] CẢNH BÁO CHỐNG LẶP: Bài #{args.post_id} đã được đăng thành công hôm nay ({state.get('last_post_datetime', today_str)})!")
                print(f"[!] Để tránh bị duplicate trên X.com (@NeithOd_7), hệ thống đã tự động ngăn bài này đăng lại.")
                print(f"[!] Nếu bạn thực sự muốn đăng lại bài này, vui lòng thêm cờ: --force")
                print(f"    Ví dụ: python x_poster.py --post-id {args.post_id} --force\n")
                return
            execute_post(target)
        else:
            print(f"[-] Không tìm thấy bài #{args.post_id}")
    elif args.post_all:
        print(f"[*] Bắt đầu đăng toàn bộ {len(posts)} bài và đổi hình nền theo từng bài...")
        for i, p in enumerate(posts):
            print(f"\n>>> Đang đăng bài #{p['id']} ({i+1}/{len(posts)}) <<<")
            execute_post(p)
            if i < len(posts) - 1:
                wait_sec = args.delay_minutes * 60
                print(f"[*] Nghỉ {args.delay_minutes} phút trước khi đăng bài tiếp theo...")
                time.sleep(wait_sec)
        print("\n[Hoàn thành] Đã đăng hết 5 bài hôm nay lên @NeithOd_7 và cập nhật hình nền!")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
