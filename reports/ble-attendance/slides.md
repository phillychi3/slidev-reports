---
theme: default
layout: center
title: 基於 RSSI 與 BLE 的鄰近感知點名系統
info: |
  ## Proximity-Based Efficient Attendance Management System Using RSSI and BLE
  S. Chavhan et al., IEEE AESPC 2025 · 論文報告
colorSchema: dark
transition: fade-out
drawings:
  persist: false
mdc: true
clicks: 0
duration: 10min
routerMode: hash
glow: bottom
glowSeed: 233
fonts:
  sans: DM Sans,Noto Sans TC
  mono: JetBrains Mono
  weights: '300,400,500,700'
---

<div flex flex-col items-center text-center gap-3>
  <div text-white:35 text-sm tracking-wide>IEEE AESPC 2025 · 論文報告</div>
  <div text-white text-6xl leading-tight>用老師的手機點名</div>
  <div text-white:80 text-2xl>基於 RSSI 與 BLE 的鄰近感知點名系統</div>
  <div mt-10 text-white:40 text-xs leading-relaxed>
    Proximity-Based Efficient Attendance Management System Using RSSI and BLE<br>
    S. Chavhan et al. · DOI 10.1109/AESPC67542.2025.11326858
  </div>
  <div mt-4 text-white:60 text-sm>戚雲飛 · 2026.12</div>
</div>

<!--
（約 15 秒）
大家好，今天要報告的論文是 2025 年 IEEE AESPC 的一篇點名系統。
一句話講完它在做什麼：不用在教室裝任何設備，直接拿老師的手機當藍牙 Beacon，學生手機收到的訊號夠強，就算你在教室裡。
-->

---
class: flex justify-center items-center px-20
clicks: 2
glow: full
glowSeed: 41
---

<div
  absolute text-5xl
  :class="$clicks < 1 ? 'text-white' : 'translate-y--32 scale-50 text-white/30'"
  transition duration-500 ease-in-out
>
  點名
</div>

<div grid="~ cols-2" gap-16 mt-12>
  <div v-click="1" flex flex-col items-center text-center gap-3>
    <div text-5xl text-sky-300><Ico name="user" /></div>
    <div text-4xl>你是誰？</div>
    <div text-white:50>按下點名的人，是不是學生本人</div>
  </div>
  <div v-click="2" flex flex-col items-center text-center gap-3>
    <div text-5xl text-amber-300><Ico name="pin" /></div>
    <div text-4xl>你在不在教室？</div>
    <div text-white:50>按下點名的那一刻，人是不是真的在教室裡</div>
  </div>
</div>

<!--
（約 15 秒）
先講動機。[click] 點名這件事其實要確認兩件事：第一，按下去的人是不是本人；[click] 第二，他那時候是不是真的在教室。
-->

---
glow: right
glowSeed: 77
---

# 現有的做法

<div text-lg text-white:55>作者整理的既有點名方式，以及論文指出的問題</div>

<div grid="~ cols-2" gap-x-14 gap-y-7 mt-10>
  <div border="l white/12" pl-5>
    <div text-xl>人工點名</div>
    <div text-white:50>耗時、容易代簽</div>
  </div>
  <div border="l white/12" pl-5>
    <div text-xl>GPS／Geofencing</div>
    <div text-white:50>室內不準，分不出教室和走廊</div>
  </div>
  <div border="l white/12" pl-5>
    <div text-xl>RFID</div>
    <div text-white:50>要裝讀卡機，卡片可以借人</div>
  </div>
  <div border="l white/12" pl-5>
    <div text-xl>生物辨識設備、CCTV</div>
    <div text-white:50>硬體成本、運算量、隱私</div>
  </div>
  <div border="l white/12" pl-5>
    <div text-xl>QR Code</div>
    <div text-white:50>截圖傳出去，教室外也能掃</div>
  </div>
  <div border="l white/12" pl-5>
    <div text-xl>傳統 BLE Beacon</div>
    <div text-white:50>每間教室裝 Beacon，還是要買設備、維護</div>
  </div>
</div>

<!--
（約 35 秒）
下面這張表是作者整理的既有做法。
RFID 要裝讀卡機，卡片還可以借給別人；QR Code 最常見的問題就是截圖丟到群組，人在宿舍也能掃；GPS 在室內不準，分不出你是在教室還是在走廊。
指紋機、攝影機這類方案成本高，也有隱私問題。就連以前的 BLE 方案，也大多要在每間教室裝專用的 Beacon。

所以作者想要的是：不加任何硬體，又能同時處理「你是誰」跟「你在哪」。
-->

---
clicks: 3
glow: left
glowSeed: 512
---

# 系統流程

<div text-lg text-white:55>依論文 Fig. 1–3 重畫</div>

