<script setup lang="ts">
// SAMS 點名流程（依論文 Fig. 1–3 重畫）
// step 0：教師開 session、BLE 廣播
// step 1：學生指紋驗證 → 掃描 → RSSI 門檻
// step 2：GATT Write 送 JSON 給教師
// step 3：下課後上傳 Firestore、之後查詢／修改
const props = withDefaults(defineProps<{ step?: number }>(), { step: 0 })
</script>

<template>
  <svg viewBox="0 0 700 330" class="zt-svg">
    <defs>
      <marker id="bf-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M0,0 L10,5 L0,10 z" style="fill: var(--zt-line)" />
      </marker>
    </defs>

    <!-- 教室邊界：BLE 這段不需要網路 -->
    <rect x="250" y="14" width="442" height="306" rx="14" class="zone" />
    <text x="684" y="32" text-anchor="end" class="zone-label">教室內 · BLE（不需網路）</text>
    <rect x="8" y="14" width="226" height="306" rx="14" class="zone" />
    <text x="16" y="32" class="zone-label">雲端</text>

    <!-- step 0：廣播 -->
    <path d="M440,70 L508,70" class="edge" :class="{ on: props.step === 0 }" marker-end="url(#bf-arrow)" />
    <text x="474" y="58" text-anchor="middle" class="halo" style="font-size: 11px">BLE 廣播</text>
    <text x="474" y="90" text-anchor="middle" class="halo" style="font-size: 10px; fill: var(--zt-muted)">預設 UUID</text>
    <text x="355" y="124" text-anchor="middle" class="zt-fade" :class="{ 'zt-hidden': props.step !== 0 }" style="font-size: 10.5px; fill: var(--zt-muted)">建立 Session（日期＋科目＋學期）</text>

    <!-- step 1：學生端檢查 -->
    <path d="M595,102 L595,146" class="edge" :class="{ on: props.step === 1 }" marker-end="url(#bf-arrow)" />
    <path d="M595,198 L595,232" class="edge" :class="{ on: props.step === 1 }" marker-end="url(#bf-arrow)" />
    <g class="zt-fade" :class="{ 'zt-hidden': props.step < 1 }">
      <text x="603" y="220" class="halo" style="font-size: 10px; fill: var(--zt-allow)">通過 → 掃描</text>
      <text x="595" y="300" text-anchor="middle" class="halo" style="font-size: 11px; fill: var(--zt-deny)">未達門檻 → 不送出</text>
    </g>

    <!-- step 2：GATT Write -->
    <path d="M355,102 L355,226" class="edge" :class="{ on: props.step === 2 }" marker-end="url(#bf-arrow)" />
    <path d="M508,261 L442,258" class="edge" :class="{ on: props.step === 2 }" marker-end="url(#bf-arrow)" />
    <text x="475" y="248" text-anchor="middle" class="halo zt-fade" :class="{ 'zt-hidden': props.step < 2 }" style="font-size: 10.5px">GATT Write</text>
    <text x="475" y="276" text-anchor="middle" class="halo zt-fade" :class="{ 'zt-hidden': props.step < 2 }" style="font-size: 10px; fill: var(--zt-muted)">學生 JSON</text>

    <!-- step 3：上傳與查詢 -->
    <path d="M268,258 C200,258 95,220 95,104" class="edge" :class="{ on: props.step === 3 }" marker-end="url(#bf-arrow)" />
    <path d="M172,70 L266,70" class="edge" :class="{ on: props.step === 3 }" marker-end="url(#bf-arrow)" marker-start="url(#bf-arrow)" />
    <g class="zt-fade" :class="{ 'zt-hidden': props.step < 3 }">
      <text x="160" y="214" text-anchor="middle" class="halo" style="font-size: 11px">下課後上傳</text>
      <text x="219" y="60" text-anchor="middle" class="halo" style="font-size: 10.5px">查詢／修改</text>
    </g>

    <!-- 節點 -->
    <SvgNode :x="20" :y="42" :w="150" :h="60" label="Firestore" sub="持久化 · 查詢" color="var(--zt-cloud)" :active="props.step === 3" :dim="props.step < 3" />
    <SvgNode :x="270" :y="42" :w="170" :h="60" label="教師手機" sub="Advertiser · GATT Server" tag="Beacon" color="var(--zt-teacher)" :active="props.step === 0" />
    <SvgNode :x="510" :y="42" :w="170" :h="60" label="學生手機" sub="Scanner · GATT Client" color="var(--zt-student)" :active="props.step === 1" />
    <SvgNode :x="510" :y="148" :w="170" :h="50" label="① 指紋驗證" sub="手機內建生物辨識" color="var(--zt-student)" :active="props.step === 1" :dim="props.step < 1" />
    <SvgNode :x="510" :y="234" :w="170" :h="54" label="② RSSI ≥ −90 dBm？" sub="訊號夠強才算在教室" color="var(--zt-student)" :active="props.step === 1" :dim="props.step < 1" />
    <SvgNode :x="270" :y="228" :w="170" :h="58" label="本機暫存" sub="收集全班 JSON" color="var(--zt-teacher)" :active="props.step === 2" :dim="props.step < 2" />
  </svg>
</template>
