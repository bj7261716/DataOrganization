# Anaconda 使用指南

專為已安裝 Anaconda 的使用者設計的快速開始指南。

## 為什麼用 Anaconda 更好？

如果你已經有 Anaconda，那就不需要另外裝 Python 了！

**Anaconda 的優勢：**
- ✅ 已包含 Python 和 200+ 科學計算套件
- ✅ 環境管理更簡單（避免套件衝突）
- ✅ 跨平台相容性更好
- ✅ 某些套件安裝更容易（特別是 Windows）

---

## 快速開始（5 分鐘）

### 步驟 1：開啟 Anaconda Prompt

**Windows：**
```
開始選單 → Anaconda3 → Anaconda Prompt
```

**macOS/Linux：**
```bash
# 開啟終端機即可
```

### 步驟 2：建立專屬環境

```bash
# 建立名為 data-organizer 的環境（Python 3.10）
conda create -n data-organizer python=3.10 -y

# 這會建立一個乾淨的環境，不影響其他專案
```

### 步驟 3：啟動環境

```bash
# 啟動環境
conda activate data-organizer

# 你會看到提示符號變成：
# (data-organizer) C:\Users\YourName>
```

### 步驟 4：進入專案目錄

```bash
# 切換到專案目錄
cd D:\_In_progress\other\DataOrganization_Claude

# 或者你的專案在其他地方
# cd C:\Users\YourName\Documents\data-organizer
```

### 步驟 5：安裝依賴

```bash
# 使用 conda 安裝主要套件（推薦）
conda install -c conda-forge pillow pyyaml sqlalchemy flask -y

# 使用 pip 安裝其他套件
pip install watchdog python-magic-bin colorama tqdm python-dateutil

# 如果要用 OCR
pip install pytesseract
```

### 步驟 6：複製設定檔

```bash
# Windows
copy config.example.yaml config.yaml
copy rules.example.yaml rules.yaml

# macOS/Linux
# cp config.example.yaml config.yaml
# cp rules.example.yaml rules.yaml
```

### 步驟 7：執行

```bash
# 初始化系統
python main.py init

# 開始使用
python main.py scan --dry-run
```

---

## 完整流程範例

```bash
# 1. 開啟 Anaconda Prompt

# 2. 建立環境
conda create -n data-organizer python=3.10 -y

# 3. 啟動環境
conda activate data-organizer

# 4. 進入專案目錄
cd D:\_In_progress\other\DataOrganization_Claude

# 5. 安裝套件（方案 A：全部用 pip）
pip install -r requirements.txt

# 或方案 B：混合使用
conda install -c conda-forge pillow pyyaml sqlalchemy flask -y
pip install watchdog python-magic-bin colorama tqdm python-dateutil

# 6. 設定檔
copy config.example.yaml config.yaml

# 7. 編輯 config.yaml（用記事本或 VS Code）
notepad config.yaml

# 8. 初始化
python main.py init

# 9. 測試執行
python main.py scan --dry-run

# 10. 啟動 Web 介面
python main.py web
```

---

## 環境管理

### 查看所有環境

```bash
conda env list

# 會顯示：
# base                  *  C:\Users\YourName\anaconda3
# data-organizer           C:\Users\YourName\anaconda3\envs\data-organizer
```

### 啟動/停用環境

```bash
# 啟動
conda activate data-organizer

# 停用（回到 base 環境）
conda deactivate
```

### 刪除環境（如果不需要了）

```bash
conda remove -n data-organizer --all
```

### 匯出環境（分享給別人）

```bash
# 匯出環境設定
conda env export > environment.yml

# 別人可以用這個檔案重建環境
conda env create -f environment.yml
```

---

## 套件管理

### 檢查已安裝的套件

```bash
# 查看所有套件
conda list

# 查看特定套件
conda list pillow
```

### 更新套件

```bash
# 更新單一套件
conda update pillow

# 或用 pip
pip install --upgrade pillow
```

### 安裝額外套件

```bash
# 如果之後要用 OCR
conda activate data-organizer
pip install pytesseract

# 如果要用本地 AI
pip install torch torchvision transformers
```

---

## 常見問題

### Q1: conda 和 pip 有什麼不同？

**A:**
```
conda：
- Anaconda 的套件管理器
- 可以管理 Python 和非 Python 套件
- 處理依賴關係更好
- 有些科學計算套件只有 conda 版本

pip：
- Python 官方套件管理器
- 只管理 Python 套件
- 套件數量更多
- 某些套件只有 pip 版本

建議：
1. 優先用 conda 安裝（如果有的話）
2. conda 沒有的用 pip 安裝
```

### Q2: 為什麼要建立專屬環境？

**A:**
```
避免套件衝突：

專案 A 需要 Flask 2.0
專案 B 需要 Flask 3.0

如果裝在同一個環境：
- 安裝 Flask 3.0 會破壞專案 A
- 降級到 2.0 會破壞專案 B

使用不同環境：
conda create -n project-a python=3.10
conda create -n project-b python=3.11

每個專案獨立，互不影響！
```

### Q3: 每次都要 conda activate 嗎？

