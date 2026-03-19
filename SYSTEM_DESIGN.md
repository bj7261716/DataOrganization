# 通用自动数据整理系统 - 设计文档

## 一、系统概述

### 设计目标
- **通用性**：支持所有常见文件类型（文档、图片、视频、音频、压缩包等）
- **智能化**：自动识别、分类、打标签
- **可扩展**：规则可配置，支持插件机制
- **用户友好**：多用户可用，无需技术背景
- **长期可维护**：清晰的架构，易于升级

---

## 二、核心架构

### 2.1 四层架构设计

```
┌──────────────────────────────────────────────────┐
│ 第一层：用户交互层                                  │
│ - Web界面 / 桌面GUI / 命令行工具                    │
│ - 支持搜索、预览、手动调整分类                       │
└──────────────────────────────────────────────────┘
                    ↓
┌──────────────────────────────────────────────────┐
│ 第二层：规则引擎层                                  │
│ - 分类规则管理（基于规则的分类）                     │
│ - 智能标签系统（自动打标签）                        │
│ - 用户自定义规则（YAML/JSON配置）                   │
└──────────────────────────────────────────────────┘
                    ↓
┌──────────────────────────────────────────────────┐
│ 第三层：分析处理层                                  │
│ - 文件扫描器（递归扫描目录）                        │
│ - 元数据提取器（EXIF、文件属性、修改时间等）         │
│ - 内容分析器（OCR文字识别、图像识别、文档解析）       │
│ - 重复文件检测（Hash比对）                          │
└──────────────────────────────────────────────────┘
                    ↓
┌──────────────────────────────────────────────────┐
│ 第四层：数据存储层                                  │
│ - 文件索引数据库（SQLite/PostgreSQL）              │
│ - 全文搜索引擎（Elasticsearch 或 Whoosh）          │
│ - 缓存系统（Redis - 可选）                         │
└──────────────────────────────────────────────────┘
```

---

## 三、文件组织策略

### 3.1 推荐的整理方式：**虚拟视图 + 原文件不动**

**原理：**
- 原始文件保持原位置不动
- 系统创建"虚拟文件夹视图"（基于符号链接或数据库映射）
- 用户可以通过多个维度查看同一批文件

**优点：**
- ✅ 安全：不会破坏原有文件结构
- ✅ 灵活：同一个文件可以出现在多个分类中
- ✅ 可逆：随时可以禁用系统，回到原始状态

**示例：**
```
实际文件位置：
D:\Photos\IMG_20250315_143022.jpg

虚拟视图 1（按时间）：
D:\OrganizedData\2025\03_March\Travel\IMG_20250315_143022.jpg (符号链接)

虚拟视图 2（按主题）：
D:\OrganizedData\Categories\Vacation\Japan_Trip\IMG_20250315_143022.jpg (符号链接)

虚拟视图 3（按人物）：
D:\OrganizedData\People\Family\IMG_20250315_143022.jpg (符号链接)
```

### 3.2 分类维度建议

建议使用**多维度分类**，而非单一文件夹树：

| 维度 | 说明 | 示例 |
|-----|------|-----|
| **时间维度** | 按年/月/日分类 | `2025/03_March/` |
| **类型维度** | 按文件类型 | `Documents/`, `Photos/`, `Videos/` |
| **主题维度** | 按内容主题 | `Work/`, `Personal/`, `Projects/` |
| **项目维度** | 按项目或事件 | `Wedding_2024/`, `House_Renovation/` |
| **来源维度** | 按设备或来源 | `iPhone/`, `Scanner/`, `Downloads/` |
| **标签维度** | 按智能标签 | `#重要`, `#待处理`, `#已归档` |

---

## 四、核心功能模块

### 4.1 文件扫描器（Scanner）

**功能：**
- 递归扫描指定目录
- 实时监控文件变化（新增、修改、删除）
- 支持排除规则（忽略系统文件、临时文件等）

**技术实现：**
```python
# 使用 Watchdog 库实现文件系统监控
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
```

### 4.2 元数据提取器（Metadata Extractor）

**支持提取的信息：**
- 基础信息：文件名、大小、创建/修改时间、扩展名
- 图片：EXIF数据（拍摄时间、GPS、相机型号、分辨率）
- 文档：作者、标题、关键词、页数
- 视频/音频：时长、编码格式、比特率、艺术家
- Office文档：作者、创建日期、修改历史

### 4.3 内容分析器（Content Analyzer）

