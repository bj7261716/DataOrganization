# 資料整理系統 - 停止腳本

$Host.UI.RawUI.WindowTitle = "資料整理系統 - 停止中"

Write-Host ""
Write-Host "========================================" -ForegroundColor Red
Write-Host "   停止資料整理系統" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Red
Write-Host ""
Write-Host "正在關閉所有服務..." -ForegroundColor Yellow
Write-Host ""

# 關閉 Node.js (前端)
$nodeProcesses = Get-Process -Name "node" -ErrorAction SilentlyContinue
if ($nodeProcesses) {
    $nodeProcesses | Stop-Process -Force
    Write-Host "[OK] 前端服務已停止" -ForegroundColor Green
} else {
    Write-Host "[提示] 前端服務未運行" -ForegroundColor Gray
}

# 關閉 Python (後端)
$pythonProcesses = Get-Process -Name "python" -ErrorAction SilentlyContinue
if ($pythonProcesses) {
    $pythonProcesses | Stop-Process -Force
    Write-Host "[OK] 後端服務已停止" -ForegroundColor Green
} else {
    Write-Host "[提示] 後端服務未運行" -ForegroundColor Gray
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Red
Write-Host "   系統已完全停止" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Red
Write-Host ""

Start-Sleep -Seconds 2
