<script setup>
import { computed } from 'vue'
const props = defineProps({ step: { type: Number, default: 0 } })
const lanes = [
  { t: 'Agent 引擎', s: 'LangGraph', x: 110, c: '#ff9f5a' },
  { t: 'Control Tower', s: '憑證', x: 420, c: '#7cc4ff' },
  { t: '陳經理手機', s: 'HITL', x: 730, c: '#ffb547' },
  { t: '郵件系統', s: '經由閘道', x: 1010, c: '#8a9bb0' },
]
const L = Object.fromEntries(lanes.map((l, i) => [i, l.x]))
const msgs = [
  { f: 0, t: 1, l: 'send_email · 高風險 → interrupt', c: '#ffb547', g: 1 },
  { f: 0, self: true, l: 'checkpoint 寫入 · 釋放算力', c: '#ff9f5a', g: 1 },
  { f: 1, t: 2, l: '推播：原始參數 ＋ 動作雜湊 a91e…', c: '#ffb547', g: 1 },
  { band: '⋯　3 小時後　⋯', g: 2 },
  { f: 2, t: 1, l: '核准（綁定 a91e…）', c: '#3ddc97', g: 2 },
  { f: 1, self: true, l: '重新檢查：附件仍是 v3？收件人仍在清單？政策版本？', c: '#7cc4ff', g: 2 },
  { f: 1, t: 0, l: '一次性寄信憑證 ＋ Idempotency-Key', c: '#3ddc97', g: 3 },
  { f: 0, t: 3, l: 'send_email（第一次）', c: '#3ddc97', g: 3 },
  { f: 0, t: 3, l: '網路逾時 → 重試，同一把 key', c: '#ff9f5a', g: 3, dash: true },
  { f: 3, t: 0, l: '閘道去重：不重寄，回傳第一次結果', c: '#7cc4ff', g: 3, back: true },
  { f: 1, self: true, l: '撤銷憑證 · 回收沙箱 · 封存稽核', c: '#3ddc97', g: 4 },
]
const rows = computed(() => {
  let y = 88
  return msgs.map(m => { const r = { ...m, y }; y += m.band ? 36 : 33; return r })
})
</script>

<template>
  <div class="rs">
    <svg viewBox="0 0 1136 450" width="1136" height="450">
      <defs>
        <marker v-for="m in ['ffb547', '3ddc97', '7cc4ff', 'ff9f5a']" :id="'rs' + m" :key="m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" :fill="'#' + m" /></marker>
      </defs>
      <g v-for="(l, i) in lanes" :key="i">
        <rect :x="l.x - 90" y="8" width="180" height="54" rx="12" fill="#0f1722" :stroke="l.c" stroke-opacity=".7" stroke-width="1.4" />
        <text :x="l.x" y="32" class="lt" text-anchor="middle">{{ l.t }}</text>
        <text :x="l.x" y="51" class="ls" text-anchor="middle">{{ l.s }}</text>
        <line :x1="l.x" y1="62" :x2="l.x" y2="440" :stroke="l.c" stroke-opacity=".3" stroke-dasharray="3 6" />
      </g>
      <g v-for="(m, i) in rows" :key="'m' + i" class="msg" :class="{ on: step >= m.g }" :style="{ transitionDelay: step >= m.g ? (i % 4) * 0.12 + 's' : '0s' }">
        <template v-if="m.band">
          <rect x="20" :y="m.y - 16" width="1096" height="28" rx="6" fill="rgba(255,181,71,.07)" />
          <text x="568" :y="m.y + 3" class="band" text-anchor="middle">{{ m.band }}</text>
        </template>
        <template v-else-if="m.self">
          <path :d="`M${L[m.f]} ${m.y - 10} h34 v18 h-30`" fill="none" :stroke="m.c" stroke-width="1.6" :marker-end="`url(#rs${m.c.slice(1)})`" />
          <text :x="L[m.f] + 44" :y="m.y + 4" class="ml" :fill="m.c">{{ m.l }}</text>
        </template>
        <template v-else>
          <line :x1="L[m.f]" :y1="m.y" :x2="L[m.t] + (L[m.t] > L[m.f] ? -4 : 4)" :y2="m.y" :stroke="m.c" stroke-width="1.6" :stroke-dasharray="m.dash || m.back ? '5 5' : null" :marker-end="`url(#rs${m.c.slice(1)})`" />
          <text :x="(L[m.f] + L[m.t]) / 2" :y="m.y - 7" class="ml" :fill="m.c" text-anchor="middle">{{ m.l }}</text>
        </template>
      </g>
    </svg>
  </div>
</template>

<style scoped>
.rs { margin-top: 10px; }
svg { display: block; overflow: visible; }
.lt { font: 800 15px "Noto Sans TC", sans-serif; fill: #e9eff6; }
.ls { font: 500 11.5px "JetBrains Mono", monospace; fill: #8a9bb0; }
.ml { font: 600 13.5px "Noto Sans TC", "JetBrains Mono", sans-serif; }
.band { font: 800 14px "Noto Sans TC", sans-serif; fill: #ffb547; letter-spacing: .1em; }
.msg { opacity: 0; transform: translateX(-10px); transition: opacity .5s var(--ease), transform .5s var(--ease); }
.msg.on { opacity: 1; transform: none; }
</style>
