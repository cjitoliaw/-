"""
数据库配置 - 本地开发用SQLite，生产环境用PostgreSQL (Supabase)
通过环境变量 DATABASE_URL 切换
"""
import os
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker, DeclarativeBase

数据库路径 = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "成绩统计.db")
数据库URL = os.environ.get("DATABASE_URL")

if 数据库URL:
    # 生产环境：PostgreSQL (Supabase)
    引擎 = create_engine(数据库URL)
else:
    # 开发环境：SQLite
    os.makedirs(os.path.dirname(数据库路径), exist_ok=True)
    数据库URL = f"sqlite:///{数据库路径}"
    引擎 = create_engine(数据库URL, connect_args={"check_same_thread": False}, echo=False)

    @event.listens_for(引擎, "connect")
    def _启用外键(连接, _):
        连接.execute("PRAGMA foreign_keys = ON")

会话工厂 = sessionmaker(bind=引擎, autocommit=False, autoflush=False)

class 基类(DeclarativeBase):
    pass

def 获取会话():
    会话 = 会话工厂()
    try:
        yield 会话
    finally:
        会话.close()

def 创建所有表():
    基类.metadata.create_all(bind=引擎)