<div w="78%" mx-auto>
  <BleFlow :step="$clicks" />
</div>

<div relative h-14 mt-1>
  <div
    v-for="(s, i) in [
      { c: 'text-amber-300', t: '① 老師開點名', d: '選日期、學期、科目，產生 Session ID；開始 BLE 廣播並啟動 GATT Server' },
      { c: 'text-sky-300', t: '② 學生端兩道檢查', d: '先過指紋，再掃描老師的 UUID；RSSI ≥ −90 dBm 才繼續' },
      { c: 'text-amber-300', t: '③ GATT Write 送出', d: 'JSON 寫到老師手機暫存，成功後學生停止掃描' },
      { c: 'text-violet-300', t: '④ 下課上傳 Firestore', d: '老師可查詢、修改；學生只能看自己的紀錄' },
    ]"
    :key="i"
    absolute inset-0 flex flex-col items-center text-center
    transition duration-500 ease-in-out
    :class="$clicks === i ? 'opacity-100' : 'opacity-0 blur-sm'"
  >
    <div :class="s.c" text-lg>{{ s.t }}</div>
    <div text-white:55 text-sm>{{ s.d }}</div>
  </div>
</div>

<!--
（約 70 秒）
這是我依論文 Fig. 1 到 Fig. 3 重畫的流程。系統是一個 Android App，用 Kotlin 寫，老師和學生登入後看到不同功能。

老師開點名時，先選日期、學期、科目，產生這堂課的 Session ID，然後手機開始廣播一個預先定義好的 UUID，同時開一個 GATT Server 等學生寫資料。

[click] 學生按點名，第一步是手機的指紋驗證，沒過就停在這裡。過了才開始掃描，找到老師的 UUID 之後看 RSSI，要大於等於 −90 dBm 才算在教室裡。

[click] 通過的話，學生手機用 GATT Write 把自己的資料用 JSON 寫到老師手機，老師先存在本機。

[click] 下課後老師一次上傳到 Firebase Firestore。之後老師可以查詢、修改，學生只能看自己的。

這裡注意一點：判斷 RSSI 的是學生自己的手機，這在最後評析的時候會再提到。
-->

---
clicks: 1
glow: top
glowSeed: 9
---

# 實驗一：哪種訊號最「怕牆」？

<div text-lg text-white:55>BLE、Wi-Fi、Classic Bluetooth，各量有／無障礙（門 4 cm、混凝土牆 42 cm），每個距離量 5 次取平均</div>

<div grid="~ cols-3" gap-4 mt-6>
  <div flex flex-col gap-2>
    <img src="./fig/fig11-ble.png" rounded-lg bg-white p-1 h-44 object-contain />
    <div text-sm text-center :class="$clicks >= 1 ? 'text-green-300' : 'text-white/60'" transition duration-500>BLE · Fig. 11</div>
  </div>
  <div flex flex-col gap-2 transition duration-500 :class="$clicks >= 1 ? 'opacity-30 grayscale' : ''">
    <img src="./fig/fig12-wifi.png" rounded-lg bg-white p-1 h-44 object-contain />
    <div text-sm text-center text-white:60>Wi-Fi · Fig. 12</div>
  </div>
  <div flex flex-col gap-2 transition duration-500 :class="$clicks >= 1 ? 'opacity-30 grayscale' : ''">
    <img src="./fig/fig13-classic.png" rounded-lg bg-white p-1 h-44 object-contain />
    <div text-sm text-center text-white:60>Classic Bluetooth · Fig. 13</div>
  </div>
</div>

<div flex items-center gap-10 mt-7>
  <div v-click="1" shrink-0>
    <div text-5xl font-mono text-green-300>≈ 14 dB</div>
    <div text-sm text-white:50 mt-1>BLE 在 1 m 時有／無障礙的差距</div>
  </div>
  <div text-sm text-white:55 leading-relaxed>
    縱軸是 <span text-white>−dBm 的絕對值</span>，線越高代表訊號越<span text-white>弱</span>。BLE 兩條線明顯分開，另外兩種幾乎重疊。
    <div text-white:35 text-xs mt-1>原文寫「14 dBm」，兩個讀數相減嚴格來說單位是 dB。</div>
  </div>
</div>

<!--
（約 60 秒）
第一個實驗想回答：哪一種無線訊號被牆擋住之後，差異最明顯？因為作者就是要拿「牆會讓訊號變弱」這件事來分室內室外。

他們比了 BLE、Wi-Fi、傳統藍牙，各自量沒有障礙物、跟隔著門或牆的情況，每個距離量 5 次取平均。

