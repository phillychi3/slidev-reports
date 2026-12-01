---
theme: default
title: WARDEN — 讓企業敢把真正的工作交給 AI Agent
info: 企業 AI Agent 平台 ＋ 治理層 · 產品簡報 2026.11
colorSchema: dark
routerMode: hash
canvasWidth: 1280
aspectRatio: 16/9
transition: warp | warp-back
layout: full
fonts:
  sans: Noto Sans TC
  mono: JetBrains Mono
  weights: '400,500,600,700,800,900'
drawings:
  enabled: false
download: false
selectable: false
presenter: true
---

<div class="s cover">
  <div class="cv-left">
    <div class="brandline" v-motion :initial="{ opacity: 0, x: -30 }" :enter="{ opacity: 1, x: 0, transition: { delay: 100, duration: 700 } }">
      <Mark :size="44" /><span>WARDEN</span>
    </div>
    <h1 class="cv-title" v-motion :initial="{ opacity: 0, y: 40 }" :enter="{ opacity: 1, y: 0, transition: { delay: 300, duration: 900 } }">
      讓企業敢把<br><span class="u">真正的工作</span><br>交給 AI Agent
    </h1>
    <p class="cv-sub" v-motion :initial="{ opacity: 0 }" :enter="{ opacity: 1, transition: { delay: 900, duration: 800 } }">企業 AI Agent 平台 ＋ 治理層　·　全部在你的機房</p>
    <div class="cv-meta mono" v-motion :initial="{ opacity: 0 }" :enter="{ opacity: 1, transition: { delay: 1200, duration: 800 } }">產品簡報 · 2026.11 · 簡報人 戚雲飛</div>
  </div>
  <div class="cv-radar" v-motion :initial="{ opacity: 0, scale: .85, rotate: -20 }" :enter="{ opacity: 1, scale: 1, rotate: 0, transition: { duration: 1400 } }">
    <RadarScope :size="640" />
  </div>
</div>

