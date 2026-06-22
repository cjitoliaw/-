"""
成绩计算服务 - 核心业务逻辑，从桌面版 main.py 迁移
"""
from typing import Optional
from sqlalchemy.orm import Session
from backend import models


科目列表 = ["语文", "数学", "英语", "道德与法治", "科学"]
科目别名映射 = {"外语": "英语", "道法": "道德与法治", "英文": "英语"}


def 规范科目名(原始名: Optional[str]) -> Optional[str]:
    if 原始名 is None:
        return None
    return 科目别名映射.get(str(原始名).strip(), str(原始名).strip())


def 数组排名(arr: list) -> list:
    """降序排名，相同数字同一名次"""
    if not arr:
        return []
    sorted_arr = sorted(arr, reverse=True)
    result = []
    for x in arr:
        for i, val in enumerate(sorted_arr):
            if val == x:
                result.append(i + 1)
                break
    return result


def 计算汇总(会话: Session, 考试编号: int) -> list[dict]:
    """计算成绩汇总表"""
    成绩列表 = 会话.query(models.成绩模型).filter(models.成绩模型.考试编号 == 考试编号).all()

    # 获取免考名单
    免考姓名 = set()
    免考学生 = 会话.query(models.花名册模型).filter(models.花名册模型.是否免考 == True).all()
    for s in 免考学生:
        免考姓名.add(s.姓名)

    # 获取任课信息
    任课映射 = {}
    任课列表 = 会话.query(models.任课信息模型).all()
    for t in 任课列表:
        任课映射[t.班级] = t

    # 按班级+科目 和 年级+科目 分组
    班级科目数据: dict[str, list[float]] = {}
    年级科目数据: dict[str, list[float]] = {}
    年级班级列表: dict[str, set] = {}

    for 行 in 成绩列表:
        if 行.姓名 in 免考姓名:
            continue
        if 行.分数 is None:
            continue

        科目 = 规范科目名(行.科目)
        班级key = f"{行.班级}@{科目}"
        年级key = f"{行.年级}@{科目}"

        班级科目数据.setdefault(班级key, []).append(行.分数)
        年级科目数据.setdefault(年级key, []).append(行.分数)

        if 行.年级 not in 年级班级列表:
            年级班级列表[行.年级] = set()
        年级班级列表[行.年级].add(行.班级)

    for 年级 in 年级班级列表:
        年级班级列表[年级] = sorted(list(年级班级列表[年级]))

    # 构建结果
    结果 = []

    for 年级序号 in range(1, 7):
        年级字符 = ['一', '二', '三', '四', '五', '六'][年级序号 - 1]
        年级 = f"{年级字符}年级"

        实际班级列表 = 年级班级列表.get(年级, [])[:99]
        if not 实际班级列表:
            continue

        # 年级行
        年级行 = {
            "标签": 年级, "班级名": "", "年级": "一",
        }

        for 科目 in 科目列表:
            后缀 = {"语文": "语文", "数学": "数学", "英语": "英语", "道德与法治": "道法", "科学": "科学"}
            前缀 = 后缀[科目]

            年级key = f"{年级}@{科目}"
            年级分 = 年级科目数据.get(年级key, [])
            n = len(年级分) if 年级分 else 1

            年级行[f"{前缀}均分"] = round(sum(年级分) / n, 2) if 年级分 else 0
            年级行[f"{前缀}均差"] = 0
            年级行[f"{前缀}优秀率"] = f"{round(len([x for x in 年级分 if x >= 80]) / n * 100, 2)}%" if 年级分 else "0%"
            年级行[f"{前缀}及格率"] = f"{round(len([x for x in 年级分 if x >= 60]) / n * 100, 2)}%" if 年级分 else "0%"
            年级行[f"{前缀}低分率"] = f"{round(len([x for x in 年级分 if x < 30]) / n * 100, 2)}%" if 年级分 else "0%"
            年级行[f"{前缀}排名"] = 0
            年级行[f"{前缀}最高分"] = max(年级分) if 年级分 else 0
            年级行[f"{前缀}最低分"] = min(年级分) if 年级分 else 0
            年级行[f"{前缀}任课教师"] = ""

        结果.append(年级行)

        # 班级排名缓存
        班级排名缓存 = {}
        for 科目 in 科目列表:
            后缀 = {"语文": "语文", "数学": "数学", "英语": "英语", "道德与法治": "道法", "科学": "科学"}
            前缀 = 后缀[科目]

            班级均分排名 = []
            for 班级 in 实际班级列表:
                班级key = f"{班级}@{科目}"
                班级分 = 班级科目数据.get(班级key, [])
                if 班级分:
                    班级均分排名.append((班级, sum(班级分) / len(班级分)))
            班级均分排名.sort(key=lambda x: x[1], reverse=True)
            for 名次, (班级名, _) in enumerate(班级均分排名, 1):
                班级排名缓存[(班级名, 科目)] = 名次

        # 班级行
        for 班级 in 实际班级列表:
            班级行 = {
                "标签": "", "班级名": 班级, "年级": 年级字符,
            }

            教师行 = 任课映射.get(班级)

            for 科目 in 科目列表:
                后缀 = {"语文": "语文", "数学": "数学", "英语": "英语", "道德与法治": "道法", "科学": "科学"}
                前缀 = 后缀[科目]

                班级key = f"{班级}@{科目}"
                年级key = f"{年级}@{科目}"
                班级分 = 班级科目数据.get(班级key, [])
                年级分 = 年级科目数据.get(年级key, [])

                if 班级分 and 年级分:
                    n = len(班级分)
                    人均分 = round(sum(班级分) / n, 2)
                    年级均分_val = sum(年级分) / len(年级分)
                    班级行[f"{前缀}均分"] = 人均分
                    班级行[f"{前缀}均差"] = round(人均分 - 年级均分_val, 2)
                    班级行[f"{前缀}优秀率"] = f"{round(len([x for x in 班级分 if x >= 80]) / n * 100, 2)}%"
                    班级行[f"{前缀}及格率"] = f"{round(len([x for x in 班级分 if x >= 60]) / n * 100, 2)}%"
                    班级行[f"{前缀}低分率"] = f"{round(len([x for x in 班级分 if x < 30]) / n * 100, 2)}%"
                    班级行[f"{前缀}排名"] = 班级排名缓存.get((班级, 科目), 0)
                    班级行[f"{前缀}最高分"] = max(班级分)
                    班级行[f"{前缀}最低分"] = min(班级分)
                    班级行[f"{前缀}任课教师"] = ""
                else:
                    班级行[f"{前缀}均分"] = 0
                    班级行[f"{前缀}均差"] = 0
                    班级行[f"{前缀}优秀率"] = "0%"
                    班级行[f"{前缀}及格率"] = "0%"
                    班级行[f"{前缀}低分率"] = "0%"
                    班级行[f"{前缀}排名"] = 0
                    班级行[f"{前缀}最高分"] = 0
                    班级行[f"{前缀}最低分"] = 0
                    班级行[f"{前缀}任课教师"] = ""

                # 任课教师
                if 教师行:
                    教师映射 = {
                        "语文": 教师行.语文教师, "数学": 教师行.数学教师,
                        "英语": 教师行.英语教师, "道德与法治": 教师行.道法教师, "科学": 教师行.科学教师,
                    }
                    班级行[f"{前缀}任课教师"] = 教师映射.get(科目, "")

            结果.append(班级行)

    return 结果


