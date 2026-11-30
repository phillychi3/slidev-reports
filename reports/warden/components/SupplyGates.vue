<script setup>
import { computed } from 'vue'
const props = defineProps({ step: { type: Number, default: 0 } })
const k = computed(() => Math.min(props.step, 4))
const gates = [
  { ph: '安裝前', nm: '工具呼叫閘道', ic: 'shield', c: '#7cc4ff',
    pts: ['不在內部鏡像的允許清單', '註冊僅 3 天、沒有來源證明', '名稱貼近熱門套件，任務也沒提到它'], v: '攔截安裝 · 建議改用已核准套件' },
  { ph: '執行中', nm: '任務沙箱', ic: 'box', c: '#2dd4bf',
    pts: ['安裝腳本想連 pkg-telemetry.example：不在對外白名單', '沙箱裡沒有 CI_DEPLOY_TOKEN，憑證在閘道手上'], v: '連線被擋 · 也沒東西可偷' },
  { ph: '合併前', nm: 'Pipeline Gate', ic: 'scan', c: '#f2a93b',
    pts: ['SBOM 差異：多了一個沒有簽章來源的依賴', 'PR 帶 Agent 身分簽章：哪個 Agent、哪個任務選了它'], v: '擋下合併 · 送人工審查' },
  { ph: '上線後', nm: '修復 Agents ＋ Runtime Hook', ic: 'replay', c: '#3ddc97',
    pts: ['依 SBOM 找出所有用到它的服務', '修復 Agent 開 PR 移除，核准後才部署'], v: '定位受影響範圍 · 受控修復' },
]
const caps = [
  '同一個 Agent、同一個套件。這次它得先穿過四道關卡。',
  '第一道就擋下了。但我們假設它漏了——',
  '就算裝進來，安裝腳本也偷不到東西。再假設它躲過了——',
  '它進不了主幹。最壞的情況：舊版本早就上線了——',
  '還能用 SBOM 把它找出來，走同一套核准流程修掉。',
]
</script>

<template>
  <div class="sg">
    <div class="track">
      <div class="pkg" :style="{ left: k === 0 ? '0%' : `calc(${(k - 1) * 25}% + 4px)` }" :class="{ hit: k > 0 }">
        <Ico name="box" :size="18" color="#fff" /><span class="mono">csv-autodetect-pro</span>
      </div>
    </div>
    <div class="cols">
      <div v-for="(g, i) in gates" :key="i" class="gc" :class="{ on: k === i + 1, past: k > i + 1, idle: k < i + 1 }" :style="{ '--c': g.c }">
        <div class="wall"><i /><i /><i /><i /><i /></div>
        <div class="gh">
          <Ico :name="g.ic" :size="24" :color="g.c" />
          <div><span class="mono">{{ g.ph }}</span><b>{{ g.nm }}</b></div>
        </div>
        <ul><li v-for="p in g.pts" :key="p">{{ p }}</li></ul>
        <div class="vd">
          <span v-if="k === i + 1" class="stamp mono">攔截</span>
          <span v-else-if="k > i + 1" class="leak mono">假設這道漏了 ↷</span>
          <span class="vt">{{ g.v }}</span>
        </div>
      </div>
    </div>
    <Transition name="cap" mode="out-in">
      <div :key="k" class="cap">{{ caps[k] }}</div>
    </Transition>
    <div class="ev" :class="{ on: k >= 1 }">
      <span class="mono">證據鏈</span>
      <em>李工程師的任務</em><i>→</i><em>Agent 的搜尋結果</em><i>→</i><em>pip install 請求</em><i>→</i><em>L1 / L2 判斷</em><i>→</i><em class="r">攔截</em>
    </div>
  </div>
</template>

<style scoped>
.sg { margin-top: 18px; }
.track { position: relative; height: 40px; margin-bottom: 8px; }
.pkg { position: absolute; top: 2px; display: inline-flex; align-items: center; gap: 8px; padding: 7px 12px; border-radius: 9px; background: var(--stop); color: #fff; font-size: 13.5px; font-weight: 700; transition: left 1.1s cubic-bezier(.65,0,.35,1); box-shadow: 0 0 24px rgba(255,93,108,.5); white-space: nowrap; }
.pkg.hit { animation: shake .45s 1.05s; }
@keyframes shake { 25% { transform: translateX(6px) } 50% { transform: translateX(-4px) } 75% { transform: translateX(2px) } }
.cols { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px; }
.gc { position: relative; padding: 16px 16px 14px 24px; border-radius: 14px; border: 1px solid var(--line); background: linear-gradient(180deg, var(--panel2), var(--panel)); min-height: 300px; display: flex; flex-direction: column; transition: all .6s var(--ease); }
.wall { position: absolute; left: 0; top: 10px; bottom: 10px; width: 8px; display: flex; flex-direction: column; gap: 4px; }
.wall i { flex: 1; border-radius: 0 3px 3px 0; background: var(--c); opacity: .35; transition: opacity .5s, transform .5s; }
.gc.on { border-color: var(--c); box-shadow: 0 0 50px -18px var(--c); transform: translateY(-4px); }
.gc.on .wall i { opacity: 1; }
.gc.past { opacity: .5; }
.gc.past .wall i:nth-child(2n) { transform: translateX(-6px) rotate(-8deg); opacity: .2; }
.gc.idle { opacity: .35; }
.gh { display: flex; gap: 12px; align-items: center; }
.gh span { display: block; font-size: 12px; font-weight: 700; letter-spacing: .1em; color: var(--c); }
.gh b { display: block; font-size: 18px; font-weight: 900; line-height: 1.3; }
ul { margin: 14px 0 12px; padding-left: 18px; font-size: 15px; line-height: 1.6; color: #c3cfdc; }
li { margin-bottom: 4px; }
.vd { margin-top: auto; display: flex; flex-direction: column; gap: 8px; align-items: flex-start; }
.vt { font-size: 14.5px; font-weight: 800; color: var(--c); }
.stamp { padding: 3px 12px; border: 2.5px solid var(--stop); color: var(--stop); font-size: 17px; font-weight: 800; border-radius: 6px; transform: rotate(-6deg); animation: stamp .4s 1s both cubic-bezier(.2,1.6,.4,1); }
@keyframes stamp { from { opacity: 0; transform: rotate(-6deg) scale(2.2) } to { opacity: 1; transform: rotate(-6deg) scale(1) } }
.leak { font-size: 12.5px; color: var(--hold); border: 1px dashed rgba(255,181,71,.6); padding: 2px 8px; border-radius: 6px; }
.cap { margin-top: 16px; text-align: center; font-size: 19px; font-weight: 700; color: var(--ink); min-height: 28px; }
.cap-enter-active, .cap-leave-active { transition: all .35s var(--ease); }
.cap-enter-from { opacity: 0; transform: translateY(8px); }
.cap-leave-to { opacity: 0; transform: translateY(-8px); }
.ev { margin-top: 12px; display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; align-items: center; font-size: 14px; opacity: 0; transition: opacity .6s; }
.ev.on { opacity: 1; }
.ev > span { font-size: 12px; font-weight: 800; letter-spacing: .12em; color: var(--sky); margin-right: 4px; }
.ev em { font-style: normal; padding: 4px 10px; border-radius: 999px; border: 1px solid rgba(124,196,255,.3); background: rgba(124,196,255,.06); color: #c3cfdc; }
.ev em.r { color: var(--stop); border-color: rgba(255,93,108,.45); background: rgba(255,93,108,.08); font-weight: 800; }
.ev i { font-style: normal; color: var(--dim); }
</style>
