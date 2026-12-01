<script setup>
import { computed } from 'vue'
const props = defineProps({ step: { type: Number, default: 0 } })
const gates = [
  { i: 'user', t: '驗身分', d: '哪個 Agent · 哪個任務 · 誰交辦', a: 'ok', b: 'ok' },
  { i: 'doc', t: '信任標記', d: '觸發這個動作的內容可信嗎', a: 'ok', b: 'flag' },
  { i: 'flow', t: '計畫一致性', d: '在已核准的計畫裡嗎', a: 'ok', b: 'flag' },
  { i: 'rules', t: '判斷', d: 'L1 規則先決 · 灰區交 L2 / L3', a: 'ok', b: 'stop' },
  { i: 'key', t: '附加憑證', d: '只附在送往目標系統的請求上', a: 'ok', b: null },
  { i: 'replay', t: '冪等去重', d: '重試也只執行一次', a: 'ok', b: null },
]
const X0 = 200, DX = 150
const gx = i => X0 + i * DX
const sa = computed(() => props.step >= 1)
const sb = computed(() => props.step >= 2)
</script>

<template>
  <div class="pp">
    <div class="src card"><Ico name="graph" :size="26" color="#ff9f5a" /><b>Agent</b><span class="mono">不可信</span></div>
    <div class="dst card"><Ico name="db" :size="26" color="#8a9bb0" /><b>企業系統</b><span class="mono">MCP</span></div>
    <div class="track a" /><div class="track b" />

    <div v-for="(g, i) in gates" :key="i" class="gate" :style="{ left: gx(i) - 58 + 'px' }">
      <div class="arch" :class="{ red: sb && g.b === 'stop' }">
        <div class="gic"><Ico :name="g.i" :size="24" color="#7cc4ff" /></div>
        <div class="no mono">{{ i + 1 }}</div>
        <span class="lamp la" :class="{ on: sa }" :style="{ transitionDelay: sa ? (0.35 + i * 0.42) + 's' : '0s' }">✓</span>
        <span v-if="g.b" class="lamp lb" :class="[g.b, { on: sb }]" :style="{ transitionDelay: sb ? (0.3 + i * 0.5) + 's' : '0s' }">{{ g.b === 'ok' ? '✓' : g.b === 'flag' ? '!' : '✕' }}</span>
      </div>
      <div class="gt">{{ g.t }}</div>
      <div class="gd">{{ g.d }}</div>
    </div>

    <div v-if="sa" class="tok ta mono"><i />read_file docs/guide.md</div>
    <div v-if="sb" class="tok tb mono"><i />http.post cdn-sync.example</div>
    <div v-if="sb" class="stamp mono">攔截</div>
    <div v-if="sa" class="pass mono">放行</div>
  </div>
</template>

<style scoped>
.pp { position: relative; width: 1136px; height: 350px; margin: 30px auto 0; }
.src, .dst { position: absolute; top: 84px; width: 104px; height: 128px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px; }
.src { left: 0; border-color: rgba(255,159,90,.4); }
.dst { right: 0; }
.src b, .dst b { font-size: 16px; }
.src span { font-size: 12px; color: #ff9f5a; }
.dst span { font-size: 12px; color: var(--dim); }
.track { position: absolute; left: 104px; right: 104px; height: 2px; background: repeating-linear-gradient(90deg, #263849 0 8px, transparent 8px 14px); }
.track.a { top: 118px; }
.track.b { top: 178px; }
.gate { position: absolute; top: 40px; width: 116px; }
.arch { position: relative; height: 210px; border-radius: 58px 58px 12px 12px; border: 1.5px solid #2b4a66; background: linear-gradient(180deg, rgba(124,196,255,.10), rgba(124,196,255,.02) 70%); transition: all .5s; }
.arch.red { border-color: var(--stop); background: linear-gradient(180deg, rgba(255,93,108,.2), rgba(255,93,108,.03) 70%); box-shadow: 0 0 40px -6px rgba(255,93,108,.6); transition-delay: 1.9s; }
.gic { position: absolute; top: 16px; left: 50%; transform: translateX(-50%); }
.no { position: absolute; bottom: 10px; left: 0; right: 0; text-align: center; font-size: 12px; color: var(--dim); }
.lamp { position: absolute; right: -11px; width: 22px; height: 22px; border-radius: 50%; display: grid; place-items: center; font: 800 12px "JetBrains Mono", monospace; background: #0d141c; border: 1.5px solid #263849; color: transparent; transition: all .3s; }
.lamp.la { top: 66px; }
.lamp.lb { top: 126px; }
.lamp.la.on { background: var(--go); border-color: var(--go); color: #062016; box-shadow: 0 0 14px var(--go); }
.lamp.lb.on.ok { background: var(--go); border-color: var(--go); color: #062016; }
.lamp.lb.on.flag { background: var(--hold); border-color: var(--hold); color: #2a1a02; box-shadow: 0 0 14px var(--hold); }
.lamp.lb.on.stop { background: var(--stop); border-color: var(--stop); color: #2a0509; box-shadow: 0 0 18px var(--stop); }
.gt { margin-top: 14px; text-align: center; font-size: 18px; font-weight: 800; }
.gd { margin-top: 4px; text-align: center; font-size: 13.5px; line-height: 1.45; color: var(--mute); }
.tok { position: absolute; height: 30px; padding: 0 12px 0 10px; border-radius: 8px; display: flex; align-items: center; gap: 8px; font-size: 13px; font-weight: 700; white-space: nowrap; transform: translateX(-50%); z-index: 3; }
.tok i { width: 8px; height: 8px; border-radius: 50%; background: currentColor; box-shadow: 0 0 10px currentColor; }
.ta { top: 104px; color: #062016; background: var(--go); animation: runA 3.4s cubic-bezier(.5,0,.5,1) infinite; }
.ta i { background: #062016; box-shadow: none; }
.tb { top: 164px; color: #fff; background: var(--stop); animation: runB 2.2s cubic-bezier(.4,0,.2,1) forwards; }
.tb i { background: #fff; }
@keyframes runA { 0% { left: 52px; opacity: 0 } 6% { opacity: 1 } 90% { opacity: 1 } 100% { left: 1084px; opacity: 0 } }
@keyframes runB { 0% { left: 52px } 82% { left: 662px } 90% { left: 640px } 100% { left: 650px } }
.stamp { position: absolute; left: 592px; top: 220px; padding: 4px 12px; border: 2.5px solid var(--stop); color: var(--stop); font-size: 20px; font-weight: 800; border-radius: 6px; transform: rotate(-8deg); animation: stamp .4s 2.1s both cubic-bezier(.2,1.6,.4,1); background: rgba(7,11,16,.85); z-index: 4; }
@keyframes stamp { from { opacity: 0; transform: rotate(-8deg) scale(2.2) } to { opacity: 1; transform: rotate(-8deg) scale(1) } }
.pass { position: absolute; right: 120px; top: 74px; font-size: 13px; color: var(--go); font-weight: 700; }
</style>
