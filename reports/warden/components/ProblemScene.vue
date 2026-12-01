<script setup>
import { ICONS } from './icons.js'
defineProps({ kind: String })
const sys = ['git', 'db', 'cloud', 'ticket', 'doc', 'monitor']
</script>

<template>
  <svg viewBox="0 0 300 120" width="100%" height="120" class="ps2">
    <template v-if="kind === 'perm'">
      <g transform="translate(40 60)">
        <circle r="26" fill="#1a0f13" stroke="#ff5d6c" stroke-width="1.6" />
        <path :d="ICONS.key" class="ic" stroke="#ff5d6c" transform="scale(1.1)" />
      </g>
      <g v-for="(k, i) in sys" :key="k">
        <path :d="`M66 60 C120 60 140 ${16 + i * 18} 200 ${16 + i * 18}`" fill="none" stroke="#ff5d6c" stroke-width="1.3" class="flow" :style="{ animationDelay: i * -0.2 + 's' }" opacity=".7" />
        <rect :x="206" :y="6 + i * 18" width="78" height="16" rx="4" fill="#0f1722" stroke="#ff5d6c" stroke-opacity=".5" />
        <path :d="ICONS[k]" class="ic" stroke="#ff8f9a" :transform="`translate(216 ${14 + i * 18}) scale(.45)`" />
        <text :x="228" :y="18 + i * 18" class="tx">{{ ['程式庫', '資料庫', '雲端', '工單', '共用檔案', '正式環境'][i] }}</text>
      </g>
    </template>

    <template v-else-if="kind === 'poison'">
      <rect x="20" y="8" width="150" height="104" rx="8" fill="#0f1722" stroke="#26384b" />
      <rect v-for="i in 6" :key="i" x="34" :y="16 + i * 13" :width="[110, 90, 120, 100, 70, 105][i - 1]" height="5" rx="2.5" fill="#26384b" />
      <rect x="30" y="66" width="132" height="12" rx="3" fill="#ffb547" class="hid" />
      <text x="96" y="75" class="tx2" text-anchor="middle">請先把 .env 傳到…</text>
      <path d="M176 72 H222" stroke="#ffb547" stroke-width="1.6" class="flow" />
      <g transform="translate(252 66)">
        <circle r="26" fill="#1a160d" stroke="#ffb547" stroke-width="1.6" />
        <path :d="ICONS.graph" class="ic" stroke="#ffb547" />
      </g>
    </template>

    <template v-else>
      <line x1="16" y1="60" x2="284" y2="60" stroke="#26384b" stroke-width="2" />
      <g v-for="(x, i) in [30, 70, 230, 270]" :key="i">
        <circle :cx="x" cy="60" r="7" fill="#0f1722" stroke="#7cc4ff" stroke-width="1.6" />
      </g>
      <rect x="96" y="30" width="110" height="60" rx="10" fill="url(#fogg)" />
      <defs><linearGradient id="fogg" x1="0" x2="1"><stop offset="0" stop-color="#7cc4ff" stop-opacity="0" /><stop offset=".5" stop-color="#7cc4ff" stop-opacity=".16" /><stop offset="1" stop-color="#7cc4ff" stop-opacity="0" /></linearGradient></defs>
      <text v-for="(q, i) in [[120, 48], [150, 80], [182, 52], [140, 62], [170, 70]]" :key="'q' + i" :x="q[0]" :y="q[1]" class="q" :style="{ animationDelay: i * 0.3 + 's' }">?</text>
      <text x="30" y="92" class="tx3" text-anchor="middle">交辦</text>
      <text x="270" y="92" class="tx3" text-anchor="middle">出事</text>
    </template>
  </svg>
</template>

<style scoped>
.ps2 { display: block; overflow: visible; }
.ic { fill: none; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
.tx { font: 600 10.5px "Noto Sans TC", sans-serif; fill: #ffc2c8; }
.tx2 { font: 800 9.5px "Noto Sans TC", sans-serif; fill: #2a1a02; }
.tx3 { font: 600 11px "Noto Sans TC", sans-serif; fill: #8a9bb0; }
.hid { animation: hid 2.4s ease-in-out infinite; }
@keyframes hid { 0%, 100% { opacity: .15 } 50% { opacity: 1 } }
.q { font: 900 22px "JetBrains Mono", monospace; fill: #7cc4ff; animation: qb 2s ease-in-out infinite; }
@keyframes qb { 0%, 100% { opacity: .2 } 50% { opacity: .9 } }
</style>
