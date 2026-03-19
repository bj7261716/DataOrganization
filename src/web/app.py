#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Web 應用程式"""

from flask import Flask, render_template, jsonify, request
from pathlib import Path


def create_app(config: dict):
    """建立 Flask 應用程式"""

    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'dev-secret-key-change-in-production'

    # 啟用 CORS
    from flask_cors import CORS
    CORS(app)

    # 設定
    db_url = config.get('system', {}).get('database', 'sqlite:///data_organizer.db')

    @app.route('/')
    def index():
        """首頁"""
        return render_template('index.html')

    @app.route('/api/stats')
    def api_stats():
        """API: 取得統計資料"""
        from src.database.models import init_database, get_session, File, Category, Tag
        from sqlalchemy import func

        engine = init_database(db_url)
        session = get_session(engine)

        total_files = session.query(File).count()
        total_categories = session.query(Category).count()
        total_tags = session.query(Tag).count()

        # 計算總大小
        total_size = session.query(File).with_entities(File.file_size).all()
        total_size_bytes = sum(size[0] or 0 for size in total_size)

        # 檔案類型分布
        file_type_dist = {}
        extensions = session.query(File.extension, func.count(File.id)).group_by(File.extension).all()

        # 分類成主要類型
        for ext, count in extensions:
            ext_lower = (ext or '').lower()
            if ext_lower in ['.txt', '.doc', '.docx', '.pdf', '.xls', '.xlsx', '.ppt', '.pptx']:
                file_type_dist['文件'] = file_type_dist.get('文件', 0) + count
            elif ext_lower in ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp']:
                file_type_dist['圖片'] = file_type_dist.get('圖片', 0) + count
            elif ext_lower in ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv']:
                file_type_dist['影片'] = file_type_dist.get('影片', 0) + count
            elif ext_lower in ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma']:
                file_type_dist['音訊'] = file_type_dist.get('音訊', 0) + count
            else:
                file_type_dist['其他'] = file_type_dist.get('其他', 0) + count

        # 分類分布
        category_dist = {}
        from src.database.models import file_categories
        cat_counts = session.query(Category.name, func.count(file_categories.c.file_id))\
            .join(file_categories, Category.id == file_categories.c.category_id)\
            .group_by(Category.name).all()

        for cat_name, count in cat_counts:
            category_dist[cat_name] = count

        # 取得最近的檔案
        recent_files = session.query(File).order_by(
            File.last_scanned.desc()
        ).limit(10).all()

        session.close()

        return jsonify({
            'total_files': total_files,
            'total_size': total_size_bytes,
            'total_categories': total_categories,
            'total_tags': total_tags,
            'file_type_distribution': file_type_dist,
            'category_distribution': category_dist,
            'recent_files': [
                {
                    'filename': f.filename,
                    'file_path': f.file_path,
                    'file_size': f.file_size,
                    'modified_at': f.modified_at.isoformat() if f.modified_at else None
                }
                for f in recent_files
            ]
        })

    @app.route('/api/search')
    def api_search():
        """API: 搜尋檔案"""
        from src.database.models import init_database, get_session, File

        query = request.args.get('q', '')
        if not query:
            return jsonify({'results': []})

        engine = init_database(db_url)
        session = get_session(engine)

        results = session.query(File).filter(
            File.filename.like(f'%{query}%')
        ).limit(50).all()

        session.close()

        return jsonify({
            'results': [
                {
                    'id': f.id,
                    'filename': f.filename,
                    'file_path': f.file_path,
                    'file_size': f.file_size,
                    'extension': f.extension
                }
                for f in results
            ]
        })

    @app.route('/api/scan', methods=['POST'])
    def api_scan():
        """API: 掃描檔案系統"""
        from src.database.models import init_database, get_session, File
        from src.scanner.file_scanner import FileScanner
        from src.utils.logger import setup_logger
        from datetime import datetime

        data = request.get_json()
        scan_path = data.get('path', '')

        if not scan_path:
            return jsonify({'error': '請提供掃描路徑'}), 400

        # 初始化
        logger = setup_logger(config)
        scanner = FileScanner(config, logger)
        engine = init_database(db_url)
        session = get_session(engine)

        try:
            file_count = 0
            new_files = 0
            updated_files = 0

            # 掃描檔案
            for file_info in scanner.scan(scan_path):
                file_count += 1

                # 檢查檔案是否已存在
                existing_file = session.query(File).filter_by(
                    file_path=file_info['file_path']
                ).first()

                if existing_file:
                    # 更新現有檔案
                    existing_file.file_size = file_info['file_size']
                    existing_file.modified_at = file_info['modified_at']
                    existing_file.last_scanned = datetime.now()
                    updated_files += 1
                else:
                    # 新增檔案
                    new_file = File(
                        file_path=file_info['file_path'],
                        filename=file_info['filename'],
                        extension=file_info['extension'],
                        file_size=file_info['file_size'],
                        created_at=file_info['created_at'],
                        modified_at=file_info['modified_at'],
                        last_scanned=datetime.now()
                    )
                    session.add(new_file)
                    new_files += 1

                # 每 100 個檔案提交一次
                if file_count % 100 == 0:
                    session.commit()

            # 最後提交
            session.commit()

            return jsonify({
                'success': True,
                'total_scanned': file_count,
                'new_files': new_files,
                'updated_files': updated_files
            })

        except Exception as e:
            session.rollback()
            logger.error(f'掃描失敗: {e}')
            return jsonify({'error': str(e)}), 500
        finally:
            session.close()

    return app
