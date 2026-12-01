<script setup>
import { ref, watch, onUnmounted, computed } from 'vue'
import { useIsSlideActive } from '@slidev/client'
const left = ref(582)
const p = ref(0)
const active = useIsSlideActive()
let t1, t2
watch(active, v => {
  clearInterval(t1); clearInterval(t2)
  if (v) { left.value = 582; p.value = 0; t1 = setInterval(() => left.value > 0 && left.value--, 1000); t2 = setInterval(() => { p.value < 100 && (p.value += 4) }, 70) }
}, { immediate: true })
onUnmounted(() => { clearInterval(t1); clearInterval(t2) })
const mmss = computed(() => `${String(Math.floor(left.value / 60)).padStart(2, '0')}:${String(left.value % 60).padStart(2, '0')}`)
const agents = [['資料分析', '#7cc4ff'], ['撰寫', '#3ddc97'], ['審查', '#ffb547'], ['程式', '#c3cfdc'], ['法務', '#ff9f5a']]
</script>

<template>
  <div class="wb">
    <aside>
      <div class="new">＋ 新任務</div>
      <div class="sec mono">進行中</div>
      <div class="it on">Q3 客訴分析</div>
      <div class="it">合約條款比對</div>
      <div class="it">修正登入頁 bug</div>
      <div class="sec mono">專家 Agents</div>
      <div v-for="a in agents" :key="a[0]" class="ag"><i :style="{ background: a[1] }" />{{ a[0] }}</div>
    </aside>
    <main>
      <div class="me">
        <div class="av">王</div>
        <div><div class="who">王小明 <span>行銷部 · 一般員工</span></div><div class="msg">把 Q3 客訴資料整理成報告，附 3 個改善建議，下班前寄給主管。</div></div>
      </div>
      <div class="bot">
        <Mark :size="26" />
        <div class="bw">
          <div class="bt">已拆成 3 個子任務，交給專家 Agents 平行處理</div>
          <div class="sub">
            <div class="sr"><i style="background:#7cc4ff" /><b>資料分析 Agent</b><span class="bar"><em :style="{ width: Math.min(100, p * 1.6) + '%' }" /></span><span class="st">{{ p * 1.6 >= 100 ? '完成 · 1,284 筆' : '分析中…' }}</span><span class="chip go">唯讀 · 放行</span></div>
            <div class="sr"><i style="background:#3ddc97" /><b>撰寫 Agent</b><span class="bar"><em :style="{ width: Math.min(100, p * 1.15) + '%' }" /></span><span class="st">{{ p * 1.15 >= 100 ? '完成 · 12 頁' : '撰寫中…' }}</span><span class="chip go">寫入 /reports · 放行</span></div>
            <div class="sr"><i style="background:#ffb547" /><b>審查 Agent</b><span class="bar"><em :style="{ width: p + '%' }" class="h" /></span><span class="st">{{ p >= 100 ? '等待核准' : '審查中…' }}</span><span class="chip hold">寄信 · 需核准</span></div>
          </div>
          <div class="acts" :class="{ on: p >= 100 }"><span class="ok">核准寄出</span><span class="no">先讓我看看</span></div>
        </div>
      </div>
    </main>
    <aside class="r">
      <div class="sec mono">交付成果</div>
      <div class="file"><Ico name="doc" :size="26" color="#7cc4ff" /><div><b>Q3_客訴分析.docx</b><span>12 頁 · 3 項建議</span></div></div>
      <div class="sec mono">本任務權限</div>
      <div class="pm"><span>讀取客訴資料</span><b class="go">唯讀</b></div>
      <div class="pm"><span>/reports</span><b class="go">可寫</b></div>
      <div class="pm"><span>寄信</span><b class="hold">需核准</b></div>
      <div class="pm"><span>其他系統</span><b class="dim">無權限</b></div>
      <div class="cd"><span>憑證剩餘</span><b class="mono">{{ mmss }}</b><em>任務結束即撤銷</em></div>
    </aside>
  </div>
</template>

