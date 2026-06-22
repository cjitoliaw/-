<template>
  <header class="h-14 bg-[var(--color-surface)] border-b border-[var(--color-border)] flex items-center justify-between px-6 shrink-0">
    <div>
      <h2 class="text-sm font-semibold text-[var(--color-text)]">{{ pageTitle }}</h2>
    </div>
    <div class="flex items-center gap-4">
      <div class="flex items-center gap-2 text-[var(--color-text-muted)]">
        <div class="w-8 h-8 rounded-full bg-[var(--color-surface-hover)] flex items-center justify-center">
          <User :size="16" />
        </div>
        <span class="text-sm">教务管理员</span>
      </div>
      <button
        class="btn btn-outline btn-sm"
        @click="$router.push('/login')"
      >
        <LogOut :size="14" />
        退出
      </button>
    </div>
  </header>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { User, LogOut } from 'lucide-vue-next'

const route = useRoute()

const titles: Record<string, string> = {
  '/dashboard': '工作台',
  '/import': '成绩导入',
  '/summary': '成绩汇总',
  '/students': '学生成绩',
  '/export': '分班导出',
  '/top10': '十佳登分册',
  '/roster': '花名册管理',
}

const pageTitle = computed(() => titles[route.path] || '成绩统计系统')
</script>
