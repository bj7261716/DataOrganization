#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""中繼資料提取器"""

import logging
from pathlib import Path
from typing import Dict, Optional

try:
    from PIL import Image
    from PIL.ExifTags import TAGS
    PILLOW_AVAILABLE = True
except ImportError:
    PILLOW_AVAILABLE = False

try:
    import magic
    MAGIC_AVAILABLE = True
except ImportError:
    MAGIC_AVAILABLE = False


class MetadataExtractor:
    """中繼資料提取器"""

    def __init__(self, config: dict, logger: logging.Logger):
        self.config = config
        self.logger = logger

    def extract(self, file_path: str) -> Dict:
        """
        提取檔案中繼資料

        Args:
            file_path: 檔案路徑

        Returns:
            中繼資料字典
        """
        path = Path(file_path)
        metadata = {}

        # MIME類型
        mime_type = self._get_mime_type(path)
        if mime_type:
            metadata['mime_type'] = mime_type

        # 根據檔案類型提取特定中繼資料
        if self._is_image(path) and self.config['analyzer'].get('extract_exif', True):
            exif_data = self._extract_image_metadata(path)
            metadata.update(exif_data)

        return metadata

    def _get_mime_type(self, path: Path) -> Optional[str]:
        """取得MIME類型"""
        if not MAGIC_AVAILABLE:
            # 簡單的副檔名對應
            mime_map = {
                '.jpg': 'image/jpeg',
                '.jpeg': 'image/jpeg',
                '.png': 'image/png',
                '.gif': 'image/gif',
                '.pdf': 'application/pdf',
                '.txt': 'text/plain',
                '.docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
                '.xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
                '.mp4': 'video/mp4',
                '.mp3': 'audio/mpeg',
            }
            return mime_map.get(path.suffix.lower(), 'application/octet-stream')

        try:
            mime = magic.Magic(mime=True)
            return mime.from_file(str(path))
        except Exception as e:
            self.logger.debug(f"無法取得MIME類型 {path}: {e}")
            return None

    def _is_image(self, path: Path) -> bool:
        """判斷是否為圖片"""
        image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.heic', '.raw', '.cr2', '.nef'}
        return path.suffix.lower() in image_extensions

    def _extract_image_metadata(self, path: Path) -> Dict:
        """提取圖片EXIF資料"""
        if not PILLOW_AVAILABLE:
            return {}

        try:
            image = Image.open(path)
            exif_data = image._getexif()

            if not exif_data:
                return {}

            metadata = {}
            for tag_id, value in exif_data.items():
                tag = TAGS.get(tag_id, tag_id)
                # 只保留常用的EXIF欄位
                if tag in ['DateTime', 'DateTimeOriginal', 'Model', 'Make', 'Software',
                          'ImageWidth', 'ImageHeight', 'Orientation']:
                    metadata[f'exif_{tag}'] = str(value)

            return metadata

        except Exception as e:
            self.logger.debug(f"無法提取EXIF {path}: {e}")
            return {}