**A:**
```
是的，每次開新的終端機視窗都要：

conda activate data-organizer

可以設定自動啟動（進階）：

# Windows（加到 .bashrc 或 PowerShell profile）
conda activate data-organizer

# 或建立批次檔 start.bat
@echo off
conda activate data-organizer
cmd
```

### Q4: Anaconda Navigator 可以用嗎？

**A:**
```
可以！圖形化介面：

1. 開啟 Anaconda Navigator
2. 左側選「Environments」
3. 點「Create」建立新環境
4. 安裝套件（搜尋並勾選）
5. 開啟 Terminal（環境會自動啟動）

但命令列更快速、更適合開發。
```

---

## 建議的設定檔（for Anaconda）

### config.yaml（本機單機版）

```yaml
system:
  database: "sqlite:///data_organizer.db"
  cache_dir: "./cache"
  log_level: "INFO"
  max_workers: 4  # 根據你的 CPU 核心數

scanner:
  watch_directories:
    # 修改為你的路徑
    - "D:/Documents"
    - "D:/Photos"
    - "D:/Downloads"

  exclude_patterns:
    - ".*"
    - "Thumbs.db"
    - "desktop.ini"
    - "*.tmp"

analyzer:
  enable_ocr: true
  ocr_languages: ["chi_tra", "eng"]
  enable_image_recognition: false  # 先不啟用 AI

organizer:
  mode: "virtual"  # 不移動原檔案
  output_directory: "D:/OrganizedData"

ui:
  enable_web_interface: true
  web_host: "127.0.0.1"  # 只有本機能存取
  web_port: 8080
```

---

## 效能優化（for Anaconda）

### 使用 conda 的 libmamba solver（更快）

```bash
# 安裝更快的 solver
conda install -n base conda-libmamba-solver

# 設定為預設
conda config --set solver libmamba

# 之後安裝套件會快很多
```

### 使用 Anaconda 的 MKL 加速

```bash
# Anaconda 預設包含 Intel MKL（數學核心函式庫）
# 某些套件會自動加速（NumPy、Pillow 等）

# 檢查是否啟用
python -c "import numpy; numpy.show_config()"
```

---

## 除錯指南

### 問題 1: conda 命令找不到

```bash
# Windows
# 檢查環境變數是否包含 Anaconda 路徑
# 或重新安裝 Anaconda，勾選「Add to PATH」

# 臨時解決
C:\Users\YourName\anaconda3\Scripts\activate
```

### 問題 2: 套件安裝失敗

```bash
# 清除快取
conda clean --all

# 更新 conda
conda update conda

# 重試安裝
conda install package-name
```

### 問題 3: 環境啟動失敗

```bash
# 初始化 conda
conda init bash  # 或 powershell、cmd

# 重新啟動終端機
```

---

## 專案檔案結構（建議）

```
D:\_In_progress\other\DataOrganization_Claude\
├── config.yaml              # 你的設定
├── rules.yaml               # 你的規則
├── main.py                  # 主程式
├── requirements.txt         # 套件清單
│
├── venv/                    # ❌ 不需要（Anaconda 管理）
├── cache/                   # 快取目錄
├── logs/                    # 日誌
├── backups/                 # 備份
└── data_organizer.db        # 資料庫
```

---

## 下一步

### 1. 安裝 Tesseract OCR（免費、可選）

**Windows：**
```
1. 下載：https://github.com/UB-Mannheim/tesseract/wiki
2. 安裝到 C:\Program Files\Tesseract-OCR
3. 加入環境變數 PATH
4. 下載繁體中文語言包（chi_tra.traineddata）
   放到 C:\Program Files\Tesseract-OCR\tessdata
```

**macOS：**
```bash
brew install tesseract tesseract-lang
```

**Linux：**
```bash
sudo apt install tesseract-ocr tesseract-ocr-chi-tra
```

**驗證：**
```bash
tesseract --version
```

### 2. 啟用 OCR

```yaml
# config.yaml
analyzer:
  enable_ocr: true
  ocr_languages: ["chi_tra", "eng"]
```

### 3. 測試 OCR

```bash
python -c "import pytesseract; from PIL import Image; print(pytesseract.image_to_string(Image.open('test.png'), lang='chi_tra'))"
```

---

## 完整的 Anaconda 工作流程

```bash
# === 開始工作 ===

# 1. 開啟 Anaconda Prompt
# 2. 啟動環境
conda activate data-organizer

# 3. 進入專案
cd D:\_In_progress\other\DataOrganization_Claude

# 4. 執行任務
python main.py scan
# 或
python main.py web

# === 結束工作 ===

# 5. 停用環境（可選）
conda deactivate
```

---

## 總結

使用 Anaconda 的優勢：

✅ **不需要另外裝 Python**
✅ **環境管理更簡單**（避免套件衝突）
✅ **科學計算套件預裝**（Pillow、NumPy 等）
✅ **跨平台相容性好**
✅ **社群支援完善**

記住這三個命令：
```bash
conda create -n data-organizer python=3.10  # 建立環境
conda activate data-organizer               # 啟動環境
pip install -r requirements.txt             # 安裝套件
```

就可以開始使用了！🚀
