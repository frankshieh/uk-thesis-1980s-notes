# 手寫塗改處．放大影像（2019 年 LSE 公布本）

這是《蔡英文論文爭議》一份查證筆記的**附圖**：把 2019 年 LSE 公布本（`tsai.pdf`，417 頁）上被指為「20 餘處手寫塗改」的頁面，逐處裁切放大，讓讀者不用下載整本論文也能自行判斷這些記號是什麼樣子。

- 製法：PDF 以 300 dpi 渲染 → 取**該行及其上下文**的區域裁切 → 轉灰階存 PNG。**未做任何修圖、未加強對比、未加標示**（避免被質疑加工）。
- 手寫筆跡 OCR 讀不到，所以裁切框一律取到足以涵蓋手寫位置（上下各留超過一行）；**每張都以 OCR 回讀確認含該處印刷上下文**。若某張還是看不到手寫，回報即可再放寬。
- 標註版（檔名 `*_marked`）與合併長條圖中的同一張，是**後加紅框＋英文標籤**的輔助圖，只為指位置；未標註的原圖（同檔名去掉 `_marked`）才是未加工版本。
- 裁切一律是**單一連續區域**（同一頁、同一塊矩形）：**沒有跨頁拼接，也沒有中間留白或補白**。第 3 張（印刷頁 18）早期版本曾把上下兩段疊在一起、中間出現白隙，看起來像斷頁，已於 2026-12-18 改為單一連續裁切並重新產生合併檔。
- 位置：以**頁首印出的頁碼**為準；PDF 頁序為 `tsai.pdf`（417 頁版）。
- 每張都已用 OCR 回讀確認含目標字串。
- 全部合併成一張**長條圖**： [`handwritten-marks-all.png`](handwritten-marks-all.png)（2387 × 12393 px、約 3 MB；2026-12-19 由合併 PDF 改為 PNG，下載／檢視較方便）。20 張依序由上而下排列（01–17，最後接 12 的標註版與 12b 細節圖）；每張上方有一條**說明帶**（編號｜印刷頁｜PDF 頁｜記號事實），說明帶是另加的、不屬於掃描內容；影像本身未縮放、未修圖。產生腳本：`tools/make_alteration_strip.py`。
- 逐項文字判讀、型態統計與條文對照：見 [`../cairn/thesis-controversy-digest.md`](../cairn/thesis-controversy-digest.md)「手寫記號逐項核對表（完整版）」與 [`../蔡英文論文爭議.md`](../蔡英文論文爭議.md) §1.3。

## 影像索引

