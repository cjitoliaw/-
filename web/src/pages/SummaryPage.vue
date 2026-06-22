<template>
  <div>
    <!-- Exam selector -->
    <div class="flex items-center gap-3 mb-4">
      <FolderOpen :size="16" class="text-[var(--color-text-muted)]" />
      <select v-model="当前考试编号" class="select" style="min-width: 250px" @change="加载数据">
        <option :value="0">请选择考试</option>
        <option v-for="e in exams" :key="e.编号" :value="e.编号">{{ e.名称 }}</option>
      </select>
      <button class="btn btn-primary btn-sm" @click="加载数据" :disabled="!当前考试编号 || loading">
        <Loader2 v-if="loading" :size="14" class="animate-spin" />
        <RefreshCw v-else :size="14" />
        {{ loading ? '计算中...' : '刷新汇总' }}
      </button>
      <span class="text-xs text-[var(--color-text-muted)]" v-if="summary.length && !loading">
        共 {{ summary.length }} 行（{{ summary.filter(r=>r.班级名).length }} 个班级）
      </span>
    </div>

    <!-- Error -->
    <div v-if="errorMsg" class="card mb-4 border-[var(--color-danger)] bg-[rgba(229,115,115,0.06)]">
      <div class="flex items-center gap-2 text-[var(--color-danger)] text-sm">
        <AlertCircle :size="16" />
        {{ errorMsg }}
        <button class="underline ml-auto text-xs" @click="加载数据">重试</button>
      </div>
    </div>

    <!-- Table -->
    <div v-if="loading" class="card text-center py-12 text-[var(--color-text-muted)]">加载中...</div>
    <div v-else-if="!当前考试编号" class="card text-center py-12 text-[var(--color-text-muted)]">请先选择考试</div>
    <div v-else class="card p-0 overflow-hidden">
      <div class="overflow-auto max-h-[calc(100vh-200px)]">
        <table class="data-table">
          <thead>
            <tr>
              <th class="sticky left-0 z-10 bg-[var(--color-surface-hover)]">班级</th>
              <th>语文均分</th><th>语文均差</th><th>语文优秀率</th><th>语文及格率</th><th>语文低分率</th><th>语文排名</th>
              <th>数学均分</th><th>数学均差</th><th>数学优秀率</th><th>数学及格率</th><th>数学低分率</th><th>数学排名</th>
              <th>英语均分</th><th>英语均差</th><th>英语优秀率</th><th>英语及格率</th><th>英语低分率</th><th>英语排名</th>
              <th>道法均分</th><th>道法均差</th><th>道法优秀率</th><th>道法及格率</th><th>道法低分率</th><th>道法排名</th>
              <th>科学均分</th><th>科学均差</th><th>科学优秀率</th><th>科学及格率</th><th>科学低分率</th><th>科学排名</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(row, i) in summary" :key="i" :class="{ 'row-grade': row.班级名 === '' }">
              <td class="sticky left-0 z-[5] bg-[var(--color-surface)] text-left font-medium">{{ row.班级名 || row.标签 }}</td>
              <td>{{ row.语文均分 }}</td><td>{{ row.语文均差 }}</td><td>{{ row.语文优秀率 }}</td><td>{{ row.语文及格率 }}</td><td>{{ row.语文低分率 }}</td><td>{{ row.语文排名 || '-' }}</td>
              <td>{{ row.数学均分 }}</td><td>{{ row.数学均差 }}</td><td>{{ row.数学优秀率 }}</td><td>{{ row.数学及格率 }}</td><td>{{ row.数学低分率 }}</td><td>{{ row.数学排名 || '-' }}</td>
              <td>{{ row.英语均分 }}</td><td>{{ row.英语均差 }}</td><td>{{ row.英语优秀率 }}</td><td>{{ row.英语及格率 }}</td><td>{{ row.英语低分率 }}</td><td>{{ row.英语排名 || '-' }}</td>
              <td>{{ row.道法均分 }}</td><td>{{ row.道法均差 }}</td><td>{{ row.道法优秀率 }}</td><td>{{ row.道法及格率 }}</td><td>{{ row.道法低分率 }}</td><td>{{ row.道法排名 || '-' }}</td>
              <td>{{ row.科学均分 }}</td><td>{{ row.科学均差 }}</td><td>{{ row.科学优秀率 }}</td><td>{{ row.科学及格率 }}</td><td>{{ row.科学低分率 }}</td><td>{{ row.科学排名 || '-' }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { FolderOpen, RefreshCw, Loader2, AlertCircle } from 'lucide-vue-next'
import { api } from '@/services/api'

const exams = ref<any[]>([])
const summary = ref<any[]>([])
const loading = ref(false)
const errorMsg = ref('')
const 当前考试编号 = ref(0)

onMounted(async () => {
  exams.value = await api.获取考试列表()
  if (exams.value.length > 0) {
    当前考试编号.value = exams.value[0].编号
    await 加载数据()
  }
})

async function 加载数据() {
  if (!当前考试编号.value) return
  loading.value = true
  errorMsg.value = ''
  try {
    const raw = await api.获取成绩汇总(当前考试编号.value)
    // 过滤掉所有科目均为0或空的行（无实际数据）
    const 科目组 = ['语文', '数学', '英语', '道法', '科学']
    summary.value = raw.filter((r: any) => {
      return 科目组.some(k => {
        const v = r[k + '均分']
        return v !== null && v !== undefined && v !== 0 && v !== '0'
      })
    })
    if (summary.value.length === 0) {
      errorMsg.value = '该考试还没有成绩数据，请先在「成绩导入」中上传成绩'
    }
  } catch (e) {
    errorMsg.value = '加载失败：' + (e as Error).message
    summary.value = []
  }
  loading.value = false
}
</script>
