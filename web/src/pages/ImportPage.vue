<template>
  <div>
    <!-- Progress stepper -->
    <div class="flex items-center gap-0 mb-6">
      <div v-for="(step, i) in steps" :key="i" class="flex items-center">
        <div class="flex items-center gap-2">
          <div
            :class="['w-8 h-8 rounded-full flex items-center justify-center text-xs font-bold transition-all',
              currentStep >= i ? 'bg-[var(--color-accent)] text-gray-900' : 'bg-[var(--color-surface-hover)] text-[var(--color-text-muted)]']"
          >
            {{ i + 1 }}
          </div>
          <span :class="['text-sm', currentStep >= i ? 'text-[var(--color-text)]' : 'text-[var(--color-text-muted)]']">{{ step }}</span>
        </div>
        <div v-if="i < steps.length - 1" class="w-12 h-px mx-3" :class="currentStep > i ? 'bg-[var(--color-accent)]' : 'bg-[var(--color-border)]'"></div>
      </div>
    </div>

    <!-- Step 1: Select exam & upload -->
    <div v-if="currentStep === 0">
      <div class="card mb-4">
        <div class="card-header">
          <FolderOpen :size="18" class="text-[var(--color-accent)]" />
          选择考试
        </div>
        <div class="flex items-center gap-3 flex-wrap">
          <select v-model="selectedExam" class="select" style="min-width: 250px">
            <option :value="0">请选择考试</option>
            <option v-for="e in exams" :key="e.编号" :value="e.编号">{{ e.名称 }}</option>
          </select>
          <span class="text-xs text-[var(--color-text-muted)]">或</span>
          <input v-model="newExamName" class="input" style="max-width: 200px" placeholder="输入新考试名称" />
          <button class="btn btn-primary btn-sm" @click="创建考试" :disabled="!newExamName">
            <Plus :size="14" /> 新建
          </button>
        </div>
        <!-- Upload mode toggle -->
        <div v-if="selectedExam" class="mt-4 flex items-center gap-3">
          <span class="text-xs text-[var(--color-text-muted)]">导入模式：</span>
          <label class="flex items-center gap-2 cursor-pointer">
            <input type="radio" v-model="uploadMode" value="file" class="accent-[var(--color-accent)]" />
            <span class="text-sm">上传Excel文件</span>
          </label>
          <label class="flex items-center gap-2 cursor-pointer">
            <input type="radio" v-model="uploadMode" value="paste" class="accent-[var(--color-accent)]" />
            <span class="text-sm">粘贴数据</span>
          </label>
        </div>
      </div>

      <!-- File upload mode -->
      <div v-if="selectedExam && uploadMode === 'file'">
        <div class="card">
          <div class="card-header">
            <Upload :size="18" class="text-[var(--color-accent)]" />
            上传成绩Excel文件
          </div>
          <input
            ref="fileInputRef"
            type="file"
            accept=".xlsx,.xls"
            multiple
            class="hidden"
            @change="处理文件选择"
          />
          <div class="upload-zone" @click="触发文件选择" @dragover.prevent @drop.prevent="处理文件拖放">
            <FileUp :size="40" class="mx-auto mb-3 text-[var(--color-text-muted)]" />
            <div class="text-sm text-[var(--color-text-muted)] mb-1">拖拽Excel文件到此处，或点击选择</div>
            <div class="text-xs text-[var(--color-text-muted)]">
              文件名格式：年级+科目.xlsx（如 一语文.xlsx）<br/>
              表格格式：序号 | 姓名 | 分数，可选第4列为班级
            </div>
          </div>
        </div>

        <!-- File list -->
        <div v-if="uploadedFiles.length > 0" class="card mt-4">
          <div class="card-header">已选择文件（{{ uploadedFiles.length }}）</div>
          <div class="space-y-2">
            <div v-for="(f, i) in uploadedFiles" :key="i"
              class="flex items-center justify-between p-3 rounded-lg bg-[var(--color-bg)] border border-[var(--color-border)]">
              <div class="flex items-center gap-3">
                <FileSpreadsheet :size="16" class="text-[var(--color-accent)]" />
                <div>
                  <div class="text-sm">{{ f.name }}</div>
                  <div class="text-xs text-[var(--color-text-muted)]">
                    年级：{{ f.年级 }} · 科目：{{ f.科目 }} · {{ f.数据行数 }}条数据
                  </div>
                </div>
              </div>
              <button class="text-[var(--color-danger)]" @click="移除文件(i)"><X :size="16" /></button>
            </div>
          </div>
          <div class="flex gap-3 mt-4">
            <button class="btn btn-outline" @click="清空文件"><Trash2 :size="14" /> 清空</button>
            <button class="btn btn-primary" @click="生成预览" :disabled="uploadedFiles.length === 0">
              <ArrowRight :size="14" /> 预览并确认
            </button>
          </div>
        </div>

        <!-- Progress -->
        <div v-if="parseProgress.show" class="card mt-4 text-center">
          <Loader2 :size="20" class="animate-spin mx-auto mb-2 text-[var(--color-accent)]" />
          <p class="text-sm text-[var(--color-text-muted)]">{{ parseProgress.text }}</p>
        </div>
      </div>

      <!-- Paste mode -->
      <div v-else-if="selectedExam && uploadMode === 'paste'">
        <div class="card">
          <div class="card-header"><Clipboard :size="18" class="text-[var(--color-accent)]" /> 粘贴表格数据</div>
          <div class="mb-3 flex items-center gap-4">
            <div class="flex items-center gap-2">
              <label class="text-xs text-[var(--color-text-muted)]">年级：</label>
              <select v-model="pasteGrade" class="select" style="min-width: 120px">
                <option value="">选择年级</option>
                <option v-for="g in ['一','二','三','四','五','六']" :key="g" :value="g+'年级'">{{ g }}年级</option>
              </select>
            </div>
            <div class="flex items-center gap-2">
              <label class="text-xs text-[var(--color-text-muted)]">科目：</label>
              <select v-model="pasteSubject" class="select" style="min-width: 120px">
                <option value="">选择科目</option>
                <option v-for="s in ['语文','数学','英语','道德与法治','科学']" :key="s" :value="s">{{ s }}</option>
              </select>
            </div>
          </div>
          <textarea
            v-model="pasteText"
            class="w-full h-40 p-3 rounded-lg border border-[var(--color-border)] bg-[var(--color-bg)] text-sm text-[var(--color-text)] resize-y"
            placeholder="粘贴表格数据（从Excel/WPS复制）&#10;格式：序号  姓名  分数  班级（班级可选）&#10;例如：&#10;1  张三  95  三(1)班&#10;2  李四  88  三(1)班"
          ></textarea>
          <button class="btn btn-primary mt-3" @click="解析粘贴数据" :disabled="!pasteText || !pasteGrade || !pasteSubject">
            <ClipboardCheck :size="14" /> 解析并预览
          </button>
        </div>
      </div>
    </div>

    <!-- Step 2: Preview -->
    <div v-if="currentStep === 1">
      <div class="card">
        <div class="card-header"><Table :size="18" class="text-[var(--color-accent)]" /> 数据预览（共 {{ previewData.length }} 条）</div>
        <div class="overflow-auto max-h-[400px] rounded-lg border border-[var(--color-border)]">
          <table class="data-table">
            <thead><tr><th>年级</th><th>科目</th><th>序号</th><th>姓名</th><th>班级</th><th>分数</th></tr></thead>
            <tbody>
              <tr v-for="(row, i) in previewData" :key="i">
                <td>{{ row.年级 }}</td><td>{{ row.科目 }}</td><td>{{ row.序号 }}</td>
                <td>{{ row.姓名 }}</td><td>{{ row.班级 }}</td>
                <td :class="row.分数 < 60 ? 'text-[var(--color-danger)]' : ''">{{ row.分数 }}</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="flex gap-3 mt-4">
          <button class="btn btn-outline" @click="currentStep = 0"><ArrowLeft :size="14" /> 返回</button>
          <button class="btn btn-primary" @click="确认导入" :disabled="importing">
            <Loader2 :size="14" v-if="importing" class="animate-spin" />
            <CheckCircle2 :size="14" v-else />
            {{ importing ? '导入中...' : '确认导入' }}
          </button>
        </div>
      </div>
    </div>

    <!-- Step 3: Done -->
    <div v-if="currentStep === 2">
      <div class="card text-center py-12">
        <div class="w-16 h-16 mx-auto mb-4 rounded-full bg-[rgba(76,175,136,0.12)] flex items-center justify-center">
          <CheckCircle2 :size="32" class="text-[var(--color-success)]" />
        </div>
        <h3 class="text-lg font-bold mb-2">导入成功！</h3>
        <p class="text-sm text-[var(--color-text-muted)] mb-6">共导入 {{ importedCount }} 条成绩数据</p>
        <div class="flex gap-3 justify-center">
          <router-link to="/summary" class="btn btn-primary">查看汇总统计</router-link>
          <button class="btn btn-outline" @click="重置">继续导入</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { Upload, FileUp, FileSpreadsheet, X, Trash2, ArrowRight, ArrowLeft, Table, CheckCircle2, FolderOpen, Plus, Loader2, Clipboard, ClipboardCheck } from 'lucide-vue-next'
