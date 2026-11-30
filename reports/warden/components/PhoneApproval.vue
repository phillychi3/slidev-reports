<script setup>
import { computed } from 'vue'
const props = defineProps({ step: { type: Number, default: 0 } })
const s = computed(() => props.step)
const rules = [
  { t: '顯示原始參數，不是 AI 摘要', d: '收件人、附件雜湊、版本差異逐字呈現，核准畫面本身不能被 LLM 誤導。', k: 'raw' },
  { t: '核准綁定動作雜湊', d: '核准的是「這一封信」。參數改一個字，就要重新簽核。', k: 'hash' },
  { t: '核准有時效', d: '逾時自動失效；恢復執行前還會重新檢查前置條件。', k: 'ttl' },
  { t: '核准人 ≠ 發起人', d: '自己交辦的高風險動作，不能自己按核准。', k: 'who' },
]
</script>

<template>
  <div class="pa">
    <div class="phone">
      <div class="notch" />
      <div class="sb mono"><span>19:02</span><span>●●● 5G</span></div>
      <div class="push" v-motion :initial="{ y: -60, opacity: 0 }" :enter="{ y: 0, opacity: 1, transition: { delay: 500, type: 'spring', stiffness: 160, damping: 14 } }">
        <Mark :size="22" :spin="false" />
        <div><b>WARDEN · 待你核准</b><span>王小明的任務要對外寄信</span></div>
      </div>
      <div class="ap">
        <div class="row" :class="{ hl: s >= 4 }"><span>發起人</span><b>王小明 · 行銷部</b></div>
        <div class="row" :class="{ hl: s >= 4 }"><span>核准人</span><b>陳經理</b></div>
        <div class="row" :class="{ hl: s >= 1 }"><span>動作</span><b class="mono">send_email</b></div>
        <div class="row" :class="{ hl: s >= 1 }"><span>收件人</span><b class="mono">cfo@partner.example <i>外部</i></b></div>
        <div class="row" :class="{ hl: s >= 1 }"><span>附件</span><b class="mono">Q3_財報_v3.pdf<br><em>sha256 7f3a…c912</em></b></div>
        <div class="row" :class="{ hl: s >= 1 }"><span>差異</span><b>與 v2 相比 3 處數字修正</b></div>
        <div class="row" :class="{ hl: s >= 2 }"><span>動作雜湊</span><b class="mono">a91e…44d0</b></div>
        <div class="row" :class="{ hl: s >= 3 }"><span>有效至</span><b class="mono">19:30 · 剩 28 分</b></div>
        <div class="btns"><span class="no">退回</span><span class="ok">核准寄出</span></div>
      </div>
    </div>
    <div class="rules">
      <div v-for="(r, i) in rules" :key="r.k" class="rl" :class="{ on: s >= i + 1 }">
        <div class="rn mono">{{ String(i + 1).padStart(2, '0') }}</div>
        <div><h4>{{ r.t }}</h4><p>{{ r.d }}</p></div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.pa { display: grid; grid-template-columns: 330px minmax(0, 1fr); gap: 56px; margin-top: 10px; align-items: start; padding-left: 40px; height: 490px; }
.rules { margin-top: 14px; }
.phone { position: relative; width: 300px; height: 540px; border-radius: 44px; border: 10px solid #1a2532; background: linear-gradient(180deg, #0c1520, #0a1017); box-shadow: 0 30px 80px -30px rgba(0,0,0,.9), 0 0 0 1px #2b3a4a, 0 0 80px -30px rgba(124,196,255,.4); overflow: hidden; transform: rotate(-3deg) scale(.86); transform-origin: top center; }
.notch { position: absolute; top: 8px; left: 50%; transform: translateX(-50%); width: 90px; height: 22px; border-radius: 12px; background: #000; z-index: 3; }
.sb { display: flex; justify-content: space-between; padding: 12px 22px 0; font-size: 12px; font-weight: 700; color: #c3cfdc; }
.push { margin: 18px 12px 0; padding: 10px 12px; border-radius: 16px; background: rgba(40,56,74,.75); backdrop-filter: blur(6px); display: flex; gap: 10px; align-items: center; }
.push b { display: block; font-size: 13px; }
.push span { font-size: 12px; color: #b9c6d4; }
.ap { margin: 12px 12px 0; padding: 4px 12px 12px; border-radius: 16px; background: #0f1824; border: 1px solid #22303f; }
.row { display: flex; justify-content: space-between; gap: 10px; padding: 7px 4px; border-bottom: 1px solid #1a2532; font-size: 12px; transition: background .4s, box-shadow .4s; border-radius: 6px; }
.row span { color: var(--dim); flex: none; }
.row b { text-align: right; font-weight: 600; font-size: 11.5px; color: #dbe4ee; }
.row b i { font-style: normal; font-size: 10px; color: var(--hold); border: 1px solid rgba(255,181,71,.5); border-radius: 4px; padding: 0 4px; margin-left: 4px; }
.row b em { font-style: normal; color: var(--dim); font-size: 10.5px; }
.row.hl { background: rgba(124,196,255,.1); box-shadow: inset 2px 0 var(--sky); }
.btns { display: grid; grid-template-columns: 1fr 1.6fr; gap: 8px; margin-top: 12px; }
.btns span { text-align: center; padding: 10px 0; border-radius: 10px; font-size: 13px; font-weight: 800; }
.btns .no { border: 1px solid #2b3a4a; color: #c3cfdc; }
.btns .ok { background: var(--go); color: #062016; }
.rules { display: flex; flex-direction: column; gap: 14px; }
.rl { display: flex; gap: 18px; padding: 16px 20px; border-radius: 14px; border: 1px solid var(--line); background: rgba(255,255,255,.02); opacity: .18; transform: translateX(20px); transition: all .6s var(--ease); }
.rl.on { opacity: 1; transform: none; border-color: rgba(124,196,255,.35); background: rgba(124,196,255,.05); }
.rn { font-size: 22px; font-weight: 800; color: var(--sky); }
.rl h4 { font-size: 21px; font-weight: 900; margin: 0 0 4px; }
.rl p { font-size: 16px; line-height: 1.55; color: var(--mute); margin: 0; }
</style>
