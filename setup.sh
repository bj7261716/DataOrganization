#!/bin/bash

echo "========================================"
echo "資料整理系統 - 安裝腳本"
echo "========================================"
echo ""

# 檢查 Python
if ! command -v python3 &> /dev/null; then
    echo "[錯誤] 找不到 Python3"
    echo "請先安裝 Python 3.10 或以上版本"
    exit 1
fi

echo "[1/5] 檢查 Python... 完成"
echo ""

# 安裝套件
echo "[2/5] 安裝相依套件..."
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "[錯誤] 套件安裝失敗"
    exit 1
fi
echo ""

# 複製設定檔
echo "[3/5] 建立設定檔..."
if [ ! -f config.yaml ]; then
    cp config.example.yaml config.yaml
    echo "已建立 config.yaml"
else
    echo "config.yaml 已存在，跳過"
fi

if [ ! -f rules.yaml ]; then
    cp rules.example.yaml rules.yaml
    echo "已建立 rules.yaml"
else
    echo "rules.yaml 已存在，跳過"
fi
echo ""

# 建立目錄
echo "[4/5] 建立目錄結構..."
mkdir -p cache/thumbnails cache/ocr_results logs backups
echo ""

# 執行測試
echo "[5/5] 執行基礎測試..."
python3 test_basic.py
if [ $? -ne 0 ]; then
    echo ""
    echo "[警告] 測試未完全通過，但可以繼續"
fi

echo ""
echo "========================================"
echo "安裝完成！"
echo "========================================"
echo ""
echo "下一步:"
echo "  1. 編輯 config.yaml 設定要掃描的目錄"
echo "  2. 執行: python3 main.py init"
echo "  3. 執行: python3 main.py scan --dry-run"
echo "  4. 執行: python3 main.py web"
echo ""
