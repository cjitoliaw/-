<template>
  <div>
    <!-- Exam selector + grade tabs -->
    <div class="flex items-center gap-3 mb-4">
      <FolderOpen :size="16" class="text-[var(--color-text-muted)]" />
      <select v-model="当前考试编号" class="select" style="min-width: 250px" @change="加载分班数据">
        <option :value="0">请选择考试</option>
        <option v-for="e in exams" :key="e.编号" :value="e.编号">{{ e.名称 }}</option>
      </select>
    </div>

    <div v-if="!当前考试编号" class="card text-center py-12 text-[var(--color-text-muted)]">请先选择考试</div>
    <div v-else>
      <div class="tab-bar">
        <div v-for="g in grades" :key="g" :class="['tab-item', { active: activeGrade === g }]" @click="切换年级(g)">{{ g }}年级</div>
      </div>

      <div class="tab-bar" v-if="classes.length > 0">
        <div v-for="c in classes" :key="c" :class="['tab-item', { active: activeClass === c }]" @click="activeClass = c">{{ c }}</div>
      </div>

      <div v-if="activeClass" class="card p-0 overflow-hidden">
        <div class="flex items-center justify-between p-4 border-b border-[var(--color-border)]">
          <div class="text-sm font-semibold">{{ activeClass }} - 成绩表</div>
          <button class="btn btn-primary btn-sm"><Download :size="14" /> 下载Excel</button>
        </div>
        <div class="overflow-auto max-h-[350px]">
          <table class="data-table">
            <thead><tr><th>序号</th><th>姓名</th><th>语文</th><th>数学</th><th>英语</th><th>道法</th><th>科学</th><th>总分</th><th>班排</th><th>年排</th></tr></thead>
            <tbody>
              <tr v-for="(s, i) in classStudents" :key="i">
                <td>{{ s.序号 }}</td><td class="font-medium">{{ s.姓名 }}</td>
                <td>{{ s.语文 ?? '-' }}</td><td>{{ s.数学 ?? '-' }}</td><td>{{ s.英语 ?? '-' }}</td>
                <td>{{ s.道德与法治 ?? '-' }}</td><td>{{ s.科学 ?? '-' }}</td>
                <td class="font-bold text-[var(--color-accent)]">{{ s.总分 }}</td>
                <td>{{ s.班级名次 }}</td><td>{{ s.年级名次 }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { FolderOpen, Download } from 'lucide-vue-next'
import { api } from '@/services/api'

const exams = ref<any[]>([])
const 当前考试编号 = ref(0)
const activeGrade = ref('一')
const activeClass = ref('')
const allClassData = ref<Record<string, any[]>>({})
const grades = ['一', '二', '三', '四', '五', '六']

onMounted(async () => {
  exams.value = await api.获取考试列表()
  if (exams.value.length > 0) {
    当前考试编号.value = exams.value[0].编号
    await 加载分班数据()
  }
})

const classes = computed(() => Object.keys(allClassData.value).sort())

const classStudents = computed(() => allClassData.value[activeClass.value] || [])

async function 加载分班数据() {
  if (!当前考试编号.value) return
  allClassData.value = await api.获取分班数据(当前考试编号.value, activeGrade.value)
  const keys = Object.keys(allClassData.value).sort()
  if (keys.length > 0) activeClass.value = keys[0]
}

async function 切换年级(g: string) {
  activeGrade.value = g
  await 加载分班数据()
}
</script>
