<script setup>
import { ref, computed, onMounted, onBeforeUnmount } from 'vue'

const props = defineProps({
  size: { type: Number, default: 640 },
  // 燈頭轉一圈的秒數（兩道光束，所以每半圈會有一次正對觀眾的閃光）
  period: { type: Number, default: 8 },
})

const CX = 320
// 燈室中心
const LX = CX, LY = 194
// 透視：圓的縱橫比（略為俯視）
const K = 0.16

// 塔身：上窄下寬的圓錐台
const yT = 240, yB = 540, wT = 36, wB = 62
const w = y => wT + (y - yT) / (yB - yT) * (wB - wT)

// 圓錐台上 y1~y2 的一圈（正面弧線往下彎）
function ring(y1, y2, w1 = w(y1), w2 = w(y2)) {
  return `M ${CX - w1} ${y1} A ${w1} ${w1 * K} 0 0 0 ${CX + w1} ${y1} L ${CX + w2} ${y2} A ${w2} ${w2 * K} 0 0 1 ${CX - w2} ${y2} Z`
}

const body = ring(yT, yB)
const bands = [ring(298, 336), ring(412, 450)]

// 窗戶：放在圓柱面不同角度，越靠邊越窄，做出立體感
const windows = [
  { y: 362, a: -8, h: 24 },
  { y: 478, a: 38, h: 26 },
  { y: 262, a: 30, h: 18 },
].map(o => {
  const r = w(o.y), rad = o.a * Math.PI / 180
  const ww = 14 * Math.cos(rad)
  return { x: CX + r * Math.sin(rad) - ww / 2, y: o.y, ww, h: o.h, lit: o.a === -8 }
})

// 迴廊欄杆的立柱
const GY = 228, GR = 52, RY = 212, RR = 50
const posts = Array.from({ length: 12 }, (_, i) => {
  const t = (i * 30 + 15) * Math.PI / 180
  return {
    x1: CX + GR * .96 * Math.cos(t), y1: GY + GR * .96 * K * Math.sin(t),
    x2: CX + RR * Math.cos(t), y2: RY + RR * K * Math.sin(t),
    front: Math.sin(t) > 0,
  }
})

// 燈室玻璃的窗框：正面弧線上等角度分佈，靠邊會擠在一起
const LR = 24, LT = 170, LBm = 218
const mullions = [30, 60, 90, 120, 150].map(d => {
  const t = d * Math.PI / 180
  return { x: CX + LR * Math.cos(t), dy: LR * K * Math.sin(t) }
})

// 迴廊下托架的肋條
const ribs = [-.8, -.45, -.15, .15, .45, .8]
const w252 = w(252)

const stars = [
  [70, 80], [140, 40], [210, 120], [470, 60], [540, 130], [600, 50], [40, 220], [590, 260], [110, 300], [520, 330], [260, 50], [400, 110],
]
// 海面上的燈光倒影
const glints = [
  [592, 18], [602, 30], [612, 14], [622, 40], [632, 22], [642, 48], [652, 26], [662, 56],
]

// ── 旋轉光束 ─────────────────────────────────────────────
// 燈頭繞垂直軸旋轉。角度 a：0 = 正對觀眾，90° = 指向右方。
// 投影到畫面上：水平長度 ∝ sin a；朝觀眾時因俯視而略往下偏、遠端變寬；
// 朝後方的光束畫在燈室後面，朝前的畫在燈室前面。
const t = ref(0)
let raf = 0
onMounted(() => {
  const t0 = performance.now()
  const tick = now => { t.value = (now - t0) / 1000; raf = requestAnimationFrame(tick) }
  raf = requestAnimationFrame(tick)
})
onBeforeUnmount(() => cancelAnimationFrame(raf))

