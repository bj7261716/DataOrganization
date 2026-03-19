#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
通用自動資料整理系統 - 主程式
"""

import sys
import argparse
from pathlib import Path

# 確保可以導入src模組
sys.path.insert(0, str(Path(__file__).parent))


def main():
    """主程式進入點"""
    parser = argparse.ArgumentParser(
        description='通用自動資料整理系統',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
使用範例:
  python main.py scan                    # 執行一次性掃描
  python main.py watch                   # 啟動即時監控
  python main.py web                     # 啟動Web介面
  python main.py search "關鍵字"         # 搜尋檔案
  python main.py duplicates              # 尋找重複檔案
  python main.py stats                   # 顯示統計資訊
        '''
    )

    parser.add_argument(
        'command',
        choices=['scan', 'watch', 'web', 'search', 'duplicates', 'stats', 'init'],
        help='要執行的命令'
    )

    parser.add_argument(
        'args',
        nargs='*',
        help='命令參數'
    )

    parser.add_argument(
        '--config',
        default='config.yaml',
        help='設定檔路徑 (預設: config.yaml)'
    )

    parser.add_argument(
        '--verbose',
        '-v',
        action='store_true',
        help='顯示詳細輸出'
    )

    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='模擬執行，不實際修改檔案'
    )

    args = parser.parse_args()

    # 載入設定
    from src.utils.config import ConfigLoader
    from src.utils.logger import setup_logger

    try:
        config = ConfigLoader(args.config).load()
        logger = setup_logger(config, verbose=args.verbose)

        logger.info(f"==> 啟動資料整理系統...")
        logger.info(f"-- 載入設定檔: {args.config}")

    except FileNotFoundError:
        print(f"[錯誤] 錯誤: 找不到設定檔 '{args.config}'")
        print(f"[提示] 提示: 請先複製 config.example.yaml 為 config.yaml")
        sys.exit(1)
    except Exception as e:
        print(f"[錯誤] 載入設定檔失敗: {e}")
        sys.exit(1)

    # 執行命令
    try:
        if args.command == 'init':
            from src.cli.commands import init_command
            init_command(config, logger)

        elif args.command == 'scan':
            from src.cli.commands import scan_command
            scan_command(config, logger, dry_run=args.dry_run)

        elif args.command == 'watch':
            from src.cli.commands import watch_command
            watch_command(config, logger)

        elif args.command == 'web':
            from src.web.app import create_app
            app = create_app(config)
            host = config.get('ui', {}).get('web_host', '0.0.0.0')
            port = 5000  # 使用 5000 與前端統一
            logger.info(f"-- 啟動Web介面: http://localhost:{port}")
            app.run(host=host, port=port, debug=config.get('ui', {}).get('web_debug', False))

        elif args.command == 'search':
            from src.cli.commands import search_command
            if not args.args:
                print("[錯誤] 錯誤: 請提供搜尋關鍵字")
                print("[提示] 範例: python main.py search \"我的文件\"")
                sys.exit(1)
            search_command(config, logger, ' '.join(args.args))

        elif args.command == 'duplicates':
            from src.cli.commands import duplicates_command
            duplicates_command(config, logger)

        elif args.command == 'stats':
            from src.cli.commands import stats_command
            stats_command(config, logger)

    except KeyboardInterrupt:
        logger.info("\n== 使用者中斷，正在退出...")
        sys.exit(0)
    except Exception as e:
        logger.error(f"[錯誤] 執行失敗: {e}", exc_info=True)
        sys.exit(1)


if __name__ == '__main__':
    main()
