<script setup>
import { computed } from 'vue'
const props = defineProps({ step: { type: Number, default: 0 } })
const k = computed(() => Math.min(props.step, 5))
const st = [
  { t: '身分與分流', tm: '16:00:00', i: 'user' },
  { t: '先擬計畫', tm: '16:00:04', i: 'flow' },
  { t: '核發任務憑證', tm: '16:00:05', i: 'key' },
  { t: '沙箱執行 · 每步檢查', tm: '16:01 – 16:06', i: 'box' },
  { t: '中斷 · 簽核 · 恢復', tm: '16:06 → 19:02', i: 'phone' },
  { t: '撤銷與封存', tm: '19:02:31', i: 'ledger' },
]
</script>

<template>
  <div class="lc">
    <div class="scn"><Ico name="user" :size="20" color="#c3cfdc" /><span>王小明在 Slack：</span><b>「整理本季財報草稿，修正錯誤後寄給客戶的財務長。」</b></div>

    <div class="track">
      <div class="rail"><i :style="{ width: (k / 5) * 100 + '%' }" /></div>
      <div v-for="(x, i) in st" :key="i" class="stn" :class="{ done: i < k, now: i === k }" :style="{ left: (i / 5) * 100 + '%' }">
        <div class="bub"><Ico :name="x.i" :size="22" /></div>
        <div class="sl">{{ x.t }}</div>
        <div class="tm mono">{{ x.tm }}</div>
      </div>
    </div>

    <Transition name="det" mode="out-in">
      <div :key="k" class="det card">
        <template v-if="k === 0">
          <div class="dl"><h4>先確認是誰、再決定走哪條路</h4><p>SSO 驗證王小明的身分。分流器判定這是「非固定流程 ＋ 對外寫入」，送進可中斷的動態狀態圖，並建立任務 <b class="mono">#8812</b>。</p><p class="sm">分流採混合式：規則先判斷，LLM 只協助分類；分類結果只影響路由，不影響任何權限。</p></div>
          <div class="dv row3"><span class="chip go">SSO ✓ 王小明</span><span class="arrow">→</span><span class="chip hold">規則：含外部寫入</span><span class="arrow">→</span><span class="chip sky">動態狀態圖</span></div>
        </template>
        <template v-else-if="k === 1">
          <div class="dl"><h4>先擬計畫，再動手</h4><p>Agent 先產出結構化計畫，Control Tower 為每一步預標風險，員工確認後才啟動，同時檢查部門預算。</p><p class="sm">計畫是 Agent 寫的，所以它本身也被當成不可信輸入審查；執行時偏離計畫的呼叫會被擋下。</p></div>
          <div class="dv plan">
            <div class="pl"><span class="mono">1</span>讀取 /finance/Q3/<span class="chip go">低</span></div>
            <div class="pl"><span class="mono">2</span>沙箱內驗算，產出 v3 PDF<span class="chip sky">中</span></div>
            <div class="pl"><span class="mono">3</span>寄給 cfo@partner.example<span class="chip stop">高</span></div>
            <div class="pf mono">✓ 員工已確認 · ✓ 預算內</div>
          </div>
        </template>
        <template v-else-if="k === 2">
          <div class="dl"><h4>只發「這個任務」需要的權限</h4><p>憑證代理核發一張 10 分鐘、只能讀 <b class="mono">/finance/Q3</b> 的任務憑證，而且交給閘道，不交給 Agent。</p><p class="sm">若派工給子 Agent 撰寫信件，子 Agent 拿到的權限只會更小，例如完全沒有檔案存取權。</p></div>
          <div class="dv tok">
            <div class="tk mono"><b>TASK TOKEN · #8812</b><span>resource /finance/Q3/**</span><span>action read</span><span>ttl 10m</span><span>holder 工具呼叫閘道</span></div>
          </div>
        </template>
        <template v-else-if="k === 3">
          <div class="dl"><h4>在沙箱裡做事，每一步都過閘道</h4><p>步驟 1、2 在 containerd 沙箱內完成。沙箱沒有寄信的網路權限，也沒有任何長期 API key。</p><p class="sm">寄信那一刻，閘道判定「高風險對外動作」，暫停並轉交人工核准。</p></div>
          <div class="dv log mono">
            <div><span class="go">✓</span> read_file /finance/Q3/draft.xlsx</div>
            <div><span class="go">✓</span> exec python verify.py</div>
            <div><span class="go">✓</span> write_file Q3_財報_v3.pdf</div>
            <div class="h"><span class="hold">⏸</span> send_email → 外部 · 高風險 · 待核准</div>
          </div>
        </template>
        <template v-else-if="k === 4">
          <div class="dl"><h4>等三小時也不怕世界變了</h4><p>引擎觸發 interrupt，把狀態寫進 checkpoint、釋放算力，推播給陳經理。三小時後核准，Control Tower <b>重新檢查前置條件</b>，才換發一次性寄信憑證與冪等鍵。</p><p class="sm">細節見下一頁。</p></div>
          <div class="dv jump">
            <div class="j1 mono">16:06</div>
            <svg width="190" height="80" viewBox="0 0 190 80"><path d="M10 64 C60 -10 130 -10 180 64" fill="none" stroke="#ffb547" stroke-width="2" class="flow" /><text x="95" y="30" text-anchor="middle" class="jt">3 小時</text></svg>
            <div class="j1 mono">19:02</div>
          </div>
        </template>
        <template v-else>
          <div class="dl"><h4>做完立刻收回，全程可回放</h4><p>寄出後立即撤銷所有任務憑證、回收沙箱。稽核鏈封存整段軌跡，送進獨立帳本與 SIEM。</p></div>
          <div class="dv audit">
            <div v-for="(a, i) in ['發起人', '核准的計畫', '實際工具參數', '簽核時間戳', '最終文件版本']" :key="a" class="ab" :style="{ animationDelay: i * 0.12 + 's' }"><span class="mono">#{{ i }}</span>{{ a }}</div>
          </div>
        </template>
      </div>
    </Transition>
  </div>
