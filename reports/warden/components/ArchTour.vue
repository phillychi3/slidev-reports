<script setup>
import { computed } from 'vue'
const props = defineProps({ step: { type: Number, default: 0 } })
const src = new URL('./arch-v3.svg', import.meta.url).href
const VX = 40, VY = 40, VW = 1540, VH = 1084
const stops = [
  { r: null, k: 'OVERVIEW', t: '一張圖看懂 WARDEN', d: '員工與外部 Agent 交辦的每個動作，都先經過 AI Control Tower 判斷，才碰得到企業系統。', c: '#f2a93b' },
  { r: [56, 96, 526, 728], k: '01 · AGENT 平台＋外部 Agents', t: '自家的、外部的 Agent，走同一條路', d: '在 WARDEN 上執行的 Agent 不持有任何憑證；客戶既有的 coding、ops Agent，工具呼叫與 LLM 請求也一樣要過閘道。', c: '#fb923c' },
  { r: [588, 96, 384, 728], k: '02 · AI CONTROL TOWER', t: '四個攔截點，一個決策中心', d: '工具閘道、AI Gateway、Pipeline Gate、Runtime Hook 都回來問同一件事：這個動作該不該做。L1 規則先決；L2、L3 地端模型只能加嚴，不能放行。', c: '#f87171' },
  { r: [978, 96, 594, 728], k: '03 · 隔離執行', t: '沙箱裡沒有鑰匙，關卡守在出口', d: '每個任務一個 containerd 沙箱，裡面沒有任何憑證，對外連線只能回閘道；要碰企業系統時，由閘道附上憑證、經 MCP 連接器送出。程式產出還要通過 Pipeline Gate，正式環境變更有 Runtime Hook 把關。', c: '#2dd4bf' },
  { r: [56, 852, 950, 252], k: '04 · 管理後台', t: '資安團隊一手掌握', d: '政策即程式碼、手機核准、緊急停止、即時監控與告警，全部在同一個後台。', c: '#60a5fa' },
  { r: [1016, 852, 558, 252], k: '05 · 獨立稽核', t: '紀錄誰也改不了', d: '稽核獨立在 Control Tower 之外：每個決策連同當時的政策版本，寫進只能追加的雜湊證據鏈並送進 SIEM，可完整回放。', c: '#e2e8f0' },
]
const i = computed(() => Math.min(Math.max(props.step, 0), stops.length - 1))
const cur = computed(() => stops[i.value])
const cam = computed(() => {
  const r = cur.value.r
  if (!r) return { transform: 'translate(0%, 0%) scale(1)' }
  const x = (r[0] - VX) / VW, y = (r[1] - VY) / VH, w = r[2] / VW, h = r[3] / VH
  const s = Math.min(1.9, Math.max(1, 0.86 / Math.max(w, h)))
  const cx = x + w / 2, cy = y + h / 2
  const cl = v => Math.min(0, Math.max(1 - s, v))
  return { transform: `translate(${cl(0.5 - cx * s) * 100}%, ${cl(0.5 - cy * s) * 100}%) scale(${s})` }
})
const hole = computed(() => {
  const r = cur.value.r
  return r
    ? { left: `${(r[0] - VX) / VW * 100}%`, top: `${(r[1] - VY) / VH * 100}%`, width: `${r[2] / VW * 100}%`, height: `${r[3] / VH * 100}%`, opacity: 1, '--c': cur.value.c }
    : { left: '0%', top: '0%', width: '100%', height: '100%', opacity: 0 }
})
</script>

<template>
  <div class="tour">
    <div class="stage">
      <div class="cam" :style="cam">
        <img :src="src" alt="WARDEN 平台架構圖">
        <div class="hole" :style="hole" />
      </div>
    </div>
    <div class="cap">
      <div class="dots"><span v-for="(s, n) in stops" :key="n" :class="{ on: n === i }" /></div>
      <Transition name="capx" mode="out-in">
        <div :key="i" class="cap-body">
          <div class="k" :style="{ color: cur.c }">{{ cur.k }}</div>
          <div class="tt">{{ cur.t }}</div>
          <p class="d">{{ cur.d }}</p>
        </div>
      </Transition>
    </div>
  </div>
</template>

<style scoped>
.tour { display: grid; grid-template-columns: minmax(0, 1fr) 250px; gap: 22px; align-items: center; margin-top: 10px; }
.stage { position: relative; aspect-ratio: 1540 / 1084; border: 1px solid rgba(148,163,184,.18); border-radius: 14px; overflow: hidden; box-shadow: 0 30px 70px -25px rgba(0,0,0,.9); }
.stage img { width: 100%; height: 100%; display: block; }
.cam { position: absolute; inset: 0; transform-origin: 0 0; transition: transform .9s cubic-bezier(.65,0,.35,1); }
.hole { position: absolute; border: 2px solid var(--c, #f2a93b); border-radius: 12px; pointer-events: none; transition: all .75s cubic-bezier(.65,0,.35,1);
  box-shadow: 0 0 0 4000px rgba(3,5,10,.62), 0 0 30px 2px color-mix(in srgb, var(--c, #f2a93b) 55%, transparent), inset 0 0 30px color-mix(in srgb, var(--c, #f2a93b) 25%, transparent); }
.cap { display: flex; flex-direction: column; justify-content: center; gap: 16px; align-self: stretch; }
.dots { display: flex; gap: 6px; }
.dots span { width: 18px; height: 3px; border-radius: 3px; background: rgba(148,163,184,.25); transition: all .4s; }
.dots span.on { width: 34px; background: #f2a93b; box-shadow: 0 0 8px #f2a93b; }
.k { font: 700 12.5px "JetBrains Mono", monospace; letter-spacing: .16em; margin-bottom: 8px; }
.tt { font-size: 23px; font-weight: 900; line-height: 1.35; margin-bottom: 10px; }
.d { font-size: 15.5px; line-height: 1.75; color: #aebccd; margin: 0; }
.capx-enter-active, .capx-leave-active { transition: all .35s cubic-bezier(.22,1,.36,1); }
.capx-enter-from { opacity: 0; filter: blur(4px); transform: translateY(12px); }
.capx-leave-to { opacity: 0; filter: blur(4px); transform: translateY(-10px); }
</style>
