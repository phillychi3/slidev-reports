<script setup lang="ts">
// 幾個簡單的線條圖示（專案裡沒有可用的 iconify 圖示集）
defineProps<{ name: 'check' | 'question' | 'user' | 'pin' }>()
</script>

<template>
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-1em h-1em inline-block">
    <template v-if="name === 'check'">
      <circle cx="12" cy="12" r="9.5" />
      <path d="M7.8 12.3l2.8 2.8 5.6-6" />
    </template>
    <template v-else-if="name === 'question'">
      <circle cx="12" cy="12" r="9.5" />
      <path d="M9.6 9.4a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1.1.9-1.1 1.6v.4" />
      <circle cx="12" cy="17" r=".6" fill="currentColor" />
    </template>
    <template v-else-if="name === 'user'">
      <circle cx="12" cy="8" r="4" />
      <path d="M4.5 20.5c1.3-3.6 4.2-5.5 7.5-5.5s6.2 1.9 7.5 5.5" />
    </template>
    <template v-else-if="name === 'pin'">
      <path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z" />
      <circle cx="12" cy="10" r="2.4" />
    </template>
  </svg>
</template>