**智能分析功能：**

| 文件类型 | 分析方法 | 提取信息 |
|---------|---------|---------|
| **图片** | OCR文字识别 | 图片中的文字内容 |
| **图片** | 图像识别（AI） | 物体、场景、人物识别 |
| **PDF** | 文本提取 | 全文内容 |
| **Office** | 文档解析 | 标题、段落、关键词 |
| **代码文件** | 语法分析 | 编程语言、框架 |

**可选AI增强：**
- 本地模型：使用 CLIP、BLIP 等开源模型
- API服务：Google Vision API、Azure Computer Vision

### 4.4 分类规则引擎（Rule Engine）

**规则类型：**

1. **基于扩展名的规则**
```yaml
rules:
  - name: "文档分类"
    condition:
      extension: [".pdf", ".docx", ".xlsx", ".txt"]
    action:
      category: "Documents"

  - name: "照片分类"
    condition:
      extension: [".jpg", ".png", ".heic", ".raw"]
    action:
      category: "Photos"
```

2. **基于文件名模式的规则**
```yaml
rules:
  - name: "扫描文件识别"
    condition:
      filename_pattern: "^Scan_.*"
    action:
      category: "Scanned_Documents"
      tags: ["scanned"]
```

3. **基于元数据的规则**
```yaml
rules:
  - name: "旧照片归档"
    condition:
      type: "image"
      exif.date_taken: "< 2020-01-01"
    action:
      category: "Photos/Archive"
      tags: ["old", "archive"]
```

4. **基于内容的规则**
```yaml
rules:
  - name: "发票识别"
    condition:
      ocr_text_contains: ["发票", "税号", "金额"]
    action:
      category: "Finance/Invoices"
      tags: ["invoice", "important"]
```

### 4.5 重复文件检测（Duplicate Detector）

**检测策略：**
1. **快速筛选**：先比对文件大小
2. **Hash比对**：使用 MD5/SHA256 计算文件哈希
3. **相似度检测**（图片）：使用感知哈希（pHash）检测相似图片

**处理建议：**
- 保留原始文件，标记重复文件
- 生成重复文件报告供用户审核
- 可选：自动移动到"待删除"文件夹

---

## 五、数据库设计

### 5.1 核心表结构

**files 表（文件索引）**
```sql
CREATE TABLE files (
    id INTEGER PRIMARY KEY,
    file_path TEXT UNIQUE NOT NULL,
    filename TEXT NOT NULL,
    extension TEXT,
    file_size INTEGER,
    file_hash TEXT,
    created_at DATETIME,
    modified_at DATETIME,
    last_scanned DATETIME,
    is_duplicate BOOLEAN DEFAULT 0,
    duplicate_of INTEGER REFERENCES files(id)
);
```

**metadata 表（元数据）**
```sql
CREATE TABLE metadata (
    file_id INTEGER REFERENCES files(id),
    key TEXT NOT NULL,
    value TEXT,
    PRIMARY KEY (file_id, key)
);
```

**categories 表（分类）**
```sql
CREATE TABLE categories (
    id INTEGER PRIMARY KEY,
    name TEXT UNIQUE NOT NULL,
    parent_id INTEGER REFERENCES categories(id),
    color TEXT,
    icon TEXT
);
```

**file_categories 表（文件-分类关联）**
```sql
CREATE TABLE file_categories (
    file_id INTEGER REFERENCES files(id),
    category_id INTEGER REFERENCES categories(id),
    confidence REAL,  -- 分类置信度 0-1
    source TEXT,  -- 'auto' 或 'manual'
    PRIMARY KEY (file_id, category_id)
);
```

**tags 表（标签）**
```sql
CREATE TABLE tags (
    id INTEGER PRIMARY KEY,
    name TEXT UNIQUE NOT NULL
);
```

**file_tags 表（文件-标签关联）**
```sql
CREATE TABLE file_tags (
    file_id INTEGER REFERENCES files(id),
    tag_id INTEGER REFERENCES tags(id),
    PRIMARY KEY (file_id, tag_id)
);
```

---

## 六、配置文件设计

### 6.1 主配置文件 `config.yaml`

