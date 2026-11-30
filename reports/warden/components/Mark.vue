<script setup>
defineProps({ size: { type: Number, default: 28 }, spin: { type: Boolean, default: true } })
</script>

<template>
  <svg :width="size" :height="size" viewBox="0 0 40 40" class="mark" aria-label="WARDEN">
    <defs>
      <linearGradient id="mk-sw" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stop-color="#7cc4ff" stop-opacity="0" />
        <stop offset="1" stop-color="#7cc4ff" stop-opacity=".9" />
      </linearGradient>
    </defs>
    <circle cx="20" cy="20" r="18" fill="none" stroke="#7cc4ff" stroke-opacity=".9" stroke-width="2" />
    <circle cx="20" cy="20" r="11" fill="none" stroke="#7cc4ff" stroke-opacity=".45" stroke-width="1.5" />
    <g :class="{ sweep: spin }" style="transform-origin: 20px 20px">
      <path d="M20 20 L38 20 A18 18 0 0 0 32.7 7.3 Z" fill="url(#mk-sw)" />
    </g>
    <circle cx="20" cy="20" r="3" fill="#e9eff6" />
    <circle cx="29" cy="12" r="2" fill="#3ddc97" />
  </svg>
</template>

<style scoped>
.mark { display: inline-block; vertical-align: middle; }
.sweep { animation: mk 4s linear infinite; }
@keyframes mk { to { transform: rotate(-360deg) } }
</style>