import * as XLSX from 'xlsx'
import { api } from '@/services/api'

const 年级字符 = ['一', '二', '三', '四', '五', '六']
const 全科 = ['语文', '数学', '英语', '道德与法治', '科学']
const 科目别名: Record<string, string> = { '道法': '道德与法治', '外语': '英语', '英文': '英语' }

const steps = ['选择考试与文件', '预览数据', '导入完成']
const currentStep = ref(0)
const selectedExam = ref(0)
const newExamName = ref('')
const exams = ref<any[]>([])
const uploadMode = ref<'file' | 'paste'>('file')
const fileInputRef = ref<HTMLInputElement>()
const parseProgress = ref({ show: false, text: '' })

// File upload
const uploadedFiles = ref<{ name: string, 年级: string, 科目: string, 数据行数: number, data: any[] }[]>([])
// Paste
const pasteText = ref('')
const pasteGrade = ref('')
const pasteSubject = ref('')
// Preview
const previewData = ref<any[]>([])
const importing = ref(false)
const importedCount = ref(0)

onMounted(async () => {
  exams.value = await api.获取考试列表()
  if (exams.value.length > 0) selectedExam.value = exams.value[0].编号
})

async function 创建考试() {
  if (newExamName.value) {
    const exam = await api.创建考试(newExamName.value)
    selectedExam.value = exam.编号
    newExamName.value = ''
    exams.value = await api.获取考试列表()
  }
}

