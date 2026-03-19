# 通用自動資料整理系統

一個智慧、可自訂的檔案管理系統，可以自動掃描、分析、分類和整理電腦中的各種檔案。

## 特色功能

- 🔍 **智慧掃描**：自動遞迴掃描指定目錄，即時監控檔案變化
- 🏷️ **自動分類**：基於規則引擎自動分類檔案（檔案類型、內容、中繼資料）
- 📊 **多維度組織**：同一檔案可從時間、類型、主題等多個角度檢視
- 🔗 **非侵入式**：使用符號連結建立虛擬視圖，不移動原始檔案
- 🤖 **AI增強**：支援OCR文字辨識、圖像辨識（可選）
- 🔎 **重複偵測**：自動找出重複檔案
- 🔐 **安全性**：唯讀模式、操作日誌、隱私保護
- ⚙️ **高度可自訂**：YAML設定檔，支援外掛擴充

## 系統架構

```
使用者介面層 (Web/CLI)
        ↓
規則引擎層 (分類規則、標籤系統)
        ↓
分析處理層 (掃描器、OCR、中繼資料提取)
        ↓
資料儲存層 (SQLite/PostgreSQL、全文搜尋)
```

## 快速開始

### 1. 系統需求

- Python 3.10 或以上
- Windows 10/11、macOS 10.15+、或 Linux
- 建議 8GB RAM（處理大量檔案）
- Tesseract OCR（如果要使用文字辨識功能）

### 2. 安裝

```bash
# 克隆專案（或下載ZIP）
git clone https://github.com/yourusername/data-organizer.git
cd data-organizer

# 建立虛擬環境
python -m venv venv

# 啟動虛擬環境
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 安裝依賴
pip install -r requirements.txt

# 安裝 Tesseract OCR（選用，用於文字辨識）
# Windows: 下載 https://github.com/UB-Mannheim/tesseract/wiki
# macOS: brew install tesseract tesseract-lang
# Ubuntu: sudo apt-get install tesseract-ocr tesseract-ocr-chi-tra
```

### 3. 設定

```bash
# 複製範例設定檔
cp config.example.yaml config.yaml
cp rules.example.yaml rules.yaml

# 編輯 config.yaml，設定要掃描的目錄
# 例如：
# scanner:
#   watch_directories:
#     - "D:\\Documents"
#     - "D:\\Photos"
```

### 4. 執行

```bash
# 命令列模式 - 執行一次性掃描
python main.py scan

# 啟動即時監控
python main.py watch

# 啟動 Web 介面（瀏覽器開啟 http://localhost:8080）
python main.py web

# 查看說明
python main.py --help
```

## 專案結構

```
data-organizer/
├── main.py                 # 主程式進入點
├── config.yaml             # 主設定檔
├── rules.yaml              # 分類規則設定
├── requirements.txt        # Python依賴清單
├── README.md              # 本檔案
├── 系統設計.md             # 詳細設計文件
│
├── src/                   # 原始碼目錄
│   ├── scanner/           # 檔案掃描器
│   │   ├── file_scanner.py
│   │   └── watcher.py
│   │
│   ├── analyzer/          # 分析器
│   │   ├── metadata_extractor.py
│   │   ├── ocr_analyzer.py
│   │   ├── content_analyzer.py
│   │   └── duplicate_detector.py
│   │
│   ├── organizer/         # 整理器
│   │   ├── rule_engine.py
│   │   ├── categorizer.py
│   │   └── virtual_view.py
│   │
│   ├── database/          # 資料庫
│   │   ├── models.py
│   │   └── repository.py
│   │
│   ├── web/               # Web介面
│   │   ├── app.py
│   │   ├── api.py
│   │   └── templates/
│   │
│   └── utils/             # 工具函式
│       ├── config.py
│       ├── logger.py
│       └── helpers.py
│
├── cache/                 # 快取目錄（縮圖等）
├── logs/                  # 日誌檔案
├── backups/               # 資料庫備份
└── data_organizer.db      # SQLite資料庫
```

## 使用範例

### 範例1：自動整理照片

