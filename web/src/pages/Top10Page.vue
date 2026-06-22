<template>
  <div class="space-y-6">
    <!-- Exam selector -->
    <div class="flex items-center gap-3">
      <FolderOpen :size="16" class="text-[var(--color-text-muted)]" />
      <select v-model="当前考试编号" class="select" style="min-width: 250px" @change="加载数据">
        <option :value="0">请选择考试</option>
        <option v-for="e in exams" :key="e.编号" :value="e.编号">{{ e.名称 }}</option>
      </select>
    </div>

    <div v-if="!当前考试编号" class="card text-center py-12 text-[var(--color-text-muted)]">请先选择考试</div>
    <div v-else>
      <!-- Top 10 -->
      <div class="card p-0 overflow-hidden">
        <div class="p-4 border-b border-[var(--color-border)]">
          <div class="card-header m-0"><Trophy :size="18" class="text-[var(--color-accent)]" /> 年级前十</div>
        </div>
        <div class="overflow-auto">
          <table class="data-table">
            <thead><tr><th>排名</th><th>年级</th><th>班级</th><th>姓名</th><th>总分</th><th>班排</th></tr></thead>
            <tbody>
              <tr v-for="(s, i) in topData.年级前十" :key="i">
                <td>
                  <span :class="['inline-flex items-center justify-center w-7 h-7 rounded-full text-xs font-bold',
                    i === 0 ? 'bg-yellow-500/20 text-yellow-400' : i === 1 ? 'bg-gray-400/20 text-gray-300' : i === 2 ? 'bg-orange-600/20 text-orange-500' : '']">
                    {{ s.年级名次 }}
                  </span>
                </td>
                <td>{{ s.年级 }}</td><td>{{ s.班级 }}</td><td class="font-medium">{{ s.姓名 }}</td>
                <td class="font-bold text-[var(--color-accent)]">{{ s.总分 }}</td><td>{{ s.班级名次 }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Class top 5 -->
      <div class="card p-0 overflow-hidden mt-6">
        <div class="p-4 border-b border-[var(--color-border)]">
          <div class="card-header m-0"><Medal :size="18" class="text-[var(--color-accent)]" /> 班级前五</div>
        </div>
        <div class="overflow-auto">
          <table class="data-table">
            <thead><tr><th>班级</th><th>姓名</th><th>总分</th><th>班排</th><th>年排</th></tr></thead>
            <tbody>
              <tr v-for="(s, i) in topData.班级前五" :key="i">
                <td>{{ s.班级 }}</td><td class="font-medium">{{ s.姓名 }}</td>
                <td class="font-bold text-[var(--color-accent)]">{{ s.总分 }}</td><td>{{ s.班级名次 }}</td><td>{{ s.年级名次 }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { FolderOpen, Trophy, Medal } from 'lucide-vue-next'
import { api } from '@/services/api'

const exams = ref<any[]>([])
const 当前考试编号 = ref(0)
const topData = ref<{ 年级前十: any[], 班级前五: any[] }>({ 年级前十: [], 班级前五: [] })

onMounted(async () => {
  exams.value = await api.获取考试列表()
  if (exams.value.length > 0) {
    当前考试编号.value = exams.value[0].编号
    await 加载数据()
  }
})

async function 加载数据() {
  if (!当前考试编号.value) return
  topData.value = await api.获取十佳(当前考试编号.value)
}
</script>
