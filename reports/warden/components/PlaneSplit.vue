<script setup>
import { computed } from 'vue'
const props = defineProps({ step: { type: Number, default: 0 } })
const s = computed(() => Math.min(props.step, 1))
const chips = computed(() => [
  { k: 'think', t: '思考', p: [[368, 128], [70, 128]], c: 'sky' },
  { k: 'act', t: '執行', p: [[588, 128], [270, 128]], c: 'sky' },
  { k: 'decide', t: '決定能不能做', p: [[368, 198], [686, 128]], c: s.value ? 'go' : 'stop' },
  { k: 'cred', t: s.value ? '發短期憑證' : '持有憑證', p: [[588, 198], [886, 128]], c: s.value ? 'go' : 'stop' },
  { k: 'ok', t: '人工核准', p: [[686, 198], [686, 198]], c: 'hold', only: 1 },
  { k: 'log', t: '記錄一切', p: [[886, 198], [886, 198]], c: 'go', only: 1 },
])
</script>

<template>
  <div class="ps">
    <div class="box a" :class="{ split: s }">
      <div class="hd mono">{{ s ? '執行面 · AGENT' : '今天的 AI Agent' }}</div>
      <div class="ft">{{ s ? '可以很聰明 · 但不被信任 · 手上沒有任何憑證' : '想、決定、做，全在同一個腦袋裡' }}</div>
    </div>
    <div class="box b" :class="{ split: s }">
      <div class="hd mono">控制面 · AI CONTROL TOWER</div>
      <div class="ft">不聽 Agent 的話 · 只看事實與政策</div>
    </div>
    <div v-for="c in chips" :key="c.k" class="chip2" :class="[c.c, { gone: c.only && !s }]"
      :style="{ left: c.p[s][0] + 'px', top: c.p[s][1] + 'px' }">{{ c.t }}</div>
    <div class="mid" :class="{ on: s }">
      <div class="arr r mono">每個動作都要先問 →</div>
      <div class="arr l mono">← 放行 · 攔截 · 待核准</div>
    </div>
  </div>
</template>

<style scoped>
.ps { position: relative; width: 1136px; height: 330px; margin: 34px auto 0; }
.box { position: absolute; top: 60px; height: 240px; border-radius: 20px; transition: all .9s var(--ease); }
.box.a { left: 318px; width: 500px; background: linear-gradient(180deg, rgba(255,93,108,.08), rgba(255,93,108,.02)); border: 1.5px solid rgba(255,93,108,.5); }
.box.a.split { left: 40px; width: 440px; background: linear-gradient(180deg, rgba(124,196,255,.08), rgba(124,196,255,.02)); border-color: rgba(124,196,255,.45); border-style: dashed; }
.box.b { left: 318px; width: 500px; opacity: 0; transform: scale(.9); background: linear-gradient(180deg, rgba(61,220,151,.08), rgba(61,220,151,.02)); border: 1.5px solid rgba(61,220,151,.5); }
.box.b.split { left: 656px; width: 440px; opacity: 1; transform: none; transition-delay: .15s; }
.hd { position: absolute; top: -13px; left: 22px; padding: 4px 10px; background: var(--bg); font-size: 14px; font-weight: 700; letter-spacing: .08em; color: var(--ink); border-radius: 6px; }
.ft { position: absolute; bottom: 20px; left: 0; right: 0; text-align: center; font-size: 16px; color: var(--mute); }
.chip2 { position: absolute; width: 180px; height: 52px; display: grid; place-items: center; border-radius: 12px; font-size: 19px; font-weight: 700; transition: all .9s var(--ease), color .4s, border-color .4s, background .4s; border: 1.5px solid; }
.chip2.sky { color: var(--sky); border-color: rgba(124,196,255,.45); background: rgba(124,196,255,.08); }
.chip2.stop { color: var(--stop); border-color: rgba(255,93,108,.5); background: rgba(255,93,108,.1); }
.chip2.go { color: var(--go); border-color: rgba(61,220,151,.45); background: rgba(61,220,151,.08); }
.chip2.hold { color: var(--hold); border-color: rgba(255,181,71,.45); background: rgba(255,181,71,.08); }
.chip2.gone { opacity: 0; transform: scale(.6); }
.mid { position: absolute; left: 480px; width: 176px; top: 130px; opacity: 0; transition: opacity .6s .7s; }
.mid.on { opacity: 1; }
.arr { font-size: 13px; text-align: center; padding: 8px 0; color: var(--mute); position: relative; }
.arr.r { color: var(--sky); }
.arr.l { color: var(--go); margin-top: 18px; }
</style>
