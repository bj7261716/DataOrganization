#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""日誌系統"""

import logging
import sys
from pathlib import Path
from logging.handlers import RotatingFileHandler
from colorama import init, Fore, Style

# 初始化 colorama（Windows 顏色支援）
init()


class ColoredFormatter(logging.Formatter):
    """彩色日誌格式化器"""

    COLORS = {
        'DEBUG': Fore.CYAN,
        'INFO': Fore.GREEN,
        'WARNING': Fore.YELLOW,
        'ERROR': Fore.RED,
        'CRITICAL': Fore.RED + Style.BRIGHT,
    }

    def format(self, record):
        levelname = record.levelname
        if levelname in self.COLORS:
            record.levelname = f"{self.COLORS[levelname]}{levelname}{Style.RESET_ALL}"
        return super().format(record)


def setup_logger(config: dict, verbose: bool = False) -> logging.Logger:
    """設定日誌系統"""

    # 取得設定
    log_level = config.get('system', {}).get('log_level', 'INFO')
    log_file = config.get('system', {}).get('log_file', './logs/organizer.log')

    if verbose:
        log_level = 'DEBUG'

    # 建立logger
    logger = logging.getLogger('DataOrganizer')
    logger.setLevel(getattr(logging, log_level))

    # 清除現有handlers
    logger.handlers.clear()

    # 控制台handler（彩色輸出）
    console_handler = logging.StreamHandler(sys.stdout)
    console_formatter = ColoredFormatter(
        '%(levelname)s - %(message)s'
    )
    console_handler.setFormatter(console_formatter)
    logger.addHandler(console_handler)

    # 檔案handler（不帶顏色）
    log_path = Path(log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    file_handler = RotatingFileHandler(
        log_path,
        maxBytes=10*1024*1024,  # 10MB
        backupCount=5,
        encoding='utf-8'
    )
    file_formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    file_handler.setFormatter(file_formatter)
    logger.addHandler(file_handler)

    return logger
