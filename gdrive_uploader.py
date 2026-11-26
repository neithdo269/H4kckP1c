import os
import sys
import json
import shutil
import subprocess
from pathlib import Path

NO_WINDOW = subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0

BASE_DIR = Path(__file__).parent.resolve()
FOLDER_NAME = "c1DKck4h"

def get_gdrive_cli_path() -> str:
    """Tìm đường dẫn gdrive CLI của plugin Google Drive."""
    # 1. Check PATH
    which_path = shutil.which("gdrive")
    if which_path:
        return which_path

    # 2. Check Antigravity plugin binary
    app_data = os.environ.get("ANTIGRAVITY_APP_DATA_DIR", os.path.expandvars(r"%USERPROFILE%\.gemini\antigravity"))
    bin_cmd = Path(app_data) / "bin" / "gdrive.cmd"
    if bin_cmd.exists():
        return str(bin_cmd)

    return "gdrive"

def upload_via_gdrive_cli(file_path_or_list, folder_name: str = FOLDER_NAME):
    """Sử dụng gdrive CLI của Google Drive plugin để tạo folder 'c1DKck4h' và upload ảnh (hỗ trợ cả 1 file hoặc danh sách nhiều file)."""
    gdrive_cmd = get_gdrive_cli_path()
    
    if isinstance(file_path_or_list, (list, tuple)):
        targets = [Path(p).resolve() for p in file_path_or_list if Path(p).exists()]
    else:
        p = Path(file_path_or_list).resolve()
        targets = [p] if p.exists() else []

    if not targets:
        print(f"[-] Không tìm thấy file hợp lệ nào để upload: {file_path_or_list}")
        return False

    print(f"[*] Đang kiểm tra thư mục '{folder_name}' trên Google Drive...")
    
    # 1. Tìm xem thư mục c1DKck4h đã tồn tại chưa
    folder_id = None
    try:
        search_res = subprocess.run(
            [gdrive_cmd, "readonly", "search", "--name-contains", folder_name, "--type", "folder", "--json"],
            capture_output=True, text=True, encoding="utf-8", check=False, creationflags=NO_WINDOW
        )
        if search_res.returncode == 0 and search_res.stdout.strip():
            try:
                folders = json.loads(search_res.stdout)
                if isinstance(folders, list):
                    for f in folders:
                        if f.get("name") == folder_name:
                            folder_id = f.get("id")
                            print(f"[GDrive] Đã tìm thấy thư mục '{folder_name}' (ID: {folder_id})")
                            break
            except Exception:
                pass
    except Exception as e:
        print(f"[-] Lỗi khi tìm thư mục: {e}")

    # 2. Nếu chưa có, tạo thư mục mới
    if not folder_id:
        print(f"[*] Đang tạo mới thư mục '{folder_name}' trên Google Drive...")
        try:
            mkdir_res = subprocess.run(
                [gdrive_cmd, "mutate", "mkdir", folder_name, "--json"],
                capture_output=True, text=True, encoding="utf-8", check=False, creationflags=NO_WINDOW
            )
            if mkdir_res.returncode == 0:
                try:
                    res_json = json.loads(mkdir_res.stdout)
                    folder_id = res_json.get("id")
                    print(f"[OK] Đã tạo thư mục '{folder_name}' thành công! (ID: {folder_id})")
                except Exception:
                    print(f"[OK] Đã tạo thư mục: {mkdir_res.stdout}")
            else:
                print(f"[-] Lỗi tạo thư mục: {mkdir_res.stderr}")
        except Exception as e:
            print(f"[-] Lỗi gọi lệnh mkdir: {e}")

    # 3. Upload từng file ảnh vào thư mục
    all_ok = True
    for path_obj in targets:
        print(f"[*] Đang upload '{path_obj.name}' vào thư mục '{folder_name}'...")
        upload_args = [gdrive_cmd, "mutate", "upload", str(path_obj)]
        if folder_id:
            upload_args.extend(["--parent", folder_id])
        upload_args.append("--json")

        try:
            up_res = subprocess.run(upload_args, capture_output=True, text=True, encoding="utf-8", check=False, creationflags=NO_WINDOW)
            if up_res.returncode == 0:
                print(f"[THÀNH CÔNG] Đã upload '{path_obj.name}' lên Google Drive!")
            else:
                print(f"[-] Lỗi khi upload '{path_obj.name}': {up_res.stderr.strip()}")
                all_ok = False
        except Exception as e:
            print(f"[-] Lỗi gọi lệnh upload '{path_obj.name}': {e}")
            all_ok = False
    return all_ok

def check_login_status() -> bool:
    """Kiểm tra xem người dùng đã đăng nhập Google Drive chưa."""
    gdrive_cmd = get_gdrive_cli_path()
    try:
        res = subprocess.run([gdrive_cmd, "auth", "status"], capture_output=True, text=True, encoding="utf-8", check=False, creationflags=NO_WINDOW)
        return "Not logged in" not in res.stdout and ("Logged in" in res.stdout or "logged in as" in res.stdout.lower())
    except Exception:
        return False

if __name__ == "__main__":
    target_img = BASE_DIR / "images" / "cyber_ninja_01.jpg"
    if not target_img.exists():
        target_img = BASE_DIR / "images" / "assets" / "cyber_wudang_sword_tea.jpg"
    if not target_img.exists():
        target_img = BASE_DIR / "cyber_ninja_01.jpg"

    print("=================================================================")
    print(f"   TIẾN TRÌNH UPLOAD ẢNH SUY TƯỞNG LÊN GOOGLE DRIVE ('{FOLDER_NAME}')   ")
    print("=================================================================")
    
    if not check_login_status():
        print("[-] Bạn chưa đăng nhập tài khoản Google Drive.")
        print("[!] Hãy nhấp đúp vào file 'login_gdrive.bat' để đăng nhập trước.")
        sys.exit(1)

    upload_via_gdrive_cli(str(target_img), FOLDER_NAME)
