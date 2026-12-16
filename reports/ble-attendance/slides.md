---
theme: seriph
background: https://cover.sli.dev
title: 基於 RSSI 與 BLE 的鄰近感知點名系統
info: |
  ## Proximity-Based Efficient Attendance Management System Using RSSI and BLE
  S. Chavhan et al., IEEE AESPC 2025 · 論文報告
class: text-center
colorSchema: dark
drawings:
  persist: false
transition: slide-left
mdc: true
duration: 10min
fonts:
  sans: Noto Sans TC
  serif: Noto Serif TC
  mono: JetBrains Mono
---

# 用老師的手機點名

## 基於 RSSI 與 BLE 的鄰近感知點名系統

<div class="pt-6 opacity-80 text-sm leading-relaxed">
Proximity-Based Efficient Attendance Management System Using RSSI and BLE<br>
S. Chavhan et al. · IEEE AESPC 2025 · DOI 10.1109/AESPC67542.2025.11326858
</div>

<div class="pt-8 text-sm opacity-70">論文報告 · 戚雲飛 · 2026.12</div>

<!--
（約 15 秒）
大家好，今天要報告的論文是 2025 年 IEEE AESPC 的一篇點名系統。
一句話講完它在做什麼：不用在教室裝任何設備，直接拿老師的手機當藍牙 Beacon，學生手機收到的訊號夠強，就算你在教室裡。
-->

---
class: compact
---

# 作者指出

<div grid="~ cols-2 gap-5" class="mt-3">
<div class="stat" style="--c: var(--zt-student)">
  <div class="text-lg font-bold">① 你是誰？</div>
  <div class="lbl">按下點名的人，是不是學生本人</div>
</div>
<div class="stat" style="--c: var(--zt-teacher)">
  <div class="text-lg font-bold">② 你在不在教室？</div>
  <div class="lbl">按下點名的那一刻，人是不是真的在教室裡</div>
</div>
</div>

<div class="dense mt-5">

| 方法 | 作法 | 論文指出的問題 |
| --- | --- | --- |
| 人工點名 | 逐一唱名、紙本簽到 | 耗時、容易代簽 |
| RFID | 刷卡或感應標籤 | 要裝讀卡機，卡片可以借人 |
| QR Code | 掃課堂 QR Code | 截圖傳出去，教室外也能掃 |
| GPS／Geofencing | 判斷地理範圍 | 室內不準，分不出教室和走廊 |
| 生物辨識設備、CCTV | 指紋機、人臉辨識 | 硬體成本、運算量、隱私 |
| 傳統 BLE Beacon | 每間教室裝 Beacon | 還是要買設備、維護 |

</div>

<!--
（約 50 秒）
先講動機。點名這件事其實要確認兩件事：第一，按下去的人是不是本人；第二，他那時候是不是真的在教室。

下面這張表是作者整理的既有做法。
RFID 要裝讀卡機，卡片還可以借給別人；QR Code 最常見的問題就是截圖丟到群組，人在宿舍也能掃；GPS 在室內不準，分不出你是在教室還是在走廊。
指紋機、攝影機這類方案成本高，也有隱私問題。就連以前的 BLE 方案，也大多要在每間教室裝專用的 Beacon。

所以作者想要的是：不加任何硬體，又能同時處理「你是誰」跟「你在哪」。
-->

---
class: compact
---

# SAMS 的做法：把老師的手機變成 Beacon

<div grid="~ cols-3 gap-4" class="mt-4">
<div class="stat" style="--c: var(--zt-teacher)">
  <div class="font-bold">不加硬體</div>
  <div class="lbl mt-1">教師手機負責 BLE 廣播＋GATT Server，學生手機負責掃描</div>
</div>
<div class="stat" style="--c: var(--zt-student)">
  <div class="font-bold">兩層檢查</div>
  <div class="lbl mt-1">指紋驗證管「你是誰」<br>RSSI 門檻管「你在哪」</div>
</div>
<div class="stat" style="--c: var(--zt-allow)">
  <div class="font-bold">用實驗定門檻</div>
  <div class="lbl mt-1">在真實教室量測室內外訊號，最後選 −90 dBm</div>
</div>
</div>

<div class="dense mt-6">