// ========== File Upload ==========

function 触发文件选择() {
  fileInputRef.value?.click()
}

function 处理文件拖放(e: DragEvent) {
  const files = e.dataTransfer?.files
  if (files) 解析文件列表(files)
}

function 处理文件选择(e: Event) {
  const input = e.target as HTMLInputElement
  if (input.files) 解析文件列表(input.files)
}

async function 解析文件列表(files: FileList) {
  for (let i = 0; i < files.length; i++) {
    const file = files[i]
    if (!file.name.match(/\.xlsx?$/i)) continue

    const { 年级, 科目 } = 从文件名解析(file.name)
    const 年级数字 = 年级.replace('年级', '')

    const data = await new Promise<{ sheets: Record<string, any[][]> }>((resolve) => {
      const reader = new FileReader()
      reader.onload = (e) => {
        try {
          const wb = XLSX.read(e.target?.result, { type: 'array' })
          const sheets: Record<string, any[][]> = {}
          for (const sheetName of wb.SheetNames) {
            const sheet = wb.Sheets[sheetName]
            sheets[sheetName] = XLSX.utils.sheet_to_json<any[]>(sheet, { header: 1 }) as any[][]
          }
          resolve({ sheets })
        } catch {
          resolve({ sheets: {} })
        }
      }
      reader.readAsArrayBuffer(file)
    })

    // 遍历每个 sheet，sheet 名即为班级
    let allParsed: any[] = []
    for (const [sheetName, rows] of Object.entries(data.sheets)) {
      const 班级 = 规范班级名(sheetName, 年级数字)
      const parsed = 解析成绩行(rows, 年级, 科目, 班级)
      allParsed = allParsed.concat(parsed)
    }

    if (allParsed.length > 0) {
      uploadedFiles.value.push({ name: file.name, 年级, 科目, 数据行数: allParsed.length, data: allParsed })
    }
  }
}

