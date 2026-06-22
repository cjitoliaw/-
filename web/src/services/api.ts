/**
 * API 服务层 - 对接 FastAPI 后端
 */
const BASE = '/api'

async function 请求<T>(url: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${BASE}${url}`, {
    headers: { 'Content-Type': 'application/json' },
    ...options,
  })
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: '网络错误' }))
    throw new Error(err.detail || `HTTP ${res.status}`)
  }
  return res.json()
}

export const api = {
  // 考试管理
  获取考试列表: () => 请求<any[]>('/exams'),
  创建考试: (名称: string) => 请求<any>('/exams', { method: 'POST', body: JSON.stringify({ 名称 }) }),
  删除考试: (eid: number) => 请求<any>(`/exams/${eid}`, { method: 'DELETE' }),

  // 成绩上传
  批量上传成绩: (eid: number, 成绩列表: any[]) =>
    请求<any>(`/exams/${eid}/scores/batch`, { method: 'POST', body: JSON.stringify({ 成绩列表 }) }),
  上传Excel: (eid: number, formData: FormData) =>
    请求<any>(`/exams/${eid}/scores/upload-excel`, { method: 'POST', body: formData }),

  // 成绩统计
  获取成绩汇总: (eid: number) => 请求<any[]>(`/exams/${eid}/summary`),
  获取学生成绩: (eid: number) => 请求<any[]>(`/exams/${eid}/students`),
  获取十佳: (eid: number) => 请求<{ 年级前十: any[], 班级前五: any[] }>(`/exams/${eid}/top10`),
  获取分班数据: (eid: number, grade: string) => 请求<Record<string, any[]>>(`/exams/${eid}/classes/${grade}`),

  // 花名册
  获取花名册: () => 请求<any[]>('/roster'),
  添加花名册: (data: any) => 请求<any>('/roster', { method: 'POST', body: JSON.stringify(data) }),
  删除花名册: (sid: number) => 请求<any>(`/roster/${sid}`, { method: 'DELETE' }),

  // 任课信息
  获取任课信息: () => 请求<any[]>('/teachers'),
  更新任课信息: (data: any) => 请求<any>('/teachers', { method: 'POST', body: JSON.stringify(data) }),
}
