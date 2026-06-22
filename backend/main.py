"""
成绩统计系统 - FastAPI 后端主入口
运行方式: .venv/Scripts/python.exe -m backend.main
或: .venv/Scripts/uvicorn.exe backend.main:app --reload
"""
from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, Request
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import Optional
import pandas as pd
import io

from .database import 创建所有表, 获取会话, 引擎
from . import models, schemas
from .services import 成绩计算

app = FastAPI(title="成绩统计系统", version="1.0.0")

# CORS - 允许前端跨域
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def 启动初始化():
    创建所有表()


# ==================== 考试管理 ====================

@app.get("/api/exams", response_model=list[schemas.考试响应])
def 获取考试列表(会话: Session = Depends(获取会话)):
    """获取所有考试记录"""
    return 会话.query(models.考试模型).order_by(models.考试模型.创建时间.desc()).all()


@app.post("/api/exams", response_model=schemas.考试响应)
def 创建考试(data: schemas.考试创建, 会话: Session = Depends(获取会话)):
    """新建考试"""
    exam = models.考试模型(名称=data.名称)
    会话.add(exam)
    会话.commit()
    会话.refresh(exam)
    return exam


@app.delete("/api/exams/{eid}")
def 删除考试(eid: int, 会话: Session = Depends(获取会话)):
    """删除考试及关联成绩"""
    考试编号 = eid
    exam = 会话.query(models.考试模型).filter(models.考试模型.编号 == 考试编号).first()
    if not exam:
        raise HTTPException(404, "考试不存在")
    会话.delete(exam)
    会话.commit()
    return {"ok": True}


# ==================== 成绩上传 ====================

@app.post("/api/exams/{eid}/scores/batch")
async def 批量上传成绩(eid: int, request: Request, 会话: Session = Depends(获取会话)):
    """批量上传一维成绩数据"""
    import json
    body = await request.json()
    成绩列表 = body.get("成绩列表", [])
    考试编号 = eid

    exam = 会话.query(models.考试模型).filter(models.考试模型.编号 == 考试编号).first()
    if not exam:
        raise HTTPException(404, "考试不存在")

    已处理 = 0
    已跳过 = 0
    for item in 成绩列表:
        分数 = item.get("分数")
        if 分数 is None:
            已跳过 += 1
            continue
        已有 = 会话.query(models.成绩模型).filter(
            models.成绩模型.考试编号 == 考试编号,
            models.成绩模型.年级 == item["年级"],
            models.成绩模型.科目 == item["科目"],
            models.成绩模型.序号 == item["序号"],
            models.成绩模型.姓名 == item["姓名"],
            models.成绩模型.班级 == item["班级"],
        ).first()
        if 已有:
            已有.分数 = 分数
        else:
            会话.add(models.成绩模型(
                考试编号=考试编号, 年级=item["年级"], 科目=item["科目"],
                序号=item["序号"], 姓名=item["姓名"], 班级=item["班级"], 分数=分数,
        ))
        已处理 += 1

    会话.commit()
    return {"已处理": 已处理, "已跳过": 已跳过}