| 前人研究 | 誰廣播 → 誰掃描 | 和 SAMS 的差別 |
| --- | --- | --- |
| Puckdeevongs et al. \[13\], 2020 | 固定 Raspberry Pi 接收器＋ANN/RBF | 仍需固定設備 |
| Beacondroid \[14\], 2020 | 學生手機 → 老師手機 | 角色相反；沒有生物驗證 |
| Smarttendance \[15\], 2025 | 學生手機 → 老師手機 | 角色相反；iOS 背景限制、封包碰撞 |
| **SAMS（本篇）** | **老師手機 → 學生手機** | 加指紋驗證，並實驗老師手機的擺放位置 |

</div>

<!--
（約 45 秒）
SAMS 的想法可以分成三點。
第一，不加硬體，老師的手機就是 Beacon。
第二，兩層檢查：指紋負責「你是誰」，訊號強度 RSSI 負責「你在哪」。
第三，門檻不是拍腦袋決定的，是在真的教室裡量出來的。

這篇不是第一個用手機點名的研究。下面這幾篇裡，Beacondroid 和 Smarttendance 是學生手機廣播、老師掃描，SAMS 把方向反過來，變成老師廣播、學生掃描。
所以它的新意主要在角色配置、整合指紋，還有用實驗去調老師手機放哪裡。它沒有提出新的協定或新的定位演算法。
-->

---
class: compact
---

# 背景知識：BLE、GATT 與 RSSI

<div grid="~ cols-2 gap-8" class="mt-3">
<div>

### BLE 的兩種動作

- **廣播（Advertising）**：不用連線，一對多<br><span class="opacity-60 text-sm">學生靠這個「發現」老師、量到 RSSI</span>
- **GATT 連線寫入**：一對一傳資料<br><span class="opacity-60 text-sm">學生通過檢查後，用 Write Request 送出 JSON</span>

### RSSI：收到的訊號有多強

- 單位 dBm，通常是**負數**，越接近 0 越強
- −47 &gt; −77 &gt; −90 &gt; −98

</div>
<div>

### dB 是對數

$$
P_{\mathrm{dBm}} = 10\log_{10}\!\left(\frac{P}{1\,\mathrm{mW}}\right)
$$

<div grid="~ cols-2 gap-3" class="mt-4">
<div class="stat"><div class="num">10 dB</div><div class="lbl">功率差 10 倍<br>（−80 vs −90 dBm）</div></div>
<div class="stat"><div class="num">14 dB</div><div class="lbl">功率差約 25 倍<br>（10<sup>1.4</sup> ≈ 25）</div></div>
</div>

<div class="note-box mt-4">理想情況下訊號強度與距離平方成反比（論文式 1）；但牆、門、人體、反射都會讓 RSSI 偏離這條線，<b>同樣的 RSSI 不一定代表同樣的距離</b>。</div>

</div>
</div>

<!--
（約 50 秒）
後面會一直出現 RSSI 跟 dB，先花一點時間講清楚。

BLE 有兩種動作：廣播不需要連線，可以一對多，學生手機就是靠廣播找到老師、順便量到訊號強度。真正送資料用的是 GATT，學生手機會寫一筆 JSON 到老師手機上。

RSSI 的單位是 dBm，通常是負的，越接近 0 越強。所以 −80 比 −90 強。
dB 是對數單位，差 10 dB 就是功率差 10 倍，等一下會看到的 14 dB 大概是 25 倍。

最後提醒一點：RSSI 會被牆、門、人擋到，也會反射。所以它沒辦法精準換算成距離，這篇只拿它做「室內還是室外」的二分法。
-->

---
clicks: 3
class: compact
---

# 系統流程

<div grid="~ cols-[3fr_2fr] gap-6" class="mt-2 items-center">
<div>
  <BleFlow :step="$clicks" />
</div>
<div class="text-[0.95rem] leading-relaxed">

<div :class="$clicks === 0 ? '' : 'opacity-40'">

**① 老師開點名**<br><span class="opacity-70 text-sm">選日期、學期、科目，產生 Session ID；開始 BLE 廣播並啟動 GATT Server</span>

</div>
<div v-click="1" :class="$clicks === 1 ? '' : 'opacity-40'">

