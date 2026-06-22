import { createRouter, createWebHashHistory } from 'vue-router'
import LoginPage from '@/pages/LoginPage.vue'
import DashboardPage from '@/pages/DashboardPage.vue'
import ImportPage from '@/pages/ImportPage.vue'
import SummaryPage from '@/pages/SummaryPage.vue'
import StudentsPage from '@/pages/StudentsPage.vue'
import ExportPage from '@/pages/ExportPage.vue'
import Top10Page from '@/pages/Top10Page.vue'
import RosterPage from '@/pages/RosterPage.vue'

const routes = [
  {
    path: '/login',
    name: 'login',
    component: LoginPage,
    meta: { layout: 'blank' },
  },
  { path: '/dashboard', name: 'dashboard', component: DashboardPage },
  { path: '/import', name: 'import', component: ImportPage },
  { path: '/summary', name: 'summary', component: SummaryPage },
  { path: '/students', name: 'students', component: StudentsPage },
  { path: '/export', name: 'export', component: ExportPage },
  { path: '/top10', name: 'top10', component: Top10Page },
  { path: '/roster', name: 'roster', component: RosterPage },
  { path: '/', redirect: '/dashboard' },
]

const router = createRouter({
  history: createWebHashHistory(),
  routes,
})

export default router
