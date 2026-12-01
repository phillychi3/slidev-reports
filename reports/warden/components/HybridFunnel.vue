<script setup>
import { computed } from 'vue'
import { ICONS } from './icons.js'
const props = defineProps({ step: { type: Number, default: 0 } })
const s = computed(() => props.step)
const P = {
  in: 'M130 220H173',
  ok: 'M345 195C380 195 380 68 418 68',
  no: 'M345 245C380 245 380 372 418 372',
  gray: 'M345 220H418',
  l2l3: 'M600 220H688',
  l2ok: 'M560 180C560 135 900 135 958 135',
  l2no: 'M560 260C560 326 900 326 958 322',
  l3ok: 'M870 205C915 205 915 152 958 152',
  l3no: 'M870 235C915 235 915 288 958 288',
  loop: 'M780 178V22H262V146',
}
</script>

<template>
  <div class="hf">
    <svg viewBox="0 0 1136 410" class="flowsvg">
      <defs>
        <marker v-for="m in ['3ddc97', 'ff5d6c', 'ffb547', '7cc4ff']" :id="'hf' + m" :key="m" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" :fill="'#' + m" /></marker>
      </defs>

      <!-- traffic (drawn first so the nodes sit on top) -->
      <circle r="4.5" fill="#3ddc97"><animateMotion dur="2s" repeatCount="indefinite" :path="P.in + 'L345 195' + P.ok.slice(8)" /></circle>
      <circle r="4.5" fill="#3ddc97"><animateMotion dur="2s" begin=".7s" repeatCount="indefinite" :path="P.in + 'L345 195' + P.ok.slice(8)" /></circle>
      <circle r="4.5" fill="#ff5d6c"><animateMotion dur="2s" begin="1.35s" repeatCount="indefinite" :path="P.in + 'L345 245' + P.no.slice(8)" /></circle>
      <g v-if="s >= 1">
        <circle r="4.5" fill="#ffb547"><animateMotion dur="3.2s" begin=".2s" repeatCount="indefinite" :path="P.in + 'L345 220H418M560 180C560 135 900 135 958 135'" /></circle>
      </g>
      <g v-if="s >= 2">
        <circle r="4.5" fill="#ff5d6c"><animateMotion dur="3.6s" begin="1.4s" repeatCount="indefinite" :path="P.in + 'L345 220H418M600 220H688M870 235C915 235 915 288 958 288'" /></circle>
      </g>

      <!-- source -->
      <rect x="6" y="174" width="124" height="80" rx="12" class="tile" opacity=".45" />
      <rect x="0" y="182" width="124" height="80" rx="12" class="tile" />
      <text x="62" y="216" class="nt" text-anchor="middle">每一次</text>
      <text x="62" y="240" class="nt" text-anchor="middle">工具呼叫</text>
      <path :d="P.in" class="ln" stroke="#7cc4ff" marker-end="url(#hf7cc4ff)" />

      <!-- L1 -->
      <rect x="175" y="150" width="170" height="140" rx="16" class="tile hero" />
      <path :d="ICONS.rules" transform="translate(260 184)" class="ic" stroke="#7cc4ff" />
      <text x="260" y="224" class="nt big" text-anchor="middle">L1 規則引擎</text>
      <text x="260" y="246" class="ns" text-anchor="middle">OPA · Cedar</text>
      <text x="260" y="268" class="lat" text-anchor="middle">毫秒級</text>

      <path :d="P.ok" class="ln" stroke="#3ddc97" marker-end="url(#hf3ddc97)" />
      <path :d="P.no" class="ln" stroke="#ff5d6c" marker-end="url(#hfff5d6c)" />
      <text x="368" y="124" class="al" fill="#3ddc97">明確</text>
      <text x="368" y="326" class="al" fill="#ff5d6c">明確</text>
      <g class="out go"><rect x="420" y="40" width="180" height="56" rx="12" /><text x="510" y="75" text-anchor="middle">放行</text></g>
      <g class="out stop"><rect x="420" y="344" width="180" height="56" rx="12" /><text x="510" y="379" text-anchor="middle">攔截</text></g>

      <!-- L2 -->
      <g class="grp" :class="{ off: s < 1 }">
        <path :d="P.gray" class="ln" stroke="#ffb547" stroke-dasharray="5 5" marker-end="url(#hfffb547)" />
        <text x="382" y="212" class="al" fill="#ffb547" text-anchor="middle">灰區</text>
        <rect x="420" y="172" width="180" height="96" rx="14" class="tile amber" />
        <path :d="ICONS.radar" transform="translate(446 200) scale(.9)" class="ic" stroke="#ffb547" />
        <text x="464" y="205" class="nt">L2 Guard</text>
        <text x="440" y="232" class="ns">地端小模型</text>
        <text x="440" y="254" class="lat">百毫秒級</text>
        <path :d="P.l2ok" class="ln" stroke="#ffb547" marker-end="url(#hfffb547)" />
        <path :d="P.l2no" class="ln" stroke="#ff5d6c" marker-end="url(#hfff5d6c)" />
        <text x="760" y="126" class="al" fill="#ffb547" text-anchor="middle">未見異常 → 依政策預設送核准</text>
        <text x="760" y="346" class="al" fill="#ff5d6c" text-anchor="middle">可疑</text>
        <g class="out hold"><rect x="960" y="96" width="176" height="80" rx="14" /><text x="1048" y="132" text-anchor="middle">待人工核准</text><text x="1048" y="156" text-anchor="middle" class="sub">附模型理由</text></g>
        <g class="out stop"><rect x="960" y="264" width="176" height="80" rx="14" /><text x="1048" y="310" text-anchor="middle">攔截</text></g>
      </g>

      <!-- L3 -->
      <g class="grp" :class="{ off: s < 2 }">
        <path :d="P.l2l3" class="ln" stroke="#ffb547" marker-end="url(#hfffb547)" />
        <text x="644" y="210" class="al" fill="#ffb547" text-anchor="middle">不確定</text>
        <text x="644" y="244" class="al" fill="#ffb547" text-anchor="middle">高風險</text>
        <rect x="690" y="172" width="180" height="96" rx="14" class="tile amber" />
        <path :d="ICONS.spark" transform="translate(716 200) scale(.9)" class="ic" stroke="#ffb547" />
        <text x="734" y="205" class="nt">L3 前沿模型</text>
        <text x="710" y="232" class="ns">地端開源 · 可替換</text>
        <text x="710" y="254" class="lat">秒級 · 可非同步</text>
        <path :d="P.l3ok" class="ln" stroke="#ffb547" marker-end="url(#hfffb547)" />
        <path :d="P.l3no" class="ln" stroke="#ff5d6c" marker-end="url(#hfff5d6c)" />
        <g v-for="x in [510, 780]" :key="x" :transform="`translate(${x} 284)`">
          <rect x="-58" y="-12" width="116" height="24" rx="12" fill="#1a0f13" stroke="#ff5d6c" stroke-width="1.4" />
          <text y="5" class="nogo" text-anchor="middle">✕ 不能放行</text>
        </g>
      </g>

      <!-- learning loop + fail-closed -->
      <g class="grp" :class="{ off: s < 3 }">
        <path :d="P.loop" class="ln" stroke="#7cc4ff" stroke-dasharray="6 6" marker-end="url(#hf7cc4ff)" />
        <text x="520" y="14" class="al" fill="#7cc4ff" text-anchor="middle">L3 把重複案例寫成規則草案 → 管理者審核 → 下放 L1：灰區越來越小</text>
        <text x="1048" y="372" class="al" fill="#ff9aa4" text-anchor="middle">模型逾時、輸出不合 schema</text>
        <text x="1048" y="392" class="al" fill="#ff9aa4" text-anchor="middle">→ 一律視為攔截</text>
      </g>
    </svg>

    <div class="why" :class="{ on: s >= 4 }">
      <div class="wh">為什麼不全部交給大模型？</div>
      <div class="wr"><Ico name="bolt" :size="20" color="#ffb547" /><b>成本</b><span>前沿模型要整組 GPU，每個動作都送進去，硬體跟著任務量爆炸。</span></div>
      <div class="wr"><Ico name="clock" :size="20" color="#7cc4ff" /><b>延遲</b><span>秒級的判斷放在每一步，Agent 會慢到沒人想用。</span></div>
      <div class="wr"><Ico name="poison" :size="20" color="#ff5d6c" /><b>守門員也會被注入</b><span>所以模型只能加嚴，最終否決權留在規則。</span></div>
    </div>
  </div>