```yaml
# 系统配置
system:
  database: "sqlite:///data_organizer.db"
  cache_dir: "./cache"
  log_level: "INFO"

# 扫描配置
scanner:
  watch_directories:
    - "D:\\Documents"
    - "D:\\Photos"
    - "C:\\Users\\YourName\\Downloads"

  exclude_patterns:
    - ".*"  # 隐藏文件
    - "Thumbs.db"
    - "desktop.ini"
    - "*.tmp"
    - "~$*"  # Office临时文件

  scan_interval: 3600  # 秒，完整扫描间隔

# 分析配置
analyzer:
  enable_ocr: true
  ocr_languages: ["chi_sim", "eng"]

  enable_image_recognition: false  # 需要AI模型

  extract_exif: true
  extract_office_metadata: true

  hash_algorithm: "sha256"

# 整理配置
organizer:
  mode: "virtual"  # virtual（符号链接）或 copy（复制）或 move（移动）

  output_directory: "D:\\OrganizedData"

  folder_structure: "multi-dimension"  # 或 "single-tree"

  dimensions:
    - "type"
    - "date"
    - "category"
    - "tags"

# 用户界面
ui:
  enable_web_interface: true
  web_port: 8080
  enable_cli: true
```

### 6.2 分类规则文件 `rules.yaml`

```yaml
# 文件类型分类规则
file_type_rules:
  Documents:
    extensions: [".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"]
    icon: "📄"

  Spreadsheets:
    extensions: [".xls", ".xlsx", ".csv", ".ods"]
    icon: "📊"

  Photos:
    extensions: [".jpg", ".jpeg", ".png", ".gif", ".heic", ".raw", ".cr2"]
    icon: "🖼️"

  Videos:
    extensions: [".mp4", ".avi", ".mov", ".mkv", ".wmv"]
    icon: "🎬"

  Music:
    extensions: [".mp3", ".wav", ".flac", ".aac", ".m4a"]
    icon: "🎵"

  Archives:
    extensions: [".zip", ".rar", ".7z", ".tar", ".gz"]
    icon: "📦"

  Code:
    extensions: [".py", ".js", ".java", ".cpp", ".html", ".css"]
    icon: "💻"

# 自动分类规则
auto_classification_rules:
  - name: "工作文档"
    priority: 10
    conditions:
      - path_contains: ["work", "office", "project"]
      - OR file_contains_text: ["合同", "报告", "会议"]
    actions:
      - set_category: "Work"
      - add_tags: ["work"]

  - name: "个人照片"
    priority: 5
    conditions:
      - file_type: "image"
      - exif_camera_exists: true
    actions:
      - set_category: "Personal/Photos"
      - organize_by_date: true

  - name: "下载文件整理"
    priority: 3
    conditions:
      - path_contains: ["Downloads"]
      - age_days: "> 7"
    actions:
      - set_category: "Downloads/Archive"
      - add_tags: ["old_download"]

  - name: "截图识别"
    priority: 8
    conditions:
      - filename_pattern: "^(Screenshot|屏幕截图).*"
      - file_type: "image"
    actions:
      - set_category: "Screenshots"
      - add_tags: ["screenshot"]
      - extract_text: true

# 智能标签规则
auto_tagging_rules:
  - tag: "important"
    conditions:
      - filename_contains: ["重要", "urgent", "important"]

  - tag: "invoice"
    conditions:
      - ocr_contains: ["发票", "invoice", "税号"]

  - tag: "receipt"
    conditions:
      - ocr_contains: ["收据", "receipt", "购买"]

  - tag: "contract"
    conditions:
      - content_contains: ["合同", "contract", "协议", "agreement"]

  - tag: "family"
    conditions:
      - exif_keywords_contain: ["family", "家庭"]
      - OR path_contains: ["family", "家人"]
```

---

## 七、技术栈推荐

### 7.1 后端技术

| 组件 | 推荐技术 | 说明 |
|-----|---------|------|
| **编程语言** | Python 3.10+ | 跨平台、生态丰富 |
| **数据库** | SQLite（小型）<br>PostgreSQL（企业级） | 轻量级或高性能选择 |
| **ORM** | SQLAlchemy | 数据库抽象层 |
| **文件监控** | watchdog | 实时监控文件系统 |
| **任务队列** | Celery + Redis | 处理异步任务 |
| **图片处理** | Pillow | 读取EXIF、缩略图 |
| **OCR** | pytesseract + Tesseract | 文字识别 |
| **文档解析** | python-docx, PyPDF2, openpyxl | Office和PDF |
| **文件类型检测** | python-magic | MIME类型识别 |
| **哈希计算** | hashlib（内置） | 重复检测 |
| **配置解析** | PyYAML | YAML配置文件 |
| **Web框架** | Flask 或 FastAPI | REST API |

