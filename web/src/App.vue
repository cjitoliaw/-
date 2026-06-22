<template>
  <router-view v-slot="{ Component, route }">
    <transition name="fade" mode="out-in">
      <component :is="Component" v-if="route.meta.layout === 'blank'" />
      <AppLayout v-else>
        <component :is="Component" />
      </AppLayout>
    </transition>
  </router-view>
</template>

<script setup lang="ts">
import AppLayout from '@/components/AppLayout.vue'
</script>
