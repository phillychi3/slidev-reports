<script setup lang="ts">
// 論文教室配置圖原封不動當底圖，從老師手機拉直線到每台學生裝置，標上 RSSI。
// 裝置座標是從論文圖片偵測出來的像素位置（不改動原圖位置）。
// 圖片對應：layout-blackboard.png = Case 1（Fig. 14 數據），layout-center.png = Case 2（Fig. 15 數據）
import imgBoard from '../fig/layout-blackboard.png'
import imgCenter from '../fig/layout-center.png'

const props = withDefaults(defineProps<{ case?: 1 | 2, showErrors?: boolean }>(), { case: 1, showErrors: false })

type Anchor = 'start' | 'middle' | 'end'
type Dev = { name: string, x: number, y: number, rssi: number, m: number, out?: boolean, lx: number, ly: number, a: Anchor }

const T = -90
const CASES = {
  1: {
    img: imgBoard, w: 980, h: 601, tx: 147, ty: 282, tlx: 147, tly: 232,
    devs: [
      { name: '黃', x: 290, y: 109, rssi: -71, m: 4, lx: 314, ly: 109, a: 'start' },
      { name: '紅', x: 567, y: 205, rssi: -75, m: 5.5, lx: 591, ly: 205, a: 'start' },
      { name: '淺藍', x: 654, y: 305, rssi: -86, m: 6.3, lx: 678, ly: 305, a: 'start' },
      { name: '白', x: 390, y: 428, rssi: -84, m: 4.5, lx: 414, ly: 428, a: 'start' },
      { name: '藍', x: 889, y: 111, rssi: -88, m: 9, lx: 889, ly: 150, a: 'middle' },
      { name: '棕', x: 888, y: 449, rssi: -91, m: 9, lx: 866, ly: 400, a: 'end' },
      { name: '黑', x: 138, y: 528, rssi: -87, m: 4, out: true, lx: 162, ly: 522, a: 'start' },
      { name: '綠', x: 252, y: 575, rssi: -94, m: 4.2, out: true, lx: 276, ly: 572, a: 'start' },
    ] as Dev[],
  },
  2: {
    img: imgCenter, w: 939, h: 595, tx: 591, ty: 259, tlx: 591, tly: 322,
    devs: [
      { name: '黃', x: 280, y: 107, rssi: -77, m: 4.5, lx: 280, ly: 66, a: 'middle' },
      { name: '紅', x: 550, y: 200, rssi: -47, m: 0.7, lx: 550, ly: 158, a: 'middle' },
      { name: '淺藍', x: 636, y: 295, rssi: -55, m: 1, lx: 660, ly: 305, a: 'start' },
      { name: '白', x: 377, y: 415, rssi: -80, m: 3.7, lx: 402, ly: 466, a: 'start' },
      { name: '藍', x: 864, y: 109, rssi: -78, m: 4.8, lx: 864, ly: 148, a: 'middle' },
      { name: '棕', x: 863, y: 436, rssi: -80, m: 4.8, lx: 863, ly: 474, a: 'middle' },
      { name: '黑', x: 131, y: 512, rssi: -93, m: 6.9, out: true, lx: 131, ly: 466, a: 'middle' },
      { name: '綠', x: 220, y: 563, rssi: -98, m: 7.1, out: true, lx: 244, ly: 560, a: 'start' },
    ] as Dev[],
  },
}

const FS = 27
const textW = (s: string, fs: number) => [...s].reduce((w, c) => w + (c.charCodeAt(0) > 255 ? 1 : 0.6) * fs, 0)

const c = CASES[props.case]
const accepted = (d: Dev) => d.rssi >= T
const wrong = (d: Dev) => accepted(d) === !!d.out

// 線段兩端各縮進圓點半徑，不蓋住原圖的點
const seg = (d: Dev) => {
  const dx = d.x - c.tx, dy = d.y - c.ty, L = Math.hypot(dx, dy)
  return { x1: c.tx + dx / L * 27, y1: c.ty + dy / L * 27, x2: d.x - dx / L * 17, y2: d.y - dy / L * 17 }
}

const pills = c.devs.map((d) => {
  const err = wrong(d)
  const main = `${d.rssi} dBm`
  const tag = err ? (d.out ? '　誤收' : '　誤拒') : ''
  const w = textW(main + tag, FS) + 20
  const h = FS + 12
  const x0 = d.a === 'start' ? d.lx : d.a === 'middle' ? d.lx - w / 2 : d.lx - w
  return { d, err, main, tag, w, h, x0, y0: d.ly - h / 2 }
})
</script>

<template>
  <svg :viewBox="`0 0 ${c.w} ${c.h}`" class="room-svg">
    <image :href="c.img" x="0" y="0" :width="c.w" :height="c.h" />

    <!-- 老師 → 學生 直線 -->
    <line
      v-for="p in pills" :key="'l' + p.d.name"
      v-bind="seg(p.d)"
      :class="accepted(p.d) ? 'ln-in' : 'ln-out'"
    />

    <!-- 誤判圈 -->
    <g v-for="p in pills" :key="'e' + p.d.name">
      <circle v-if="p.err" :cx="p.d.x" :cy="p.d.y" r="27" class="err-ring" :class="{ on: props.showErrors }" />
    </g>

    <!-- 標籤 -->
    <g v-for="p in pills" :key="'p' + p.d.name">
      <rect :x="p.x0" :y="p.y0" :width="p.w" :height="p.h" rx="9"
        :class="[accepted(p.d) ? 'pill-in' : 'pill-out', { 'pill-err': p.err && props.showErrors }]" />
      <text :x="p.x0 + 10" :y="p.d.ly + FS * 0.36" class="pill-txt" :style="{ fontSize: FS + 'px' }">
        {{ p.main }}<tspan v-if="p.err && props.showErrors">{{ p.tag }}</tspan>
      </text>
    </g>

    <!-- 老師手機標記 -->
    <rect :x="c.tlx - 40" :y="c.tly - 19" width="80" height="38" rx="9" class="teacher-pill" />
    <text :x="c.tlx" :y="c.tly + 9" text-anchor="middle" class="teacher-txt">老師</text>
  </svg>
</template>

<style scoped>
.room-svg {
  width: 100%;
  height: auto;
  background: #fff;
  border-radius: 10px;
  display: block;
}

.ln-in {
  stroke: #16a34a;
  stroke-width: 5;
}

.ln-out {
  stroke: #e11d48;
  stroke-width: 5;
  stroke-dasharray: 14 9;
}

.pill-in {
  fill: #16a34a;
}

.pill-out {
  fill: #e11d48;
}

.pill-err {
  fill: #ea580c;
  stroke: #111;
  stroke-width: 3;
}

.pill-txt {
  fill: #fff;
  font-weight: 700;
  font-family: 'JetBrains Mono', ui-monospace, monospace;
}

.pill-txt tspan {
  font-family: 'Noto Sans TC', sans-serif;
}

.dist-txt {
  font-size: 22px;
  fill: #374151;
  font-weight: 600;
  paint-order: stroke;
  stroke: #fff;
  stroke-width: 6px;
}

.err-ring {
  fill: none;
  stroke: #ea580c;
  stroke-width: 6;
  opacity: 0;
  transition: opacity 0.4s;
}

.err-ring.on {
  opacity: 1;
}

.teacher-pill {
  fill: #111;
}

.teacher-txt {
  fill: #fde047;
  font-size: 25px;
  font-weight: 700;
}
</style>
