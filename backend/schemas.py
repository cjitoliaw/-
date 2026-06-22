"""
Pydantic 数据校验模型
"""
from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class 考试创建(BaseModel):
    名称: str

class 考试响应(BaseModel):
    编号: int
    名称: str
    创建时间: datetime
    状态: str

    model_config = {"from_attributes": True}


class 成绩上传行(BaseModel):
    年级: str
    科目: str
    序号: int
    姓名: str
    班级: str
    分数: Optional[float] = None

class 成绩批量上传(BaseModel):
    成绩列表: list[成绩上传行]

class 成绩响应(BaseModel):
    编号: int
    考试编号: int
    年级: str
    科目: str
    序号: int
    姓名: str
    班级: str
    分数: Optional[float]

    model_config = {"from_attributes": True}


class 汇总行响应(BaseModel):
    标签: str
    班级名: str
    年级: str
    语文均分: float
    语文均差: float
    语文优秀率: str
    语文及格率: str
    语文低分率: str
    语文排名: int
    语文最高分: float
    语文最低分: float
    语文任课教师: str
    数学均分: float
    数学均差: float
    数学优秀率: str
    数学及格率: str
    数学低分率: str
    数学排名: int
    数学最高分: float
    数学最低分: float
    数学任课教师: str
    英语均分: float
    英语均差: float
    英语优秀率: str
    英语及格率: str
    英语低分率: str
    英语排名: int
    英语最高分: float
    英语最低分: float
    英语任课教师: str
    道法均分: float
    道法均差: float
    道法优秀率: str
    道法及格率: str
    道法低分率: str
    道法排名: int
    道法最高分: float
    道法最低分: float
    道法任课教师: str
    科学均分: float
    科学均差: float
    科学优秀率: str
    科学及格率: str
    科学低分率: str
    科学排名: int
    科学最高分: float
    科学最低分: float
    科学任课教师: str


class 学生成绩响应(BaseModel):
    班级: str
    序号: int
    姓名: str
    语文: Optional[float]
    数学: Optional[float]
    英语: Optional[float]
    道德与法治: Optional[float]
    科学: Optional[float]
    总分: float
    班级名次: int
    年级名次: int


class 十佳响应(BaseModel):
    序号: int
    年级: str
    班级: str
    姓名: str
    总分: float
    班级名次: int
    年级名次: int


class 花名册创建(BaseModel):
    序号: int
    姓名: str
    性别: str = "男"
    年级: str
    班级: str
    是否免考: bool = False

class 花名册响应(BaseModel):
    编号: int
    序号: int
    姓名: str
    性别: str
    年级: str
    班级: str
    是否免考: bool

    model_config = {"from_attributes": True}


class 任课信息更新(BaseModel):
    班级: str
    语文教师: str = ""
    数学教师: str = ""
    英语教师: str = ""
    道法教师: str = ""
    科学教师: str = ""

class 任课信息响应(BaseModel):
    编号: int
    班级: str
    语文教师: str
    数学教师: str
    英语教师: str
    道法教师: str
    科学教师: str

    model_config = {"from_attributes": True}