@app.post("/api/exams/{eid}/scores/upload-excel")
async def 上传Excel成绩(eid: int, file: UploadFile = File(...), 会话: Session = Depends(获取会话)):
    """上传Excel文件，自动解析年级和科目（文件名格式：年级+科目.xlsx，如 '一语文.xlsx'）"""
    考试编号 = eid
    exam = 会话.query(models.考试模型).filter(models.考试模型.编号 == 考试编号).first()
    if not exam:
        raise HTTPException(404, "考试不存在")

    content = await file.read()
    filename = file.filename or ""

    # 从文件名解析年级和科目
    if len(filename) >= 3:
        年级 = filename[0] + "年级"
        科目 = 成绩计算.规范科目名(filename[1:3])
    else:
        年级 = "未知年级"
        科目 = "未知科目"

    try:
        df = pd.read_excel(io.BytesIO(content), engine="openpyxl")
    except Exception as e:
        raise HTTPException(400, f"Excel解析失败: {e}")

    已处理 = 0
    for _, row in df.iterrows():
        if len(row) < 3:
            continue
        try:
            序号 = int(row.iloc[0])
            姓名 = str(row.iloc[1]).strip()
            分数 = float(row.iloc[2])
            班级 = str(row.iloc[3]) if len(row) >= 4 and pd.notna(row.iloc[3]) else str(row.iloc[0])[:0]
        except (ValueError, TypeError):
            continue

        # 如果Excel有班级列（第4列），使用它；否则尝试从工作表名获取（单文件处理）
        班级名 = row.iloc[3] if len(row) >= 4 and pd.notna(row.iloc[3]) else filename.replace('.xlsx', '').replace('.xls', '')

        已有 = 会话.query(models.成绩模型).filter(
            models.成绩模型.考试编号 == 考试编号,
            models.成绩模型.年级 == 年级,
            models.成绩模型.科目 == 科目,
            models.成绩模型.序号 == 序号,
            models.成绩模型.姓名 == 姓名,
        ).first()
        if not 已有:
            会话.add(models.成绩模型(
                考试编号=考试编号, 年级=年级, 科目=科目,
                序号=序号, 姓名=姓名, 班级=str(班级名), 分数=分数,
            ))
            已处理 += 1

    会话.commit()
    return {"文件名": filename, "已处理": 已处理, "年级": 年级, "科目": 科目}


# ==================== 成绩统计 ====================

@app.get("/api/exams/{eid}/summary")
def 获取成绩汇总(eid: int, 会话: Session = Depends(获取会话)):
    """获取成绩汇总表"""
    return 成绩计算.计算汇总(会话, eid)


@app.get("/api/exams/{eid}/students")
def 获取学生成绩(eid: int, 会话: Session = Depends(获取会话)):
    """获取学生成绩二维表（含总分和排名）"""
    return 成绩计算.计算二维表(会话, eid)


@app.get("/api/exams/{eid}/top10")
def 获取十佳(eid: int, 会话: Session = Depends(获取会话)):
    """获取年级前十和班级前五"""
    return 成绩计算.计算十佳(会话, eid)


@app.get("/api/exams/{eid}/classes/{grade}")
def 获取分班数据(eid: int, grade: str, 会话: Session = Depends(获取会话)):
    """按年级获取分班数据"""
    return 成绩计算.按年级分班数据(会话, eid, grade)


# ==================== 花名册管理 ====================

@app.get("/api/roster", response_model=list[schemas.花名册响应])
def 获取花名册(会话: Session = Depends(获取会话)):
    return 会话.query(models.花名册模型).all()


@app.post("/api/roster", response_model=schemas.花名册响应)
def 添加花名册学生(data: schemas.花名册创建, 会话: Session = Depends(获取会话)):
    student = models.花名册模型(**data.model_dump())
    会话.add(student)
    会话.commit()
    会话.refresh(student)
    return student


@app.delete("/api/roster/{sid}")
def 删除花名册学生(sid: int, 会话: Session = Depends(获取会话)):
    student = 会话.query(models.花名册模型).filter(models.花名册模型.编号 == sid).first()
    if not student:
        raise HTTPException(404, "学生不存在")
    会话.delete(student)
    会话.commit()
    return {"ok": True}


# ==================== 任课信息 ====================

@app.get("/api/teachers", response_model=list[schemas.任课信息响应])
def 获取任课信息(会话: Session = Depends(获取会话)):
    return 会话.query(models.任课信息模型).all()


@app.post("/api/teachers")
def 更新任课信息(data: schemas.任课信息更新, 会话: Session = Depends(获取会话)):
    existing = 会话.query(models.任课信息模型).filter(models.任课信息模型.班级 == data.班级).first()
    if existing:
        for key, val in data.model_dump(exclude={"班级"}).items():
            setattr(existing, key, val)
    else:
        会话.add(models.任课信息模型(**data.model_dump()))
    会话.commit()
    return {"ok": True}


# ==================== 健康检查 ====================

@app.get("/api/health")
def 健康检查():
    return {"status": "ok", "version": "1.0.0"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
