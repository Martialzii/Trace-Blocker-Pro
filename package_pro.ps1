# 1. Create the Business Folder Structure
$distPath = "C:\Users\ADMIN\dist"
$marketPath = "C:\Users\ADMIN\TraceBlocker_Pro"

if (!(Test-Path $marketPath)) { New-Item -ItemType Directory -Path $marketPath }

# 2. Move the Asset (The Engine)
Copy-Item "$distPath\TraceBlocker_Pro_v1.exe" "$marketPath\TraceBlocker_v1.exe"

# 3. Create the Client Config File
$configJson = @{
    target_apps = @("notepad.exe", "snippingtool.exe", "taskmgr.exe")
    check_interval_seconds = 10
    max_log_kb = 10
} | ConvertTo-Json
$configJson | Out-File "$marketPath\config.json"

# 4. Create a Professional README/User Guide
$guide = @"
=========================================
TRACE BLOCKER PRO v1.0 - USER GUIDE
=========================================
Product: Trace Blocker Pro
Vendor: Company X / Cyrus Sifa
Status: Enterprise Grade

INSTRUCTIONS:
1. Ensure 'license.key' is in the same folder.
2. Run 'TraceBlocker_v1.exe' as Administrator.
3. The app will run in the background (check Task Manager).
4. Custom targets can be added to 'config.json'.

SUPPORT: Contact via WhatsApp/M-Pesa for License Renewal.
"@
$guide | Out-File "$marketPath\User_Guide.txt"

# 5. Create the Placeholder License Key
"PENDING_ACTIVATION_VIA_MPESA" | Out-File "$marketPath\license.key"

# 6. Compress for GitHub Release
Compress-Archive -Path "$marketPath\*" -DestinationPath "C:\Users\ADMIN\TraceBlocker_Pro_v1.0.zip" -Force

Write-Host "✅ MARKET PACKAGE CREATED: TraceBlocker_Pro_v1.0.zip" -ForegroundColor Green