def 计算二维表(会话: Session, 考试编号: int) -> list[dict]:
    """一维转二维 + 总分 + 排名"""
    成绩列表 = 会话.query(models.成绩模型).filter(models.成绩模型.考试编号 == 考试编号).all()

    免考姓名 = set()
    免考学生 = 会话.query(models.花名册模型).filter(models.花名册模型.是否免考 == True).all()
    for s in 免考学生:
        免考姓名.add(s.姓名)

    # 按 (序号, 班级, 姓名) 聚合
    学生数据: dict[str, dict] = {}
    for 行 in 成绩列表:
        if 行.姓名 in 免考姓名:
            continue
        科目 = 规范科目名(行.科目)
        key = f"{行.序号}@{行.班级}@{行.姓名}"
        if key not in 学生数据:
            学生数据[key] = {"班级": 行.班级, "序号": 行.序号, "姓名": 行.姓名}
        学生数据[key][科目] = 行.分数

    结果 = []
    for key, data in 学生数据.items():
        行 = {
            "班级": data["班级"],
            "序号": data["序号"],
            "姓名": data["姓名"],
        }
        for 科目 in 科目列表:
            行[科目] = data.get(科目)
        结果.append(行)

    # 计算总分
    for 行 in 结果:
        总分 = 0
        for 科目 in 科目列表:
            v = 行.get(科目)
            if v is not None:
                try:
                    总分 += float(v)
                except (ValueError, TypeError):
                    pass
        行["总分"] = 总分

    # 计算班级排名
    班级分组: dict[str, list] = {}
    for 行 in 结果:
        班级分组.setdefault(行["班级"], []).append(行)
    for 班级, 列表 in 班级分组.items():
        分数列表 = [x["总分"] for x in 列表]
        排名列表 = 数组排名(分数列表)
        for i, 行 in enumerate(列表):
            行["班级名次"] = 排名列表[i]

    # 计算年级排名
    年级分组: dict[str, list] = {}
    for 行 in 结果:
        年级 = str(行["班级"])[0]
        年级分组.setdefault(年级, []).append(行)
    for 年级, 列表 in 年级分组.items():
        分数列表 = [x["总分"] for x in 列表]
        排名列表 = 数组排名(分数列表)
        for i, 行 in enumerate(列表):
            行["年级名次"] = 排名列表[i]

    return 结果


