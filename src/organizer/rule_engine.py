#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""規則引擎"""

import logging
import re
from typing import Dict, List, Optional
from pathlib import Path


class RuleEngine:
    """分類規則引擎"""

    def __init__(self, rules: dict, config: dict, logger: logging.Logger):
        self.rules = rules
        self.config = config
        self.logger = logger

    def classify(self, file_info: Dict, metadata: Dict) -> Dict:
        """
        根據規則分類檔案

        Args:
            file_info: 檔案基本資訊
            metadata: 中繼資料

        Returns:
            分類結果 {'category': ..., 'tags': [...], 'confidence': ...}
        """
        result = {
            'category': None,
            'tags': [],
            'confidence': 0.0
        }

        # 1. 基於檔案類型的分類
        file_type_category = self._classify_by_file_type(file_info)
        if file_type_category:
            result['category'] = file_type_category
            result['confidence'] = 0.9

        # 2. 執行自動分類規則（優先級高的會覆蓋）
        for rule in sorted(
            self.rules.get('auto_classification_rules', []),
            key=lambda r: r.get('priority', 0),
            reverse=False  # 優先級低的先執行，高的後覆蓋
        ):
            if not rule.get('enabled', True):
                continue

            if self._match_rule(rule, file_info, metadata):
                # 應用規則動作
                actions = rule.get('actions', [])
                for action in actions:
                    if 'set_category' in action:
                        result['category'] = action['set_category']
                        result['confidence'] = rule.get('confidence', 0.8)

                    if 'add_tags' in action:
                        tags = action['add_tags']
                        if isinstance(tags, str):
                            tags = [tags]
                        for tag in tags:
                            if tag not in result['tags']:
                                result['tags'].append(tag)

        # 3. 執行自動標籤規則
        for tag_rule in self.rules.get('auto_tagging_rules', []):
            if not tag_rule.get('enabled', True):
                continue

            if self._match_rule(tag_rule, file_info, metadata):
                tag = tag_rule.get('tag')
                if tag and tag not in result['tags']:
                    result['tags'].append(tag)

        return result

    def _classify_by_file_type(self, file_info: Dict) -> Optional[str]:
        """根據副檔名分類"""
        extension = file_info.get('extension', '').lower()

        for category, rule in self.rules.get('file_type_rules', {}).items():
            extensions = rule.get('extensions', [])
            if extension in extensions:
                return category

        return None

    def _match_rule(self, rule: Dict, file_info: Dict, metadata: Dict) -> bool:
        """檢查規則是否匹配"""
        conditions = rule.get('conditions', {})

        # 處理 any_of 條件（任一符合即可）
        if 'any_of' in conditions:
            return any(
                self._check_condition(cond, file_info, metadata)
                for cond in conditions['any_of']
            )

        # 處理 all_of 條件（全部符合）
        if 'all_of' in conditions:
            return all(
                self._check_condition(cond, file_info, metadata)
                for cond in conditions['all_of']
            )

        # 處理單一條件（向後相容）
        if isinstance(conditions, list):
            # 如果是列表，預設為 any_of
            return any(
                self._check_condition(cond, file_info, metadata)
                for cond in conditions
            )

        return self._check_condition(conditions, file_info, metadata)

    def _check_condition(self, condition: Dict, file_info: Dict, metadata: Dict) -> bool:
        """檢查單一條件"""

        # 處理 OR 條件
        if list(condition.keys())[0].startswith('OR '):
            # 移除 'OR ' 前綴
            actual_condition = {k.replace('OR ', ''): v for k, v in condition.items()}
            # OR 邏輯已在上層處理，這裡直接檢查
            condition = actual_condition

        # 檢查路徑包含
        if 'path_contains' in condition:
            file_path = file_info.get('file_path', '').lower()
            keywords = condition['path_contains']
            if isinstance(keywords, str):
                keywords = [keywords]
            return any(keyword.lower() in file_path for keyword in keywords)

        # 檢查檔名包含
        if 'filename_contains' in condition:
            filename = file_info.get('filename', '').lower()
            keywords = condition['filename_contains']
            if isinstance(keywords, str):
                keywords = [keywords]
            return any(keyword.lower() in filename for keyword in keywords)

        # 檢查檔名模式（正則表達式）
        if 'filename_pattern' in condition:
            filename = file_info.get('filename', '')
            pattern = condition['filename_pattern']
            return bool(re.match(pattern, filename, re.IGNORECASE))

        # 檢查檔案類型
        if 'file_type' in condition:
            category = self._classify_by_file_type(file_info)
            expected_type = condition['file_type']
            return category and category.lower() == expected_type.lower()

        # 檢查 EXIF 資料存在
        if 'has_exif_data' in condition:
            has_exif = any(key.startswith('exif_') for key in metadata.keys())
            return has_exif == condition['has_exif_data']

        # 檢查 EXIF 相機存在
        if 'exif_camera_exists' in condition:
            has_camera = 'exif_Model' in metadata or 'exif_Make' in metadata
            return has_camera == condition['exif_camera_exists']

        # 檢查檔案年齡（天數）
        if 'age_days' in condition:
            from datetime import datetime, timedelta
            age_condition = condition['age_days']
            modified_at = file_info.get('modified_at')

            if not modified_at:
                return False

            age_days = (datetime.now() - modified_at).days

            # 解析條件（如 "> 7", "< 30"）
            if isinstance(age_condition, str):
                match = re.match(r'([<>]=?)\s*(\d+)', age_condition)
                if match:
                    operator, value = match.groups()
                    value = int(value)

                    if operator == '>':
                        return age_days > value
                    elif operator == '>=':
                        return age_days >= value
                    elif operator == '<':
                        return age_days < value
                    elif operator == '<=':
                        return age_days <= value

            return False

        # 未知條件
        return False
