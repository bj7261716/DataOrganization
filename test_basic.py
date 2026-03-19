#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""基礎功能測試"""

import sys
import os
from pathlib import Path

# 設定 Windows 編碼
if os.name == 'nt':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# 確保可以導入src模組
sys.path.insert(0, str(Path(__file__).parent))

def test_config_loader():
    """測試設定檔載入器"""
    print("測試 1: 設定檔載入器...")
    from src.utils.config import ConfigLoader, RulesLoader

    try:
        config = ConfigLoader('config.yaml').load()
        print("[OK] 設定檔載入成功")
        print(f"  - 掃描目錄: {len(config['scanner']['watch_directories'])} 個")

        rules = RulesLoader('rules.yaml').load()
        print("[OK] 規則檔載入成功")
        print(f"  - 檔案類型規則: {len(rules['file_type_rules'])} 個")
        print(f"  - 自動分類規則: {len(rules['auto_classification_rules'])} 個")

        return True
    except Exception as e:
        print(f"[FAIL] 失敗: {e}")
        return False


def test_logger():
    """測試日誌系統"""
    print("\n測試 2: 日誌系統...")
    from src.utils.config import ConfigLoader
    from src.utils.logger import setup_logger

    try:
        config = ConfigLoader('config.yaml').load()
        logger = setup_logger(config, verbose=False)
        logger.info("這是測試訊息")
        print("[OK] 日誌系統正常")
        return True
    except Exception as e:
        print(f"[FAIL] 失敗: {e}")
        return False


def test_database():
    """測試資料庫"""
    print("\n測試 3: 資料庫...")
    from src.database.models import init_database, get_session, File, Category, Tag

    try:
        engine = init_database('sqlite:///test_db.db')
        session = get_session(engine)

        # 測試建立記錄
        test_file = File(
            file_path='/test/file.txt',
            filename='file.txt',
            extension='.txt',
            file_size=1024
        )
        session.add(test_file)
        session.commit()

        # 測試查詢
        count = session.query(File).count()
        print(f"[OK] 資料庫正常（測試記錄數: {count}）")

        session.close()
        engine.dispose()

        # 清理測試資料庫
        import time
        time.sleep(0.1)  # 等待檔案鎖定釋放
        try:
            Path('test_db.db').unlink(missing_ok=True)
        except:
            pass  # Windows 檔案鎖定問題，忽略
        return True
    except Exception as e:
        print(f"[FAIL] 失敗: {e}")
        try:
            Path('test_db.db').unlink(missing_ok=True)
        except:
            pass
        return False


def test_scanner():
    """測試檔案掃描器"""
    print("\n測試 4: 檔案掃描器...")
    from src.utils.config import ConfigLoader
    from src.utils.logger import setup_logger
    from src.scanner.file_scanner import FileScanner

    try:
        config = ConfigLoader('config.yaml').load()
        logger = setup_logger(config, verbose=False)

        # 測試掃描當前目錄
        scanner = FileScanner(config, logger)
        files = list(scanner.scan('.'))[:5]  # 只取前5個

        print(f"[OK] 檔案掃描器正常（找到 {len(files)} 個測試檔案）")
        if files:
            print(f"  範例: {files[0]['filename']}")
        return True
    except Exception as e:
        print(f"[FAIL] 失敗: {e}")
        return False


def test_rule_engine():
    """測試規則引擎"""
    print("\n測試 5: 規則引擎...")
    from src.utils.config import ConfigLoader, RulesLoader
    from src.utils.logger import setup_logger
    from src.organizer.rule_engine import RuleEngine

    try:
        config = ConfigLoader('config.yaml').load()
        rules = RulesLoader('rules.yaml').load()
        logger = setup_logger(config, verbose=False)

        engine = RuleEngine(rules, config, logger)

        # 測試分類
        test_file = {
            'filename': 'test.pdf',
            'extension': '.pdf',
            'file_path': '/test/documents/test.pdf'
        }

        result = engine.classify(test_file, {})
        print(f"[OK] 規則引擎正常")
        print(f"  - 分類結果: {result['category']}")
        print(f"  - 標籤: {result['tags']}")
        return True
    except Exception as e:
        print(f"[FAIL] 失敗: {e}")
        return False


if __name__ == '__main__':
    print("="*50)
    print("資料整理系統 - 基礎功能測試")
    print("="*50)

    tests = [
        test_config_loader,
        test_logger,
        test_database,
        test_scanner,
        test_rule_engine,
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            if test():
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"[FAIL] 測試異常: {e}")
            failed += 1

    print("\n" + "="*50)
    print(f"測試結果: {passed} 通過, {failed} 失敗")
    print("="*50)

    if failed == 0:
        print("\n[OK] 所有測試通過！系統已準備就緒。")
        print("\n下一步:")
        print("  1. 編輯 config.yaml 設定掃描目錄")
        print("  2. 執行: python main.py init")
        print("  3. 執行: python main.py scan --dry-run")
        print("  4. 執行: python main.py web")
    else:
        print("\n[FAIL] 部分測試失敗，請檢查錯誤訊息")

    sys.exit(0 if failed == 0 else 1)
