<template>
  <div>
    <!-- Exam selector + filters -->
    <div class="flex items-center gap-3 mb-4">
      <FolderOpen :size="16" class="text-[var(--color-text-muted)]" />
      <select v-model="当前考试编号" class="select" style="min-width: 250px" @change="加载数据">
        <option :value="0">请选择考试</option>
        <option v-for="e in exams" :key="e.编号" :value="e.编号">{{ e.名称 }}</option>
      </select>
      <button class="btn btn-primary btn-sm" @click="加载数据" :disabled="!当前考试编号 || loading">
        <Loader2 v-if="loading" :size="14" class="animate-spin" />
        <RefreshCw v-else :size="14" />
        {{ loading ? '加载中...' : '刷新' }}
      </button>
      <select v-model="filterGrade" class="select">
        <option value="">全部年级</option>
        <option value="一">一年级</option><option value="二">二年级</option><option value="三">三年级</option>
      </select>
      <input v-model="searchName" class="input max-w-[160px]" placeholder="搜索姓名..." />
      <span class="text-xs text-[var(--color-text-muted)]">共 {{ filteredData.length }} 人</span>
    </div>

    <div v-if="loading" class="card text-center py-12 text-[var(--color-text-muted)]">加载中...</div>
    <div v-else-if="!当前考试编号" class="card text-center py-12 text-[var(--color-text-muted)]">请先选择考试</div>
    <div v-else class="card p-0 overflow-hidden">
      <div class="overflow-auto max-h-[calc(100vh-200px)]">
        <table class="data-table">
          <thead>
            <tr>
              <th class="sticky left-0 z-10 bg-[var(--color-surface-hover)]">班级</th><th>序号</th><th>姓名</th>
              <th>语文</th><th>数学</th><th>英语</th><th>道法</th><th>科学</th>
              <th class="text-[var(--color-accent)]">总分</th><th>班级名次</th><th>年级名次</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(s, i) in filteredData" :key="i">
              <td class="sticky left-0 z-[5] bg-[var(--color-surface)] text-left">{{ s.班级 }}</td>
              <td>{{ s.序号 }}</td>
              <td class="font-medium">{{ s.姓名 }}</td>
              <td :class="scoreColor(s.语文)">{{ s.语文 ?? '-' }}</td>
              <td :class="scoreColor(s.数学)">{{ s.数学 ?? '-' }}</td>
              <td :class="scoreColor(s.英语)">{{ s.英语 ?? '-' }}</td>
              <td :class="scoreColor(s.道德与法治)">{{ s.道德与法治 ?? '-' }}</td>
              <td :class="scoreColor(s.科学)">{{ s.科学 ?? '-' }}</td>
              <td class="font-bold text-[var(--color-accent)]">{{ s.总分 }}</td>
              <td>
                <span :class="['inline-flex items-center justify-center w-6 h-6 rounded-full text-xs font-bold',
                  s.班级名次 <= 3 ? 'bg-amber-500/20 text-amber-400' : 'text-[var(--color-text-muted)]']">
                  {{ s.班级名次 }}
                </span>
              </td>
              <td>{{ s.年级名次 }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { FolderOpen, Loader2, RefreshCw } from 'lucide-vue-next'
import { api } from '@/services/api'

const exams = ref<any[]>([])
const students = ref<any[]>([])
const loading = ref(false)
const 当前考试编号 = ref(0)
const filterGrade = ref('')
const searchName = ref('')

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
  try {
    students.value = await api.获取学生成绩(当前考试编号.value)
  } catch (e) {
    students.value = []
  }
  loading.value = false
}

const filteredData = computed(() => {
  let data = students.value
  if (filterGrade.value) data = data.filter(s => s.班级.startsWith(filterGrade.value))
  if (searchName.value) data = data.filter(s => s.姓名.includes(searchName.value))
  return data
})

function scoreColor(score: number | null): string {
  if (score === null) return ''
  if (score >= 90) return 'text-[var(--color-success)]'
  if (score >= 80) return 'text-[var(--color-accent)]'
  if (score >= 60) return ''
  return 'text-[var(--color-danger)]'
}
</script>