### 7.2 前端技术（可选）

**方案A：桌面应用**
- Electron + React/Vue
- PyQt6（纯Python）

**方案B：Web应用**
- React/Vue.js 前端
- TailwindCSS 样式
- Axios 数据交互

### 7.3 部署方案

**单用户版：**
- 打包为独立可执行文件（PyInstaller）
- Windows: .exe / macOS: .app / Linux: AppImage

**多用户版：**
- Docker 容器化
- Nginx 反向代理
- 支持网络共享存储（NAS）

---

## 八、实施路线图

### Phase 1：核心功能（MVP）
✅ 文件扫描和索引
✅ 基本元数据提取
✅ 简单规则分类
✅ SQLite数据库
✅ 命令行界面

### Phase 2：智能增强
✅ OCR文字识别
✅ 重复文件检测
✅ 实时文件监控
✅ 基础Web界面

### Phase 3：高级功能
✅ AI图像识别
✅ 全文搜索
✅ 多维度虚拟视图
✅ 用户权限管理

### Phase 4：优化和扩展
✅ 性能优化（大规模文件）
✅ 插件系统
✅ 移动端App
✅ 云同步支持

---

## 九、最佳实践建议

### 9.1 对用户友好的设计

1. **初次使用向导**
   - 引导用户选择要扫描的目录
   - 预设常见分类规则模板
   - 提供示例配置

2. **渐进式复杂度**
   - 默认使用简单自动规则
   - 高级用户可自定义YAML规则
   - 专家模式可编写Python插件

3. **可视化反馈**
   - 扫描进度条
   - 分类结果预览（执行前确认）
   - 统计图表（文件类型分布、时间线等）

### 9.2 安全性考虑

- 默认只读模式，不修改原文件
- 重要操作需要二次确认
- 操作日志记录（审计）
- 定期备份数据库
- 隐私保护：敏感文件可标记为"不扫描"

### 9.3 性能优化

- 增量扫描（只处理变化的文件）
- 缓存机制（缩略图、OCR结果）
- 多线程/异步处理
- 大文件跳过或按需处理
- 数据库索引优化

---

## 十、示例使用场景

### 场景1：个人照片整理
```
输入：杂乱的5000张照片
↓
系统自动：
1. 按拍摄时间分类：2020/01_January/, 2020/02_February/...
2. 按地点分类（GPS）：Japan_Trip/, Paris_Vacation/...
3. 检测人脸，按人物分类：Family/, Friends/...
4. 识别重复照片，标记待删除
↓
输出：多维度虚拟视图，用户可按需浏览
```

### 场景2：工作文档管理
```
输入：散落各处的工作文件
↓
系统自动：
1. 识别文档类型：合同、报告、发票...
2. 提取关键信息：客户名称、日期、金额
3. 按项目分类：ProjectA/, ProjectB/...
4. OCR扫描件，建立全文索引
↓
输出：可搜索、可筛选的智能文档库
```

### 场景3：下载文件夹清理
```
输入：混乱的Downloads文件夹
↓
系统自动：
1. 按文件类型分类：软件安装包、文档、图片...
2. 识别临时文件和过期文件
3. 检测重复下载
4. 归档超过30天的文件
↓
输出：清爽的下载文件夹 + 有序的归档区
```

---

## 十一、与现有方案对比

| 方案 | 优点 | 缺点 | 适用场景 |
|-----|------|------|---------|
| **本系统** | 灵活、可定制、开源 | 需要初期开发 | 高级用户、程序员 |
| **Everything（Windows）** | 极速搜索 | 仅搜索，无分类 | 快速查找文件 |
| **TagSpaces** | 跨平台、标签管理 | 手动打标签 | 个人知识管理 |
| **Adobe Bridge** | 专业图片管理 | 仅支持创意文件 | 摄影师、设计师 |
| **Windows文件资源管理器** | 自带、简单 | 功能有限 | 普通用户 |

---

## 十二、总结

这个系统的核心思想是：

1. **不破坏原有结构**：使用虚拟视图而非移动文件
2. **智能而非完全自动**：AI辅助 + 人工审核
3. **多维度组织**：同一文件可从多个角度查看
4. **规则驱动**：用户可自定义，适应不同需求
5. **渐进式使用**：从简单开始，逐步深入

这样的设计能够长期使用，并且适合不同技术水平的用户。
