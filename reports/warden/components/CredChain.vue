<script setup>
import { computed } from 'vue'
const props = defineProps({ step: { type: Number, default: 0 } })
const s = computed(() => props.step)
const blocks = [
  { who: 'Control Tower 簽發', to: '主 Agent', rows: [['任務', '#8812'], ['資源', 'Q3/** · drafts/'], ['動作', 'read · draft_email'], ['期限', '10 分鐘']], c: 'go' },
  { who: '主 Agent 附加', to: '撰寫子 Agent', rows: [['資源', '只剩 drafts/'], ['動作', '只剩 draft_email']], c: 'sky' },
  { who: '撰寫 Agent 附加', to: '審查子 Agent', rows: [['動作', '只剩 read_draft'], ['期限', '≤ 5 分鐘']], c: 'hold' },
]
</script>

<template>
  <div class="cc">
    <div class="left card">
      <div class="lh">Agent 手上沒有鑰匙</div>
      <div class="lane">
        <div class="nd"><Ico name="graph" :size="24" color="#ff9f5a" /><b>Agent</b></div>
        <div class="ar"><span class="mono tkn">handle · tk_8812</span></div>
        <div class="nd hero"><Ico name="shield" :size="24" color="#7cc4ff" /><b>工具呼叫閘道</b></div>
        <div class="ar g"><span class="mono tkn g">附上真正的憑證</span></div>
        <div class="nd"><Ico name="db" :size="24" color="#8a9bb0" /><b>企業系統</b></div>
      </div>
      <div class="lf">Agent 被注入、被誘導，<br>也交不出它從沒拿過的東西。</div>
    </div>

    <div class="right">
      <div class="rh">權限只能越傳越小，由密碼學保證</div>
      <div class="chain">
        <template v-for="(b, i) in blocks" :key="i">
          <div v-if="i" class="link" :class="{ on: s >= i + 1 }"><Ico name="chain" :size="22" color="#7cc4ff" /></div>
          <div class="blk card" :class="[b.c, { on: s >= i + 1 }]">
            <div class="bh mono">BLOCK {{ i }}</div>
            <div class="bw">{{ b.who }}</div>
            <div v-for="r in b.rows" :key="r[0]" class="br"><span>{{ r[0] }}</span><b class="mono">{{ r[1] }}</b></div>
            <div class="bt mono">→ {{ b.to }}</div>
          </div>
        </template>
      </div>
      <div class="rings">
        <div class="ring r0" :class="{ on: s >= 1 }"><span>主 Agent</span></div>
        <div class="ring r1" :class="{ on: s >= 2 }"><span>撰寫</span></div>
        <div class="ring r2" :class="{ on: s >= 3 }"><span>審查</span></div>
        <div class="deny mono" :class="{ on: s >= 4 }">審查 Agent → read_file /finance/Q3/report.xlsx　<b>✕ 不在權限交集</b></div>
      </div>
      <div class="foot2">每個區塊只能「加限制」。拿掉或竄改任何一塊，簽章就失效。</div>
    </div>
  </div>
</template>

<style scoped>
.cc { display: grid; grid-template-columns: 330px minmax(0, 1fr); gap: 30px; margin-top: 26px; }
.left { padding: 22px 22px; display: flex; flex-direction: column; }
.lh, .rh { font-size: 21px; font-weight: 900; margin-bottom: 16px; }
.lane { display: flex; flex-direction: column; align-items: stretch; }
.nd { display: flex; align-items: center; gap: 12px; padding: 14px 16px; border-radius: 12px; border: 1px solid var(--line2); background: rgba(255,255,255,.02); }
.nd b { font-size: 17px; }
.nd.hero { border-color: #7cc4ff; background: rgba(124,196,255,.08); box-shadow: 0 0 30px -10px #7cc4ff; }
.ar { height: 52px; margin-left: 28px; border-left: 2px dashed #ff9f5a; display: flex; align-items: center; padding-left: 14px; }
.ar.g { border-left-color: var(--go); }
.tkn { font-size: 13px; color: #ff9f5a; font-weight: 700; }
.tkn.g { color: var(--go); }
.lf { margin-top: auto; padding-top: 16px; font-size: 16px; line-height: 1.6; color: var(--mute); }
.chain { display: flex; align-items: stretch; gap: 0; }
.blk { flex: 1; padding: 14px 16px; opacity: .12; transform: translateY(16px); transition: all .7s var(--ease); }
.blk.on { opacity: 1; transform: none; }
.blk.go.on { border-color: rgba(61,220,151,.5); }
.blk.sky.on { border-color: rgba(124,196,255,.5); }
.blk.hold.on { border-color: rgba(255,181,71,.5); }
.bh { font-size: 12px; font-weight: 800; letter-spacing: .14em; color: var(--dim); }
.bw { font-size: 17px; font-weight: 800; margin: 4px 0 10px; }
.br { display: flex; justify-content: space-between; gap: 8px; font-size: 14px; padding: 4px 0; border-top: 1px solid var(--line); }
.br span { color: var(--mute); flex: none; }
.br b { font-size: 12.5px; text-align: right; }
.bt { margin-top: 10px; font-size: 13px; font-weight: 700; }
.go .bt { color: var(--go); } .sky .bt { color: var(--sky); } .hold .bt { color: var(--hold); }
.link { width: 38px; display: grid; place-items: center; opacity: .1; transition: opacity .5s .3s; }
.link.on { opacity: 1; }
.rings { position: relative; height: 150px; margin-top: 20px; }
.ring { position: absolute; top: 50%; border-radius: 50%; border: 2px solid; display: flex; align-items: flex-start; justify-content: center; transform: translate(-50%, -50%) scale(.6); opacity: 0; transition: all .8s var(--ease); }
.ring span { font-size: 13px; font-weight: 700; margin-top: 6px; }
.ring.on { opacity: 1; transform: translate(-50%, -50%) scale(1); }
.r0 { left: 150px; width: 260px; height: 140px; border-color: rgba(61,220,151,.6); color: var(--go); background: rgba(61,220,151,.04); }
.r1 { left: 150px; width: 170px; height: 96px; border-color: rgba(124,196,255,.7); color: var(--sky); top: 58%; background: rgba(124,196,255,.05); }
.r2 { left: 150px; width: 84px; height: 50px; border-color: rgba(255,181,71,.8); color: var(--hold); top: 66%; background: rgba(255,181,71,.08); }
.deny { position: absolute; left: 310px; right: 0; top: 50%; transform: translateY(-50%); font-size: 14px; padding: 12px 14px; border-radius: 10px; border: 1px solid rgba(255,93,108,.45); background: rgba(255,93,108,.08); color: #ffc2c8; opacity: 0; transition: all .6s var(--ease); line-height: 1.6; }
.deny b { color: var(--stop); display: block; }
.deny.on { opacity: 1; }
.foot2 { font-size: 16px; color: var(--mute); margin-top: 8px; }
</style>
