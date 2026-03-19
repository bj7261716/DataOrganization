# 從這裡開始 - 5 分鐘快速指南

## 🚀 立即開始（適用 Anaconda 使用者）

### 步驟 1：開啟 Anaconda Prompt（1 分鐘）

```bash
# 建立環境
conda create -n data-organizer python=3.10 -y

# 啟動環境
conda activate data-organizer

# 進入專案目錄
cd D:\_In_progress\other\DataOrganization_Claude
```

### 步驟 2：安裝依賴（2 分鐘）

```bash
# 方案 A：使用 conda（推薦）
conda install -c conda-forge pillow pyyaml sqlalchemy flask -y
pip install watchdog python-magic-bin colorama tqdm python-dateutil

# 或方案 B：全部用 pip
pip install -r requirements.txt
```

### 步驟 3：執行測試（1 分鐘）

```bash
python test_basic.py
```

應該看到：
```
✓ 設定檔載入成功
✓ 日誌系統正常
✓ 資料庫正常
✓ 檔案掃描器正常
✓ 規則引擎正常

測試結果: 5 通過, 0 失敗
```

### 步驟 4：初始化系統（30 秒）

```bash
python main.py init
```

### 步驟 5：開始使用（30 秒）

#### 選項 A：命令列模式

```bash
# 模擬掃描（不會修改任何東西）
python main.py scan --dry-run

# 實際掃描並儲存到資料庫
python main.py scan

# 查看統計
python main.py stats

# 搜尋檔案
python main.py search "關鍵字"
```

#### 選項 B：Web 介面模式（推薦）

```bash
# 啟動 Web 介面
python main.py web

# 然後開啟瀏覽器
# http://localhost:8080
```

---

## ⚙️ 自訂設定（選用）

### 修改掃描目錄

編輯 `config.yaml`:

```yaml
scanner:
  watch_directories:
    - "D:/Documents"      # 改成你的路徑
    - "D:/Photos"         # 改成你的路徑
    - "D:/Downloads"      # 改成你的路徑
```

### 修改分類規則

編輯 `rules.yaml`:

```yaml
# 新增自訂規則
auto_classification_rules:
  - name: "我的工作文件"
    priority: 10
    conditions:
      any_of:
        - path_contains: ["工作"]
        - filename_contains: ["報告"]
    actions:
      - set_category: "Work"
      - add_tags: ["重要"]
```

---

## 📊 使用範例

### 範例 1：整理照片

```bash
# 1. 設定掃描目錄（在 config.yaml）
scanner:
  watch_directories:
    - "D:/Photos"

# 2. 執行掃描
python main.py scan

# 系統會自動：
# - 提取 EXIF 資料（拍攝時間、相機）
# - 按檔案類型分類為 "Photos"
# - 偵測舊照片並標記
```

### 範例 2：整理工作文件

```bash
# 1. 新增規則（在 rules.yaml）
auto_classification_rules:
  - name: "合約文件"
    conditions:
      - filename_contains: ["合約", "contract"]
    actions:
      - set_category: "Work/Contracts"
      - add_tags: ["重要", "法律"]

# 2. 執行掃描
python main.py scan

# 3. 搜尋
python main.py search "合約"
```

### 範例 3：清理下載資料夾

```bash
# 1. 新增規則（在 rules.yaml）
auto_classification_rules:
  - name: "舊下載檔案"
    conditions:
      - path_contains: ["Downloads"]
      - age_days: "> 30"
    actions:
      - set_category: "Downloads/Archive"
      - add_tags: ["舊檔案"]

# 2. 執行掃描
python main.py scan

# 3. 查看統計
python main.py stats
```

---

## 🎯 常見任務

### 任務 1：查看系統狀態

```bash
python main.py stats
```

### 任務 2：搜尋檔案

```bash
# 命令列搜尋
python main.py search "關鍵字"

# 或使用 Web 介面（更方便）
python main.py web
```

### 任務 3：重新掃描

```bash
# 先測試（模擬模式）
python main.py scan --dry-run

# 確認無誤後執行
python main.py scan
```

### 任務 4：重置系統

```bash
# 刪除資料庫
rm data_organizer.db  # Linux/Mac
del data_organizer.db  # Windows

# 重新初始化
python main.py init
```

---

## 📖 更多資訊

- **完整說明**：`README.md`
- **系統設計**：`系統設計.md`
- **實作摘要**：`IMPLEMENTATION_SUMMARY.md`
- **Anaconda 指南**：`Anaconda使用指南.md`
- **常見問題**：`常見問題解答.md`

---

## ❓ 疑難排解

### 問題：找不到模組

```bash
# 確認環境已啟動
conda activate data-organizer

# 確認套件已安裝
pip list | grep -E "flask|sqlalchemy|pillow"
```

### 問題：找不到設定檔

```bash
# 複製範例設定
cp config.example.yaml config.yaml
cp rules.example.yaml rules.yaml
```

### 問題：掃描沒有找到檔案

```bash
# 檢查 config.yaml 中的路徑是否正確
# Windows 路徑格式：
watch_directories:
  - "D:\\Documents"  # 或 "D:/Documents"
```

---

## 🎉 開始使用

```bash
# 1. 啟動環境
conda activate data-organizer

# 2. 進入專案
cd D:\_In_progress\other\DataOrganization_Claude

# 3. 初始化
python main.py init

# 4. 開始使用
python main.py web
```

**就這麼簡單！** 🚀

---

## 下次使用

```bash
# 每次開始工作時
conda activate data-organizer
cd D:\_In_progress\other\DataOrganization_Claude
python main.py web
```

祝使用愉快！