</template>

<style scoped>
.lc { margin-top: 20px; }
.scn { display: flex; align-items: center; gap: 10px; font-size: 17px; padding: 12px 18px; border-radius: 12px; background: rgba(255,255,255,.025); border: 1px solid var(--line); color: var(--mute); }
.scn b { color: var(--ink); font-weight: 700; }
.track { position: relative; height: 110px; margin: 26px 70px 0; }
.rail { position: absolute; left: 0; right: 0; top: 22px; height: 3px; background: #1c2a39; border-radius: 3px; }
.rail i { display: block; height: 100%; background: linear-gradient(90deg, #3ddc97, #7cc4ff); box-shadow: 0 0 12px #7cc4ff; transition: width .8s var(--ease); border-radius: 3px; }
.stn { position: absolute; top: 0; transform: translateX(-50%); display: flex; flex-direction: column; align-items: center; width: 170px; }
.bub { width: 46px; height: 46px; border-radius: 50%; display: grid; place-items: center; background: #0d141c; border: 2px solid #263849; color: var(--dim); transition: all .5s var(--ease); }
.stn.done .bub { border-color: var(--go); color: var(--go); background: #0c1a14; }
.stn.now .bub { border-color: var(--sky); color: #0a1520; background: var(--sky); box-shadow: 0 0 0 6px rgba(124,196,255,.15), 0 0 30px #7cc4ff; transform: scale(1.12); }
.sl { margin-top: 10px; font-size: 15px; font-weight: 800; color: var(--mute); white-space: nowrap; transition: color .4s; }
.stn.now .sl { color: var(--ink); }
.tm { font-size: 12px; color: var(--dim); margin-top: 3px; }
.stn.now .tm { color: var(--sky); }
.det { display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr); gap: 30px; padding: 24px 30px; margin-top: 8px; min-height: 230px; align-items: center; }
.det h4 { font-size: 25px; font-weight: 900; margin: 0 0 10px; }
.det p { font-size: 17px; line-height: 1.65; color: #c3cfdc; margin: 0 0 8px; }
.det p b { color: var(--ink); }
.det p.sm { font-size: 15px; color: var(--mute); }
.det-enter-active, .det-leave-active { transition: all .45s var(--ease); }
.det-enter-from { opacity: 0; transform: translateX(40px); filter: blur(6px); }
.det-leave-to { opacity: 0; transform: translateX(-40px); filter: blur(6px); }
.row3 { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; justify-content: center; }
.row3 .chip { font-size: 14px; padding: 8px 12px; }
.arrow { color: var(--dim); }
.plan { display: flex; flex-direction: column; gap: 8px; }
.pl { display: flex; align-items: center; gap: 12px; padding: 10px 12px; border-radius: 10px; background: rgba(255,255,255,.03); border: 1px solid var(--line); font-size: 15.5px; }
.pl > span.mono { width: 24px; height: 24px; border-radius: 50%; display: grid; place-items: center; background: #1c2a39; font-size: 12px; font-weight: 800; flex: none; }
.pl .chip { margin-left: auto; }
.pf { font-size: 13px; color: var(--go); margin-top: 4px; text-align: right; }
.tok { display: grid; place-items: center; }
.tk { display: flex; flex-direction: column; gap: 6px; padding: 18px 22px; border-radius: 14px; border: 1.5px solid rgba(61,220,151,.5); background: linear-gradient(135deg, rgba(61,220,151,.1), rgba(124,196,255,.05)); font-size: 14px; color: #c3cfdc; box-shadow: 0 0 40px -14px #3ddc97; width: 100%; }
.tk b { color: var(--go); letter-spacing: .1em; font-size: 13px; margin-bottom: 4px; }
.log { display: flex; flex-direction: column; gap: 6px; font-size: 14px; padding: 14px 16px; border-radius: 12px; background: #080d13; border: 1px solid var(--line); }
.log .h { color: var(--hold); background: rgba(255,181,71,.08); border-radius: 6px; padding: 4px 6px; margin: 0 -6px; }
.jump { display: flex; align-items: center; justify-content: center; gap: 6px; }
.j1 { font-size: 26px; font-weight: 800; padding-top: 40px; }
.jt { font: 800 16px "Noto Sans TC", sans-serif; fill: #ffb547; }
.audit { display: flex; flex-direction: column; gap: 6px; }
.ab { display: flex; gap: 12px; align-items: center; padding: 8px 12px; border-radius: 8px; border: 1px solid rgba(124,196,255,.3); background: rgba(124,196,255,.05); font-size: 15px; font-weight: 700; animation: abin .5s var(--ease) both; }
.ab span { color: var(--sky); font-size: 12px; }
@keyframes abin { from { opacity: 0; transform: translateX(20px) } }
</style>