function 从文件名解析(filename: string): { 年级: string, 科目: string } {
  // 规则：第1个字=年级，第2-3个字=科目，其余字符忽略
  const name = filename.replace(/\.xlsx?$/i, '')
  // 去掉所有非中文字符，只保留纯中文
  const 纯中文 = name.replace(/[^\u4e00-\u9fff]/g, '')
  if (纯中文.length >= 3) {
    const grade = 纯中文[0]
    const subj = 纯中文.substring(1, 3)  // 只取第2、3个字
    const 规范名 = 科目别名[subj] || subj
    return { 年级: grade + '年级', 科目: 规范名 }
  }
  // Fallback
  for (const g of 年级字符) {
    if (name.startsWith(g)) {
      const subj = 纯中文.substring(1, 3)
      return { 年级: g + '年级', 科目: 科目别名[subj] || subj }
    }
  }
  return { 年级: '未知年级', 科目: '未知科目' }
}

function 规范班级名(sheetName: string, 年级数字: string): string {
  // 从 sheet 名提取班级号，如 "四1班" → "四(1)班"
  const match = sheetName.match(/(\d+)/)
  const 班级号 = match ? match[1] : sheetName
  return `${年级数字}(${班级号})班`
}

function 解析成绩行(rows: any[][], 默认年级: string, 默认科目: string, 指定班级: string): any[] {
  const result: any[] = []
  // Skip header row(s) - find first numeric row
  let 起始行 = 0
  for (let i = 0; i < Math.min(3, rows.length); i++) {
    const r = rows[i]
    if (r && typeof r[0] === 'number') { 起始行 = i; break }
  }

  for (let i = 起始行; i < rows.length; i++) {
    const row = rows[i]
    if (!row || row.length < 3) continue
    const 序号 = typeof row[0] === 'number' ? row[0] : parseInt(String(row[0]))
    if (isNaN(序号)) continue

    const 姓名 = String(row[1] || '').trim()
    if (!姓名) continue

    const 分数 = typeof row[2] === 'number' ? row[2] : parseFloat(String(row[2]))
    if (isNaN(分数)) continue

    // 优先用 sheet 名派生的班级，其次用第4列数据
    const 班级 = 指定班级 || (row.length >= 4 && row[3] ? String(row[3]).trim() : '')

    result.push({ 年级: 默认年级, 科目: 默认科目, 序号, 姓名, 班级, 分数 })
  }
  return result
}

function 移除文件(index: number) {
  uploadedFiles.value.splice(index, 1)
}

function 清空文件() {
  uploadedFiles.value = []
}

function 生成预览() {
  previewData.value = uploadedFiles.value.flatMap(f => f.data)
  currentStep.value = 1
}

// ========== Paste Mode ==========

function 解析粘贴数据() {
  if (!pasteText.value || !pasteGrade.value || !pasteSubject.value) return

  const lines = pasteText.value.trim().split('\n')
  const result: any[] = []
  for (const line of lines) {
    const parts = line.trim().split(/\s+/)
    if (parts.length < 3) continue
    const 序号 = parseInt(parts[0])
    if (isNaN(序号)) continue
    const 姓名 = parts[1]
    const 分数 = parseFloat(parts[2])
    if (isNaN(分数)) continue
    const 班级 = parts.length >= 4 ? parts[3] : pasteGrade.value.replace('年级', '') + '(?)班'
    result.push({ 年级: pasteGrade.value, 科目: pasteSubject.value, 序号, 姓名, 班级, 分数 })
  }

  if (result.length > 0) {
    previewData.value = result
    currentStep.value = 1
  }
}

// ========== Confirm Import ==========

async function 确认导入() {
  importing.value = true
  try {
    const result = await api.批量上传成绩(selectedExam.value, previewData.value.map(r => ({
      年级: r.年级, 科目: r.科目, 序号: r.序号, 姓名: r.姓名, 班级: r.班级, 分数: r.分数
    })))
    importedCount.value = result.已处理 || 0
    currentStep.value = 2
  } catch (e) {
    alert('导入失败: ' + (e as Error).message)
  }
  importing.value = false
}

function 重置() {
  currentStep.value = 0
  uploadedFiles.value = []
  previewData.value = []
  pasteText.value = ''
  pasteGrade.value = ''
  pasteSubject.value = ''
}
</script>
