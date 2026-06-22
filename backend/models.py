"""
数据库模型定义
"""
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import 基类


class 考试模型(基类):
    """考试记录表"""
    __tablename__ = "考试"

    编号 = Column(Integer, primary_key=True, autoincrement=True)
    名称 = Column(String(200), nullable=False)
    创建时间 = Column(DateTime, default=datetime.now)
    状态 = Column(String(20), default="进行中")  # 进行中 / 已完成

    成绩列表 = relationship("成绩模型", back_populates="考试", cascade="all, delete-orphan")


class 成绩模型(基类):
    """一维原始成绩表"""
    __tablename__ = "一维成绩"

    编号 = Column(Integer, primary_key=True, autoincrement=True)
    考试编号 = Column(Integer, ForeignKey("考试.编号"), nullable=False)
    年级 = Column(String(20), nullable=False)   # 一年级~六年级
    科目 = Column(String(20), nullable=False)   # 语文/数学/英语/道德与法治/科学
    序号 = Column(Integer, nullable=False)
    姓名 = Column(String(50), nullable=False)
    班级 = Column(String(50), nullable=False)
    分数 = Column(Float, nullable=True)

    考试 = relationship("考试模型", back_populates="成绩列表")

    __table_args__ = (
        UniqueConstraint("考试编号", "年级", "科目", "序号", "姓名", "班级", name="uq_成绩_唯一"),
    )


class 花名册模型(基类):
    """学生花名册表"""
    __tablename__ = "花名册"

    编号 = Column(Integer, primary_key=True, autoincrement=True)
    序号 = Column(Integer, nullable=False)
    姓名 = Column(String(50), nullable=False)
    性别 = Column(String(4), default="男")
    年级 = Column(String(20), nullable=False)
    班级 = Column(String(50), nullable=False)
    是否免考 = Column(Boolean, default=False)

    __table_args__ = (
        UniqueConstraint("姓名", "班级", name="uq_花名册_唯一"),
    )


class 任课信息模型(基类):
    """任课教师信息表"""
    __tablename__ = "任课信息"

    编号 = Column(Integer, primary_key=True, autoincrement=True)
    班级 = Column(String(50), nullable=False, unique=True)
    语文教师 = Column(String(50), default="")
    数学教师 = Column(String(50), default="")
    英语教师 = Column(String(50), default="")
    道法教师 = Column(String(50), default="")
    科学教师 = Column(String(50), default="")
