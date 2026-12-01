<script setup>
import { ref, watch, onUnmounted } from 'vue'
import { useIsSlideActive } from '@slidev/client'
const pool = [
  ['doc-helper', 'read_file', 'docs/guide.md', 'go', '放行'],
  ['analyst-02', 'query_db', 'crm.complaints', 'go', '放行'],
  ['writer-01', 'write_file', '/reports/Q3.docx', 'go', '放行'],
  ['mailer', 'send_email', 'cfo@partner.example', 'hold', '待核准'],
  ['coder-07', 'git.push', 'main', 'stop', '攔截'],
  ['doc-helper', 'http.post', 'cdn-sync.example', 'stop', '攔截'],
  ['analyst-02', 'search', 'intranet', 'go', '放行'],
  ['coder-07', 'exec', 'pytest -q', 'go', '放行'],
  ['ops-bot', 'deploy', 'prod / api', 'hold', '待核准'],
]
let id = 0
const mk = () => { const r = pool[Math.floor(Math.random() * pool.length)]; return { id: id++, a: r[0], t: r[1], g: r[2], c: r[3], v: r[4] } }
const rows = ref(pool.slice(0, 6).map((r, i) => ({ id: id++, a: r[0], t: r[1], g: r[2], c: r[3], v: r[4] })))
const calls = ref(12483), blocked = ref(47)
const active = useIsSlideActive()
let tm
watch(active, v => {
  clearInterval(tm)
  if (v) tm = setInterval(() => {
    const r = mk(); rows.value = [r, ...rows.value].slice(0, 6); calls.value += 1 + Math.floor(Math.random() * 3); if (r.c === 'stop') blocked.value++
  }, 1300)
}, { immediate: true })
onUnmounted(() => clearInterval(tm))
const reasons = [['資料外傳', 41, 'stop'], ['越權存取', 33, 'stop'], ['對外寄信', 26, 'hold'], ['受保護分支', 17, 'hold'], ['正式環境', 11, 'hold']]
</script>

<template>
  <div class="cm">
    <div class="kpis">
      <div class="k card"><span>今日工具呼叫</span><b class="mono">{{ calls.toLocaleString() }}</b><em class="go">▲ 12% vs 昨日</em></div>
      <div class="k card"><span>已攔截</span><b class="mono stop">{{ blocked }}</b><em>其中 18 起 prompt injection</em></div>
      <div class="k card"><span>待人工核准</span><b class="mono hold">3</b><em>平均 2 分鐘內處理</em></div>
      <div class="k card"><span>L1 規則判斷延遲</span><b class="mono">38<small>ms</small></b><em>Agent 幾乎無感</em></div>
    </div>
    <div class="row2">
      <div class="live card">
        <div class="lh"><span class="dotl" />即時工具呼叫<span class="mono cols">AGENT · TOOL · TARGET · 判定</span></div>
        <TransitionGroup name="rw" tag="div">
          <div v-for="r in rows" :key="r.id" class="lr mono">
            <span class="ca">{{ r.a }}</span><span class="ct2">{{ r.t }}</span><span class="cg">{{ r.g }}</span><span class="chip" :class="r.c">{{ r.v }}</span>
          </div>
        </TransitionGroup>
      </div>
      <div class="side2">
        <div class="rs card">
          <div class="lh">攔截原因 · 近 7 天</div>
          <div v-for="r in reasons" :key="r[0]" class="rb"><span>{{ r[0] }}</span><i><em :class="r[2]" :style="{ width: r[1] * 2.2 + '%' }" /></i><b class="mono">{{ r[1] }}</b></div>
        </div>
        <div class="code card mono">
          <div class="lh">政策即程式碼</div>
<pre><span class="kw">package</span> warden.egress

<span class="kw">deny</span>[msg] {
  input.session.labels[_] == <span class="str">"secret"</span>
  <span class="kw">not</span> allowed_host(input.call.host)
  msg := <span class="str">"資料外傳"</span>
}</pre>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.cm { margin-top: 20px; }
.kpis { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; }
.k { padding: 12px 18px; display: flex; flex-direction: column; gap: 2px; }
.k span { font-size: 14px; color: var(--mute); }
.k b { font-size: 30px; font-weight: 800; line-height: 1.2; }
.k b small { font-size: 16px; margin-left: 4px; color: var(--mute); }
.k em { font-style: normal; font-size: 13px; color: var(--mute); }
.k em.go { color: var(--go); }
.row2 { display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr); gap: 16px; margin-top: 14px; }
.live { padding: 14px 16px; height: 352px; overflow: hidden; }
.lh { font-size: 15px; font-weight: 800; display: flex; align-items: center; gap: 8px; margin-bottom: 8px; }
.cols { margin-left: auto; font-size: 11px; color: var(--dim); font-weight: 600; letter-spacing: .08em; }
.dotl { width: 8px; height: 8px; border-radius: 50%; background: var(--stop); box-shadow: 0 0 10px var(--stop); animation: blink 1.2s infinite; }
.lr { display: grid; grid-template-columns: 104px 96px minmax(0, 1fr) 74px; gap: 10px; align-items: center; padding: 9px 10px; border-radius: 8px; font-size: 13.5px; border-bottom: 1px solid var(--line); }
.lr .ca { color: var(--sky); } .lr .ct2 { color: var(--ink); font-weight: 700; } .lr .cg { color: var(--mute); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.lr .chip { justify-content: center; }
.rw-enter-active { transition: all .5s var(--ease); }
.rw-enter-from { opacity: 0; transform: translateY(-14px); background: rgba(124,196,255,.15); }
.rw-move { transition: transform .5s var(--ease); }
.rw-leave-active { display: none; }
.side2 { display: flex; flex-direction: column; gap: 12px; }
.rs { padding: 12px 16px; }
.rb { display: grid; grid-template-columns: 82px minmax(0, 1fr) 30px; gap: 10px; align-items: center; font-size: 13.5px; color: #c3cfdc; padding: 2px 0; }
.rb i { height: 8px; border-radius: 4px; background: #1c2a39; overflow: hidden; }
.rb em { display: block; height: 100%; border-radius: 4px; }
.rb em.stop { background: var(--stop); } .rb em.hold { background: var(--hold); }
.rb b { text-align: right; font-size: 13px; }
.code { padding: 12px 16px; flex: 1; }
.code .lh { font-family: "Noto Sans TC", sans-serif; margin-bottom: 4px; }
pre { margin: 0; font-size: 12px; line-height: 1.42; color: #c3cfdc; white-space: pre; }
.kw { color: var(--sky); } .str { color: var(--go); }
</style>
