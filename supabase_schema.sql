-- Supabase 建表 SQL
-- 在 Supabase SQL Editor 中执行此文件

-- 考试表
CREATE TABLE IF NOT EXISTS "考试" (
    "编号" SERIAL PRIMARY KEY,
    "名称" VARCHAR(200) NOT NULL,
    "创建时间" TIMESTAMP DEFAULT NOW(),
    "状态" VARCHAR(20) DEFAULT '进行中'
);

-- 一维成绩表
CREATE TABLE IF NOT EXISTS "一维成绩" (
    "编号" SERIAL PRIMARY KEY,
    "考试编号" INTEGER NOT NULL REFERENCES "考试"("编号") ON DELETE CASCADE,
    "年级" VARCHAR(20) NOT NULL,
    "科目" VARCHAR(20) NOT NULL,
    "序号" INTEGER NOT NULL,
    "姓名" VARCHAR(50) NOT NULL,
    "班级" VARCHAR(50) NOT NULL,
    "分数" FLOAT,
    CONSTRAINT "uq_成绩_唯一" UNIQUE ("考试编号", "年级", "科目", "序号", "姓名", "班级")
);

-- 花名册表
CREATE TABLE IF NOT EXISTS "花名册" (
    "编号" SERIAL PRIMARY KEY,
    "序号" INTEGER NOT NULL,
    "姓名" VARCHAR(50) NOT NULL,
    "性别" VARCHAR(4) DEFAULT '男',
    "年级" VARCHAR(20) NOT NULL,
    "班级" VARCHAR(50) NOT NULL,
    "是否免考" BOOLEAN DEFAULT FALSE,
    CONSTRAINT "uq_花名册_唯一" UNIQUE ("姓名", "班级")
);

-- 任课信息表
CREATE TABLE IF NOT EXISTS "任课信息" (
    "编号" SERIAL PRIMARY KEY,
    "班级" VARCHAR(50) NOT NULL UNIQUE,
    "语文教师" VARCHAR(50) DEFAULT '',
    "数学教师" VARCHAR(50) DEFAULT '',
    "英语教师" VARCHAR(50) DEFAULT '',
    "道法教师" VARCHAR(50) DEFAULT '',
    "科学教师" VARCHAR(50) DEFAULT ''
);

-- 索引（加速查询）
CREATE INDEX IF NOT EXISTS "idx_成绩_考试" ON "一维成绩" ("考试编号");
CREATE INDEX IF NOT EXISTS "idx_成绩_班级" ON "一维成绩" ("班级");
CREATE INDEX IF NOT EXISTS "idx_成绩_年级" ON "一维成绩" ("年级");
