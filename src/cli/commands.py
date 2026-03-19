#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CLI命令實作"""

import logging
from pathlib import Path
from tqdm import tqdm
from datetime import datetime


def init_command(config: dict, logger: logging.Logger):
    """初始化專案"""
    logger.info("初始化資料整理系統...")

    # 建立必要目錄
    dirs_to_create = [
        'cache',
        'cache/thumbnails',
        'cache/ocr_results',
        'logs',
        'backups',
    ]

    for dir_name in dirs_to_create:
        Path(dir_name).mkdir(parents=True, exist_ok=True)
        logger.info(f"建立目錄: {dir_name}")

    # 初始化資料庫
    from src.database.models import init_database
    db_path = config.get('system', {}).get('database', 'sqlite:///data_organizer.db')
    init_database(db_path)
    logger.info(f"初始化資料庫: {db_path}")

    logger.info("初始化完成！")
    logger.info("下一步: 編輯 config.yaml 設定要掃描的目錄")


def scan_command(config: dict, logger: logging.Logger, dry_run: bool = False):
    """執行檔案掃描"""
    from src.scanner.file_scanner import FileScanner
    from src.analyzer.metadata_extractor import MetadataExtractor
    from src.organizer.rule_engine import RuleEngine
    from src.utils.config import RulesLoader
    from src.database.models import init_database, get_session, File, Category, Tag, Metadata

    if dry_run:
        logger.info("模擬模式：只掃描不儲存")

    # 載入規則
    rules = RulesLoader().load()

    # 建立元件
    scanner = FileScanner(config, logger)
    extractor = MetadataExtractor(config, logger)
    rule_engine = RuleEngine(rules, config, logger)

    # 初始化資料庫
    if not dry_run:
        db_url = config.get('system', {}).get('database', 'sqlite:///data_organizer.db')
        engine = init_database(db_url)
        session = get_session(engine)

    # 掃描檔案
    logger.info("開始掃描檔案...")
    files = list(scanner.scan_all())

    if not files:
        logger.warning("沒有找到任何檔案")
        return

    logger.info(f"開始分析 {len(files)} 個檔案...")

    # 統計資料
    stats = {
        'total': len(files),
        'processed': 0,
        'skipped': 0,
        'categories': {},
        'tags': {}
    }

    # 處理檔案
    for file_info in tqdm(files, desc="分析中"):
        try:
            # 提取中繼資料
            metadata = extractor.extract(file_info['file_path'])

            # 分類
            classification = rule_engine.classify(file_info, metadata)

            # 更新統計
            stats['processed'] += 1

            category = classification.get('category', 'Uncategorized')
            stats['categories'][category] = stats['categories'].get(category, 0) + 1

            for tag in classification.get('tags', []):
                stats['tags'][tag] = stats['tags'].get(tag, 0) + 1

            # 儲存到資料庫
            if not dry_run:
                # 檢查檔案是否已存在
                existing_file = session.query(File).filter_by(
                    file_path=file_info['file_path']
                ).first()

                if existing_file:
                    # 更新現有記錄
                    existing_file.last_scanned = datetime.now()
                    existing_file.file_size = file_info['file_size']
                    existing_file.modified_at = file_info['modified_at']
                else:
                    # 建立新記錄
                    file_obj = File(
                        file_path=file_info['file_path'],
                        filename=file_info['filename'],
                        extension=file_info['extension'],
                        file_size=file_info['file_size'],
                        mime_type=metadata.get('mime_type'),
                        created_at=file_info['created_at'],
                        modified_at=file_info['modified_at'],
                        last_scanned=datetime.now()
                    )
                    session.add(file_obj)
                    session.flush()  # 取得 ID

                    # 新增分類
                    if category:
                        cat_obj = session.query(Category).filter_by(name=category).first()
                        if not cat_obj:
                            cat_obj = Category(name=category)
                            session.add(cat_obj)
                            session.flush()
                        file_obj.categories.append(cat_obj)

                    # 新增標籤
                    for tag_name in classification.get('tags', []):
                        tag_obj = session.query(Tag).filter_by(name=tag_name).first()
                        if not tag_obj:
                            tag_obj = Tag(name=tag_name)
                            session.add(tag_obj)
                            session.flush()
                        file_obj.tags.append(tag_obj)

                    # 新增中繼資料
                    for key, value in metadata.items():
                        if key != 'mime_type':  # mime_type 已存在主表
                            meta_obj = Metadata(
                                file_id=file_obj.id,
                                key=key,
                                value=str(value)
                            )
                            session.add(meta_obj)

                # 每100個檔案提交一次
                if stats['processed'] % 100 == 0:
                    session.commit()

            logger.debug(
                f"{file_info['filename']} -> "
                f"{classification['category']} "
                f"[{', '.join(classification['tags'])}]"
            )

        except Exception as e:
            logger.error(f"處理檔案失敗 {file_info.get('filename')}: {e}")
            stats['skipped'] += 1

    # 最終提交
    if not dry_run:
        session.commit()
        session.close()

    # 顯示統計
    logger.info("\n" + "="*50)
    logger.info("掃描統計")
    logger.info("="*50)
    logger.info(f"總檔案數: {stats['total']}")
    logger.info(f"已處理: {stats['processed']}")
    logger.info(f"跳過: {stats['skipped']}")
    logger.info(f"\n分類分布:")
    for category, count in sorted(stats['categories'].items(), key=lambda x: x[1], reverse=True):
        logger.info(f"  {category}: {count}")
    logger.info(f"\n標籤分布:")
    for tag, count in sorted(stats['tags'].items(), key=lambda x: x[1], reverse=True)[:10]:
        logger.info(f"  #{tag}: {count}")

    logger.info("="*50)
    logger.info("掃描完成")