const BEAM_LEN = 540
function beam(a, id) {
  const s = Math.sin(a), c = Math.cos(a)
  const ex = LX + BEAM_LEN * s
  const ey = LY + BEAM_LEN * K * .9 * c
  const hw = 88 * (1 + .45 * c)     // 遠端半寬：越朝觀眾越寬
  const cw = hw * .32               // 光芯半寬
  const r0 = 7
  const pts = `${LX},${LY - r0} ${ex},${ey - hw} ${ex},${ey + hw * .85} ${LX},${LY + r0}`
  const core = `${LX},${LY - 3} ${ex},${ey - cw} ${ex},${ey + cw * .85} ${LX},${LY + 3}`
  return { id, pts, core, ex, ey, front: c > 0, alpha: Math.max(0, .52 + .42 * c) * Math.min(1, Math.abs(s) * 3) }
}
const ang = computed(() => (t.value / props.period) * Math.PI * 2 + Math.PI * .38)
const beams = computed(() => [beam(ang.value, 0), beam(ang.value + Math.PI, 1)])
// 光束正對觀眾時的閃光強度 0~1
const flare = computed(() => {
  const c = Math.abs(Math.cos(ang.value))
  return Math.pow(c, 14)
})
</script>

<template>
  <div class="lh" :style="{ width: size + 'px', height: size + 'px' }">
    <div class="inner" :style="{ transform: `scale(${size / 640})` }">
      <svg width="640" height="640" viewBox="0 0 640 640" overflow="visible">
        <defs>
          <radialGradient id="lh-bg" cx="50%" cy="50%" r="50%">
            <stop offset="0" stop-color="#13283b" />
            <stop offset=".7" stop-color="#08121b" stop-opacity=".9" />
            <stop offset="1" stop-color="#060c12" stop-opacity="0" />
          </radialGradient>
          <radialGradient id="lh-halo" cx="50%" cy="50%" r="50%">
            <stop offset="0" stop-color="#fff8e6" stop-opacity="1" />
            <stop offset=".18" stop-color="#ffe2a0" stop-opacity=".6" />
            <stop offset=".5" stop-color="#ffc061" stop-opacity=".16" />
            <stop offset="1" stop-color="#ffb547" stop-opacity="0" />
          </radialGradient>
          <!-- 每道光束各自一組漸層，方向跟著光束端點走 -->
          <template v-for="b in beams" :key="'g' + b.id">
            <linearGradient :id="'lh-bs' + b.id" gradientUnits="userSpaceOnUse" :x1="LX" :y1="LY" :x2="b.ex" :y2="b.ey">
              <stop offset="0" stop-color="#ffe9b8" stop-opacity=".85" />
              <stop offset=".3" stop-color="#ffd27a" stop-opacity=".34" />
              <stop offset=".7" stop-color="#ffc061" stop-opacity=".1" />
              <stop offset="1" stop-color="#ffb547" stop-opacity="0" />
            </linearGradient>
            <linearGradient :id="'lh-bc' + b.id" gradientUnits="userSpaceOnUse" :x1="LX" :y1="LY" :x2="b.ex" :y2="b.ey">
              <stop offset="0" stop-color="#ffffff" stop-opacity=".95" />
              <stop offset=".2" stop-color="#fff2cc" stop-opacity=".5" />
              <stop offset=".55" stop-color="#ffe2a0" stop-opacity=".1" />
              <stop offset="1" stop-color="#ffd27a" stop-opacity="0" />
            </linearGradient>
          </template>
          <linearGradient id="lh-ray" x1="0" x2="1">
            <stop offset="0" stop-color="#fff4d6" stop-opacity="0" />
            <stop offset=".5" stop-color="#fff8e6" stop-opacity=".9" />
            <stop offset="1" stop-color="#fff4d6" stop-opacity="0" />
          </linearGradient>
          <filter id="lh-soft" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation="7" />
          </filter>
          <filter id="lh-soft2" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation="2" />
          </filter>

          <!-- 圓柱明暗：左上月光，右側背光 -->
          <linearGradient id="lh-cyl" x1="0" x2="1">
            <stop offset="0" stop-color="#0c1620" />
            <stop offset=".14" stop-color="#22394f" />
            <stop offset=".34" stop-color="#4a6c8c" />
            <stop offset=".46" stop-color="#36536f" />
            <stop offset=".75" stop-color="#172738" />
            <stop offset="1" stop-color="#070d14" />
          </linearGradient>
          <linearGradient id="lh-band" x1="0" x2="1">
            <stop offset="0" stop-color="#4a2f0c" />
            <stop offset=".14" stop-color="#a86a1f" />
            <stop offset=".34" stop-color="#ffd38a" />
            <stop offset=".48" stop-color="#e9a043" />
            <stop offset=".76" stop-color="#7a4a14" />
            <stop offset="1" stop-color="#2e1c07" />
          </linearGradient>
          <linearGradient id="lh-metal" x1="0" x2="1">
            <stop offset="0" stop-color="#0d1823" />
            <stop offset=".32" stop-color="#3f6283" />
            <stop offset=".5" stop-color="#2a4560" />
            <stop offset="1" stop-color="#08111a" />
          </linearGradient>
          <linearGradient id="lh-glass" x1="0" x2="1">
            <stop offset="0" stop-color="#3b2a10" />
            <stop offset=".3" stop-color="#b8863c" />
            <stop offset=".5" stop-color="#ffe7b0" />
            <stop offset=".7" stop-color="#b8863c" />
            <stop offset="1" stop-color="#2a1d0a" />
          </linearGradient>
          <!-- 燈光從上方灑在塔頂 -->
          <linearGradient id="lh-glow-top" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stop-color="#ffcf7a" stop-opacity=".34" />
            <stop offset=".3" stop-color="#ffcf7a" stop-opacity="0" />
          </linearGradient>
          <!-- 迴廊下方的陰影 -->
          <linearGradient id="lh-ao" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stop-color="#000" stop-opacity=".55" />
            <stop offset=".12" stop-color="#000" stop-opacity="0" />
          </linearGradient>
          <linearGradient id="lh-sea" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stop-color="#0d1c2a" />
            <stop offset="1" stop-color="#060c12" stop-opacity="0" />
          </linearGradient>
          <linearGradient id="lh-haze" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stop-color="#7cc4ff" stop-opacity="0" />
            <stop offset=".6" stop-color="#7cc4ff" stop-opacity=".07" />
            <stop offset="1" stop-color="#7cc4ff" stop-opacity="0" />
          </linearGradient>
          <linearGradient id="lh-fade" gradientUnits="userSpaceOnUse" x1="-40" y1="0" x2="680" y2="0">
            <stop offset="0" stop-color="#fff" stop-opacity="0" />
            <stop offset=".3" stop-color="#fff" stop-opacity="1" />
            <stop offset=".8" stop-color="#fff" stop-opacity="1" />
            <stop offset="1" stop-color="#fff" stop-opacity="0" />
          </linearGradient>
          <mask id="lh-sea-mask" maskUnits="userSpaceOnUse" x="-200" y="480" width="1040" height="220">
            <rect x="-200" y="480" width="1040" height="220" fill="url(#lh-fade)" />
          </mask>
          <clipPath id="lh-tower">
            <path :d="body" />
          </clipPath>
        </defs>

        <circle cx="320" cy="300" r="300" fill="url(#lh-bg)" />
        <circle v-for="(s, i) in stars" :key="i" :cx="s[0]" :cy="s[1]" :r="i % 3 === 0 ? 1.6 : 1" fill="#cfe6ff" class="star" :style="{ animationDelay: (i * .37) + 's' }" />

        <!-- 海面、遠方小島、地平線霧氣 -->
        <g mask="url(#lh-sea-mask)">
          <rect x="-40" y="500" width="720" height="60" fill="url(#lh-haze)" />
          <path d="M452 548 Q474 537 498 540 Q522 531 552 539 Q570 541 584 548 Z" fill="#0c1824" stroke="#2b4a66" stroke-opacity=".4" />
          <rect x="-40" y="548" width="720" height="92" fill="url(#lh-sea)" />
          <line x1="-40" y1="548" x2="680" y2="548" stroke="#7cc4ff" stroke-opacity=".22" />
          <g class="waves" :style="{ animationDuration: period * 1.5 + 's' }">
            <path v-for="k in 3" :key="k" :d="`M-120 ${578 + k * 18} q 30 -6 60 0 t 60 0 t 60 0 t 60 0 t 60 0 t 60 0 t 60 0 t 60 0 t 60 0 t 60 0 t 60 0 t 60 0 t 60 0 t 60 0 t 60 0`" fill="none" stroke="#7cc4ff" :stroke-opacity=".2 - k * .05" stroke-width="1.2" />
          </g>
        </g>

        <!-- 朝後方的光束：在燈室後面 -->
        <g class="beam">
          <g v-for="b in beams.filter(b => !b.front)" :key="'bb' + b.id" :opacity="b.alpha">
            <polygon :points="b.pts" :fill="`url(#lh-bs${b.id})`" filter="url(#lh-soft)" />
            <polygon :points="b.core" :fill="`url(#lh-bc${b.id})`" filter="url(#lh-soft2)" />
          </g>
        </g>

        <!-- 燈光在海面的倒影：閃光時變亮 -->
        <g :opacity=".45 + .55 * flare">
          <rect v-for="(g, i) in glints" :key="i" :x="CX - g[1] / 2 + (i % 2 ? 6 : -6)" :y="g[0]" :width="g[1] * (1 + .5 * flare)" height="1.6" rx=".8" fill="#ffcf7a" :opacity=".55 - i * .05" />
        </g>

        <!-- 礁石（後排） -->
        <polygon points="214,566 236,540 262,548 270,572" fill="#132231" />
        <polygon points="236,540 262,548 252,532" fill="#24405a" />
        <polygon points="372,572 384,544 414,540 432,568" fill="#0c1621" />
        <polygon points="384,544 414,540 398,530" fill="#1a2f44" />

        <!-- 基座 -->
        <path :d="ring(540, 560, 78, 78)" fill="url(#lh-metal)" stroke="#3d6182" stroke-opacity=".6" />
        <ellipse :cx="CX" cy="540" rx="78" :ry="78 * K" fill="#1e3247" stroke="#4f7598" stroke-opacity=".6" />

        <!-- 礁石（前排） -->
        <polygon points="196,578 222,556 262,562 290,584" fill="#0f1b28" />
        <polygon points="222,556 262,562 246,550" fill="#2b4a66" />
        <polygon points="290,584 312,566 352,568 372,586" fill="#0b1520" />
        <polygon points="312,566 352,568 330,560" fill="#20384f" />
        <polygon points="362,584 392,560 428,564 450,580" fill="#09121b" />
        <polygon points="392,560 428,564 414,554" fill="#183048" />

        <!-- 塔身 -->
        <path :d="body" fill="url(#lh-cyl)" />
        <path v-for="(b, i) in bands" :key="i" :d="b" fill="url(#lh-band)" />
        <g clip-path="url(#lh-tower)">
          <rect :x="CX - wB" :y="yT" :width="wB * 2" :height="yB - yT" fill="url(#lh-glow-top)" :opacity=".75 + .5 * flare" />
          <rect :x="CX - wB" :y="yT" :width="wB * 2" :height="yB - yT" fill="url(#lh-ao)" />
        </g>
        <line :x1="CX - wT" :y1="yT" :x2="CX - wB" :y2="yB" stroke="#a9d6ff" stroke-opacity=".35" />
        <path :d="body" fill="none" stroke="#3d6182" stroke-opacity=".7" />

        <!-- 窗戶 -->
        <g v-for="(o, i) in windows" :key="'w' + i">
          <rect :x="o.x - 1.5" :y="o.y - 1.5" :width="o.ww + 3" :height="o.h + 3" :rx="(o.ww + 3) / 2" fill="#3d6182" fill-opacity=".55" />
          <rect :x="o.x" :y="o.y" :width="o.ww" :height="o.h" :rx="o.ww / 2" :fill="o.lit ? '#3a2a12' : '#070d14'" />
          <rect v-if="o.lit" :x="o.x + o.ww * .25" :y="o.y + 4" :width="o.ww * .5" :height="o.h - 6" :rx="o.ww * .25" fill="#ffcf7a" fill-opacity=".55" class="win" />
          <line :x1="o.x - 2" :y1="o.y + o.h + 2.5" :x2="o.x + o.ww + 2" :y2="o.y + o.h + 2.5" stroke="#6d93b5" stroke-opacity=".6" stroke-width="1.5" />
        </g>

        <!-- 門 -->
        <path :d="`M ${CX - 16} 551 L ${CX - 16} 520 Q ${CX} 502 ${CX + 16} 520 L ${CX + 16} 551 Z`" fill="#2c4560" />
        <path :d="`M ${CX - 12} 552 L ${CX - 12} 522 Q ${CX} 508 ${CX + 12} 522 L ${CX + 12} 552 Z`" fill="#060b11" />

        <!-- 迴廊下的托架 -->
        <path :d="ring(234, 252, 50, w252)" fill="url(#lh-metal)" />
        <line v-for="(f, i) in ribs" :key="'r' + i" :x1="CX + f * 50" :y1="234 + 50 * K * Math.sqrt(1 - f * f)" :x2="CX + f * w252" :y2="252 + w252 * K * Math.sqrt(1 - f * f)" stroke="#06101a" stroke-opacity=".7" />

        <!-- 迴廊平台 -->
        <path :d="ring(GY, GY + 7, GR, GR)" fill="url(#lh-metal)" stroke="#4f7598" stroke-opacity=".6" />
        <ellipse :cx="CX" :cy="GY" :rx="GR" :ry="GR * K" fill="#284159" stroke="#6d93b5" stroke-opacity=".7" />

        <!-- 欄杆（後半） -->
        <line v-for="(p, i) in posts.filter(p => !p.front)" :key="'pb' + i" :x1="p.x1" :y1="p.y1" :x2="p.x2" :y2="p.y2" stroke="#4f7598" stroke-opacity=".55" />
        <path :d="`M ${CX - RR} ${RY} A ${RR} ${RR * K} 0 0 1 ${CX + RR} ${RY}`" fill="none" stroke="#4f7598" stroke-opacity=".6" />

        <!-- 燈室 -->
        <path :d="ring(LBm, LBm + 8, 30, 30)" fill="url(#lh-metal)" />
        <ellipse :cx="CX" :cy="LBm" rx="30" :ry="30 * K" fill="#1e3247" />
        <path :d="ring(LT, LBm, LR, LR)" fill="url(#lh-glass)" :fill-opacity=".82 + .18 * flare" />
        <!-- 菲涅爾透鏡 -->
        <ellipse :cx="LX" :cy="LY" rx="10" ry="15" fill="#fff4d6" :opacity=".8 + .2 * flare" />
        <line v-for="k in 5" :key="'f' + k" :x1="LX - 9" :y1="LY - 15 + k * 5" :x2="LX + 9" :y2="LY - 15 + k * 5" stroke="#c98a2e" stroke-opacity=".55" />
        <line v-for="(m, i) in mullions" :key="'m' + i" :x1="m.x" :y1="LT + m.dy" :x2="m.x" :y2="LBm + m.dy" stroke="#0b1622" stroke-width="2" />
        <path :d="ring(LT - 6, LT, 27, 27)" fill="url(#lh-metal)" />

        <!-- 燈頂圓頂 -->
        <path :d="`M ${CX - 28} ${LT - 6} C ${CX - 28} 146, ${CX - 14} 136, ${CX} 134 C ${CX + 14} 136, ${CX + 28} 146, ${CX + 28} ${LT - 6} A 28 ${28 * K} 0 0 1 ${CX - 28} ${LT - 6} Z`" fill="url(#lh-metal)" stroke="#6d93b5" stroke-opacity=".7" />
        <path :d="`M ${CX - 18} 154 Q ${CX - 14} 142 ${CX - 4} 138`" fill="none" stroke="#cfe6ff" stroke-opacity=".35" stroke-width="2" stroke-linecap="round" />
        <circle :cx="CX" cy="129" r="5.5" fill="url(#lh-metal)" stroke="#6d93b5" stroke-opacity=".8" />
        <line :x1="CX" y1="123" :x2="CX" y2="110" stroke="#6d93b5" stroke-width="1.5" />
        <circle :cx="CX" cy="108" r="2.6" fill="#ff5d6c" class="tip" />

        <!-- 欄杆（前半） -->
        <line v-for="(p, i) in posts.filter(p => p.front)" :key="'pf' + i" :x1="p.x1" :y1="p.y1" :x2="p.x2" :y2="p.y2" stroke="#8fb6d8" stroke-opacity=".8" />
        <path :d="`M ${CX - RR} ${RY + 8} A ${RR} ${RR * K} 0 0 0 ${CX + RR} ${RY + 8}`" fill="none" stroke="#6d93b5" stroke-opacity=".55" />
        <path :d="`M ${CX - RR} ${RY} A ${RR} ${RR * K} 0 0 0 ${CX + RR} ${RY}`" fill="none" stroke="#a9d6ff" stroke-opacity=".85" stroke-width="1.5" />

        <!-- 朝前方的光束：蓋在燈室與欄杆前面 -->
        <g class="beam">
          <g v-for="b in beams.filter(b => b.front)" :key="'bf' + b.id" :opacity="b.alpha">
            <polygon :points="b.pts" :fill="`url(#lh-bs${b.id})`" filter="url(#lh-soft)" />
            <polygon :points="b.core" :fill="`url(#lh-bc${b.id})`" filter="url(#lh-soft2)" />
          </g>
        </g>

        <!-- 光暈與正對觀眾時的星芒 -->
        <circle :cx="LX" :cy="LY" :r="70 * (1 + .9 * flare)" fill="url(#lh-halo)" :opacity=".7 + .3 * flare" class="beam" />
        <g :opacity="flare" class="beam">
          <rect :x="LX - 220" :y="LY - 1.5" width="440" height="3" fill="url(#lh-ray)" />
          <rect :x="LX - 90" :y="LY - 1" width="180" height="2" fill="url(#lh-ray)" :transform="`rotate(90 ${LX} ${LY})`" />
          <rect :x="LX - 70" :y="LY - .8" width="140" height="1.6" fill="url(#lh-ray)" :transform="`rotate(35 ${LX} ${LY})`" />
          <rect :x="LX - 70" :y="LY - .8" width="140" height="1.6" fill="url(#lh-ray)" :transform="`rotate(-35 ${LX} ${LY})`" />
        </g>
      </svg>
    </div>
  </div>
</template>

<style scoped>
.lh { position: relative; }
.inner { position: absolute; left: 0; top: 0; width: 640px; height: 640px; transform-origin: 0 0; }
svg { position: absolute; inset: 0; overflow: visible; }
.beam { mix-blend-mode: screen; }
.win { animation: twinkle 4s ease-in-out infinite; }
.star { animation: twinkle 3.2s ease-in-out infinite; }
@keyframes twinkle { 0%, 100% { opacity: .25 } 50% { opacity: .9 } }
.waves { animation: drift linear infinite; }
@keyframes drift { to { transform: translateX(60px) } }
.tip { animation: twinkle 1.6s ease-in-out infinite; }
</style>