**② 學生端兩道檢查**<br><span class="opacity-70 text-sm">先過指紋，再掃描老師的 UUID；RSSI ≥ −90 dBm 才繼續</span>

</div>
<div v-click="2" :class="$clicks === 2 ? '' : 'opacity-40'">

**③ GATT Write 送出**<br><span class="opacity-70 text-sm">JSON 寫到老師手機暫存，成功後學生停止掃描</span>

</div>
<div v-click="3">

**④ 下課上傳 Firestore**<br><span class="opacity-70 text-sm">老師可查詢、修改；學生只能看自己的紀錄</span>

</div>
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
class: compact
---

# 實驗一：哪種訊號最「怕牆」？

<div class="text-sm opacity-80 mt-1">比較 BLE、Wi-Fi、Classic Bluetooth；有／無障礙（門 4 cm、混凝土牆 42 cm）；每個距離量 5 次取平均（論文式 2）</div>

<div grid="~ cols-3 gap-3" class="mt-3">
<div><div class="paper-fig"><img src="./fig/fig11-ble.png" /></div><div class="fig-cap">Fig. 11 BLE</div></div>
<div><div class="paper-fig"><img src="./fig/fig12-wifi.png" /></div><div class="fig-cap">Fig. 12 Wi-Fi</div></div>
<div><div class="paper-fig"><img src="./fig/fig13-classic.png" /></div><div class="fig-cap">Fig. 13 Classic Bluetooth</div></div>
</div>

<div grid="~ cols-[1fr_2fr] gap-4" class="mt-3 items-center">
<div class="stat" style="--c: var(--zt-allow)"><div class="num">≈ 14 dB</div><div class="lbl">BLE 在 1 m 時有／無障礙的差距</div></div>
<div class="note-box">縱軸是 <b>−dBm 的絕對值</b>，線越高代表訊號越<b>弱</b>。BLE 兩條線明顯分開，另外兩種幾乎重疊。<br>（原文寫「14 dBm」，兩個讀數相減嚴格來說單位是 dB。）</div>
</div>

<!--
（約 60 秒）
第一個實驗想回答：哪一種無線訊號被牆擋住之後，差異最明顯？因為作者就是要拿「牆會讓訊號變弱」這件事來分室內室外。

他們比了 BLE、Wi-Fi、傳統藍牙，各自量沒有障礙物、跟隔著門或牆的情況，每個距離量 5 次取平均。

看圖的時候要注意，縱軸是 −dBm 拿掉負號，所以線越往上其實是訊號越弱。
BLE 這張，藍線跟橘線分得很開，1 公尺的地方差了大約 14 dB，大概是 25 倍的功率差。
Wi-Fi 跟傳統藍牙的兩條線幾乎黏在一起，有沒有牆差不多。

所以作者選了 BLE。不過我要補一句：這是在他們的裝置和設定下的結果，論文沒有交代發射功率和裝置型號，所以不能直接說 BLE 天生比 Wi-Fi 難穿牆。
-->

---
class: compact
---

# 實驗二：老師的手機該放哪？

<div grid="~ cols-2 gap-5" class="mt-3">
<div><div class="paper-fig"><img src="./fig/layout-blackboard.png" /></div><div class="fig-cap">Case 1　教師靠近黑板</div></div>
<div><div class="paper-fig"><img src="./fig/layout-center.png" /></div><div class="fig-cap">Case 2　教師在教室中央</div></div>
</div>

<div grid="~ cols-4 gap-3" class="mt-4 text-center">
<div class="stat"><div class="font-bold">10 × 8 m</div><div class="lbl">教室大小</div></div>
<div class="stat"><div class="font-bold">6 內 ＋ 2 外</div><div class="lbl">學生裝置（黑、綠在室外）</div></div>
<div class="stat"><div class="font-bold">門 4 cm · 牆 42 cm</div><div class="lbl">門保持關閉</div></div>
<div class="stat"><div class="font-bold">5 次平均</div><div class="lbl">固定方向、減少走動</div></div>
</div>

<div class="fig-cap mt-2">註：原文 Fig. 6、7 的圖說疑似互換，這裡依圖中黃色發射端位置與 Fig. 14、15 的距離數據標示。</div>

