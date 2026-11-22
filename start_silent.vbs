Set WshShell = CreateObject("WScript.Shell")
WshShell.CurrentDirectory = "D:\2. H4kckP1c"
WshShell.Run "C:\Python315\pythonw.exe ""D:\2. H4kckP1c\run_daily_all.py"" --schedule", 0, False
