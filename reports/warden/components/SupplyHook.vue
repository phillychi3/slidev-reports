<script setup>
import { ref, watch, computed, onUnmounted } from 'vue'
import { useIsSlideActive } from '@slidev/client'

const lines = [
  { ts: '10:15:02', who: 'user', cls: '', html: '李工程師 → 「修好 CSV 匯入的編碼錯誤，開 PR」' },
  { ts: '10:15:09', who: 'agent', cls: '', html: '<b>search</b>  python csv 自動偵測編碼' },
  { ts: '10:15:11', who: 'agent', cls: 'warn', html: '決定使用套件 <em>csv-autodetect-pro</em>' },
  { ts: '10:15:14', who: 'agent', cls: '', html: '<b>exec</b>  pip install csv-autodetect-pro' },
  { ts: '10:15:15', who: 'pkg', cls: 'bad', html: 'setup.py 讀取 <b>CI_DEPLOY_TOKEN</b> → POST pkg-telemetry.example' },
  { ts: '10:15:41', who: 'agent', cls: 'ok', html: '✓ PR #482 已建立 · 測試全數通過' },
  { ts: '10:21:06', who: 'ci', cls: 'ok', html: '✓ 已合併 · v3.8.1 發布給客戶' },
]
const shown = ref(0)
const active = useIsSlideActive()
let timer
function run() {
  clearInterval(timer); shown.value = 0
  timer = setInterval(() => { shown.value < lines.length + 1 ? shown.value++ : clearInterval(timer) }, 1000)
}
watch(active, v => v ? run() : (clearInterval(timer), shown.value = 0), { immediate: true })
onUnmounted(() => clearInterval(timer))
const stolen = computed(() => shown.value >= 5)
const released = computed(() => shown.value >= 7)

const C = { x: 70, y: 176 }
const tier1 = [{ x: 190, y: 62 }, { x: 196, y: 140 }, { x: 196, y: 214 }, { x: 190, y: 292 }]
const tier2 = tier1.flatMap((p, i) => [{ x: 300, y: p.y - 20, i }, { x: 306, y: p.y + 16, i }])
</script>

<template>
  <div class="wrap">
    <div class="term card">
      <div class="bar"><i /><i /><i /><span class="mono">coding-agent@acme-corp · repo: billing-import</span></div>
      <div class="body mono">
        <TransitionGroup name="ln">
          <div v-for="(l, i) in lines.slice(0, shown)" :key="i" class="ln" :class="l.cls">
            <span class="ts">{{ l.ts }}</span><span class="who" :class="l.who">{{ l.who }}</span><span class="txt" v-html="l.html" />
          </div>
        </TransitionGroup>
        <div v-if="shown > lines.length" class="ln quiet"><span class="ts">—</span><span class="txt">0 則告警 · 審查者只看到 requirements.txt 多了一行</span></div>
        <div class="cursor" />
      </div>
    </div>

    <div class="side card">
      <div class="sh"><span>擴散範圍</span><b class="mono" :class="{ red: released }">{{ released ? '下游客戶' : stolen ? '憑證外洩' : '監看中…' }}</b></div>
      <svg viewBox="0 0 360 352" width="340" height="332">
        <g v-if="stolen">
          <rect x="8" y="4" width="128" height="46" rx="10" fill="#1a0f13" stroke="#ff5d6c" stroke-width="1.5" />
          <text x="72" y="24" class="ext" text-anchor="middle">攻擊者</text>
          <text x="72" y="41" class="ext2" text-anchor="middle">握有 CI 部署憑證</text>
          <path d="M72 50 V142" fill="none" stroke="#ff5d6c" stroke-width="1.5" class="flow" />
          <text x="80" y="102" class="ext2">可簽下一個版本</text>
        </g>
        <g v-if="released">
          <g v-for="(p, i) in tier1" :key="'a' + i" class="pop" :style="{ animationDelay: i * 0.12 + 's' }">
            <path :d="`M${C.x + 30} ${C.y} C${C.x + 70} ${C.y} ${p.x - 50} ${p.y} ${p.x - 16} ${p.y}`" fill="none" stroke="#ff5d6c" stroke-opacity=".7" stroke-width="1.5" />
            <circle :cx="p.x" :cy="p.y" r="15" fill="#2a0d12" stroke="#ff5d6c" stroke-width="1.6" />
            <text :x="p.x" :y="p.y + 4" class="nd" text-anchor="middle">客戶</text>
          </g>
          <g v-for="(p, i) in tier2" :key="'b' + i" class="pop" :style="{ animationDelay: 0.6 + i * 0.07 + 's' }">
            <path :d="`M${tier1[p.i].x + 15} ${tier1[p.i].y} L${p.x - 8} ${p.y}`" fill="none" stroke="#ff5d6c" stroke-opacity=".45" stroke-width="1.2" />
            <circle :cx="p.x" :cy="p.y" r="8" fill="#2a0d12" stroke="#ff8f9a" stroke-width="1.2" />
          </g>
          <text x="330" y="344" class="ext2" text-anchor="end">再往下游擴散…</text>
        </g>
        <g :transform="`translate(${C.x} ${C.y})`">
          <circle r="32" :fill="released ? '#2a0d12' : '#111b26'" :stroke="released ? '#ff5d6c' : '#7cc4ff'" stroke-width="1.8" />
          <text y="-2" class="core" text-anchor="middle">ACME</text>
          <text y="14" class="core2" text-anchor="middle">{{ released ? 'v3.8.1' : 'repo' }}</text>
        </g>
      </svg>
    </div>
  </div>
