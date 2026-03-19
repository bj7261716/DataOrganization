#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""檔案掃描器"""

import os
import logging
from pathlib import Path
from typing import List, Dict, Generator
from datetime import datetime
import fnmatch


class FileScanner:
    """檔案系統掃描器"""

    def __init__(self, config: dict, logger: logging.Logger):
        self.config = config
        self.logger = logger
        self.exclude_patterns = config['scanner'].get('exclude_patterns', [])
        self.exclude_dirs = config['scanner'].get('exclude_directories', [])
        self.max_file_size = config['scanner'].get('max_file_size_for_analysis', 100) * 1024 * 1024  # MB to bytes

    def scan(self, directory: str) -> Generator[Dict, None, None]:
        """
        掃描目錄並產生檔案資訊

        Args:
            directory: 要掃描的目錄路徑

        Yields:
            檔案資訊字典
        """
        dir_path = Path(directory)

        if not dir_path.exists():
            self.logger.error(f"目錄不存在: {directory}")
            return

        if not dir_path.is_dir():
            self.logger.error(f"不是目錄: {directory}")
            return

        self.logger.info(f"開始掃描: {directory}")
        file_count = 0

        try:
            for root, dirs, files in os.walk(directory):
                # 過濾排除的目錄（修改 dirs in-place 以避免遞迴進入）
                dirs[:] = [d for d in dirs if not self._should_exclude_dir(d)]

                for filename in files:
                    if self._should_exclude_file(filename):
                        continue

                    file_path = Path(root) / filename

                    try:
                        file_info = self._get_file_info(file_path)
                        file_count += 1

                        if file_count % 100 == 0:
                            self.logger.debug(f"已掃描 {file_count} 個檔案...")

                        yield file_info

                    except PermissionError:
                        self.logger.warning(f"無權限存取: {file_path}")
                    except Exception as e:
                        self.logger.warning(f"無法讀取檔案 {file_path}: {e}")
                        continue

        except Exception as e:
            self.logger.error(f"掃描目錄時發生錯誤: {e}")

        self.logger.info(f"掃描完成，共 {file_count} 個檔案")

    def _get_file_info(self, file_path: Path) -> Dict:
        """取得檔案基本資訊"""
        stat = file_path.stat()

        return {
            'file_path': str(file_path.absolute()),
            'filename': file_path.name,
            'extension': file_path.suffix.lower(),
            'file_size': stat.st_size,
            'created_at': datetime.fromtimestamp(stat.st_ctime),
            'modified_at': datetime.fromtimestamp(stat.st_mtime),
            'parent_dir': str(file_path.parent),
        }

    def _should_exclude_file(self, filename: str) -> bool:
        """判斷檔案是否應被排除"""
        for pattern in self.exclude_patterns:
            if fnmatch.fnmatch(filename, pattern):
                return True
        return False

    def _should_exclude_dir(self, dirname: str) -> bool:
        """判斷目錄是否應被排除"""
        return dirname in self.exclude_dirs

    def scan_all(self) -> Generator[Dict, None, None]:
        """掃描所有設定的目錄"""
        watch_dirs = self.config['scanner']['watch_directories']

        for directory in watch_dirs:
            yield from self.scan(directory)
