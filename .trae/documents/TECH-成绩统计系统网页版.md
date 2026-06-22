## 1. 架构设计

```mermaid
graph TD
    A["浏览器 - Vue3 前端"] --> B["Vercel 静态托管"]
    A --> C["FastAPI 后端 API"]
    C --> D["Supabase PostgreSQL"]
    C --> E["Supabase Storage"]
    C --> F["Supabase Auth"]
```

本次先做**前端界面原型**，使用 Vue3 + Tailwind CSS + mock 数据，后端 API 暂不实现。

## 2. 技术描述

- **前端框架**：Vue 3 + TypeScript + Composition API
- **UI 组件库**：自定义组件 + Tailwind CSS
- **初始化工具**：vite-init（vue-ts 模板）
- **路由**：Vue Router 4
- **状态管理**：Vue Reactivity API（本阶段简单场景无需 Pinia）
- **后端**：暂不实现（展示用 mock 数据）
- **数据库**：暂不实现（展示用内存数据）

## 3. 路由定义

| 路由 | 页面组件 | 用途 |
|------|---------|------|
| `/login` | LoginPage | 登录/注册页 |
| `/dashboard` | DashboardPage | 工作台首页，考试列表+快捷入口 |
| `/import` | ImportPage | 成绩导入：上传 Excel + 预览 |
| `/summary` | SummaryPage | 成绩汇总统计表 |
| `/students` | StudentsPage | 学生成绩二维表 |
| `/export` | ExportPage | 按年级分班 + 在线预览 + 下载 |
| `/top10` | Top10Page | 十佳榜单 + 登分册生成 |
| `/roster` | RosterPage | 花名册管理（学生/教师/免考） |

## 4. 页面组件树

```
App.vue
├── LoginPage.vue              # 登录/注册
├── AppLayout.vue              # 主布局（侧边栏+内容区）
│   ├── Sidebar.vue            # 侧边导航栏
│   ├── Navbar.vue             # 顶部栏（用户信息+退出）
│   └── <router-view>
│       ├── DashboardPage.vue  # 工作台
│       ├── ImportPage.vue     # 成绩导入
│       ├── SummaryPage.vue    # 成绩汇总
│       ├── StudentsPage.vue   # 学生成绩
│       ├── ExportPage.vue     # 分班导出
│       ├── Top10Page.vue      # 十佳登分册
│       └── RosterPage.vue     # 花名册管理
```

## 5. 5. Mock 数据设计

本阶段使用静态 mock 数据模拟以下场景：

- 考试列表（3 场考试记录）
- 成绩汇总表（5 科目 × N 班级的统计矩阵）
- 学生成绩二维表（约 50 条学生记录）
- 十佳榜单数据
- 花名册数据

所有数据以 TypeScript 类型定义，存储在 `src/mock/` 目录下。

## 6. 不包含在本阶段的内容

- 后端 API 开发
- 真实数据库操作
- 用户认证逻辑（UI 表单展示但无后端验证）
- Excel 文件真实解析（UI 展示上传交互流程）
