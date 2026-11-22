$TaskName = "DailyCyberNinjaXPosterDaemon"
$Action = New-ScheduledTaskAction -Execute "C:\Python315\pythonw.exe" -Argument "run_daily_all.py --schedule" -WorkingDirectory "D:\2. H4kckP1c"
$Trigger = New-ScheduledTaskTrigger -AtLogOn
$Settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Days 365)

try {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false -ErrorAction SilentlyContinue
    Register-ScheduledTask -TaskName $TaskName -Action $Action -Trigger $Trigger -Settings $Settings -Description "Tu dong dang bai X.com va doi wallpaper theo lich trinh"
    Write-Host "[SUCCESS] Da dang ky thanh cong Windows Task Scheduler: $TaskName" -ForegroundColor Green
} catch {
    Write-Host "[-] Loi: $($_.Exception.Message)" -ForegroundColor Red
}
