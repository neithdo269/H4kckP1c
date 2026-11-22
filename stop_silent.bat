@echo off
taskkill /F /IM pythonw.exe >nul 2>&1
echo [OK] Da tat toan bo tien trinh chay ngam pythonw.
ping 127.0.0.1 -n 2 >nul
