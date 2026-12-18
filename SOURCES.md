# 資料來源與未收錄檔案

## 一、本公開版收了什麼

- 研究文本：`REPORT.md`、`蔡英文論文爭議.md`、`bs4821_thesis_regulation_research.md`、`uk_thesis_errata_evidence.md`、`cairn/*.md`（`cairn/LOG.md` 除外，內部工作誌不收）
- 衍生素引：`folios.json`、`folios_ncl.json`、`lse_index.json`
- 查詢腳本：`folios.py`、`folio_ncl.py`、`ocr_safe.sh`、`tools/archive_fts.py`

## 二、本公開版**不收錄**什麼，為什麼

| 未收錄 | 內容 | 原因 |
|---|---|---|
| 論文 PDF 32 檔（813 MB） | 1980 年代英國大學博士論文 22 篇＋UCL／IOE 3 篇、總統府簡報、行政院訴願決定書、2019 年 LSE 公布本 | LSE Research Online／UCL Discovery 的館藏授權為**個人研究用**；把全文放進公開 repo 等於公開散布他人學位論文，超出授權 |
| 頁面截圖 175 張（37 MB） | 逐頁核對時的裁切圖 | 同上（論文掃描頁影像）。**例外**：與手寫塗改直接相關的 18 張已另行裁切收錄於 [`alterations/`](alterations/README.md)（每張僅一行上下文，屬評論引用） |
| 原始網頁存檔 26 檔 | LSE 系所／年度清單、EThOS、全國法規資料庫、教育部新聞稿、法院判決等 | 第三方網頁內容；關鍵出處已以 URL 標註在各檔正文 |
| `cairn/LOG.md` | 內部工作日誌（各輪進度、決策與修正過程） | 內部文件，含工作過程細節 |

因此文中出現的「PDF 檔名（如 `tsai.pdf`、`p_131118.pdf`）」是原工作目錄的檔名，**本 repo 內沒有這些檔**；要核對請依下表自行下載。

## 三、附表一：LSE Research Online（22 篇）