</template>

<style scoped>
.hf { margin-top: 14px; }
.flowsvg { display: block; width: 100%; height: 368px; overflow: visible; }
.tile { fill: #0f1722; stroke: #26384b; stroke-width: 1.3; }
.tile.hero { fill: #101e2c; stroke: #7cc4ff; stroke-width: 2; }
.tile.amber { fill: #1a160d; stroke: #ffb547; stroke-width: 1.6; }
.ic { fill: none; stroke-width: 1.7; stroke-linecap: round; stroke-linejoin: round; }
.nt { font: 700 16px "Noto Sans TC", sans-serif; fill: #e9eff6; }
.nt.big { font-size: 19px; }
.ns { font: 500 12.5px "JetBrains Mono", "Noto Sans TC", monospace; fill: #8a9bb0; }
.lat { font: 700 12px "JetBrains Mono", "Noto Sans TC", monospace; fill: #7cc4ff; }
.al { font: 700 13px "JetBrains Mono", "Noto Sans TC", monospace; }
.nogo { font: 800 12px "Noto Sans TC", sans-serif; fill: #ff5d6c; }
.ln { fill: none; stroke-width: 1.8; }
.out rect { stroke-width: 1.6; }
.out text { font: 800 19px "Noto Sans TC", sans-serif; }
.out text.sub { font: 600 12.5px "Noto Sans TC", sans-serif; }
.out.go rect { fill: rgba(61,220,151,.1); stroke: #3ddc97; } .out.go text { fill: #3ddc97; }
.out.stop rect { fill: rgba(255,93,108,.1); stroke: #ff5d6c; } .out.stop text { fill: #ff5d6c; }
.out.hold rect { fill: rgba(255,181,71,.1); stroke: #ffb547; } .out.hold text { fill: #ffb547; }
.grp { transition: opacity .6s var(--ease); }
.grp.off { opacity: 0; }
.why { display: grid; grid-template-columns: auto repeat(3, minmax(0, 1fr)); gap: 12px; align-items: stretch; margin-top: 12px; opacity: 0; transform: translateY(16px); transition: all .6s var(--ease); }
.why.on { opacity: 1; transform: none; }
.wh { font-size: 17px; font-weight: 900; align-self: center; padding-right: 6px; }
.wr { display: grid; grid-template-columns: auto 1fr; gap: 2px 10px; align-items: center; padding: 10px 14px; border-radius: 12px; background: rgba(255,255,255,.025); border: 1px solid var(--line); }
.wr b { font-size: 15px; }
.wr span { grid-column: 1 / -1; font-size: 13.5px; line-height: 1.5; color: var(--mute); }
</style>