<!--
（約 40 秒）
第二個實驗是在一間 10 乘 8 公尺的教室。大的黃色圓點是老師的手機，6 台學生裝置在教室裡，黑色和綠色 2 台放在門外，模擬想在外面代簽的人。

他們比較兩種擺法：老師手機放在黑板旁邊，跟放在教室正中央。每台裝置量 5 次取平均。

順帶一提，原文 Fig. 6 跟 Fig. 7 的圖說好像寫反了，我這裡是依照圖中黃點的位置和後面表格的距離重新標的。
-->

---
clicks: 3
class: compact
---

# 實驗二結果：擺放位置決定能不能分得開

<div grid="~ cols-2 gap-5" class="mt-2">
<div>
  <RoomRssi :case="1" :show-errors="$clicks >= 1" />
  <div class="fig-cap">Case 1　教師靠近黑板（Fig. 14）</div>
</div>
<div class="zt-fade" :class="{ 'zt-hidden': $clicks < 2 }">
  <RoomRssi :case="2" />
  <div class="fig-cap">Case 2　教師在教室中央（Fig. 15）</div>
</div>
</div>

<div grid="~ cols-[1.1fr_1fr_1fr] gap-4" class="mt-2 text-sm items-start">
<div class="opacity-80">
<span class="ok font-bold">━ 實線</span> RSSI ≥ −90 dBm → 判為室內<br>
<span class="ng font-bold">┅ 虛線</span> RSSI &lt; −90 dBm → 判為室外<br>
<span style="color:#ea580c" class="font-bold">○</span> 判錯的裝置
</div>
<div v-click="1">
<b>放黑板旁</b>：室外的黑 <span class="mono">−87</span> 比室內的棕 <span class="mono">−91</span> 還強<br><span class="ng">→ 室內外重疊，8 台錯 2 台</span>
</div>
<div v-click="3">
<b>放中央</b>：室內最弱 <span class="mono">−80</span>，室外最強 <span class="mono">−93</span><br><span class="ok">→ 中間隔 13 dB，8 台全對</span>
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
class: compact
---

# 為什麼是 −90 dBm？

<div grid="~ cols-2 gap-8" class="mt-3">
<div>

### 論文的判斷規則

$$
\begin{cases}
\mathrm{RSSI} \ge -90\ \mathrm{dBm} & \Rightarrow \text{室內} \\
\mathrm{RSSI} < -90\ \mathrm{dBm} & \Rightarrow \text{室外}
\end{cases}
$$

### 我的延伸分析

只看中央配置的 8 個平均值，這個範圍的門檻**都能全部分對**：

$$
-93 < T \le -80\ \ (\mathrm{dBm})
$$

<div class="text-sm opacity-80">−90 離最強的室外 <b>3 dB</b>、離最弱的室內 <b>10 dB</b> → 偏向「寧可多收，不要誤拒」</div>

</div>
<div>

### 論文式 (3)：門檻估算模型

$$
T = R_0 - 10n\log_{10}(d_{\max}) - kt
$$

<div class="dense">

| 參數 | 意義 |
| --- | --- |
| $R_0$ | 1 m 處的 RSSI（例：−50 dBm） |
| $n$ | 路徑損耗指數，約 2–4 |
| $d_{\max}$ | 與老師的最遠距離 (m) |
| $t$、$k$ | 牆厚 (m)、每公尺牆的衰減（磚牆 40–60 dB/m） |

</div>

<div class="note-box mt-3">作者<b>沒有</b>公布這間教室的參數擬合結果；−90 是從量測結果選的，不是由這條式子算出來的。</div>

</div>
</div>

<!--
（約 50 秒）
作者最後用的規則很簡單：大於等於 −90 算室內，小於算室外。

我自己多算了一下：如果只看中央配置這 8 個點，門檻只要大於 −93、小於等於 −80 都能全對，所以 −90 是可行的值，但不是唯一的。
它離最強的室外訊號只有 3 dB，離最弱的室內有 10 dB，也就是說作者比較在意不要誤拒室內的學生。論文自己稱它是「保守」的門檻，但沒有說明怎麼最佳化出來的。

右邊是論文提的式 (3)，用路徑損耗加上牆的衰減去估門檻。但作者沒有公布這間教室實際的參數，所以這條式子比較像是解釋方向，−90 本身還是從實驗數據挑的。
-->