| 檔名（未收錄於本 repo） | 作者／年 | 題名 | 頁數 | 來源連結 |
|---|---|---|---|---|
| `daycock.pdf` | Daycock, Davis William（1980） | The KPD and the NSDAP: a study of the relationship between political extremes in Weimar Germany, 1923-1933 | 359 | [eprints.lse.ac.uk/135034](https://eprints.lse.ac.uk/135034/) |
| `p_132992.pdf` | Jakob, Roberto（1980） | A descriptive study of the relationships between work related self-esteem, job involvement and job satisfaction in four occupational groups | 378 | [eprints.lse.ac.uk/132992](https://eprints.lse.ac.uk/132992/) |
| `p_131118.pdf` | Peri, Yoram（1980） | Some aspects of the relationship between the military and polity in Israel 1947 - 1977 | 702 | [eprints.lse.ac.uk/131118](https://eprints.lse.ac.uk/131118/) |
| `p_135047.pdf` | Seifert, Roger Victor（1980） | Trade union government and membership participation: a study of the National Union of Teachers | 356 | [eprints.lse.ac.uk/135047](https://eprints.lse.ac.uk/135047/) |
| `p_131232.pdf` | Silverstone, Roger（1980） | The television message as social object: a comparative study of the structure and content of television programmes in Britain | 393 | [eprints.lse.ac.uk/131232](https://eprints.lse.ac.uk/131232/) |
| `p_134945.pdf` | Wright, Stephen John（1980） | The foreign policy of Kenya 1963-1978 | 281 | [eprints.lse.ac.uk/134945](https://eprints.lse.ac.uk/134945/) |
| `p_131156.pdf` | Young, T.（1980） | The eugenics movement and the eugenic idea in Britain 1900-1914: a historical study | 232 | [eprints.lse.ac.uk/131156](https://eprints.lse.ac.uk/131156/) |
| `p_134862.pdf` | Al-Umran, Hala Ahmed（1981） | The experimental use of television in a developing country: widening social recruitment into the nursing profession in Bahrain | 751 | [eprints.lse.ac.uk/134862](https://eprints.lse.ac.uk/134862/) |
| `p_132975.pdf` | Bird, John Clement（1981） | Control of enemy alien civilians in Great Britain 1914-1918 | 367 | [eprints.lse.ac.uk/132975](https://eprints.lse.ac.uk/132975/) |
| `p_135094.pdf` | Chong, Yock Yoon（1981） | Comparative methods of computing maximum likelihood estimates for non-linear econometric systems | 264 | [eprints.lse.ac.uk/135094](https://eprints.lse.ac.uk/135094/) |
| `p_134279.pdf` | Emmanuel, Dimitris（1981） | The growth of speculative building in Greece: modes of housing production and socioeconomic change, 1950-1974 | 435 | [eprints.lse.ac.uk/134279](https://eprints.lse.ac.uk/134279/) |
| `p_132977.pdf` | Tarry, Dorothy Muriel（1981） | The utopian vision of the total state in the 20th century: With special reference to Zamyatin, Aldous Huxley and George Orwell | 280 | [eprints.lse.ac.uk/132977](https://eprints.lse.ac.uk/132977/) |
| `p_135569.pdf` | Twigg, Julia（1981） | The vegetarian movement in England, 1847-1981: a study in the structure of its ideology | 321 | [eprints.lse.ac.uk/135569](https://eprints.lse.ac.uk/135569/) |
| `bilovich.pdf` | Bilovich, Yossef（1982） | Great power and corporate rivalry in Kuwait 1912-1934: a study in international oil politics | 485 | [eprints.lse.ac.uk/134393](https://eprints.lse.ac.uk/134393/) |
| `q_fricke.pdf` | Fricke, Haworth（1982） | Two rival programmes in 19th. century classical electrodynamics action-at-a-distance versus field theories | 303 | [eprints.lse.ac.uk/134394](https://eprints.lse.ac.uk/134394/) |
| `q_jones.pdf` | Jones, Simon Mark Oliver（1982） | Domestic factors in Italian intervention in the First World War | 295 | [eprints.lse.ac.uk/132979](https://eprints.lse.ac.uk/132979/) |
| `palmer.pdf` | Palmer, Kent（1982） | The structure of theoretical systems in relation to emergence | 490 | [eprints.lse.ac.uk/134142](https://eprints.lse.ac.uk/134142/) |
| `q_shepherd.pdf` | Shepherd, Gillian Marie（1982） | The Comorians in Kenya: the establishment and loss of an economic niche | 422 | [eprints.lse.ac.uk/131203](https://eprints.lse.ac.uk/131203/) |
| `douzinas.pdf` | Douzinas, Constantinos（1983） | Constitutional law and freedom of expression: a critique of the Constitution of the public sphere in legal discourse and practice with special reference to 20th century American law and jurisprudence | 641 | [eprints.lse.ac.uk/135041](https://eprints.lse.ac.uk/135041/) |
| `lan.pdf` | Lan, David Mark（1983） | Making history: spirit mediums and the guerilla war in the Dande area of Zimbabwe | 363 | [eprints.lse.ac.uk/135037](https://eprints.lse.ac.uk/135037/) |
| `longstreth.pdf` | Longstreth, Frank Hoover（1983） | State economic planning in a capitalist society: the political sociology of economic policy in Britain, 1940-79 | 512 | [eprints.lse.ac.uk/134892](https://eprints.lse.ac.uk/134892/) |
| `tsai.pdf` | Tsai, Ing-Wen（1983） | Unfair trade practices and safeguard actions [A digital copy of Ing-wen Tsai's personal copy of the original thesis presented to the Library in 2019.] | 417 | [eprints.lse.ac.uk/134932](https://eprints.lse.ac.uk/134932/) |
## 四、附表二：其他來源（UCL／IOE 論文與官方文件）

| 檔名（未收錄） | 首頁文字（節錄） | 頁數 | 說明 |
|---|---|---|---|
| `allen.pdf` | PALYNOLOGY OF THE PALAEOCENE AND EA~ EOCENE OF THE LONDON BASIN. by LYNN OLIVE ALLEN Msc. University College L | 433 | UCL（University College London）博士論文 1982，考古學／孢粉學；來源：UCL Discovery |
| `appeal.pdf` | 案號：A-109-000414 第1 頁 行 政 院 訴 願 決 定 書 院臺訴字第 1090172850 號 訴願人：賀○芬 訴願人因申請應用檔案事件，不服教育部109 年1 月17 日臺 教高(五)字第1080180 | 9 | 行政院訴願決定書（院臺訴字第 1090172850 號，案號 A-109-000414）；來源：行政院訴願審議委員會公開資料 |
| `bell.pdf` | VALLEY SEDIMENTS AS EVIDENCE OF PREHISTORIC LAND-USE: A STUDY BASED ON DRY VALLEYS IN SOUTH FAST ENGLAND Marti | 306 | UCL 博士論文 1981，考古學；來源：UCL Discovery |
| `fakhoury.pdf` | ART EDUCATION IN LEBANON by BUSHRA FAKHOURY 1 Submitted for the Degree of Doctor of Philosophy Institute of Ed | 430 | 倫敦大學教育學院（Institute of Education）博士論文 1983；來源：UCL Discovery／IOE |
| `poc_doc.pdf` | 2019.09.23 總統府記者會 蔡英文總統 博士學位與畢業論文說明 | 36 | 總統府 2019-09-23 記者會「蔡英文總統博士學位與畢業論文說明」簡報；來源：總統府公開資料 |
| `q_morris.pdf` | Morris, Timothy (1984) The establishment and operation of national negotiating machinery in the London Clearin | 376 | LSE 博士論文 1984；未列於本專案 `lse_index.json` 索引，來源為 LSE Research Online（請自行以題名檢索） |
| `q_reynolds.pdf` | Reynolds, Jaime (1984) The Polish workers’ party and the opposition to communist power in Poland, 1944-47. [Ph | 444 | LSE 博士論文 1984；同上 |
## 五、衍生素引資料（本 repo 有收錄）

| 檔案 | 內容 |
|---|---|
| `folios.json` | `tsai.pdf`（2019 年 LSE 公布本，417 頁）頁首右下角頁碼的 OCR 結果（每頁一個陣列） |
| `folios_ncl.json` | 國家圖書館本（416 頁）頁首頁碼的 OCR 結果 |
| `lse_index.json` | LSE Research Online 1980–1984 年論文清單擷取（年、eprint id、題名、作者、原檔名），是附表一連結與 `p_*.pdf` 檔名的來源 |

## 六、著作權

上列 PDF 與網頁的著作權屬原權利人（作者、大學、圖書館、政府機關），本 repo 只做**書目著錄與連結**；相關引文出現在研究文本中時，均標明出處與頁碼供讀者回核原始文件。