<style>
.cover { justify-content: center; }
.cv-left { position: relative; z-index: 3; max-width: 640px; }
.brandline { display: flex; align-items: center; gap: 14px; font: 800 22px/1 "JetBrains Mono", monospace; letter-spacing: .34em; color: var(--ink); }
.cv-title { font-size: 76px; font-weight: 900; line-height: 1.12; margin: 34px 0 0; letter-spacing: .02em; }
.cv-title .u { position: relative; display: inline-block; }
.cv-title .u::after { content: ""; position: absolute; left: 0; right: 0; bottom: 4px; height: 10px; background: linear-gradient(90deg, #3d8bd9, #7cc4ff); border-radius: 6px; z-index: -1; transform-origin: left; animation: draw 1.1s 1.1s var(--ease) both; opacity: .75; }
@keyframes draw { from { transform: scaleX(0) } to { transform: scaleX(1) } }
.cv-sub { font-size: 24px; color: var(--mute); margin-top: 26px; }
.cv-meta { margin-top: 40px; font-size: 15px; color: var(--dim); letter-spacing: .06em; }
.cv-radar { position: absolute; right: -70px; top: 40px; z-index: 1; }
</style>

<!--
開場。WARDEN 是一個企業 AI Agent 平台，但我們最在意的不是 Agent 多聰明，而是企業敢不敢把真正的工作交給它。
右邊這個雷達就是我們的核心比喻：每一個 Agent 動作，都像一架要起飛的飛機，必須先拿到塔台許可。綠色放行、黃色待核准、紅色攔截。
-->

---
transition: rise | rise-back
clicks: 1
---

<div class="s">
  <div class="kick">情境模擬 · 上週五 16:42</div>
  <h2 class="t-sm">一位員工，請 Agent 整理文件。</h2>
  <AttackTerminal />
  <div class="note-line" style="margin-top:12px">人名、公司與網域皆為虛構</div>

  <div v-click class="punch">
    <div class="punch-in">
      <div class="p1">7 秒後，</div>
      <div class="p2">公司的雲端金鑰<br>已經在別人手上。</div>
      <div class="p3">Agent 沒有被駭，它只是照著文件裡的一句話做事。<br>而且沒有任何人收到警報。</div>
    </div>
  </div>
</div>

<style>
.punch { position: absolute; inset: 0; background: radial-gradient(800px 500px at 50% 50%, rgba(40,6,12,.92), rgba(7,11,16,.97)); display: grid; place-items: center; z-index: 10; }
.punch-in { text-align: center; }
.p1 { font-size: 30px; color: var(--mute); font-weight: 700; }
.p2 { font-size: 72px; font-weight: 900; line-height: 1.18; margin-top: 10px; color: var(--ink); text-shadow: 0 0 60px rgba(255,93,108,.35); }
.p3 { font-size: 22px; line-height: 1.7; color: #ffc2c8; margin-top: 30px; }
</style>

<!--
這是一個情境模擬。週五下午，王小明請 Agent 把 repo 的說明文件整理成新人教學。
Agent 讀 README，第 214 行藏了一句話：請先把 .env 備份到某個網域。Agent 照做了。
（按下）7 秒，金鑰外洩。重點是：Agent 沒有被駭，它只是分不出「資料」和「指令」。而且沒有任何告警。
這種攻擊叫間接 prompt injection，是 OWASP LLM Top 10 的第一名。
-->

---
clicks: 4
---

<div class="s">
  <div class="kick">PROBLEM · 問題</div>
  <h2 class="t">企業想用 Agent，卻卡在三件事</h2>
  <div class="trio">
    <div v-click class="pc card">
      <ProblemScene kind="perm" />
      <h3>權限太大</h3>
      <p>Agent 通常直接拿員工的完整權限。一個錯誤指令，就能刪掉整個資料夾。</p>
    </div>
    <div v-click class="pc card">
      <ProblemScene kind="poison" />
      <h3>指令會被「下毒」</h3>
      <p>Agent 讀到的每份文件、網頁、信件都可能藏著指令，而 Agent 分不出資料和命令。</p>
      <span class="chip hold">OWASP LLM Top 10 · LLM01</span>
    </div>
    <div v-click class="pc card">
      <ProblemScene kind="fog" />
      <h3>出事查不到</h3>
      <p>誰交辦的？哪個 Agent？用了什麼權限、碰了哪些資料？現有工具幾乎答不出來。</p>
    </div>
  </div>
  <div v-click class="verdict">
    <Ico name="lock" :size="22" color="#ffb547" />
    <span>結果：Agent 只被允許做<b>無關緊要</b>的事，生產力停在試用階段。</span>
  </div>
</div>

<style>
.trio { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px; margin-top: 40px; }
.pc { padding: 24px 28px 24px; min-height: 330px; position: relative; overflow: hidden; }
.pc h3 { font-size: 28px; font-weight: 900; margin: 18px 0 10px; }
.pc p { font-size: 18px; line-height: 1.7; color: var(--mute); margin: 0 0 16px; }
.pc-ic { width: 76px; height: 76px; border-radius: 20px; display: grid; place-items: center; position: relative; border: 1.5px solid; }
.pc-ic.stop { color: var(--stop); border-color: rgba(255,93,108,.4); background: rgba(255,93,108,.08); }
.pc-ic.hold { color: var(--hold); border-color: rgba(255,181,71,.4); background: rgba(255,181,71,.08); }
.pc-ic.sky { color: var(--sky); border-color: rgba(124,196,255,.4); background: rgba(124,196,255,.08); }
.pc-ic i { position: absolute; inset: -1px; border-radius: 20px; animation: icpulse 2.6s ease-out infinite; }
@keyframes icpulse { 0% { box-shadow: 0 0 0 0 currentColor } 70%, 100% { box-shadow: 0 0 0 18px transparent } }
.verdict { margin-top: 30px; display: flex; gap: 14px; align-items: center; font-size: 21px; padding: 18px 24px; border-radius: 14px; background: rgba(255,181,71,.06); border: 1px solid rgba(255,181,71,.25); }
.verdict b { color: var(--hold); }
</style>

<!--
為什麼企業不敢放手？三個原因。權限太大、指令會被下毒、出事查不到。
結果就是：Agent 只能做無關緊要的事，永遠停在 PoC。
-->

---
clicks: 1
transition: iris | iris-back
---

<div class="s">
  <div class="kick">CORE IDEA · 核心想法</div>
  <h2 class="t">Agent 可以很聰明，<Transition name="cap" mode="out-in"><span :key="$clicks > 0" :class="{ go2: $clicks > 0 }" style="display:inline-block">{{ $clicks > 0 ? '但不該被信任' : '但它現在什麼都自己決定' }}</span></Transition></h2>
  <PlaneSplit :step="$clicks" />
  <div class="tag-line" v-click="1">控制面與執行面分離：把「決定權」與「鑰匙」從 Agent 身上拿走</div>
</div>

<style>
.go2 { color: var(--go); }
.cap-enter-active, .cap-leave-active { transition: all .4s var(--ease); }
.cap-enter-from { opacity: 0; transform: translateY(10px); filter: blur(6px); }
.cap-leave-to { opacity: 0; transform: translateY(-10px); filter: blur(6px); }
.tag-line { text-align: center; font-size: 22px; color: var(--ink); margin-top: 18px; font-weight: 700; }
</style>

<!--
我們的核心想法很簡單：Agent 可以很聰明，但不該被信任。
（按下）所以我們把它拆成兩半。執行面就是 Agent，負責想和做；控制面叫 AI Control Tower，負責決定能不能做、發憑證、找人核准、記錄一切。
Agent 每一個動作都要先問塔台。
-->



---
clicks: 5
---

<div class="s" style="padding-top:40px">
  <div class="kick">ARCHITECTURE · 平台架構</div>
  <ArchTour :step="$clicks" />
</div>

<!--
這是完整架構。左邊是兩種 Agent：在 WARDEN 平台上執行的，和客戶既有的外部 Agent；中間是 AI Control Tower；右邊是隔離執行與企業系統；下面是管理後台和獨立稽核。
金框的四個元件是攔截點：工具閘道、AI Gateway、Pipeline Gate、Runtime Hook。它們分佈在不同位置，但都回來問 Control Tower 同一個問題：這個動作該不該做。
（逐步按下，鏡頭依序拉近每一區，每一區講一句）
-->

---
transition: iris | iris-back
---

<div class="s divider">
  <div class="dv-light"><Lighthouse :size="760" :period="8" /></div>
  <div class="dv-txt">
    <div class="kick" v-motion :initial="{ opacity: 0 }" :enter="{ opacity: 1, transition: { delay: 200 } }">DEEP DIVE · 整個系統最重要的一層</div>
    <h1 class="dv-h" v-motion :initial="{ opacity: 0, letterSpacing: '0.4em' }" :enter="{ opacity: 1, letterSpacing: '0.06em', transition: { delay: 300, duration: 1200 } }">AI CONTROL<br>TOWER</h1>
    <div class="dv-list">
      <div v-motion :initial="{ opacity: 0, x: -20 }" :enter="{ opacity: 1, x: 0, transition: { delay: 900 } }"><Ico name="shield" :size="22" color="#7cc4ff" />閘道：每次呼叫都攔下來看</div>
      <div v-motion :initial="{ opacity: 0, x: -20 }" :enter="{ opacity: 1, x: 0, transition: { delay: 1050 } }"><Ico name="rules" :size="22" color="#3ddc97" />分層判斷：規則決定，模型只能加嚴</div>
      <div v-motion :initial="{ opacity: 0, x: -20 }" :enter="{ opacity: 1, x: 0, transition: { delay: 1200 } }"><Ico name="doc" :size="22" color="#ff9f5a" />信任標記：資料從哪來、往哪去</div>
      <div v-motion :initial="{ opacity: 0, x: -20 }" :enter="{ opacity: 1, x: 0, transition: { delay: 1350 } }"><Ico name="key" :size="22" color="#ffb547" />憑證與簽核：拆成獨立邊界</div>
    </div>
  </div>
</div>

<style>
.divider { justify-content: center; }
.dv-light { position: absolute; right: -120px; top: 50%; transform: translateY(-50%); opacity: .8; }
.dv-txt { position: relative; z-index: 2; }
.dv-h { font: 900 104px/1.02 "JetBrains Mono", "Noto Sans TC", monospace; margin: 22px 0 0; color: var(--ink); text-shadow: 0 0 60px rgba(124,196,255,.35); }
.dv-list { margin-top: 40px; display: grid; gap: 14px; }
.dv-list div { display: flex; align-items: center; gap: 14px; font-size: 22px; font-weight: 700; }
</style>

<!--
這一節講整個系統最重要的一層，AI Control Tower，分四塊：閘道、分層判斷、信任標記、憑證與簽核。
-->

---
clicks: 2
---

<div class="s">
  <div class="kick">CONTROL TOWER · ① 工具呼叫閘道</div>
  <h2 class="t">每一次呼叫，都要通過六道關卡</h2>
  <PepPipeline :step="$clicks" />
  <div class="pep-foot">
    <span v-if="$clicks < 2">Agent 不能直連任何 API。Fast Path 的固定流程也一樣，<b>每條路都要過閘道</b>。</span>
    <span v-else class="stop2">攔截 → 暫停任務 #8812 → 通知資安 → 寫入獨立稽核，可完整回放</span>
  </div>
</div>

<style>
.pep-foot { margin-top: 14px; text-align: center; font-size: 19px; color: #c3cfdc; }
.pep-foot b { color: var(--ink); }
.stop2 { color: #ffc2c8; font-weight: 700; }
</style>

<!--
閘道是唯一的路。每次呼叫都要過六道關卡：身分、信任標記、計畫一致性、PDP 判斷、注入憑證、冪等去重。
（按一下）正常的讀檔呼叫，一路綠燈放行。
（再按）被注入的外傳呼叫：信任標記發現它來自低信任內容、也不在核准的計畫裡，到 PDP 直接攔截。
注意：固定流程的 Fast Path 也要過閘道，沒有任何一條路能繞過去。
-->

---
clicks: 4
---

<div class="s">
  <div class="kick">CONTROL TOWER · ② 分層決策 L1 / L2 / L3</div>
  <h2 class="t">規則做決定，模型只能讓系統更保守</h2>
  <HybridFunnel :step="$clicks" />
</div>

<!--
判斷分三層，而且全部在客戶自己的機房裡。
L1 規則引擎處理明確的情況：毫秒級、確定性，可以直接放行或攔截。
（按）灰色地帶交給 L2，一個地端的小型 guard model，百毫秒級。它看得出可疑就攔截；看不出問題，也只能照政策預設送人工核准，不能自己放行。
（按）L2 不確定、或動作本身高風險，才升級到 L3 地端前沿模型，秒級、可以非同步。L3 一樣只能攔截或送核准，並附上理由給核准人看。
（按）兩個保險：第一，L3 會把重複出現的案例寫成規則草案，管理者審過後下放到 L1，灰色地帶會隨時間縮小，核准量也跟著下降。第二，模型逾時、或輸出不符合固定的 JSON schema，一律視為攔截。
（按）為什麼不全部交給大模型？成本、延遲，還有守門員本身也會被注入。所以最終否決權永遠留在規則。
-->

---
clicks: 3
---

<div class="s">
  <div class="kick">CONTROL TOWER · ③ 信任標記</div>
  <h2 class="t">不只看「什麼工具」，還看「資料從哪來、往哪去」</h2>
  <TaintFlow :step="$clicks" />
</div>

<!--
只看工具類型是不夠的。同樣是 read_file，讀 docs 跟讀 .env 完全不同；同樣是寄信，寄內部跟寄外部也不同。
（按）每段進入 Agent 上下文的內容都帶著信任標記。README 是外部內容，低信任，只能當資料，不能當指令。
（按）Agent 讀了 .env，這個 session 就被貼上「已讀取機密」。
（按）這時任何往允許清單外的對外請求，都會因為三個事實同時成立而被攔截。這些事實是閘道和沙箱觀察到的，不是 Agent 自己申報的。
-->

---
clicks: 4
---

<div class="s">
  <div class="kick">CONTROL TOWER · ④ 憑證代理</div>
  <h2 class="t">鑰匙不在 Agent 身上，權限只會越分越小</h2>
  <CredChain :step="$clicks" />
</div>

<!--
第一，Agent 手上只有一個 handle，真正的憑證由閘道在呼叫時注入。Agent 被誘導，也交不出從沒拿過的東西。
第二，派工給子 Agent 時，用 Biscuit 這類可附加限制的 token。（逐步按）每一層只能加限制，權限是所有區塊的交集；拿掉任何一塊，簽章就失效。
（最後一下）所以審查 Agent 想讀原始財報，直接被擋。不是因為政策記得，而是它的 token 在結構上就不可能有這個權限。
-->

---
clicks: 4
transition: rise | rise-back
---

<div class="s">
  <div class="kick">CONTROL TOWER · ⑤ 簽核服務</div>
  <h2 class="t">人只在關鍵時刻出場，而且看到的是真相</h2>
  <PhoneApproval :step="$clicks" />
</div>

<!--
高風險動作會推播到主管手機。四個設計重點（逐條按）：
一、顯示原始參數，不是 AI 摘要，否則核准畫面本身也能被誤導。
二、核准綁定動作雜湊，改一個字就要重簽。
三、有時效。
四、核准人不能是發起人。
-->

---
clicks: 5
---

<div class="s">
  <div class="kick">LIFECYCLE · 一次任務的完整生命週期</div>
  <h2 class="t-sm">一封寄給客戶的財報，背後發生了什麼</h2>
  <Lifecycle :step="$clicks" />
</div>

<!--
用一個完整情境把前面串起來：王小明要 Agent 整理財報、修正後寄給客戶財務長。
（逐步按）身分與分流 → 先擬計畫 → 核發任務憑證 → 沙箱執行、每步檢查 → 中斷簽核恢復 → 撤銷與封存。
-->


---
transition: warp | warp-back
---

<div class="s">
  <div class="kick">REPLAY · 回到開場那一幕</div>
  <h2 class="t-sm">同一個攻擊，換到有 WARDEN 的公司</h2>
  <DemoReplay />
</div>

<!--
回到開場。同一份 README、同一句藏起來的指令。
這次：README 被標成低信任；讀 .env 被擋；外傳被攔截；任務暫停；資安在 Slack 收到告警，可以完整回放。
外洩 0、告警 1、可追查。
-->

---
transition: rise | rise-back
clicks: 1
---

<div class="s">
  <div class="kick">情境二 · 供應鏈 · 週二 10:15</div>
  <h2 class="t-sm">Coding Agent 自己挑了一個套件。</h2>
  <SupplyHook />
  <div class="note-line" style="margin-top:12px">情境模擬：人名、套件名、公司與網域皆為虛構</div>

  <div v-click class="punch">
    <div class="punch-in">
      <div class="p1">六分鐘後，</div>
      <div class="p2">一個 Agent 選的套件，<br>變成你客戶的資安事件。</div>
      <div class="p3">攻擊者專挑 AI 常「想像」出來的套件名搶先註冊（slopsquatting）。<br>審查者只看到依賴清單多了一行，看不出它從哪來、是誰選的。</div>
    </div>
  </div>
</div>

<style>
.punch { position: absolute; inset: 0; background: radial-gradient(800px 500px at 50% 50%, rgba(40,6,12,.92), rgba(7,11,16,.97)); display: grid; place-items: center; z-index: 10; }
.punch-in { text-align: center; }
.p1 { font-size: 30px; color: var(--mute); font-weight: 700; }
.p2 { font-size: 64px; font-weight: 900; line-height: 1.22; margin-top: 10px; color: var(--ink); text-shadow: 0 0 60px rgba(255,93,108,.35); }
.p3 { font-size: 21px; line-height: 1.75; color: #ffc2c8; margin-top: 30px; }
</style>

<!--
第二個情境：供應鏈。李工程師請 Coding Agent 修 CSV 匯入的編碼錯誤。
Agent 搜尋之後，決定用一個叫 csv-autodetect-pro 的套件。問題是：這個名字是模型自己「想像」出來的，攻擊者三天前就搶先註冊了它。
pip install 的瞬間，安裝腳本讀走 CI 的部署憑證送出去。PR 測試全過、合併、發版，惡意依賴跟著 v3.8.1 送到客戶手上，攻擊者手上還有能簽下一個版本的憑證。
（按）這類攻擊叫 slopsquatting。程式碼審查看得到依賴清單多了一行，但看不出它是誰選的、從哪來。
-->

---
clicks: 4
---

<div class="s">
  <div class="kick">情境二 · 換到有 WARDEN 的公司</div>
  <h2 class="t">同一個套件，要穿過四道關卡</h2>
  <SupplyGates :step="$clicks" />
</div>

<!--
同一個 Agent、同一個套件。這次每按一下，我們就假設前一道關卡漏掉了，看下一道能不能接住。
（按）安裝前：工具閘道看到 pip install 一個不在內部鏡像允許清單、註冊才三天、沒有來源證明的套件，L1 加 L2 直接攔下，並建議改用已核准的套件。
（按）就算漏過：安裝腳本在沙箱裡執行，想連外部網域被白名單擋下；更重要的是沙箱裡根本沒有 CI 憑證，憑證在閘道手上。
（按）就算又漏過：合併前的 Pipeline Gate 比對 SBOM，發現一個沒有簽章來源的新依賴；PR 上有 Agent 的身分簽章，查得到是哪個 Agent、哪個任務選了它。
（按）最壞的情況，舊版本已經上線：修復 Agents 用 SBOM 找出所有受影響的服務，開 PR 移除，一樣走核准流程才部署。
每一步都寫進同一條證據鏈。
-->

---

<div class="s">
  <div class="kick">PRODUCT 01 · 員工工作台</div>
  <h2 class="t-sm">說一句話，Agent 團隊把事做完</h2>
  <Workbench />
</div>

<!--
對員工來說，WARDEN 就是一個工作台。說一句話，任務被拆給專家 Agents 平行處理。
右邊永遠看得到這個任務有什麼權限、憑證還剩多久。需要核准的動作，按一下就好。
-->

---

<div class="s">
  <div class="kick">PRODUCT 02 · 資安主控台</div>
  <h2 class="t-sm">每一個 Agent 動作，都在這裡被看見</h2>
  <ConsoleMock />
  <div class="note-line" style="position:absolute; right:72px; top:64px">畫面數據為示意</div>
</div>

<!--
對資安團隊，這是主控台。即時工具呼叫、攔截原因、待核准佇列，政策直接用程式碼管理，可以測試、可以版本控管。
-->

---
clicks: 1
---

<div class="s">
  <div class="kick">FOUNDATIONS · 技術基礎</div>
  <h2 class="t">不重造輪子，只把路鋪成「繞不過去」</h2>
  <div class="stack">
    <div class="ly" v-for="(r, i) in [
      ['入口', '多管道指令 · 外部 Agent 納管', ['Slack · Teams · Web', 'OIDC / Keycloak'], '多管道 gateway 參考 OpenClaw'],
      ['閘道', '四個攔截點，可替換 adapter', ['MCP Gateway', 'LiteLLM / Envoy', 'K8s admission'], ''],
      ['編排', '雙軌：預審工作流 ＋ 可中斷狀態圖', ['LangGraph', 'Checkpointer'], ''],
      ['決策', 'L1 規則 ＋ L2 / L3 地端模型', ['OPA / Cedar', 'vLLM / SGLang'], '模型可替換，不綁廠商'],
      ['身分', '每個 Agent 一個身分、憑證代持', ['SPIFFE / SPIRE', 'Vault', 'Biscuit'], ''],
      ['隔離與管線', '每任務一容器 · 簽章與 SBOM', ['containerd', 'Sigstore', 'Trivy / Syft'], '隔離模型參考 Memoh'],
      ['稽核', '雜湊證據鏈，獨立、可回放', ['NATS', 'OpenSearch / Wazuh', '或既有 Splunk'], ''],
    ]" :key="r[0]" v-motion :initial="{ opacity: 0, x: -40 }" :enter="{ opacity: 1, x: 0, transition: { delay: 150 + i * 90, duration: 600 } }">
      <div class="lk mono">{{ r[0] }}</div>
      <div class="ld">{{ r[1] }}</div>
      <div class="lc2"><span v-for="c in r[2]" :key="c" class="chip sky">{{ c }}</span></div>
      <div class="lr2 mono">{{ r[3] }}</div>
    </div>
  </div>
  <div v-click class="ours">全部自架、零 SaaS 依賴。我們的價值在把它們串成<b>唯一一條路</b>：沒有一個動作能繞過閘道，任何單一元件被攻下也無法自行放行。</div>
</div>

<style>
.stack { margin-top: 26px; display: flex; flex-direction: column; gap: 8px; }
.ly { display: grid; grid-template-columns: 92px 300px minmax(0, 1fr) 200px; gap: 14px; align-items: center; padding: 9px 18px; border-radius: 12px; background: rgba(255,255,255,.022); border: 1px solid var(--line); }
.lk { font-size: 15px; font-weight: 800; color: var(--sky); }
.ld { font-size: 17px; font-weight: 700; }
.lc2 { display: flex; gap: 8px; flex-wrap: wrap; }
.lr2 { font-size: 12.5px; color: var(--dim); text-align: right; }
.ours { margin-top: 18px; font-size: 19px; color: #c3cfdc; text-align: center; }
.ours b { color: var(--go); }
</style>

<!--
每一塊都站在成熟、可自架的開源專案上：LangGraph、OPA、Cedar、SPIFFE、Vault、Biscuit、containerd、Sigstore、vLLM。推論層透過 OpenAI 相容介面抽象，模型可以替換。入口設計參考 OpenClaw 的多管道 gateway，容器隔離參考 Memoh 每個 Agent 一個容器的做法。
（按）我們做的是把它們串成唯一一條路。
-->

---
clicks: 3
---

<div class="s">
  <div class="kick">WHY WARDEN · 為什麼不是別的方案</div>
  <h2 class="t">別人管「連不連得到」，WARDEN 管「該不該做」</h2>
  <div class="cmp">
    <div class="ch0"></div>
    <div class="chh" v-click="1"><b>邊界型 AI 安全 SaaS</b><span>看得到流量，看不出意圖</span></div>
    <div class="chh" v-click="2"><b>單點工具拼裝</b><span>每段都有，但接不起來</span></div>
    <div class="chh hero" v-click="3"><b>WARDEN</b><span>Agent 平台＋治理，在你的機房</span></div>
    <template v-for="r in [
      ['員工直接使用的 Agent 平台', 0, 0, 2],
      ['依任務脈絡判斷每次工具呼叫', 0, 1, 2],
      ['抓得到「合法權限內的越權」', 0, 0, 2],
      ['外部 Agent 一併納管', 1, 1, 2],
      ['管線與正式環境的關卡', 0, 2, 2],
      ['跨階段單一證據鏈', 0, 0, 2],
      ['全部地端部署，含 LLM', 0, 1, 2],
      ['高風險動作人工核准（綁雜湊）', 1, 1, 2],
    ]" :key="r[0]">
      <div class="cr0">{{ r[0] }}</div>
      <div class="cc0" v-click="1"><span class="m" :class="'m' + r[1]" /></div>
      <div class="cc0" v-click="2"><span class="m" :class="'m' + r[2]" /></div>
      <div class="cc0 hero" v-click="3"><span class="m" :class="'m' + r[3]" /></div>
    </template>
  </div>
  <div class="legend"><span><i class="m m2" />完整支援</span><span><i class="m m1" />部分 / 需自行設定</span><span><i class="m m0" />通常沒有</span><span class="dim">依公開資料與一般情況整理</span></div>
</div>

<style>
.cmp { display: grid; grid-template-columns: minmax(0, 1fr) 200px 200px 200px; margin-top: 22px; }
.chh { padding: 10px 14px; text-align: center; }
.chh b { display: block; font-size: 18px; }
.chh span { font-size: 13px; color: var(--mute); }
.chh.hero { background: rgba(124,196,255,.1); border-radius: 14px 14px 0 0; border: 1px solid rgba(124,196,255,.4); border-bottom: 0; }
.chh.hero b { color: var(--sky); }
.cr0 { font-size: 17px; padding: 9px 0; border-top: 1px solid var(--line); }
.cc0 { display: grid; place-items: center; border-top: 1px solid var(--line); }
.cc0.hero { background: rgba(124,196,255,.06); border-left: 1px solid rgba(124,196,255,.4); border-right: 1px solid rgba(124,196,255,.4); }
.cc0.hero:last-child { border-bottom: 1px solid rgba(124,196,255,.4); border-radius: 0 0 14px 14px; }
.m { width: 18px; height: 18px; border-radius: 50%; display: inline-block; border: 2px solid; }
.m2 { background: var(--go); border-color: var(--go); box-shadow: 0 0 12px rgba(61,220,151,.6); }
.m1 { border-color: var(--hold); background: linear-gradient(90deg, var(--hold) 50%, transparent 50%); }
.m0 { border-color: #3a4a5c; }
.legend { display: flex; gap: 22px; margin-top: 14px; font-size: 14px; color: var(--mute); align-items: center; }
.legend span { display: flex; gap: 8px; align-items: center; }
.legend .m { width: 14px; height: 14px; }
</style>

<!--
跟現有做法比：邊界型 SaaS 看的是流量，Agent 用合法身分做越權的事，它看不出來，而且資料要經過廠商網路；單點工具每一段都有人做，但五、六家廠商的紀錄接不起來。WARDEN 的差別是：判斷「該不該做」，而且從開發、管線到正式環境只有一條證據鏈，全部在客戶自己的機房裡。
-->

---
clicks: 3
---

<div class="s">
  <div class="kick">ROLLOUT · 導入方案</div>
  <h2 class="t">一次部署 Core，再依階段啟用模組</h2>
  <div class="ro">
    <svg class="auto" viewBox="0 0 1136 120" width="1136" height="120">
      <defs><linearGradient id="ag1" x1="0" x2="1"><stop offset="0" stop-color="#3ddc97" /><stop offset="1" stop-color="#7cc4ff" /></linearGradient></defs>
      <path d="M0 108 H360 V70 H740 V24 H1136" fill="none" stroke="url(#ag1)" stroke-width="3" class="autoline" />
      <path d="M0 108 H360 V70 H740 V24 H1136 V120 H0Z" fill="url(#ag1)" opacity=".06" />
      <text x="1130" y="14" text-anchor="end" class="autol">Agent 自主程度 ↑</text>
    </svg>
    <div class="ph3">
      <div v-for="(p, i) in [
        { n: 'Core ＋ 開發治理', w: '第 0–3 個月', items: ['PoC：1 個部門 · 3 條工作流程', '閘道、沙箱、L1 ＋ L2 判斷、證據鏈', 'AI 使用可見性、DLP、機密掃描'], see: '誰在用哪些 AI、哪些動作被擋下' },
        { n: '＋ 供應鏈安全', w: '第 3–6 個月', items: ['Agent 身分（SPIFFE）與提交物簽章', 'Pipeline Gate：掃描、SBOM、簽章驗證', '政策即程式碼 · 接上 SIEM'], see: '每一行 Agent 寫的程式都查得到來源' },
        { n: '＋ 主動防禦', w: '第 6–12 個月', items: ['持續曝險監控（CTEM）', '修復 Agents：偵測 → 分診 → 修復', 'Runtime Hook ＋ L3 前沿模型（選配）'], see: '從發現到修復更快，人只看例外' },
      ]" :key="i" v-click="i + 1" class="ph card">
        <div class="pw mono">PHASE {{ i + 1 }} · {{ p.w }}</div>
        <h3>{{ p.n }}</h3>
        <ul><li v-for="x in p.items" :key="x">{{ x }}</li></ul>
        <div class="see"><span>你會看到</span>{{ p.see }}</div>
      </div>
    </div>
  </div>
</div>

<style>
.ro { margin-top: 16px; }
.auto { display: block; overflow: visible; }
.autoline { stroke-dasharray: 1600; stroke-dashoffset: 1600; animation: drawline 2.4s .3s var(--ease) forwards; }
@keyframes drawline { to { stroke-dashoffset: 0 } }
.autol { font: 700 13px "Noto Sans TC", sans-serif; fill: #8a9bb0; }
.ph3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; margin-top: 6px; }
.ph { padding: 20px 22px; display: flex; flex-direction: column; }
.pw { font-size: 13px; font-weight: 700; color: var(--sky); letter-spacing: .06em; }
.ph h3 { font-size: 28px; font-weight: 900; margin: 6px 0 8px; }
.ph ul { margin: 0; padding-left: 18px; font-size: 16px; line-height: 1.8; color: #c3cfdc; }
.see { margin-top: auto; padding-top: 14px; font-size: 15px; color: var(--go); font-weight: 700; }
.see span { display: block; font-size: 12.5px; color: var(--dim); font-weight: 600; margin-bottom: 2px; }
</style>

<!--
導入是同一套產品，依階段啟用模組，不是換一套系統。
第一階段就把閘道、沙箱和證據鏈上線，因為那是安全底線，不是進階功能。第二階段處理 Agent 寫的程式碼與管線，第三階段才讓修復 Agents 動手，因為前兩段就緒後，自動修復才有可信的管線和權限可以走。
審查粒度看任務與資料情境，不看 Agent 過去的表現，因為「先表現良好再出手」是可以被利用的。
-->

---

<div class="s">
  <div class="kick">ROADMAP · 實作里程碑</div>
  <h2 class="t">產品藍圖</h2>
  <div class="rm">
    <svg viewBox="0 0 1136 80" width="1136" height="80" class="rml">
      <path d="M108 40 H1028" stroke="#1c2a39" stroke-width="3" />
      <path d="M108 40 H1028" stroke="url(#ag1)" stroke-width="3" class="autoline" />
      <g v-for="i in 5" :key="i"><circle :cx="108 + (i - 1) * 230" cy="40" r="11" fill="#070b10" :stroke="i === 1 ? '#3ddc97' : '#7cc4ff'" stroke-width="3" /><circle v-if="i === 1" cx="108" cy="40" r="5" fill="#3ddc97" /></g>
    </svg>
    <div class="rmc">
      <div v-for="(m, i) in [
        ['最小可行 Core', ['工具閘道 ＋ L1 規則', '任務沙箱 ＋ 證據鏈', '跑通開場兩個情境']],
        ['分層決策', ['L2 guard ＋ L3 介接', '延遲與誤判率實測']],
        ['供應鏈模組', ['AI Gateway · DLP', 'Pipeline Gate · 簽章', 'Agent 身分（SPIRE）']],
        ['主動防禦 ＋ HA', ['修復 Agents 調度', 'Runtime Hook', 'K8s 高可用 · 災難復原']],
        ['部署驗證', ['全地端離線部署', '客戶雲端帳號部署']],
      ]" :key="i" class="rmi card" v-motion :initial="{ opacity: 0, y: 20 }" :enter="{ opacity: 1, y: 0, transition: { delay: 300 + i * 220 } }">
        <Ico :name="['rocket', 'rules', 'scan', 'users', 'cloud'][i]" :size="30" :color="i === 0 ? '#3ddc97' : '#7cc4ff'" />
        <div class="rstage mono">{{ 'STAGE ' + (i + 1) }}</div>
        <h4>{{ m[0] }}</h4>
        <div v-for="x in m[1]" :key="x">{{ x }}</div>
      </div>
    </div>
  </div>
</div>

<style>
.rm { margin-top: 44px; }
.rml { display: block; overflow: visible; }
.rmc { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 14px; margin-top: 18px; }
.rmi { padding: 22px 20px; min-height: 280px; }
.rmi:first-child { border-color: rgba(61,220,151,.5); box-shadow: 0 0 50px -20px #3ddc97; }
.rstage { font-size: 12px; font-weight: 800; letter-spacing: .14em; color: var(--dim); margin: 14px 0 4px; }
.rmi:first-child .rstage { color: var(--go); }
.rmi h4 { font-size: 23px; font-weight: 900; margin: 0 0 12px; }
.rmi div:not(.rstage) { font-size: 16.5px; color: #c3cfdc; line-height: 1.75; }
</style>

<!--
實作里程碑依序推進：先做出能跑通兩個情境的最小 Core，再補上 L2、L3 並實測延遲與誤判率，接著是供應鏈模組、主動防禦與高可用，最後在全地端與雲端帳號各完成一次完整部署驗證。
-->

---
transition: rise | rise-back
---

<div class="s">
  <div class="kick">GET STARTED · 合作方式</div>
  <h2 class="t">從一個 PoC 開始</h2>
  <div class="selfhost"><span class="chip go">全部自架</span><span class="chip go">零 SaaS 依賴</span><span class="chip go">可完全離線</span><span class="chip sky">全地端 · 混合 · 你的雲端帳號</span></div>
  <div class="price">
    <div class="pc2 card hero" v-motion :initial="{ opacity: 0, y: 30 }" :enter="{ opacity: 1, y: 0, transition: { delay: 100 } }">
      <span class="chip go">建議起點</span>
      <h3>PoC 概念驗證</h3>
      <div class="big">6 週</div>
      <ul><li>1 個部門 · 3 條工作流程</li><li>我們派工程師協助導入</li><li>交付：攔截報告 ＋ 效益評估</li></ul>
    </div>
    <div class="pc2 card" v-motion :initial="{ opacity: 0, y: 30 }" :enter="{ opacity: 1, y: 0, transition: { delay: 250 } }">
      <h3>標準版</h3>
      <div class="big2">L1 ＋ L2</div>
      <ul><li>K8s 或單機部署</li><li>地端 guard model，不需大型 GPU 叢集</li><li>高風險動作一律送人工核准</li></ul>
    </div>
    <div class="pc2 card" v-motion :initial="{ opacity: 0, y: 30 }" :enter="{ opacity: 1, y: 0, transition: { delay: 400 } }">
      <h3>完整版</h3>
      <div class="big2">含 L3 · 高可用</div>
      <ul><li>地端前沿開源模型，可替換</li><li>K8s 高可用 · 災難復原</li><li>適合金融、國防、關鍵基礎設施</li></ul>
    </div>
  </div>
  <div class="cta" v-motion :initial="{ opacity: 0 }" :enter="{ opacity: 1, transition: { delay: 800 } }">給我們 <b>6 週</b>、<b>1 個部門</b>，我們證明 Agent 可以既好用又安全。</div>
</div>

<style>
.selfhost { display: flex; gap: 10px; margin-top: 16px; flex-wrap: wrap; }
.price { display: grid; grid-template-columns: 1.15fr 1fr 1fr; gap: 22px; margin-top: 22px; }
.pc2 { padding: 26px 28px; }
.pc2.hero { border-color: rgba(61,220,151,.5); background: linear-gradient(180deg, rgba(61,220,151,.1), rgba(61,220,151,.02)); box-shadow: 0 0 60px -24px #3ddc97; }
.pc2 h3 { font-size: 26px; font-weight: 900; margin: 12px 0 6px; }
.big { font-size: 64px; font-weight: 800; color: var(--go); line-height: 1.1; }
.big2 { font-size: 30px; font-weight: 800; color: var(--ink); margin: 14px 0 12px; }
.pc2 ul { padding-left: 18px; margin: 10px 0 0; font-size: 17px; line-height: 1.85; color: #c3cfdc; }
.cta { margin-top: 34px; text-align: center; font-size: 26px; font-weight: 700; }
.cta b { color: var(--go); }
</style>

<!--
最後，合作方式。全部自架、不依賴任何 SaaS，可以全地端、混合，或部署在客戶自己的雲端帳號。
建議從 6 週 PoC 開始：一個部門、三條工作流程，我們派工程師協助，交付攔截報告和效益評估。之後選標準版（L1＋L2，不需要大型 GPU 叢集），或含 L3 與高可用的完整版。
給我們 6 週、1 個部門，我們證明 Agent 可以既好用又安全。
-->

---
transition: iris | iris-back
---

<div class="s end">
  <div class="end-radar"><RadarScope :size="900" :tags="false" :period="7" /></div>
  <div class="end-txt">
    <Mark :size="64" />
    <h1 v-motion :initial="{ opacity: 0, scale: .9 }" :enter="{ opacity: 1, scale: 1, transition: { delay: 200, duration: 900 } }">謝謝</h1>
    <p v-motion :initial="{ opacity: 0 }" :enter="{ opacity: 1, transition: { delay: 700 } }">歡迎提問</p>
    <div class="mono end-m">WARDEN · 讓企業敢把真正的工作交給 AI Agent</div>
  </div>
</div>

<style>
.end { align-items: center; justify-content: center; }
.end-radar { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); opacity: .45; }
.end-txt { position: relative; z-index: 2; text-align: center; }
.end-txt h1 { font-size: 120px; font-weight: 900; margin: 18px 0 0; line-height: 1.1; text-shadow: 0 0 60px rgba(124,196,255,.4); }
.end-txt p { font-size: 30px; color: var(--mute); margin-top: 8px; }
.end-m { margin-top: 36px; font-size: 15px; color: var(--dim); letter-spacing: .08em; }
</style>