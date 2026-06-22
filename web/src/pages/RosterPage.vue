<template>
  <div class="space-y-6">
    <!-- Student roster -->
    <div class="card p-0 overflow-hidden">
      <div class="p-4 border-b border-[var(--color-border)] flex items-center justify-between">
        <div class="card-header m-0"><Users :size="18" class="text-[var(--color-accent)]" /> 学生花名册</div>
        <button class="btn btn-primary btn-sm" @click="添加学生"><Plus :size="14" /> 添加学生</button>
      </div>
      <div class="overflow-auto max-h-[300px]">
        <table class="data-table">
          <thead><tr><th>序号</th><th>姓名</th><th>性别</th><th>年级</th><th>班级</th><th>免考</th><th>操作</th></tr></thead>
          <tbody>
            <tr v-for="s in roster" :key="s.编号">
              <td>{{ s.序号 }}</td><td class="font-medium">{{ s.姓名 }}</td><td>{{ s.性别 }}</td>
              <td>{{ s.年级 }}</td><td>{{ s.班级 }}</td>
              <td><span :class="['badge', s.是否免考 ? 'badge-warning' : 'badge-success']">{{ s.是否免考 ? '免考' : '正常' }}</span></td>
              <td><button class="text-[var(--color-danger)] hover:opacity-80 text-xs" @click="删除学生(s.编号)">删除</button></td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- Teacher assignment -->
    <div class="card p-0 overflow-hidden">
      <div class="p-4 border-b border-[var(--color-border)]">
        <div class="card-header m-0"><UserCheck :size="18" class="text-[var(--color-accent)]" /> 任课教师信息</div>
      </div>
      <div class="overflow-auto max-h-[300px]">
        <table class="data-table">
          <thead><tr><th>班级</th><th>语文</th><th>数学</th><th>英语</th><th>道法</th><th>科学</th></tr></thead>
          <tbody>
            <tr v-for="t in teachers" :key="t.班级">
              <td class="font-medium">{{ t.班级 }}</td>
              <td>{{ t.语文教师 }}</td><td>{{ t.数学教师 }}</td><td>{{ t.英语教师 }}</td><td>{{ t.道法教师 }}</td><td>{{ t.科学教师 }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- Exempt students -->
    <div class="card p-0 overflow-hidden">
      <div class="p-4 border-b border-[var(--color-border)]">
        <div class="card-header m-0"><ShieldAlert :size="18" class="text-[var(--color-warning)]" /> 随班就读免考名单</div>
      </div>
      <div v-if="exemptList.length === 0" class="p-8 text-center text-sm text-[var(--color-text-muted)]">暂无免考学生</div>
      <div v-else class="overflow-auto">
        <table class="data-table">
          <thead><tr><th>姓名</th><th>班级</th><th>操作</th></tr></thead>
          <tbody>
            <tr v-for="(s, i) in exemptList" :key="i">
              <td class="font-medium">{{ s.姓名 }}</td><td>{{ s.班级 }}</td>
              <td><button class="text-[var(--color-danger)] hover:opacity-80 text-xs">移除</button></td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { Users, UserCheck, ShieldAlert, Plus } from 'lucide-vue-next'
import { api } from '@/services/api'

const roster = ref<any[]>([])
const teachers = ref<any[]>([])

const exemptList = computed(() => roster.value.filter(s => s.是否免考))

onMounted(async () => {
  const [r, t] = await Promise.all([api.获取花名册(), api.获取任课信息()])
  roster.value = r
  teachers.value = t
})

function 添加学生() {
  alert('添加学生功能')
}

async function 删除学生(sid: number) {
  await api.删除花名册(sid)
  roster.value = await api.获取花名册()
}
</script>
