<script setup lang="ts">
// 背景光暈：幾塊模糊的多邊形，每頁依 glowSeed 換位置，換頁時慢慢移動。
// 頁面 frontmatter 可設：glow（分布範圍）、glowOpacity、glowSeed
import { useNav } from '@slidev/client'
import { computed, ref, watch } from 'vue'

type Range = [number, number]

const { currentSlideRoute } = useNav()
const fm = computed(() => (currentSlideRoute.value.meta?.slide as any)?.frontmatter || {})
const area = computed(() => String(fm.value.glow || 'full'))
const opacity = computed(() => +(fm.value.glowOpacity ?? 0.35))
const seed = computed(() => String(fm.value.glowSeed ?? 'ble'))

// mulberry32：固定種子的亂數，讓同一頁每次光暈都一樣
function rng(s: string) {
  let h = 1779033703
  for (const ch of s) h = Math.imul(h ^ ch.charCodeAt(0), 3432918353)
  return () => {
    h += 0x6D2B79F5
    let t = h
    t = Math.imul(t ^ (t >>> 15), t | 1)
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61)
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296
  }
}

function limits(a: string) {
  let x: Range = [0, 1]
  let y: Range = [0, 1]
  for (const p of a.split('-')) {
    if (p === 'top') y = [-0.2, 0.6]
    if (p === 'bottom') y = [0.4, 1.2]
    if (p === 'left') x = [-0.2, 0.6]
    if (p === 'right') x = [0.4, 1.2]
    if (p === 'center') { x = [0.25, 0.75]; y = [0.25, 0.75] }
  }
  return { x, y }
}

function points(n: number, salt: string) {
  const r = rng(`${seed.value}-${currentSlideRoute.value.no}-${salt}`)
  const { x, y } = limits(area.value)
  const pick = ([a, b]: Range) => (r() * (b - a) + a) * 1.6 - 0.3
  return Array.from({ length: n }, () => `${pick(x) * 100}% ${pick(y) * 100}%`).join(', ')
}

const p1 = ref('')
const p2 = ref('')
const p3 = ref('')
watch([currentSlideRoute, seed, area], () => {
  p1.value = points(10, 'a')
  p2.value = points(6, 'b')
  p3.value = points(3, 'c')
}, { immediate: true })
</script>

<template>
  <div class="bg" aria-hidden="true">
    <div class="clip from-blue" :style="{ clipPath: `polygon(${p1})`, opacity }" />
    <div class="clip from-cyan" :style="{ clipPath: `polygon(${p2})`, opacity }" />
    <div class="clip from-amber" :style="{ clipPath: `polygon(${p3})`, opacity: opacity * 0.5 }" />
  </div>
</template>

<style scoped>
.bg {
  position: absolute;
  inset: 0;
  z-index: -10;
  overflow: hidden;
  pointer-events: none;
  background: #000;
  filter: blur(70px);
  transform: translateZ(0);
}

.clip {
  position: absolute;
  inset: 0;
  transition: all 2.5s ease;
}

.from-blue { background: linear-gradient(90deg, #2563eb, #22d3ee); }
.from-cyan { background: linear-gradient(270deg, #0ea5e9, #67e8f9); }
.from-amber { background: linear-gradient(0deg, #f59e0b, #fcd34d); }
</style>
