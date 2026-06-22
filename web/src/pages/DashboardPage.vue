<template>
  <div>
    <!-- Stats row -->
    <div class="grid grid-cols-4 gap-4 mb-6">
      <div class="stat-card">
        <div class="stat-label">考试场次</div>
        <div class="stat-value">{{ exams.length }}</div>
        <div class="stat-sub">本学期累计</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">学生总数</div>
        <div class="stat-value">{{ stats.students }}</div>
        <div class="stat-sub">覆盖多个年级</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">科目数</div>
        <div class="stat-value">5</div>
        <div class="stat-sub">语数英道科</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">班级数</div>
        <div class="stat-value">{{ stats.classes }}</div>
        <div class="stat-sub">1-6年级</div>
      </div>
    </div>

    <!-- Quick actions -->
    <div class="flex gap-3 mb-6">
      <router-link to="/import" class="btn btn-primary">
        <Upload :size="16" />
        上传成绩
      </router-link>
      <button class="btn btn-outline" @click="一键处理">
        <Zap :size="16" />
        一键全部执行
      </button>
      <button class="btn btn-outline" @click="showNewExam = true">
        <Plus :size="16" />
        新建考试
      </button>
    </div>

    <!-- Exam list -->
    <div class="card">
      <div class="card-header">
        <ClipboardList :size="18" class="text-[var(--color-accent)]" />
        考试列表
      </div>
      <div v-if="loading" class="text-center py-8 text-[var(--color-text-muted)]">加载中...</div>
      <div v-else-if="exams.length === 0" class="text-center py-8 text-[var(--color-text-muted)]">
        暂无考试记录，点击上方按钮新建
      </div>
      <div v-else class="grid gap-3">
        <div
          v-for="exam in exams"
          :key="exam.编号"
          class="flex items-center gap-4 p-4 rounded-lg border border-[var(--color-border)] hover:border-[var(--color-accent)] transition-all cursor-pointer group"
          @click="选中考试 = exam.编号"
        >
          <div class="w-10 h-10 rounded-lg bg-[var(--color-surface-hover)] flex items-center justify-center group-hover:bg-[rgba(240,160,64,0.12)] transition-colors">
            <FileText :size="20" class="text-[var(--color-accent)]" />
          </div>
          <div class="flex-1 min-w-0">
            <div class="text-sm font-medium mb-1">{{ exam.名称 }}</div>
            <div class="text-xs text-[var(--color-text-muted)]">创建时间：{{ formatTime(exam.创建时间) }} · 状态：{{ exam.状态 }}</div>
          </div>
          <span :class="['badge', exam.状态 === '已完成' ? 'badge-success' : 'badge-warning']">
            {{ exam.状态 }}
          </span>
          <button class="btn btn-outline btn-sm opacity-0 group-hover:opacity-100 transition-opacity" @click.stop="deleteExam(exam.编号)">
            <Trash2 :size="14" />
          </button>
        </div>
      </div>
    </div>

    <!-- New exam dialog -->
    <div v-if="showNewExam" class="fixed inset-0 bg-black/50 flex items-center justify-center z-50" @click.self="showNewExam = false">
      <div class="card w-[420px]">
        <div class="card-header">新建考试</div>
        <div class="space-y-4">
          <div>
            <label class="block text-sm text-[var(--color-text-muted)] mb-2">考试名称</label>
            <input v-model="newExamName" class="input" placeholder="例如：2026年秋季期中考试" />
          </div>
          <div class="flex gap-3 justify-end">
            <button class="btn btn-outline" @click="showNewExam = false">取消</button>
            <button class="btn btn-primary" @click="创建考试">创建</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { Upload, Zap, Plus, ClipboardList, FileText, Trash2 } from 'lucide-vue-next'
import { api } from '@/services/api'

const exams = ref<any[]>([])
const loading = ref(true)
const showNewExam = ref(false)
const newExamName = ref('')
const 选中考试 = ref(0)
const stats = reactive({ students: 0, classes: 0 })

async function loadExams() {
  loading.value = true
  try {
    exams.value = await api.获取考试列表()
    if (exams.value.length > 0) 选中考试.value = exams.value[0].编号
    stats.classes = exams.value.length > 0 ? 12 : 0
    stats.students = exams.value.length > 0 ? 200 : 0
  } catch (e) {
    console.error(e)
  }
  loading.value = false
}

onMounted(loadExams)

function 一键处理() {
  alert('将依次执行：合并成绩 → 汇总统计 → 二维转换 → 排名计算')
}

async function 创建考试() {
  if (newExamName.value) {
    await api.创建考试(newExamName.value)
    showNewExam.value = false
    newExamName.value = ''
    await loadExams()
  }
}

async function deleteExam(eid: number) {
  if (confirm('确定删除该考试及其所有成绩数据？')) {
    await api.删除考试(eid)
    await loadExams()
  }
}

function formatTime(t: string) {
  return t ? t.substring(0, 16).replace('T', ' ') : ''
}
</script>
