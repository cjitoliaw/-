<template>
  <aside class="w-[220px] bg-[var(--color-surface)] border-r border-[var(--color-border)] flex flex-col shrink-0">
    <!-- Logo -->
    <div class="p-5 border-b border-[var(--color-border)]">
      <div class="flex items-center gap-3">
        <div class="w-9 h-9 rounded-lg bg-gradient-to-br from-amber-400 to-amber-600 flex items-center justify-center">
          <GraduationCap :size="20" class="text-gray-900" />
        </div>
        <div>
          <div class="text-sm font-bold text-[var(--color-text)]">成绩统计系统</div>
          <div class="text-[10px] text-[var(--color-text-muted)]">Grade Statistics</div>
        </div>
      </div>
    </div>

    <!-- Nav Items -->
    <nav class="flex-1 py-3 px-3 space-y-1 overflow-auto">
      <router-link
        v-for="item in navItems"
        :key="item.path"
        :to="item.path"
        class="flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm transition-all duration-200"
        :class="isActive(item.path) ? 'bg-[rgba(240,160,64,0.12)] text-[var(--color-accent)]' : 'text-[var(--color-text-muted)] hover:bg-[var(--color-surface-hover)] hover:text-[var(--color-text)]'"
      >
        <component :is="item.icon" :size="18" />
        <span>{{ item.label }}</span>
      </router-link>
    </nav>

    <!-- Footer -->
    <div class="p-4 border-t border-[var(--color-border)]">
      <div class="text-xs text-[var(--color-text-muted)]">v1.0.0 网页版</div>
    </div>
  </aside>
</template>

<script setup lang="ts">
import { useRoute } from 'vue-router'
import {
  LayoutDashboard, Upload, BarChart3, Users, FileSpreadsheet,
  Trophy, UserRoundCheck, GraduationCap
} from 'lucide-vue-next'

const route = useRoute()

const navItems = [
  { path: '/dashboard', label: '工作台', icon: LayoutDashboard },
  { path: '/import', label: '成绩导入', icon: Upload },
  { path: '/summary', label: '成绩汇总', icon: BarChart3 },
  { path: '/students', label: '学生成绩', icon: Users },
  { path: '/export', label: '分班导出', icon: FileSpreadsheet },
  { path: '/top10', label: '十佳登分册', icon: Trophy },
  { path: '/roster', label: '花名册管理', icon: UserRoundCheck },
]

function isActive(path: string): boolean {
  return route.path === path || route.path.startsWith(path + '/')
}
</script>
