<script setup>
import { computed } from 'vue'
const props = defineProps({
  size: { type: Number, default: 600 },
  period: { type: Number, default: 6 },
  tags: { type: Boolean, default: true },
})
const C = 320, R = 290
const blips = [
  { a: 28, r: .62, c: '#3ddc97', t: 'read_file', s: '放行' },
  { a: 74, r: .38, c: '#3ddc97', t: 'query_db', s: '放行' },
  { a: 118, r: .78, c: '#ffb547', t: 'send_email', s: '待核准' },
  { a: 168, r: .52, c: '#3ddc97', t: 'write_file', s: '放行' },
  { a: 214, r: .7, c: '#ff5d6c', t: 'http.post', s: '攔截' },
  { a: 262, r: .3, c: '#3ddc97', t: 'git.diff', s: '放行' },
  { a: 305, r: .84, c: '#3ddc97', t: 'search', s: '放行' },
  { a: 338, r: .46, c: '#ffb547', t: 'deploy', s: '待核准' },
]
const pts = computed(() => blips.map((b, i) => {
  const rad = b.a * Math.PI / 180
  const x = C + b.r * R * Math.sin(rad), y = C - b.r * R * Math.cos(rad)
  const delay = (b.a / 360) * props.period - props.period
  const right = x < C + 140
  return { ...b, x, y, delay, right, i }
}))
const ticks = Array.from({ length: 72 }, (_, i) => i * 5)
</script>

<template>
  <div class="radar" :style="{ width: size + 'px', height: size + 'px' }">
    <div class="inner" :style="{ transform: `scale(${size / 640})` }">
      <svg width="640" height="640" viewBox="0 0 640 640" class="rings">
        <defs>
          <radialGradient id="rd-bg" cx="50%" cy="50%" r="50%">
            <stop offset="0" stop-color="#0f2233" />
            <stop offset=".85" stop-color="#08121b" />
            <stop offset="1" stop-color="#060c12" />
          </radialGradient>
        </defs>
        <circle :cx="C" :cy="C" :r="R + 14" fill="none" stroke="#1c2a39" stroke-width="1" />
        <circle :cx="C" :cy="C" :r="R" fill="url(#rd-bg)" stroke="#2b4a66" stroke-width="1.5" />
        <circle v-for="k in [.25, .5, .75]" :key="k" :cx="C" :cy="C" :r="R * k" fill="none" stroke="#7cc4ff" stroke-opacity=".14" />
        <line :x1="C - R" :y1="C" :x2="C + R" :y2="C" stroke="#7cc4ff" stroke-opacity=".12" />
        <line :x1="C" :y1="C - R" :x2="C" :y2="C + R" stroke="#7cc4ff" stroke-opacity=".12" />
        <g v-for="d in ticks" :key="d" :transform="`rotate(${d} ${C} ${C})`">
          <line :x1="C" :y1="C - R - 14" :x2="C" :y2="C - R - (d % 30 === 0 ? 2 : 8)" stroke="#7cc4ff" :stroke-opacity="d % 30 === 0 ? .6 : .25" />
        </g>
        <text v-for="d in [0, 90, 180, 270]" :key="'l' + d" :x="C + (R + 30) * Math.sin(d * Math.PI / 180)" :y="C - (R + 30) * Math.cos(d * Math.PI / 180) + 4" class="deg">{{ String(d).padStart(3, '0') }}</text>
      </svg>
      <div class="sweep" :style="{ animationDuration: period + 's', left: (C - R) + 'px', top: (C - R) + 'px', width: R * 2 + 'px', height: R * 2 + 'px' }" />
      <div v-for="p in pts" :key="p.i" class="blip" :style="{ left: p.x + 'px', top: p.y + 'px', color: p.c, animationDuration: period + 's', animationDelay: p.delay + 's' }">
        <i />
        <div v-if="tags" class="tag mono" :class="{ left: !p.right }">
          <b>{{ p.t }}</b><span>{{ p.s }}</span>
        </div>
      </div>
      <div class="hub"><span /></div>
    </div>
  </div>
</template>

<style scoped>
.radar { position: relative; }
.inner { position: absolute; left: 0; top: 0; width: 640px; height: 640px; transform-origin: 0 0; }
.rings { position: absolute; inset: 0; }
.deg { font: 600 11px "JetBrains Mono", monospace; fill: #56677b; text-anchor: middle; }
.sweep {
  position: absolute; border-radius: 50%;
  background: conic-gradient(from 300deg, rgba(124,196,255,0) 0deg, rgba(124,196,255,.05) 30deg, rgba(124,196,255,.38) 59.5deg, rgba(186,226,255,.9) 60deg, rgba(124,196,255,0) 60.6deg);
  animation: spin linear infinite;
  mix-blend-mode: screen;
}
@keyframes spin { to { transform: rotate(360deg) } }
.blip { position: absolute; width: 0; height: 0; animation-name: flash; animation-timing-function: linear; animation-iteration-count: infinite; }
.blip i { position: absolute; left: -6px; top: -6px; width: 12px; height: 12px; border-radius: 50%; background: currentColor; box-shadow: 0 0 18px 4px currentColor; }
.blip i::after { content: ""; position: absolute; inset: -6px; border-radius: 50%; border: 1.5px solid currentColor; animation: pulse-ring 2s ease-out infinite; }
.tag { position: absolute; left: 14px; top: -30px; display: flex; flex-direction: column; gap: 3px; padding: 6px 9px; border-left: 2px solid currentColor; background: rgba(7,11,16,.78); backdrop-filter: blur(4px); border-radius: 0 6px 6px 0; white-space: nowrap; }
.tag.left { left: auto; right: 14px; border-left: 0; border-right: 2px solid currentColor; border-radius: 6px 0 0 6px; text-align: right; }
.tag b { font-size: 13px; color: #e9eff6; font-weight: 600; }
.tag span { font-size: 12px; font-weight: 700; }
@keyframes flash { 0% { opacity: 1; filter: brightness(1.6) } 8% { opacity: 1; filter: none } 70% { opacity: .5 } 100% { opacity: .38 } }
.hub { position: absolute; left: 310px; top: 310px; width: 20px; height: 20px; border-radius: 50%; background: #0b1622; border: 2px solid #7cc4ff; box-shadow: 0 0 24px #7cc4ff; }
.hub span { position: absolute; inset: 5px; border-radius: 50%; background: #e9eff6; }
</style>
