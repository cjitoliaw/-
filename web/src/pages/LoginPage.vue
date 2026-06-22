<template>
  <div class="min-h-screen flex">
    <!-- Left brand panel -->
    <div class="hidden lg:flex w-[480px] bg-gradient-to-br from-gray-900 via-gray-800 to-amber-900 flex-col items-center justify-center relative overflow-hidden">
      <div class="absolute inset-0 opacity-10">
        <div class="absolute top-20 left-10 w-64 h-64 rounded-full bg-amber-400 blur-3xl"></div>
        <div class="absolute bottom-20 right-10 w-96 h-96 rounded-full bg-amber-600 blur-3xl"></div>
      </div>
      <div class="relative z-10 text-center px-12">
        <div class="w-20 h-20 mx-auto mb-6 rounded-2xl bg-gradient-to-br from-amber-400 to-amber-600 flex items-center justify-center shadow-2xl shadow-amber-500/20">
          <GraduationCap :size="40" class="text-gray-900" />
        </div>
        <h1 class="text-3xl font-bold text-white mb-3">成绩统计系统</h1>
        <p class="text-gray-400 leading-relaxed">
          小学考试成绩在线管理平台<br/>
          一键导入 · 自动汇总 · 智能排名
        </p>
      </div>
    </div>

    <!-- Right form panel -->
    <div class="flex-1 flex items-center justify-center bg-[var(--color-bg)] p-8">
      <div class="w-full max-w-[380px]">
        <!-- Tabs -->
        <div class="tab-bar mb-8">
          <div
            :class="['tab-item flex-1 text-center', { active: isLogin }]"
            @click="isLogin = true"
          >登录</div>
          <div
            :class="['tab-item flex-1 text-center', { active: !isLogin }]"
            @click="isLogin = false"
          >注册</div>
        </div>

        <!-- Login Form -->
        <form v-if="isLogin" @submit.prevent="handleLogin" class="space-y-5">
          <div>
            <label class="block text-sm text-[var(--color-text-muted)] mb-2">邮箱</label>
            <input
              v-model="loginForm.email"
              type="email"
              class="input"
              placeholder="请输入邮箱地址"
              required
            />
          </div>
          <div>
            <label class="block text-sm text-[var(--color-text-muted)] mb-2">密码</label>
            <input
              v-model="loginForm.password"
              type="password"
              class="input"
              placeholder="请输入密码"
              required
            />
          </div>
          <div class="flex items-center justify-between text-sm">
            <label class="flex items-center gap-2 text-[var(--color-text-muted)] cursor-pointer">
              <input type="checkbox" v-model="loginForm.remember" class="accent-[var(--color-accent)]" />
              记住我
            </label>
            <a href="#" class="text-[var(--color-accent)] hover:underline">忘记密码？</a>
          </div>
          <button type="submit" class="btn btn-primary w-full py-3 text-base">
            登 录
          </button>
        </form>

        <!-- Register Form -->
        <form v-else @submit.prevent="handleRegister" class="space-y-5">
          <div>
            <label class="block text-sm text-[var(--color-text-muted)] mb-2">姓名</label>
            <input v-model="registerForm.name" type="text" class="input" placeholder="请输入姓名" required />
          </div>
          <div>
            <label class="block text-sm text-[var(--color-text-muted)] mb-2">邮箱</label>
            <input v-model="registerForm.email" type="email" class="input" placeholder="请输入邮箱地址" required />
          </div>
          <div>
            <label class="block text-sm text-[var(--color-text-muted)] mb-2">密码</label>
            <input v-model="registerForm.password" type="password" class="input" placeholder="请设置密码（至少6位）" required />
          </div>
          <div>
            <label class="block text-sm text-[var(--color-text-muted)] mb-2">角色</label>
            <select v-model="registerForm.role" class="input">
              <option value="admin">教务管理员</option>
              <option value="teacher">科任教师</option>
            </select>
          </div>
          <button type="submit" class="btn btn-primary w-full py-3 text-base">
            注 册
          </button>
        </form>

        <div class="mt-6 text-center text-xs text-[var(--color-text-muted)]">
          仅作界面展示，输入任意内容点击登录即可进入
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { GraduationCap } from 'lucide-vue-next'

const router = useRouter()
const isLogin = ref(true)

const loginForm = ref({ email: '', password: '', remember: false })
const registerForm = ref({ name: '', email: '', password: '', role: 'admin' })

onMounted(() => {
  router.push('/dashboard')
})

function handleLogin() {
  if (loginForm.value.email && loginForm.value.password) {
    router.push('/dashboard')
  }
}

function handleRegister() {
  if (registerForm.value.email && registerForm.value.password && registerForm.value.name) {
    router.push('/dashboard')
  }
}
</script>
