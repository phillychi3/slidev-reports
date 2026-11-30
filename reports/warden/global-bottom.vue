<script setup>
import { computed } from 'vue'
import { useNav } from '@slidev/client'
const { currentPage, total } = useNav()
const show = computed(() => currentPage.value > 1 && currentPage.value < total.value)
const pct = computed(() => ((currentPage.value - 1) / Math.max(1, total.value - 1)) * 100)
</script>

<template>
  <div v-if="show" class="foot">
    <div class="brand"><Mark :size="18" /><span>WARDEN</span></div>
    <div class="pg mono">{{ String(currentPage).padStart(2, '0') }} <span>/ {{ String(total).padStart(2, '0') }}</span></div>
    <div class="bar"><i :style="{ width: pct + '%' }" /></div>
  </div>
</template>

<style scoped>
.foot { position: absolute; left: 0; right: 0; bottom: 0; height: 44px; z-index: 20; pointer-events: none; }
.brand { position: absolute; left: 72px; bottom: 16px; display: flex; gap: 8px; align-items: center; font: 800 13px/1 "JetBrains Mono", monospace; letter-spacing: .22em; color: #8a9bb0; }
.pg { position: absolute; right: 72px; bottom: 16px; font: 700 13px/1 "JetBrains Mono", monospace; color: #e9eff6; }
.pg span { color: #56677b; }
.bar { position: absolute; left: 0; right: 0; bottom: 0; height: 3px; background: rgba(124,196,255,.08); }
.bar i { display: block; height: 100%; background: linear-gradient(90deg, #3d8bd9, #7cc4ff); box-shadow: 0 0 12px #7cc4ff; transition: width .8s cubic-bezier(.22,1,.36,1); }
</style>