看圖的時候要注意，縱軸是 −dBm 拿掉負號，所以線越往上其實是訊號越弱。
[click] BLE 這張，藍線跟橘線分得很開，1 公尺的地方差了大約 14 dB，大概是 25 倍的功率差。
Wi-Fi 跟傳統藍牙的兩條線幾乎黏在一起，有沒有牆差不多。

所以作者選了 BLE。不過我要補一句：這是在他們的裝置和設定下的結果，論文沒有交代發射功率和裝置型號，所以不能直接說 BLE 天生比 Wi-Fi 難穿牆。
-->

---
glow: bottom-right
glowSeed: 1024
---

# 實驗二：老師的手機該放哪？

<div text-lg text-white:55>10 × 8 m 教室 · 6 台裝置在內、2 台在門外 · 門保持關閉 · 每台量 5 次取平均</div>

<div grid="~ cols-2" gap-6 mt-7>
  <div flex flex-col gap-2>
    <img src="./fig/layout-blackboard.png" rounded-lg bg-white p-1 h-56 object-contain />
    <div text-center><span text-amber-300>Case 1</span><span text-white:60 ml-2>教師靠近黑板</span></div>
  </div>
  <div flex flex-col gap-2>
    <img src="./fig/layout-center.png" rounded-lg bg-white p-1 h-56 object-contain />
    <div text-center><span text-amber-300>Case 2</span><span text-white:60 ml-2>教師在教室中央</span></div>
  </div>
</div>

<div text-xs text-white:35 mt-5 text-center>註：原文 Fig. 6、7 的圖說疑似互換，這裡依圖中黃色發射端位置與 Fig. 14、15 的距離數據標示。</div>

<!--
（約 40 秒）
第二個實驗是在一間 10 乘 8 公尺的教室。大的黃色圓點是老師的手機，6 台學生裝置在教室裡，黑色和綠色 2 台放在門外，模擬想在外面代簽的人。

他們比較兩種擺法：老師手機放在黑板旁邊，跟放在教室正中央。每台裝置量 5 次取平均。

順帶一提，原文 Fig. 6 跟 Fig. 7 的圖說好像寫反了，我這裡是依照圖中黃點的位置和後面表格的距離重新標的。
-->

---
clicks: 3
glow: full
glowSeed: 2049
---

# 擺放位置決定能不能分得開

<div text-sm text-white:50 mt-1 flex items-center gap-6>
  <span><span text-green-300>━</span> RSSI ≥ −90 dBm，判為室內</span>
  <span><span text-rose-300>┅</span> RSSI &lt; −90 dBm，判為室外</span>
  <span><span text-orange-400>○</span> 判錯的裝置</span>
</div>

<div grid="~ cols-2" gap-6 mt-5>
  <div flex flex-col gap-3>
    <div class="[&>svg]:!h-56"><RoomRssi :case="1" :show-errors="$clicks >= 1" /></div>
    <div text-center text-sm><span text-amber-300>Case 1</span><span text-white:60 ml-2>教師靠近黑板 · Fig. 14</span></div>
    <div v-click="1" text-center>
      <div>室外的黑 <span font-mono>−87</span> 比室內的棕 <span font-mono>−91</span> 還強</div>
      <div text-rose-300>室內外重疊，8 台錯 2 台</div>
    </div>
  </div>
  <div flex flex-col gap-3 transition duration-500 ease-in-out :class="$clicks < 2 ? 'opacity-0 blur-sm' : ''">
    <div class="[&>svg]:!h-56"><RoomRssi :case="2" /></div>
    <div text-center text-sm><span text-amber-300>Case 2</span><span text-white:60 ml-2>教師在教室中央 · Fig. 15</span></div>
    <div v-click="3" text-center>
      <div>室內最弱 <span font-mono>−80</span>，室外最強 <span font-mono>−93</span></div>
      <div text-green-300>中間隔 13 dB，8 台全對</div>
    </div>
  </div>
</div>

<!--
（約 75 秒）
這張是整篇最重要的結果。底圖就是論文的教室配置圖，位置沒有動。我從老師的手機拉一條直線到每台學生裝置，線的長短就是實際距離，旁邊標的是量到的 RSSI。
綠色實線代表 −90 以上、會被判成在教室裡；紅色虛線代表低於 −90、會被判成在外面。

先看老師放黑板旁邊。下面兩台在門外，黑色離老師只有 4 公尺；教室最右邊的棕色在裡面，但離老師 9 公尺。

[click] 結果黑色量到 −87，比 −90 強，被當成在教室裡；棕色只有 −91，反而被拒絕。
重點是：室外最強的訊號比室內最弱的還強，所以不管門檻設在哪，這兩台至少會錯一台。

[click] 把老師手機搬到中央，跟每台室內裝置的距離都變短，最遠的室內只剩 4.8 公尺；門外兩台反而變遠，大約 7 公尺。