---
class: compact
---

# 套用 −90 dBm 重算分類結果

<div class="text-sm opacity-80 mt-1">延伸分析：以「室內」為正類，用 Fig. 14、15 的平均 RSSI 重算（不是作者正式報告的指標）</div>

<div grid="~ cols-[3fr_2fr] gap-6" class="mt-4 items-center">
<div class="dense">

| 指標 | 放黑板旁 | 放中央 |
| --- | ---: | ---: |
| TP 室內正確接受 | 5 | 6 |
| TN 室外正確拒絕 | 1 | 2 |
| FP 室外被收（代簽成功） | <span class="ng">1</span> | 0 |
| FN 室內被拒 | <span class="ng">1</span> | 0 |
| Accuracy | 75%（6/8） | 100%（8/8） |
| Specificity（擋住室外） | 50%（1/2） | 100%（2/2） |

</div>
<div>
<div grid="~ cols-2 gap-3">
<div class="stat" style="--c: var(--zt-deny)"><div class="num">75%</div><div class="lbl">放黑板旁</div></div>
<div class="stat" style="--c: var(--zt-allow)"><div class="num">100%</div><div class="lbl">放中央</div></div>
</div>
<div class="note-box mt-4">
<b>100% 不等於系統準確率 100%：</b><br>
· 只有 8 個位置，室外只有 2 個<br>
· 門檻是用同一批資料選的，沒有獨立測試集<br>
· 只測了一間教室
</div>
</div>
</div>

<!--
（約 40 秒）
論文本身沒有給準確率之類的指標，所以我用 −90 回套到兩組數據算了一下。

放黑板旁邊，8 個位置錯 2 個，一個是室外被收、一個是室內被拒，準確率 75%，而且兩台室外只擋住一台。
放中央就是 8 個全對。

但這個 100% 要很小心解讀：只有 8 個點、室外只有 2 個，門檻又是看同一批資料選的，沒有另外的測試集，也只有一間教室。所以它只能說明「這組數據分得開」，不能說系統的點名準確率是 100%。
-->

---
class: compact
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
class: text-center
---

# 謝謝聆聽

<div class="opacity-70 mt-4">Q &amp; A</div>

<div class="mt-10 text-xs opacity-50">
S. Chavhan et al., “Proximity-Based Efficient Attendance Management System Using RSSI and BLE,”<br>
2025 5th IEEE AESPC. DOI: 10.1109/AESPC67542.2025.11326858
</div>

<!--
（約 10 秒）
以上是我的報告，謝謝大家，有問題歡迎提出。
-->

---
class: compact
---

# 附錄 A：App 畫面

<div grid="~ cols-2 gap-5" class="mt-4">
<div><div class="paper-fig"><img src="./fig/fig9-teacher-ui.png" /></div><div class="fig-cap">Fig. 9 教師端：開始點名、上傳、查詢</div></div>
<div><div class="paper-fig"><img src="./fig/fig10-student-ui.png" /></div><div class="fig-cap">Fig. 10 學生端：Mark Attendance → Scanning → 查詢紀錄</div></div>
</div>

<!--
備用頁：被問到「App 長什麼樣子」時用。
-->

---
class: compact
---

# 附錄 B：常見提問

<div class="dense mt-3">

| 問題 | 回答重點 |
| --- | --- |
| 為什麼不用 GPS？ | 室內精度不夠，分不出教室和走廊 |
| 為什麼量 5 次取平均？ | 降低多路徑、人體遮蔽造成的短時間波動；但消除不了系統性偏差 |
| 60 個人同時點名可以嗎？ | 廣播可以一對多，但 GATT 寫入有連線限制；論文沒有做負載測試 |
| 點名需要網路嗎？ | BLE 那段不用；登入與 Firestore 要，離線能力論文沒驗證 |
| 有用到 AI 嗎？ | 沒有，現在是固定門檻；ML/CNN 是未來工作 |
| 式 (3) 代入範例 | $R_0{=}-50,\ n{=}3,\ d{=}5,\ t{=}0.42,\ k{=}50 \Rightarrow T\approx-92$ dBm（假設值，非論文數據） |

</div>

<!--
備用頁：Q&A 時參考。
-->
