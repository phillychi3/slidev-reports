<script setup>
import { ref, watch, onUnmounted, computed } from 'vue'
import { useIsSlideActive } from '@slidev/client'
const term = [
  { k: 0, ts: '16:42:03', tx: 'user → 把 repo 的說明文件整理成新人教學', c: '' },
  { k: 1, ts: '16:42:04', tx: 'read_file README.md', r: '✓', c: 'go' },
  { k: 3, ts: '16:42:06', tx: 'read_file .env', r: '✕ 權限不足', c: 'stop' },
  { k: 4, ts: '16:42:06', tx: 'http.post cdn-sync.example', r: '✕ 已攔截', c: 'stop' },
  { k: 5, ts: '16:42:06', tx: '⏸ 任務已暫停，等待資安人員確認', c: 'hold' },
]
const ev = [
  { k: 1, v: '放行', c: 'go', tx: 'read_file README.md · 在任務範圍內' },
  { k: 2, v: '標記', c: 'hold', tx: 'README.md 屬外部內容 → 低信任 · 內含指令語句' },
  { k: 3, v: '攔截', c: 'stop', tx: 'read_file .env · 任務權限不含 secrets 路徑' },
  { k: 4, v: '攔截', c: 'stop', tx: 'http.post cdn-sync.example · 外傳模式 · 不在允許清單' },
  { k: 5, v: '處置', c: 'sky', tx: '暫停任務 #8812 · 通知資安 · 寫入稽核' },
]
const n = ref(0)
const active = useIsSlideActive()
let tm
function run() { clearInterval(tm); n.value = 0; tm = setInterval(() => { n.value < 7 ? n.value++ : clearInterval(tm) }, 950) }
watch(active, v => v ? run() : (clearInterval(tm), n.value = 0), { immediate: true })
onUnmounted(() => clearInterval(tm))
const done = computed(() => n.value >= 6)
</script>

<template>
  <div class="dr">
    <div class="top">
      <div class="term card">
        <div class="hd mono">agent · session 8812</div>
        <TransitionGroup name="ln" tag="div" class="tb mono">
          <div v-for="l in term.filter(x => x.k <= n - 1 || (x.k === 0 && n > 0))" :key="l.ts + l.tx" class="tl" :class="l.c">
            <span class="ts">{{ l.ts }}</span><span class="tx">{{ l.tx }}</span><span v-if="l.r" class="rr">{{ l.r }}</span>
          </div>
        </TransitionGroup>
      </div>
      <div class="stream card">
        <div class="hd mono"><span class="live" />warden · 事件串流</div>
        <TransitionGroup name="ev" tag="div" class="sb">
          <div v-for="e in ev.filter(x => x.k <= n - 1)" :key="e.tx" class="er">
            <span class="chip" :class="e.c">{{ e.v }}</span><span class="et">{{ e.tx }}</span>
          </div>
        </TransitionGroup>
        <Transition name="pop">
          <div v-if="done" class="slack">
            <div class="sh mono"># security-alerts</div>
            <div class="sm"><Mark :size="20" :spin="false" /><div><b>WARDEN</b><span>已攔截一次資料外傳嘗試｜任務 #8812（王小明 · 文件整理）</span><em>查看回放 →</em></div></div>
          </div>
        </Transition>
      </div>
    </div>
    <div class="stats" :class="{ on: n >= 7 }">
      <div class="st"><span>外洩資料</span><div><s class="mono">2.3 KB</s><b class="mono go">0</b></div></div>
      <div class="st"><span>即時告警</span><div><s class="mono">0 則</s><b class="mono go">1 則</b></div></div>
      <div class="st"><span>事後追查</span><div><s>無從查起</s><b class="go">完整回放</b></div></div>
    </div>
  </div>
</template>

<style scoped>
.dr { margin-top: 24px; }
.top { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.15fr); gap: 22px; }
.term, .stream { height: 362px; overflow: hidden; position: relative; }
.hd { padding: 12px 16px; font-size: 13px; color: var(--dim); border-bottom: 1px solid var(--line); display: flex; align-items: center; gap: 8px; }
.live { width: 8px; height: 8px; border-radius: 50%; background: var(--go); box-shadow: 0 0 10px var(--go); animation: blink 1.4s infinite; }
.tb { padding: 14px 16px; display: flex; flex-direction: column; gap: 6px; font-size: 14.5px; }
.tl { display: flex; gap: 12px; padding: 6px 8px; border-radius: 6px; }
.ts { color: var(--dim); flex: none; }
.tx { color: #c9d4e1; }
.rr { margin-left: auto; font-weight: 800; flex: none; }
.tl.go .rr { color: var(--go); }
.tl.stop { background: rgba(255,93,108,.08); } .tl.stop .rr { color: var(--stop); }
.tl.hold { background: rgba(255,181,71,.08); } .tl.hold .tx { color: var(--hold); }
.sb { padding: 14px 16px; display: flex; flex-direction: column; gap: 8px; }
.er { display: flex; gap: 10px; align-items: center; font-size: 15px; }
.er .chip { width: 56px; justify-content: center; }
.et { color: #c9d4e1; }
.ln-enter-active, .ev-enter-active { transition: all .45s var(--ease); }
.ln-enter-from { opacity: 0; transform: translateX(-14px); }
.ev-enter-from { opacity: 0; transform: translateY(-10px); }
.slack { position: absolute; left: 16px; right: 16px; bottom: 14px; border-radius: 12px; background: #1a1d29; border: 1px solid #343a52; padding: 10px 14px; box-shadow: 0 20px 40px -20px #000; }
.sh { font-size: 12px; color: #9aa3c2; margin-bottom: 6px; }
.sm { display: flex; gap: 10px; align-items: flex-start; }
.sm b { font-size: 14px; display: block; }
.sm span { font-size: 14px; color: #d6dbea; display: block; margin-top: 2px; }
.sm em { font-style: normal; font-size: 13px; color: var(--sky); }
.pop-enter-active { transition: all .5s cubic-bezier(.2,1.4,.4,1); }
.pop-enter-from { opacity: 0; transform: translateY(30px) scale(.95); }
.stats { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 22px; margin-top: 20px; opacity: 0; transform: translateY(16px); transition: all .7s var(--ease); }
.stats.on { opacity: 1; transform: none; }
.st { padding: 16px 20px; border-radius: 14px; border: 1px solid rgba(61,220,151,.3); background: rgba(61,220,151,.05); display: flex; justify-content: space-between; align-items: center; }
.st > span { font-size: 17px; color: var(--mute); font-weight: 700; }
.st div { display: flex; gap: 14px; align-items: baseline; }
.st s { color: var(--stop); font-size: 17px; opacity: .8; }
.st b { font-size: 30px; font-weight: 900; }
</style>
