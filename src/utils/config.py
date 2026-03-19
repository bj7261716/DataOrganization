#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""設定檔載入器"""

import yaml
from pathlib import Path
from typing import Dict, Any


class ConfigLoader:
    """YAML設定檔載入器"""

    def __init__(self, config_path: str = 'config.yaml'):
        self.config_path = Path(config_path)

    def load(self) -> Dict[str, Any]:
        """載入設定檔"""
        if not self.config_path.exists():
            raise FileNotFoundError(
                f"設定檔不存在: {self.config_path}\n"
                f"請先執行: copy config.example.yaml config.yaml"
            )

        with open(self.config_path, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f)

        # 驗證必要欄位
        self._validate_config(config)

        # 設定預設值
        config = self._set_defaults(config)

        return config

    def _validate_config(self, config: Dict) -> None:
        """驗證設定檔格式"""
        required_sections = ['system', 'scanner', 'analyzer', 'organizer']

        for section in required_sections:
            if section not in config:
                raise ValueError(f"設定檔缺少必要區段: {section}")

        # 驗證掃描目錄
        if not config['scanner'].get('watch_directories'):
            raise ValueError("scanner.watch_directories 不能為空")

        # 驗證目錄存在
        for directory in config['scanner']['watch_directories']:
            if not Path(directory).exists():
                print(f"警告: 目錄不存在: {directory}")

    def _set_defaults(self, config: Dict) -> Dict:
        """設定預設值"""
        # System defaults
        config['system'].setdefault('log_level', 'INFO')
        config['system'].setdefault('cache_dir', './cache')
        config['system'].setdefault('max_workers', 4)

        # Scanner defaults
        config['scanner'].setdefault('exclude_patterns', [])
        config['scanner'].setdefault('exclude_directories', [])
        config['scanner'].setdefault('enable_realtime_watch', False)

        # Analyzer defaults
        config['analyzer'].setdefault('enable_ocr', False)
        config['analyzer'].setdefault('enable_image_recognition', False)
        config['analyzer'].setdefault('extract_exif', True)
        config['analyzer'].setdefault('enable_hash_calculation', True)
        config['analyzer'].setdefault('hash_algorithm', 'sha256')

        # Organizer defaults
        config['organizer'].setdefault('mode', 'virtual')
        config['organizer'].setdefault('folder_structure', 'multi-dimension')

        # UI defaults
        config.setdefault('ui', {})
        config['ui'].setdefault('enable_web_interface', True)
        config['ui'].setdefault('web_host', '127.0.0.1')
        config['ui'].setdefault('web_port', 8080)

        return config


class RulesLoader:
    """規則檔載入器"""

    def __init__(self, rules_path: str = 'rules.yaml'):
        self.rules_path = Path(rules_path)

    def load(self) -> Dict[str, Any]:
        """載入規則檔"""
        if not self.rules_path.exists():
            print(f"警告: 找不到規則檔 {self.rules_path}，使用預設規則")
            return self._get_default_rules()

        with open(self.rules_path, 'r', encoding='utf-8') as f:
            rules = yaml.safe_load(f)

        # 確保必要的鍵存在
        rules.setdefault('file_type_rules', {})
        rules.setdefault('auto_classification_rules', [])
        rules.setdefault('auto_tagging_rules', [])

        return rules

    def _get_default_rules(self) -> Dict:
        """預設規則"""
        return {
            'file_type_rules': {
                'Documents': {
                    'extensions': ['.pdf', '.doc', '.docx', '.txt'],
                },
                'Photos': {
                    'extensions': ['.jpg', '.jpeg', '.png', '.gif'],
                },
                'Videos': {
                    'extensions': ['.mp4', '.avi', '.mov', '.mkv'],
                },
            },
            'auto_classification_rules': [],
            'auto_tagging_rules': []
        }
