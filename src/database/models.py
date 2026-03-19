#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""資料庫模型定義"""

from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Boolean, Float, ForeignKey, Table, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker

Base = declarative_base()

# 多對多關聯表
file_categories = Table(
    'file_categories',
    Base.metadata,
    Column('file_id', Integer, ForeignKey('files.id'), primary_key=True),
    Column('category_id', Integer, ForeignKey('categories.id'), primary_key=True),
    Column('confidence', Float, default=1.0),
    Column('source', String(20), default='manual')  # 'auto' 或 'manual'
)

file_tags = Table(
    'file_tags',
    Base.metadata,
    Column('file_id', Integer, ForeignKey('files.id'), primary_key=True),
    Column('tag_id', Integer, ForeignKey('tags.id'), primary_key=True)
)


class File(Base):
    """檔案模型"""
    __tablename__ = 'files'

    id = Column(Integer, primary_key=True)
    file_path = Column(String(1024), unique=True, nullable=False, index=True)
    filename = Column(String(512), nullable=False, index=True)
    extension = Column(String(50), index=True)
    file_size = Column(Integer)  # bytes
    file_hash = Column(String(128), index=True)  # SHA256
    mime_type = Column(String(128))

    created_at = Column(DateTime)
    modified_at = Column(DateTime)
    last_scanned = Column(DateTime, default=datetime.now)

    is_duplicate = Column(Boolean, default=False)
    duplicate_of = Column(Integer, ForeignKey('files.id'), nullable=True)

    # 關聯
    categories = relationship('Category', secondary=file_categories, back_populates='files')
    tags = relationship('Tag', secondary=file_tags, back_populates='files')
    file_metadata = relationship('Metadata', back_populates='file', cascade='all, delete-orphan')

    def __repr__(self):
        return f"<File(id={self.id}, filename='{self.filename}')>"


class Category(Base):
    """分類模型"""
    __tablename__ = 'categories'

    id = Column(Integer, primary_key=True)
    name = Column(String(256), unique=True, nullable=False, index=True)
    parent_id = Column(Integer, ForeignKey('categories.id'), nullable=True)
    color = Column(String(20))
    icon = Column(String(50))

    # 關聯
    files = relationship('File', secondary=file_categories, back_populates='categories')
    parent = relationship('Category', remote_side=[id], backref='children')

    def __repr__(self):
        return f"<Category(id={self.id}, name='{self.name}')>"


class Tag(Base):
    """標籤模型"""
    __tablename__ = 'tags'

    id = Column(Integer, primary_key=True)
    name = Column(String(128), unique=True, nullable=False, index=True)

    # 關聯
    files = relationship('File', secondary=file_tags, back_populates='tags')

    def __repr__(self):
        return f"<Tag(id={self.id}, name='{self.name}')>"


class Metadata(Base):
    """中繼資料模型（鍵值對）"""
    __tablename__ = 'metadata'

    id = Column(Integer, primary_key=True)
    file_id = Column(Integer, ForeignKey('files.id'), nullable=False, index=True)
    key = Column(String(128), nullable=False, index=True)
    value = Column(Text)

    # 關聯
    file = relationship('File', back_populates='file_metadata')

    def __repr__(self):
        return f"<Metadata(file_id={self.file_id}, key='{self.key}')>"


def init_database(db_url: str = 'sqlite:///data_organizer.db'):
    """初始化資料庫"""
    engine = create_engine(db_url, echo=False)
    Base.metadata.create_all(engine)
    return engine


def get_session(engine):
    """取得資料庫 session"""
    Session = sessionmaker(bind=engine)
    return Session()
