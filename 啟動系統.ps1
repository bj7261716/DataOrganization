# 資料整理系統 - 啟動腳本
# PowerShell 執行策略: Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned

$Host.UI.RawUI.WindowTitle = "資料整理系統 - 啟動中"

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "   資料整理系統 v1.0.0" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Green
Write-Host ""

# 檢查 Python
Write-Host "[1/3] 檢查環境..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "[OK] Python: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "[錯誤] 找不到 Python，請先安裝 Python 3.10+" -ForegroundColor Red
    Read-Host "按 Enter 鍵退出"
    exit 1
}

# 檢查 Node.js
try {
    $nodeVersion = node --version 2>&1
    Write-Host "[OK] Node.js: $nodeVersion" -ForegroundColor Green
} catch {
    Write-Host "[錯誤] 找不到 Node.js，請先安裝 Node.js" -ForegroundColor Red
    Read-Host "按 Enter 鍵退出"
    exit 1
}

Write-Host ""
Write-Host "[2/3] 啟動後端服務..." -ForegroundColor Yellow

# 啟動後端
$backendProcess = Start-Process -FilePath "python" -ArgumentList "main.py", "web" -WindowStyle Minimized -PassThru
Start-Sleep -Seconds 3

if ($backendProcess.HasExited) {
    Write-Host "[錯誤] 後端啟動失敗" -ForegroundColor Red
    Read-Host "按 Enter 鍵退出"
    exit 1
}

Write-Host "[OK] 後端服務已啟動 (http://localhost:5000)" -ForegroundColor Green

Write-Host ""
Write-Host "[3/3] 啟動前端介面..." -ForegroundColor Yellow

# 啟動前端
Set-Location -Path "src\web\frontend"
$frontendProcess = Start-Process -FilePath "cmd" -ArgumentList "/c", "npm run dev" -WindowStyle Minimized -PassThru
Set-Location -Path "..\..\..\"

Start-Sleep -Seconds 5

Write-Host "[OK] 前端介面已啟動" -ForegroundColor Green

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "   系統已成功啟動！" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "前端介面: http://localhost:5173" -ForegroundColor White
Write-Host "後端 API:  http://localhost:5000" -ForegroundColor White
Write-Host ""
Write-Host "正在開啟瀏覽器..." -ForegroundColor Yellow
Start-Sleep -Seconds 2

# 開啟瀏覽器
Start-Process "http://localhost:5173"

Write-Host ""
Write-Host "[提示] 如需關閉系統，請執行「停止系統.ps1」" -ForegroundColor Cyan
Write-Host "       或直接關閉此視窗" -ForegroundColor Cyan
Write-Host ""
Write-Host "按 Ctrl+C 停止系統" -ForegroundColor Yellow
Write-Host ""

# 保持視窗開啟
try {
    while ($true) {
        Start-Sleep -Seconds 1
    }
} finally {
    # 清理
    if ($backendProcess -and !$backendProcess.HasExited) {
        Stop-Process -Id $backendProcess.Id -Force
    }
    if ($frontendProcess -and !$frontendProcess.HasExited) {
        Stop-Process -Id $frontendProcess.Id -Force
    }
}
