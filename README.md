# thesis_check-notes

> 核對 1980 年代初英國大學學位論文的編頁與格式規範（含修改、勘誤、裝訂），並與台灣同期法規比較；另收一份蔡英文博士論文爭議的證據整理。

這是一個**研究中間稿**的倉庫，不是發表品，也不是法律或政治評論。內容隨時修訂；請先讀下面的〈免責聲明〉與〈證據分級〉再引用任何內容。

**這是文字公開版**：不含論文 PDF、不含核對截圖、不含內部工作日誌。原工作目錄有 32 個 PDF（813 MB）與 175 張截圖，因館藏授權為個人研究用，不在公開 repo 散布 —— 逐篇書目、頁數與來源連結見 [`SOURCES.md`](SOURCES.md)。

## 這是什麼

- `REPORT.md` —— 以 LSE Research Online／UCL Discovery 的論文掃描影像**逐頁目視**核對編頁慣例（9 篇），結論表與逐篇細節。
- `蔡英文論文爭議.md` —— 蔡英文博士論文爭議的雙方主張與查證彙整（彙整稿，細節以 `cairn/` 為準）。
- `bs4821_thesis_regulation_research.md`、`uk_thesis_errata_evidence.md` —— 英國國家標準 BS 4821 與 1980 年代論文修改／勘誤規定的查證。
- `cairn/` —— 知識層：`ROADMAP.md` 路線圖、各知識專題文檔（證據分級、手寫記號逐項核對、判決引文、英國規章原文等）。
- `alterations/` —— **手寫塗改處的放大影像**：2019 年 LSE 公布本上被指為「20 餘處手寫塗改」的頁面逐處裁切（300 dpi、未修圖、每張一行上下文），含索引表與全部合併的長條圖 `handwritten-marks-all.png`（每張上方附說明帶）。見 [`alterations/README.md`](alterations/README.md)。
- `folios.json`、`folios_ncl.json`、`lse_index.json` —— 衍生素引：兩份論文的頁首頁碼 OCR 結果、LSE Research Online 1980–1984 論文清單擷取（書目來源見 `SOURCES.md`）。
- `folios.py`、`folio_ncl.py`、`ocr_safe.sh`、`tools/archive_fts.py` —— 頁首頁碼 OCR 與 archive.org 全文查詢的小工具。
- `tools/make_alteration_strip.py` —— 把 `alterations/` 逐張放大圖合成一張長條 PNG（含說明帶）的腳本。

## 方法

1. 所有編頁結論都以**頁面影像目視確認**為準，不只依賴 OCR 文字層（掃描件常無文字層或誤讀）。
2. 頁首頁碼以 RapidOCR 抽取成 `folios.json`（2019 年公布本，417 頁）與 `folios_ncl.json`（國家圖書館本，416 頁），供交叉檢索；OCR 只是輔助索引，判定仍回歸目視。
3. 條文一律以一手文件逐字核對（原規章、法院判決、官方函文），二手整理與他方敘述另標等級。
4. 修訂處一律留「更正註記」，不默默覆蓋舊判斷。

## 證據分級

| 等級 | 意思 |
|---|---|
| **已核實** | 本專案親見一手文件（含掃描影像逐頁核對）並逐字確認 |
| **判決引述** | 法院判決書內引用的校方／官方文件，未取得原件 |
| **他方主張** | 質疑方、媒體、其他 AI 的敘述，**未經獨立核對** |
| **作者觀點**（文件中標作「用戶觀點」） | 作者本人的個人判斷，例如 `蔡英文論文爭議.md` §9「用戶觀點」 |

## 免責聲明

- 本倉庫是研究中間稿：部分文檔 `authoring_mode: ai_generated`，為 AI 依指示起草後再與一手文件比對，**引用前必須回核一手來源**（論文頁碼、判決字號、法條條號）。
- 本專案**不作法律或政治結論**；文中整理雙方主張，不代表承認任何一方事實主張為真。
- 文中「用戶」一詞＝作者本人（協作時的內部代稱）；標為「用戶觀點」者即作者個人立場，非本專案的查證結論。
- 文中「造假／偽造／詐欺／抄襲」等字，除標明為引文或他方主張者外，均屬法定構成要件的技術性討論，不含對任何個人的指控。
- 標為「他方主張」或「用戶觀點」的段落，是第三人意見或作者個人立場，**不是**本專案的查證結論。任何人不得僅憑本倉庫對任何個人作事實指控或法律主張。
- 文中提到的 PDF 檔名（如 `tsai.pdf`、`p_131118.pdf`）屬原工作目錄，本 repo 未收錄；本 repo 著作物之著作權屬原權利人。
- 文內出現「第 N 輪」「`cairn/LOG.md`」等指向，屬原始工作日誌的編號，該日誌不對外公開。

## 重現方式

要重跑 OCR 需自備對應 PDF（書目見 `SOURCES.md`）：

```bash
python3 -m venv .venv
.venv/bin/pip install pymupdf rapidocr-onnxruntime numpy

./ocr_safe.sh folios.py                       # 頁首頁碼 OCR → folios.json（讀 tsai.pdf）
NCL_PDF=<國圖本.pdf> OUT_JSON=folios_ncl.json ./ocr_safe.sh folio_ncl.py
python3 tools/archive_fts.py "關鍵字"          # archive.org 全文搜尋（需 curl）
```

`ocr_safe.sh` 用 `systemd-run --user --scope -p MemoryMax=${OCR_MEM_MAX:-3G}` 包住 python：整頁高 dpi OCR 曾衝到 6.7 GB 觸發 kernel OOM。沒有 systemd 的環境請直接跑 python，但自行控制記憶體（`OCR_DPI` 可調，預設 200）。

## 授權

- **研究文本**（本倉庫所有 `*.md`、`*.json`）：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)——可自由引用、改作、散布，**須標明出處**（作者 frankshieh＋倉庫網址），並註明是否修訂；全文見 [`LICENSE`](LICENSE)。
- **程式**（`folios.py`、`folio_ncl.py`、`ocr_safe.sh`、`tools/archive_fts.py`）：MIT License，見 [`LICENSE-CODE`](LICENSE-CODE)。
- **不在授權範圍**：文中引用的第三方文件（法院判決、法規條文、學位論文、新聞、官方簡報等），權利屬各原權利人，本倉庫僅做書目著錄、連結與必要引用。
- 本倉庫為研究中間稿，不附任何明示或默示擔保，且不構成法律或政治意見。