<style scoped>
.wb { display: grid; grid-template-columns: 190px minmax(0, 1fr) 250px; height: 452px; margin-top: 22px; border-radius: 18px; border: 1px solid var(--line2); background: #0b1118; overflow: hidden; box-shadow: 0 40px 80px -40px #000, 0 0 0 1px rgba(255,255,255,.02) inset; }
aside { padding: 16px 14px; background: #0d141c; border-right: 1px solid var(--line); display: flex; flex-direction: column; gap: 6px; }
aside.r { border-right: 0; border-left: 1px solid var(--line); }
.new { padding: 9px 12px; border-radius: 10px; background: var(--sky); color: #08131e; font-weight: 800; font-size: 14px; text-align: center; margin-bottom: 6px; }
.sec { font-size: 11.5px; font-weight: 700; letter-spacing: .12em; color: var(--dim); margin: 10px 2px 2px; }
.it { padding: 7px 10px; border-radius: 8px; font-size: 14px; color: var(--mute); }
.it.on { background: rgba(124,196,255,.1); color: var(--ink); box-shadow: inset 2px 0 var(--sky); }
.ag { display: flex; align-items: center; gap: 8px; font-size: 14px; color: #c3cfdc; padding: 4px 10px; }
.ag i { width: 8px; height: 8px; border-radius: 50%; }
main { padding: 22px 26px; display: flex; flex-direction: column; gap: 18px; }
.me { display: flex; gap: 12px; }
.av { width: 34px; height: 34px; border-radius: 50%; background: #263849; display: grid; place-items: center; font-weight: 800; font-size: 14px; flex: none; }
.who { font-size: 14px; font-weight: 800; } .who span { font-weight: 500; color: var(--dim); font-size: 12.5px; margin-left: 6px; }
.msg { margin-top: 6px; padding: 10px 14px; border-radius: 4px 14px 14px 14px; background: #152231; font-size: 16px; }
.bot { display: flex; gap: 12px; }
.bw { flex: 1; }
.bt { font-size: 16px; font-weight: 700; margin-bottom: 10px; }
.sub { display: flex; flex-direction: column; gap: 8px; }
.sr { display: grid; grid-template-columns: 8px 112px minmax(0, 1fr) 104px auto; gap: 10px; align-items: center; padding: 10px 12px; border-radius: 10px; background: rgba(255,255,255,.025); border: 1px solid var(--line); font-size: 13.5px; }
.sr i { width: 8px; height: 8px; border-radius: 50%; }
.sr b { font-size: 14px; }
.bar { height: 5px; border-radius: 4px; background: #1c2a39; overflow: hidden; }
.bar em { display: block; height: 100%; background: var(--go); transition: width .1s linear; }
.bar em.h { background: var(--hold); }
.st { color: var(--mute); font-size: 13px; }
.acts { display: flex; gap: 10px; margin-top: 12px; opacity: .2; transition: opacity .5s; }
.acts.on { opacity: 1; }
.acts span { padding: 9px 16px; border-radius: 10px; font-size: 14px; font-weight: 800; }
.acts .ok { background: var(--go); color: #062016; }
.acts .no { border: 1px solid var(--line2); color: #c3cfdc; }
.file { display: flex; gap: 10px; align-items: center; padding: 10px 12px; border-radius: 10px; border: 1px solid rgba(124,196,255,.3); background: rgba(124,196,255,.05); }
.file b { display: block; font-size: 13.5px; } .file span { font-size: 12px; color: var(--mute); }
.pm { display: flex; justify-content: space-between; font-size: 13.5px; padding: 6px 4px; border-bottom: 1px solid var(--line); color: #c3cfdc; }
.pm b { font-size: 13px; }
.cd { margin-top: auto; padding: 12px; border-radius: 12px; background: rgba(61,220,151,.06); border: 1px solid rgba(61,220,151,.3); display: flex; flex-direction: column; gap: 2px; }
.cd span { font-size: 12.5px; color: var(--mute); }
.cd b { font-size: 28px; color: var(--go); font-weight: 800; }
.cd em { font-style: normal; font-size: 12px; color: var(--mute); }
</style>
