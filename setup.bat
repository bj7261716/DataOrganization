@echo off
echo ========================================
echo 資料整理系統 - 安裝腳本
echo ========================================
echo.

REM 檢查 Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [錯誤] 找不到 Python
    echo 請先安裝 Python 3.10 或以上版本
    pause
    exit /b 1
)

echo [1/5] 檢查 Python... 完成
echo.

REM 建立虛擬環境（如果使用 Anaconda 可跳過）
echo [2/5] 安裝相依套件...
pip install -r requirements.txt
if errorlevel 1 (
    echo [錯誤] 套件安裝失敗
    pause
    exit /b 1
)
echo.

REM 複製設定檔（如果不存在）
echo [3/5] 建立設定檔...
if not exist config.yaml (
    copy config.example.yaml config.yaml
    echo 已建立 config.yaml
) else (
    echo config.yaml 已存在，跳過
)

if not exist rules.yaml (
    copy rules.example.yaml rules.yaml
    echo 已建立 rules.yaml
) else (
    echo rules.yaml 已存在，跳過
)
echo.

REM 建立目錄
echo [4/5] 建立目錄結構...
if not exist cache mkdir cache
if not exist cache\thumbnails mkdir cache\thumbnails
if not exist cache\ocr_results mkdir cache\ocr_results
if not exist logs mkdir logs
if not exist backups mkdir backups
echo.

REM 執行測試
echo [5/5] 執行基礎測試...
python test_basic.py
if errorlevel 1 (
    echo.
    echo [警告] 測試未完全通過，但可以繼續
)

echo.
echo ========================================
echo 安裝完成！
echo ========================================
echo.
echo 下一步:
echo   1. 編輯 config.yaml 設定要掃描的目錄
echo   2. 執行: python main.py init
echo   3. 執行: python main.py scan --dry-run
echo   4. 執行: python main.py web
echo.
pause