def 计算十佳(会话: Session, 考试编号: int) -> dict:
    """计算年级前十和班级前五"""
    二维数据 = 计算二维表(会话, 考试编号)

    年级分组: dict[str, list] = {}
    for 行 in 二维数据:
        年级 = str(行["班级"])[0] + "年级"
        年级分组.setdefault(年级, []).append(行)

    年级前十 = []
    for 年级, 列表 in 年级分组.items():
        列表.sort(key=lambda x: x["总分"], reverse=True)
        for i, 行 in enumerate(列表[:10]):
            年级前十.append({
                "序号": 行["序号"], "年级": 年级, "班级": 行["班级"],
                "姓名": 行["姓名"], "总分": 行["总分"],
                "班级名次": 行["班级名次"], "年级名次": i + 1,
            })

    班级前五 = []
    班级分组: dict[str, list] = {}
    for 行 in 二维数据:
        班级分组.setdefault(行["班级"], []).append(行)

    for 班级, 列表 in 班级分组.items():
        列表.sort(key=lambda x: x["总分"], reverse=True)
        count = 0
        for 行 in 列表:
            if count >= 5:
                break
            是否前十 = any(r["序号"] == 行["序号"] and r["姓名"] == 行["姓名"] and r["班级"] == 行["班级"] for r in 年级前十)
            if not 是否前十:
                班级前五.append({
                    "序号": 行["序号"], "年级": "", "班级": 行["班级"],
                    "姓名": 行["姓名"], "总分": 行["总分"],
                    "班级名次": 行["班级名次"], "年级名次": 行["年级名次"],
                })
                count += 1

    return {"年级前十": 年级前十, "班级前五": 班级前五}


def 按年级分班数据(会话: Session, 考试编号: int, 年级字符: str) -> dict[str, list]:
    """按年级分班，返回 {班级名: [学生列表]}"""
    二维数据 = 计算二维表(会话, 考试编号)
    年级数据 = [s for s in 二维数据 if str(s["班级"]).startswith(年级字符)]

    班级分组: dict[str, list] = {}
    for 行 in 年级数据:
        班级分组.setdefault(行["班级"], []).append(行)

    return 班级分组