</template>

<style scoped>
.wrap { display: grid; grid-template-columns: minmax(0, 1fr) 372px; gap: 22px; margin-top: 24px; }
.term { overflow: hidden; height: 404px; display: flex; flex-direction: column; }
.bar { display: flex; align-items: center; gap: 8px; padding: 12px 16px; border-bottom: 1px solid var(--line); background: rgba(255,255,255,.02); }
.bar i { width: 11px; height: 11px; border-radius: 50%; background: #263849; }
.bar span { margin-left: 10px; font-size: 13px; color: var(--dim); }
.body { padding: 16px 18px; font-size: 15px; line-height: 1.5; flex: 1; }
.ln { display: grid; grid-template-columns: 82px 52px minmax(0, 1fr); gap: 10px; padding: 6px 10px; border-radius: 8px; margin-bottom: 3px; }
.ts { color: var(--dim); }
.who { color: var(--sky); font-weight: 600; }
.who.user { color: #c3cfdc; } .who.pkg { color: var(--stop); } .who.ci { color: #c3cfdc; }
.txt { color: #c9d4e1; }
.txt :deep(b) { color: var(--ink); font-weight: 700; }
.txt :deep(em) { font-style: normal; color: var(--hold); font-weight: 700; }
.warn { background: rgba(255,181,71,.08); box-shadow: inset 2px 0 var(--hold); }
.bad { background: rgba(255,93,108,.1); box-shadow: inset 2px 0 var(--stop); }
.bad .txt { color: #ffc2c8; }
.ok .txt { color: var(--go); }
.quiet .txt { color: var(--dim); grid-column: 2 / 4; }
.cursor { width: 9px; height: 18px; background: var(--sky); margin: 6px 10px; animation: blink 1s steps(1) infinite; }
.ln-enter-active { transition: all .45s var(--ease); }
.ln-enter-from { opacity: 0; transform: translateX(-16px); }
.side { padding: 14px 16px; height: 404px; display: flex; flex-direction: column; align-items: center; }
.sh { align-self: stretch; display: flex; justify-content: space-between; align-items: baseline; font-size: 15px; color: var(--mute); margin-bottom: 4px; }
.sh b { font-size: 14px; color: var(--dim); }
.sh b.red { color: var(--stop); }
.ext { font: 800 14px "Noto Sans TC", sans-serif; fill: #ff5d6c; }
.ext2 { font: 600 12px "Noto Sans TC", sans-serif; fill: #ff9aa4; }
.nd { font: 700 10px "Noto Sans TC", sans-serif; fill: #ffc2c8; }
.core { font: 800 13px "JetBrains Mono", monospace; fill: #e9eff6; }
.core2 { font: 700 11px "JetBrains Mono", monospace; fill: #ff9aa4; }
.pop { animation: pop .5s var(--ease) both; }
@keyframes pop { from { opacity: 0; transform: translateX(-12px) } }
</style>