系統會自動：
1. 讀取照片的EXIF資訊（拍攝時間、GPS位置、相機型號）
2. 按時間分類：`2025/03_March/`
3. 偵測重複照片
4. 辨識人臉（如果啟用AI功能）

### 範例2：整理工作文件

系統會自動：
1. 辨識文件類型（合約、報告、發票等）
2. OCR掃描件提取文字
3. 按專案或客戶分類
4. 建立全文搜尋索引

### 範例3：清理下載資料夾

系統會自動：
1. 按檔案類型分類
2. 標記超過30天的舊檔案
3. 偵測重複下載
4. 建議可刪除的臨時檔

## 設定檔說明

### config.yaml - 主設定檔

```yaml
scanner:
  watch_directories:        # 要掃描的目錄清單
    - "D:\\Documents"
    - "D:\\Photos"

  exclude_patterns:         # 排除的檔案模式
    - ".*"                  # 隱藏檔案
    - "*.tmp"               # 暫存檔

analyzer:
  enable_ocr: true          # 啟用OCR文字辨識
  ocr_languages: ["chi_tra", "eng"]  # 繁體中文、英文

organizer:
  mode: "virtual"           # 使用符號連結（推薦）
  output_directory: "D:\\OrganizedData"
```

### rules.yaml - 分類規則

```yaml
auto_classification_rules:
  - name: "工作文件"
    conditions:
      - path_contains: ["work", "工作"]
    actions:
      - set_category: "Work"
      - add_tags: ["工作"]
```

## 常見問題

### Q: 系統會移動我的原始檔案嗎？
A: 不會。預設使用「虛擬模式」，只建立符號連結，原始檔案保持不動。

### Q: 如何自訂分類規則？
A: 編輯 `rules.yaml`，參考範例新增規則。無需重啟，系統會自動載入。

### Q: 支援哪些檔案類型？
A: 支援所有常見類型：文件（PDF, Office）、圖片、影片、音訊、壓縮檔、程式碼等。

### Q: 可以用於多台電腦嗎？
A: 可以。使用PostgreSQL資料庫 + 網路共享儲存（NAS）即可多人使用。

### Q: OCR辨識準確嗎？
A: 使用Tesseract引擎，繁體中文辨識率約85-95%，取決於圖片品質。

### Q: 會佔用多少儲存空間？
A: 符號連結幾乎不佔空間，主要是資料庫（每萬個檔案約10-50MB）和快取（縮圖）。

## 進階功能

### 1. 啟用AI圖像辨識

```bash
# 安裝額外依賴
pip install torch torchvision transformers pillow

# 在 config.yaml 中啟用
analyzer:
  enable_image_recognition: true
  image_recognition_model: "clip"
```

### 2. 使用PostgreSQL（企業級）

```yaml
system:
  database: "postgresql://user:password@localhost/organizer"
```

### 3. 開發自訂外掛

在 `plugins/` 目錄建立 Python 檔案：

```python
# plugins/my_plugin.py
class MyPlugin:
    def analyze(self, file_path):
        # 自訂分析邏輯
        return {"custom_tag": "value"}
```

## 效能建議

- **小型使用（< 1萬個檔案）**：SQLite + 單執行緒即可
- **中型使用（1-10萬個檔案）**：建議4個worker + SSD硬碟
- **大型使用（> 10萬個檔案）**：PostgreSQL + 8個worker + 快取

## 安全性

- 預設唯讀模式，不修改原始檔案
- 敏感資料夾可設定為不掃描
- 所有操作記錄於稽核日誌
- 支援資料庫自動備份

## 授權

MIT License - 自由使用、修改和分發

## 貢獻

歡迎提交 Issue 和 Pull Request！

## 支援

- 文件：`系統設計.md`
- GitHub Issues: https://github.com/yourusername/data-organizer/issues
- Email: support@example.com

## 更新日誌

### v1.0.0 (2025-03-19)
- 初始版本發布
- 核心掃描和分類功能
- Web介面和CLI工具
- OCR文字辨識
- 重複檔案偵測

---

**開始整理你的數位生活！** 🚀