| 影像 | 印刷頁 | 記號所在原文 | 手寫事實 | 型態 |
|---|---|---|---|---|
| [01_pv_pdf20_infringement.png](01_pv_pdf20_infringement.png) | v | `dumping, infri^gement of foreign patent` | caret＋手寫 **n** | 補漏字 |
| [02_p17_pdf51_environment.png](02_p17_pdf51_environment.png) | 17 | `(4) Enviro^mental Pollution` | caret＋手寫 n（同頁 2 處） | 補漏字 |
| [03_p18_pdf52_environment_standards.png](03_p18_pdf52_environment_standards.png) | 18 | `enviro^mental` ×3、`sta^ndards` ×1 | caret＋手寫字母（4 處） | 補漏字 |
| [04_p63_pdf98_are_referred.png](04_p63_pdf98_are_referred.png) | 63 | `Export subsidies ~~are~~ usually refer~~red~~ to subsidies…` | 波浪筆劃劃掉 **are**；**referred** 末三字母 **red** 劃掉 | **刪字（語意層級）** |
| [05_p87_pdf122_environment.png](05_p87_pdf122_environment.png) | 87 | `that envir^onment is in an acceptable state` | caret＋手寫 on | 補漏字 |
| [06_p89_pdf124_sulphur.png](06_p89_pdf124_sulphur.png) | 89 | `high sulph^ur content industrial fuel oil` | 原打字 e 劃去、補 u | 換字母 |
| [07_p92_pdf127_envir_notes.png](07_p92_pdf127_envir_notes.png) | 92 | 註腳 76、77 `Enviro^n` | caret＋手寫 n（2 處） | 補漏字 |
| [08_p97_pdf133_constitutes.png](08_p97_pdf133_constitutes.png) | 97 | `interpretation of what constitute^s a subsidy` | caret＋手寫 s | 補漏字 |
| [09_p172_pdf209_exporter_s.png](09_p172_pdf209_exporter_s.png) | 172 | `enables an exporter~~s~~ to practice…` | 手寫劃掉字尾 **s** | 刪字母 |
| [10_p177_pdf214_practices.png](10_p177_pdf214_practices.png) | 177 | `previous practices` 之後 | 手寫插入一字（似 and），當場自行劃銷成一團墨 | 加字又刪（淨效果＝未改） |
| [11_p187_pdf224_federal_trade.png](11_p187_pdf224_federal_trade.png) | 187 | `counterpart of the Federal Trade Commission`、`Tr^de` | Federal 橫劃；下方手寫 **Int'l** 亦被劃掉＋旁小三角（恢復記號）；caret＋手寫 a | 換字＋恢復記號＋補字 |
| [12_p188_pdf225_160days.png](12_p188_pdf225_160days.png)　→ [**細節圖**](12b_p188_pdf225_160days_detail.png)／[標註版](12_p188_pdf225_160days_marked.png) | 188 | 流程圖：`Sufficiency of evidence` 與 `Preliminary Determination (s.733 b2)` 兩箭線之間的**空白帶** | 手寫「**160 days**」（2026-12-18 作者目視細節圖確認；OCR 讀不到，數字判讀靠肉眼）。**位置在整張圖的 76–82% 高度、靠左 21–31% 寬度**，字很小，縮圖容易漏看 | 補漏（期間標註） |
| [13_p216_pdf254_producers.png](13_p216_pdf254_producers.png) | 216 | `the ~~producers~~ in the antidumping administration` | producers 劃掉＋下方小三角 | 刪除又恢復記號 |
| [14_p230_pdf268_bumping_injury.png](14_p230_pdf268_bumping_injury.png) | 230 | `(E) Determination of ~~Bumping~~` | 上方手寫 **Injury** | **換字（法律術語）** |
| [15_p237_pdf275_certain.png](15_p237_pdf275_certain.png) | 237 | `there was a certa^in danger of discrimination` | 原打字 certin，caret＋手寫 a | 補漏字 |
| [16a_p299_pdf340_primary_aim.png](16a_p299_pdf340_primary_aim.png)、[16b_p299_pdf340_source.png](16b_p299_pdf340_source.png) | 299 | `the primary aim`、`the source of political pressure` | 2 處 caret **未寫入字母**（600 dpi 仍無字） | 未完成記號 |
| [17_p303_pdf344_environment.png](17_p303_pdf344_environment.png) | 303 | `greater enviro^nmental assimilative capacity` | caret＋手寫 n | 補漏字 |

## 本附圖**不含**的項目（與手寫塗改無關的版面差異）

依編者決定，下列三項屬頁面版面／頁碼問題，不是手寫塗改，未收錄：

- 印刷頁 93–97：整段改為左靠齊（右緣參差、非兩側對齊），疑重打換頁
- 印刷頁 300：同為左靠齊版面
- 印刷頁 295 重複（PDF 333／334 兩頁頁首同印「295」）：疑補頁未重編

## 判讀要點（引自查證筆記，事實／推論分開）

- 已核實：全篇未見立可白／修正帶；所有修改皆為**原子筆直接書寫**，筆法只有三種——caret 補字、橫劃刪字、三角恢復記號。
- 已核實：被刪者含**打字機打出的完整單詞**（are、producers、Federal、Bumping），不只錯字；230 頁 Bumping→Injury 屬法律術語更換。
- 推論（未經證實）：93–97、172、299–300 的版面與其他頁不一致，可能係重打後替換。PDF 為影印再影印，**無從判定墨跡先後或修改年代**。
- 未能核實：這些修改是口試前（作者自校）或口試後所為。1983–84 規章 §22.7 明定允許口委要求的 minor amendments 於口試後一個月內提出——該路徑本身合法。

## 著作權

這些是**第三方文件**（作者／倫敦政治經濟學院，LSE Research Online 公開本）的頁面影像，權利屬原權利人，**不在本倉庫 CC BY 4.0 授權範圍內**。此處僅為評論、教學與查證目的，節錄各該處一行上下的必要片段；如需完整內容，請自行自 LSE Research Online 下載原論文（見 [`../SOURCES.md`](../SOURCES.md)）。