def stats_command(config: dict, logger: logging.Logger):
    """顯示統計資訊"""
    from src.database.models import init_database, get_session, File, Category, Tag

    db_url = config.get('system', {}).get('database', 'sqlite:///data_organizer.db')
    engine = init_database(db_url)
    session = get_session(engine)

    # 統計資料
    total_files = session.query(File).count()
    total_categories = session.query(Category).count()
    total_tags = session.query(Tag).count()

    # 計算總大小
    total_size = session.query(File).with_entities(
        File.file_size
    ).all()
    total_size_bytes = sum(size[0] or 0 for size in total_size)
    total_size_mb = total_size_bytes / (1024 * 1024)
    total_size_gb = total_size_mb / 1024

    logger.info("\n" + "="*50)
    logger.info("系統統計資訊")
    logger.info("="*50)
    logger.info(f"總檔案數: {total_files:,}")
    logger.info(f"總大小: {total_size_gb:.2f} GB ({total_size_mb:.2f} MB)")
    logger.info(f"分類數: {total_categories}")
    logger.info(f"標籤數: {total_tags}")
    logger.info("="*50)

    session.close()


def search_command(config: dict, logger: logging.Logger, query: str):
    """搜尋檔案"""
    from src.database.models import init_database, get_session, File

    logger.info(f"搜尋: {query}")

    db_url = config.get('system', {}).get('database', 'sqlite:///data_organizer.db')
    engine = init_database(db_url)
    session = get_session(engine)

    # 簡單的檔名搜尋
    results = session.query(File).filter(
        File.filename.like(f'%{query}%')
    ).limit(50).all()

    logger.info(f"\n找到 {len(results)} 個結果：")
    for file in results:
        logger.info(f"  - {file.filename} ({file.file_path})")

    session.close()


def watch_command(config: dict, logger: logging.Logger):
    """啟動即時監控"""
    logger.info("啟動即時監控模式...")
    logger.info("按 Ctrl+C 停止")

    # TODO: 實作檔案系統監控
    import time
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        logger.info("\n停止監控")


def duplicates_command(config: dict, logger: logging.Logger):
    """尋找重複檔案"""
    logger.info("尋找重複檔案...")

    # TODO: 實作重複檔案偵測
    logger.warning("重複檔案偵測功能尚未實作")