[click] 室內最弱變成 −80，室外最強是 −93，中間空出 13 dB，−90 剛好落在裡面，八台全部分對。
所以作者的結論是：門檻本身不是重點，老師手機放哪裡才是關鍵。
-->


---
glow: right
glowSeed: 314
---

# 論文式 (3)：門檻估算模型

<div text-lg text-white:55>用路徑損耗加上牆的衰減去估門檻</div>

<div text-3xl mt-8>

$$
T = R_0 - 10n\log_{10}(d_{\max}) - kt
$$

</div>

<div grid="~ cols-4" gap-4 mt-8>
<div border="l white/12" pl-4>

<div text-xl>

$R_0$

</div>

<div text-sm text-white:55>1 m 處的 RSSI（例：−50 dBm）</div>
</div>
<div border="l white/12" pl-4>

<div text-xl>

$n$

</div>

<div text-sm text-white:55>路徑損耗指數，約 2–4</div>
</div>
<div border="l white/12" pl-4>

<div text-xl>

$d_{\max}$

</div>

<div text-sm text-white:55>與老師的最遠距離 (m)</div>
</div>
<div border="l white/12" pl-4>

<div text-xl>

$t$、$k$

</div>

<div text-sm text-white:55>牆厚 (m)、每公尺牆的衰減（磚牆 40–60 dB/m）</div>
</div>
</div>

<div mt-10 text-white:50>作者<span text-white>沒有</span>公布這間教室的參數擬合結果；−90 是從量測結果選的，不是由這條式子算出來的。</div>

<!--
（約 15 秒）
右邊是論文提的式 (3)，用路徑損耗加上牆的衰減去估門檻。但作者沒有公布這間教室實際的參數，所以這條式子比較像是解釋方向，−90 本身還是從實驗數據挑的。
-->


---
glow: left
glowSeed: 333
---

# 評析：證明了什麼、還沒證明什麼

<div grid="~ cols-2 gap-6" class="mt-3">
<div class="stat" style="--c: var(--zt-allow)">

<div class="font-bold mb-2">論文有拿出證據的</div>

- 手機當 Beacon 的 Android 原型可以運作
- 在他們的設定下，BLE 受障礙影響比 Wi-Fi、傳統藍牙明顯
- 老師手機的位置會改變室內外 RSSI 能不能分開

</div>
<div class="stat" style="--c: var(--zt-deny)">

<div class="font-bold mb-2">還沒驗證的</div>

- **泛化**：不同教室、建材、手機型號、開門、人群遮蔽
- **效能**：整班點名時間、GATT 同時連線數、耗電
- **資安**：RSSI 在**學生手機**上判斷，App 被改就能直接送出；沒有防重放、中繼的測試
- **身分綁定**：手機指紋 ≠ 學籍帳號，借手機＋登錄自己的指紋就能繞過

</div>
</div>

<div class="note-box mt-4">論文用了「proxy-proof」這個詞，但沒有威脅模型和對抗測試。比較準確的說法是：<b>在受控的教室配置下，能擋住一部分教室外的代簽</b>。</div>

<!--
（約 60 秒）
最後講我的評析。

左邊是論文確實有證據支持的：原型做出來了；在他們的設定下 BLE 對牆比較敏感；還有老師手機放哪裡很重要，這是我覺得這篇最有價值的發現。

右邊是還沒驗證的。第一是泛化，只有一間教室、門一直關著，現實中門會開、人會走動。
第二是效能，標題寫 Efficient，但沒有量全班點名要多久、GATT 能同時接幾個人、耗電多少。
第三是資安。RSSI 是學生手機自己量、自己判斷的，老師那邊只是收到一筆 JSON。如果有人改 App 跳過檢查，老師端沒辦法分辨。也沒有討論重放或中繼攻擊。
另外，手機的指紋只證明「拿手機的人有登錄在這台手機上」，不等於是學籍上那個人。

所以論文說 proxy-proof 有點太強了，比較準確的說法是在受控的教室配置下能擋住一部分室外代簽。
-->


---
layout: center
glow: bottom
glowSeed: 233
---

<div flex flex-col items-center text-center gap-3>
  <div text-6xl text-white>謝謝聆聽</div>
  <div text-white:50 text-xl>Q &amp; A</div>
  <div mt-10 text-xs text-white:35 leading-relaxed>
    S. Chavhan et al., “Proximity-Based Efficient Attendance Management System Using RSSI and BLE,”<br>
    2025 5th IEEE AESPC. DOI: 10.1109/AESPC67542.2025.11326858
  </div>
</div>

<!--
（約 10 秒）
以上是我的報告，謝謝大家，有問題歡迎提出。
-->
