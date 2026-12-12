<script setup lang="ts">
// 論文 Fig. 14 / Fig. 15 的 RSSI 平均值，畫在同一條數線上
// step 0：Case 1（教師靠近黑板）
// step 1：加 −90 dBm 門檻 → 標出重疊與誤判
// step 2：Case 2（教師在中央）
// step 3：Case 2 的 13 dB 間隔
const props = withDefaults(defineProps<{ step?: number }>(), { step: 0 })

const X0 = 70
const X1 = 730
const MIN = -100
const MAX = -44
const x = (r: number) => X0 + ((r - MIN) / (MAX - MIN)) * (X1 - X0)

const C = {
  yellow: '#f5b301',
  red: '#e5322d',
  lightblue: '#29a8e0',
  white: 'hollow',
  blue: '#1d5fc4',
  brown: '#b8561b',
  black: '#0b0b0b',
  green: '#1f9d55',
}

type Dot = { c: string, r: number, out?: boolean, dx?: number, noLabel?: boolean, below?: boolean }

// 數值直接取自論文 Fig. 14、Fig. 15
const case1: Dot[] = [
  { c: C.yellow, r: -71 },
  { c: C.red, r: -75 },
  { c: C.lightblue, r: -86 },
  { c: C.white, r: -84 },
  { c: C.blue, r: -88 },
  { c: C.brown, r: -91 },
  { c: C.black, r: -87, out: true },
  { c: C.green, r: -94, out: true },
]
const case2: Dot[] = [
  { c: C.yellow, r: -77 },
  { c: C.red, r: -47 },
  { c: C.lightblue, r: -55 },
  { c: C.white, r: -80, dx: -5 },
  { c: C.blue, r: -78, below: true },
  { c: C.brown, r: -80, dx: 5, noLabel: true },
  { c: C.black, r: -93, out: true },
  { c: C.green, r: -98, out: true },
]

const rows = [
  { dots: case1, yIn: 88, yOut: 124, title: 'Case 1　教師靠近黑板', show: 0 },
  { dots: case2, yIn: 218, yOut: 254, title: 'Case 2　教師在教室中央', show: 2 },
]
const ticks = [-100, -90, -80, -70, -60, -50]
</script>

<template>
  <svg viewBox="0 0 760 336" class="zt-svg">
    <!-- 軸 -->
    <line :x1="X0" y1="290" :x2="X1" y2="290" style="stroke: var(--zt-line)" />
    <g v-for="t in ticks" :key="t">
      <line :x1="x(t)" y1="286" :x2="x(t)" y2="294" style="stroke: var(--zt-line)" />
      <text :x="x(t)" y="310" text-anchor="middle" style="font-size: 11px; fill: var(--zt-muted)" class="mono">{{ t }}</text>
    </g>
    <text :x="X0" y="330" style="font-size: 10.5px; fill: var(--zt-muted)">← 較弱</text>
    <text :x="X1" y="330" text-anchor="end" style="font-size: 10.5px; fill: var(--zt-muted)">平均 RSSI (dBm)　較強 →</text>

    <!-- Case 1 重疊區 -->
    <g class="zt-fade" :class="{ 'zt-hidden': props.step < 1 }">
      <rect :x="x(-91) - 9" y="68" :width="x(-87) - x(-91) + 18" height="76" rx="8" style="fill: var(--zt-deny); opacity: 0.16" />
    </g>

    <!-- Case 2 間隔 -->
    <g class="zt-fade" :class="{ 'zt-hidden': props.step < 3 }">
      <rect :x="x(-93)" y="198" :width="x(-80) - x(-93)" height="74" style="fill: var(--zt-allow); opacity: 0.14" />
      <line :x1="x(-93)" y1="190" :x2="x(-80)" y2="190" style="stroke: var(--zt-allow); stroke-width: 1.5" />
      <text :x="(x(-93) + x(-80)) / 2" y="184" text-anchor="middle" class="halo" style="font-size: 13px; font-weight: 700; fill: var(--zt-allow)">13 dB 間隔</text>
    </g>

    <!-- 門檻線 -->
    <g class="zt-fade" :class="{ 'zt-hidden': props.step < 1 }">
      <line :x1="x(-90)" y1="34" :x2="x(-90)" y2="284" style="stroke: var(--zt-teacher); stroke-width: 2; stroke-dasharray: 6 5" />
      <text :x="x(-90)" y="26" text-anchor="middle" class="mono halo" style="font-size: 12px; font-weight: 700; fill: var(--zt-teacher)">−90 dBm</text>
    </g>

    <!-- 兩列資料 -->
    <g v-for="(row, i) in rows" :key="i" class="zt-fade" :class="{ 'zt-hidden': props.step < row.show }">
      <text :x="X1" :y="row.yIn - 34" text-anchor="end" style="font-size: 13px; font-weight: 700">{{ row.title }}</text>
      <text x="18" :y="row.yIn + 4" style="font-size: 11px; fill: var(--zt-muted)">室內</text>
      <text x="18" :y="row.yOut + 4" style="font-size: 11px; fill: var(--zt-deny)">室外</text>
      <line :x1="X0" :y1="row.yIn" :x2="X1" :y2="row.yIn" class="zone" />
      <line :x1="X0" :y1="row.yOut" :x2="X1" :y2="row.yOut" class="zone" />
      <g v-for="(d, j) in row.dots" :key="j">
        <circle
          :cx="x(d.r) + (d.dx ?? 0)"
          :cy="d.out ? row.yOut : row.yIn"
          r="8"
          :style="d.c === 'hollow'
            ? 'fill: var(--zt-bg); stroke: var(--zt-fg); stroke-width: 3'
            : `fill: ${d.c}; stroke: ${d.c === C.black ? 'var(--zt-fg)' : 'var(--zt-bg)'}; stroke-width: 1.5`"
        />
        <text
          v-if="!d.noLabel"
          :x="x(d.r)"
          :y="d.out || d.below ? (d.out ? row.yOut : row.yIn) + 22 : row.yIn - 13"
          text-anchor="middle"
          class="mono"
          style="font-size: 11px; fill: var(--zt-muted)"
        >{{ d.r }}</text>
      </g>
    </g>

    <!-- Case 1 誤判標註 -->
    <g class="zt-fade" :class="{ 'zt-hidden': props.step !== 1 && props.step !== 2 }">
      <circle :cx="x(-91)" cy="88" r="13" style="fill: none; stroke: var(--zt-deny); stroke-width: 2" />
      <circle :cx="x(-87)" cy="124" r="13" style="fill: none; stroke: var(--zt-deny); stroke-width: 2" />
      <text :x="x(-91) - 18" y="58" text-anchor="end" class="halo" style="font-size: 11px; fill: var(--zt-deny)">棕：室內 9 m → 被拒</text>
      <text :x="x(-87) + 18" y="160" class="halo" style="font-size: 11px; fill: var(--zt-deny)">黑：室外 4 m → 被收</text>
    </g>
  </svg>
</template>
