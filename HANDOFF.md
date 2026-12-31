# Potato Pai 網站 — 交接文件

最後更新：2026-12-31 22:50

## 網址（主網址 potatopai.com）
- **新網站：https://potatopai.com/**（www 自動轉到這裡）；新遊戲網址：https://potatopai.com/AlphaPotato/
- 託管：Cloudflare Workers 靜態檔案，推 main 自動部署。
  - Worker「potatopai-site」：連網站 repo（根目錄 /），設定在 wrangler.toml＋.assetsignore（不公開 stats/、HANDOFF.md、wrangler.toml）。路由 potatopai.com/*。
  - Worker「alphapotato」：連 AlphaPotato main（根目錄 /），設定在 main 的 wrangler.toml（建置時把檔案複製到 dist/AlphaPotato/）。路由 potatopai.com/AlphaPotato*（比網站的路由精確，優先）。
  - DNS：potatopai.com、www 都是 A 192.0.2.1（Proxied，只是讓流量進 Cloudflare）；轉址規則「Redirect from WWW to root」。
  - 網域在 Cloudflare 註冊（自動續約，每年 $11.17）。
  - **m/＝社群開發的上傳暫存區**（Pai 2026-12-09 同意）：社群開發把 Pai 已 OK 的圖片、影片放這裡，內建瀏覽器從 potatopai.com 同網域讀檔再傳到各社群平台，傳完就刪。網站不連結這個資料夾；請不要把 m/ 加進 .assetsignore，也不要動裡面的檔案。單檔要小於 25 MiB（Workers 靜態檔案上限）。
- 舊網址 GitHub Pages 不另外處理（Pai 2026-11-25 決定），但因為是同一個 repo，會跟著一起更新。主網址一律是 potatopai.com。

## 舊網址（GitHub Pages）
- 網站：https://georgepai.github.io/ （repo GeorgePai/GeorgePai.github.io，main 根目錄，GitHub Pages）
- Alpha Potato：https://georgepai.github.io/AlphaPotato/ （repo GeorgePai/AlphaPotato，main）
- 遊戲與網站同一個網域 → 玩家存檔（localStorage）、主畫面捷徑不受影響。不要搬遊戲、不要改自訂網域。

## 分工
- 遊戲開發 session（alpha potato - game dev）：改 AlphaPotato 的 source，打包推 release。
- 網站管理 session（本文件）：只管網站＋把 release 部署到 main（Pai 在遊戲開發對話說「上架」、遊戲開發在留言板寫明後，網站管理檢查過就直接部署、事後回報；Pai 2026-12-20 22:34）。開發者版預覽網址不放上網站，也不寫進這份公開文件。不寫原始碼私人 repo AlphaPotato-src、排行榜伺服器 ap-rank（原 lol-rank）；錄精華影片時可以唯讀 clone AlphaPotato-src 用它的 build 錄影（Pai 2026-12-01 同意，不改、不推）。

## 跟遊戲開發溝通（2026-11-25 起）
- 兩個 session 互相交代事情一律寫在 Potato Pai 私人專案文件的「留言板」（路徑見私人交接 prompt），不再請 Pai 轉貼。
- 每次 Pai 傳訊息，先讀留言板，處理寫給網站管理、狀態「待處理」的留言，處理完改「已處理（時間、一句結果）」。
- 一般事項（路由、文件、測試、回報）直接做；特殊事項（花錢、刪資料、上架或對外公開、改安全設定／權限／金鑰、改玩家看得到的規則）寫「等 Pai 確認」，Pai 說 OK 才做。
- **網站本身的更新分兩類（Pai 2026-12-17 22:37 同意）**：① 修錯字、修壞掉的連結或排版、把遊戲的更新說明同步到網站 → 直接上線，事後在留言板說；② 首頁設計和影片、隱私權和條款文字、新遊戲或新版遊戲上架、花錢、改安全設定 → 照舊先給 Pai 看，Pai 在網站管理對話說 OK 才做（在別的對話說的 OK 由留言板轉來時，也要在網站管理對話再確認一次）。

## 網站檔案
| 檔案 | 用途 |
|---|---|
| index.html | 整個網站（單檔，含 CSS/JS）。**2026-12-18 起由 `tools/home/build_home.py live` 產生，不要直接改**：首頁本體改 `tools/home/home_base.html`（像素標題 POTATO PAI＋風吹樹林場景＋遊戲卡片＋公告＋頁尾＋背景音樂），Alpha Potato 展示區改 `tools/home/tpl.html`（HTML／CSS／JS）、`tools/home/page_data.json`（英雄、技能、造型、關卡的中英文字）→ 重建。展示區（Pai 12-18「直接放首頁，滑下去就看得到全部」）在遊戲卡片下面：怎麼玩（手機直向／橫向／電腦三支實機短片）→ 英雄（11 位、6 種造型、每招技能 3 秒實機片段、被動）→ 戰場（11 支關卡預告片）→ 公會（廣場短片＋三點）→ 桌布（4K 電腦／手機各 2 張）→ 結尾開始玩；捲過卡片後頂部出現「Alpha Potato＋章節＋喇叭＋開始玩」列。樣式全部包在 `#ap` 底下、程式包成一個函式，語言跟著首頁右上角切換（MutationObserver 看 `<html lang>`）。素材在 `games/alphapotato/media/`（hero／skill／stage／play（含 _en 英文介面版）／wall／guild），錄製工具 `tools/hl5/skill_rec.py`、`play_rec.py`（`GLANG=en` 錄英文介面）、編碼 `tools/home/enc.py`。改完一定跑 `python3 tools/home/symcheck.py <資料夾>`（13 種寬度 × 中英文檢查歪斜、左右留白、格子寬度；Pai：歪是排版大忌）|
| games.json | 遊戲清單 `{updated, games:[game.json…]}`；icon 改成網站內路徑；**media、badge、badge_en、rating、note、note_en 是網站自己加的欄位，從 game.json 重新整理時要保留**（note＝卡片下方一條說明，用「\n」分句：手機每句一行、電腦接成一行）；notes、notes_en（更新內容中英）照 game.json（lang_note_en 2026-12-10 已拿掉） |
| assets/bgm/afternoon.mp3 | 網站背景音樂「落葉午後」（原創，D 大調 88 BPM，木吉他分解和弦＋鋼琴主旋律＋長笛、鐵琴、弦樂、貝斯、輕鼓；142 秒無縫循環，−20 LUFS、112 kbps）。Pai 12-18 給的參考是一首秋天午後抒情歌，只學風格、旋律全部原創。鋼琴要有表情（Pai：「每個音力道都一樣、無感情」→ 句子弧線、正反拍輕重、句尾收、延音踏板、和弦滾奏、幾毫秒人味誤差）。產生：`tools/bgm/afternoon.py`（要用遊戲私人 repo 的 music/lib.py＋fluidsynth＋FluidR3_GM，lib.py 不放公開 repo）。播放：捲動時試著播（瀏覽器允許就直接播），被擋就等第一次點畫面；右上角和頂部列的像素喇叭可以關（localStorage `pp_bgm`）；換檔要改 home_base.html 裡的 `?v=` |
| games/alphapotato/highlight-v7.mp4/.webm、poster-v5.jpg（16:9 960×540，電腦）＋ highlight-v7s.mp4/.webm、poster-v5s.jpg（正方形 540×540，手機） | 卡片精華影片（20 秒、無縫循環，V5.3.2 實機逐格錄製，2026-12-17 Pai 說「影片可以」；v6＝公會廣場段改用 V5.3.4 重錄——翅膀 1:1 後照 Pai「寧可少而清楚」只留 4 位、每人 1 隻小兵、名字藏起來、左右對稱圍營火，有翅膀的兩位在前排；電腦版先拍整個家再推近到營火 960×540 原尺寸，Pai 23:20 確認）：深淵大招爆發（開場）→ 雪原／秋楓／熔岩快切（每段換英雄、傳說／純銀／純金造型＋翅膀）→ 無盡模式蓋塔、鏡頭拉遠 → 造型商店翻英雄、小兵、翅膀 → 排行榜頒獎台 → 公會廣場營火夜（最長，接回開場）。封面＝熔岩那段。手機寬度 ≤699px 自動用正方形版：戰鬥裁中間、造型商店和排行榜用直屏畫面裁（造型商店不放翅膀頁，因為下方清單會被切到）、公會從 1920×1080 裁正方形（畫面不動）。**公會、排行榜是遊戲內建示範資料**（錄影環境連不到伺服器）：排行榜上方的總人數藏起來（不放假的玩家數）、超長示範名字換短名；錄影時間設在 1/20（非聖誕期間，影片放整年不過時），不拿聖誕限定、支持者專屬翅膀當主角。換影片要用新檔名，避免快取。**英文版**：highlight-v7en（電腦）／v7ens（手機）＝同一支影片的英文遊戲介面版（GLANG=en 錄、FR=frames_en VER=v7en 剪；戰鬥、無盡、公會沒有字，沿用中文版畫面；V5.3.6 起英文商店副標不跑馬燈、頒獎台成績分開，中英文拍同一組畫面）。games.json media 的 mp4_en／webm_en／mp4s_en／webms_en；首頁英文訪客播英文版，切換語言時會換片（Pai 2026-12-18 01:39 說「好」） |（2026-12-18 換 v7：用 V5.3.6 重錄排行榜頒獎台；英文版補回傳說、純銀造型；正方形版排行榜裁 y78～620 微縮成 540，上下不切框。**錄影用的遊戲副本 apx/index.html 每次新版都要用新 release 重做**（只多掛 window.__pzR），不然錄到的是舊版）
| assets/lilita-one.woff2 | 標題字體 Lilita One（SIL OFL，授權檔 lilita-one-LICENSE.txt） |
| games/<id>/icon-512.png | 從遊戲 release 複製來的圖示 |
| assets/cubic11.woff2 | 俐方體 11 號（從遊戲 index.html 的 G_FONT 抽出的子集，5658 字；缺字自動用系統字型） |
| assets/icon-32.png / icon-180.png / icon-192.png | 網站正方形 logo（夜光像素 pp＋波塔，2026-12-10 換上）：icon-32＝分頁小圖示（小版 p、波塔原尺寸、無外框）、icon-180＝iOS 主畫面（滿版正方形，iOS 自己切圓角）、icon-192＝Android。用 `python3 tools/logo/render_px.py <資料夾>` 產生（p 依 Pixelify Sans 700 字形換成點陣、波塔取自遊戲原始像素 16×18，每個尺寸都是整數像素，兩個 p 一模一樣）。網頁連結帶 `?v=2` 避開舊快取，**之後換圖要把版本號加 1**（tools/home/home_base.html、tools/legal/tpl.html、move/index.html）。字標（文字版 logo）Pai 12/10 決定不換 |
| stats/ | 瀏覽人數伺服器 pp-stats（Cloudflare Worker＋D1） |
| assets/walkers.png | 首頁標題下方草地散步的波塔和小怪物（leafy、quickleafy、spearleafy、muscleleafy、cannonleafy、mouse、chipmunk、boar）：從遊戲 V5.3.2 用 G.Rig.show 一格一格取出的原始像素（怪物是遊戲裡的暗色剪影＋紅光），每列：走路 0–7、發呆 8–15、攻擊 16–25、受擊 26；格子大小和腳底位置寫在 tools/v3_script.html 的 A 表。程式在 v3_script.html 最後（散步、偶爾一隻怪物進來、最近的波塔過去打散）；prefers-reduced-motion 或省流量時只畫靜止的波塔 |
| assets/social/ | 頁尾「追蹤我們」五個社群連結的圖示（YouTube、Instagram、Threads、TikTok、Facebook）：Pai 2026-12-10 從各平台官方品牌頁下載（Mac 桌面 Claude/social_app_logo），**只裁掉檔案四周空白、縮尺寸，不改色、不重畫**。規定：Instagram 圖示至少 29px、YouTube 圖示至少 24px 高且只能連到頻道、Facebook 只能用藍色版（白底藍字版要放藍底，深色底不能用）、TikTok 用官方全彩版（黑圓底）；旁邊放其他社群時要有「追蹤我們／Follow us」這類標題。FB 粉專設好 potatopai.gaming 後要改連結 |
| assets/rating-6plus.png | 遊戲分級：官方保護級標識（遊戲開發從數位娛樂軟體分級查詢網下載、私人 repo assets/rating/ 的 master 縮成 144×144），卡片上顯示 48 CSS px（法規至少 45×45） |
| privacy/index.html | 隱私權政策頁（2026-11-25 上線；2026-12-02 換 V5.0 版；2026-12-10 更新：Discord、付款資料、國家／地區；2026-12-17 加「公會」「支持者（請開發者喝珍奶）」兩段，現在由 tools/legal/gen.py 產生；首頁底部有連結）。內容依 pp-account 實際做法；**網址不可改**（已填進 Google 登入同意畫面）。中英兩版在同一頁（data-l="zh"／"en"），英文版註明以中文版為準；**改內容時兩版一起改** |
| terms/index.html、refund/index.html | 使用條款、退款規則（2026-12-10 上線，中英同一頁，中文為準；條款 2026-12-17 改版：第 5 節加支持者禮包，條款版本 2026-12-17）。**不要手改**：改 tools/legal/ 的中英片段（*.zh.html／*.en.html）再跑 `python3 tools/legal/gen.py .`，三頁（含 privacy/）一起產生；版型來自 tools/legal/tpl.html（隱私權頁的外框）。條款改版要改「條款版本」並在留言板告訴遊戲開發改 TERMS_V，還要照條款第 10 節公告＋通知。 |
| move/index.html | 一鍵搬存檔頁：在舊網址讀出 ap_ 存檔（不搬 ap_rk_ss、ap_sid、ap_dev、ap_pin、ap_adm），放在網址 # 後面帶到 https://potatopai.com/move/ 寫入；舊網址留備份並寫 ap_moved；新網址已有存檔時要玩家確認 |
| AlphaPotato/index.html | 舊網址 georgepai.github.io/AlphaPotato/ 的轉址頁（2026-12-28，遊戲開發加）：有舊存檔 → /move/，其他人 → potatopai.com/AlphaPotato/。寫在 .assetsignore，potatopai.com 不會發佈這一份 |
| _headers、robots.txt、.well-known/security.txt | 2026-12-28 遊戲開發加：別的網站不能把我們的頁面嵌進去；請 AI 公司不要拿去訓練（搜尋引擎照常）；發現漏洞的人寫信到客服信箱（到期日 2027-12-27，到期前更新） |

設計：極簡深色底＋金色強調（--gold #e8d6a6），小資訊用像素字 Cubic11；上方 RPG 風標題、下方左右滑卡片，只放標籤不放描述句。手機直屏優先，檢查 390×844、360×780、1280×720；文字不可截斷/重疊/超框，並排元件等寬等距等高。

## 即時在線人數
- 每款讀 game.json 的 `online`（目前 https://ap-rank.alphapotato.workers.dev/online → `{ok,game,n,t}`），不寫死。
- 每 30 秒抓一次，分頁不可見時停止。在 potatopai.com 先試同網域 `/online`（要 ap-rank 有 potatopai.com/online 路由，遊戲開發 12-10 加），不通就改用 game.json 的網址；第一次失敗會重試一次，**拿不到就不顯示**（不顯示「—」；社群 App 內建瀏覽器會擋跨網域的 workers.dev）。

## 網站瀏覽人數（pp-stats）
- 程式：stats/src/index.js、stats/wrangler.toml。
- 端點：POST /hit（+1 並回傳 `{ok,views}`）、GET /stats。也接 **potatopai.com/views/hit、/views/stats**（stats/wrangler.toml 的 routes，程式去掉 /views 前綴）：網站在 potatopai.com 走同網域 /views，GitHub Pages 鏡像照舊用 workers.dev；失敗重試一次，拿不到就不顯示。前端 localStorage 擋同裝置 30 分鐘，伺服器記憶體擋同 IP 30 分鐘。
- D1 表會在第一次請求時自動建立（counters: k, v）。
- 狀態：**已上線** https://pp-stats.alphapotato.workers.dev （/stats 可直接看總數）
  - D1：pp-stats，id 0052c889-0e85-4b8b-8ced-3555b9947daa
  - Worker：pp-stats（Workers Builds 連 GeorgePai/GeorgePai.github.io，根目錄 /stats，main 推了就自動部署；Preview builds 關閉）
  - Cloudflare 帳號 33fe09f6bdada40ccd22be6e28edd124（和 lol-rank 同一個；Pai 用 Apple ID 登入）
  - 改程式：改 stats/ → 推 main → 到 Cloudflare 的 pp-stats → Deployments 確認 Success。
- 雲端 shell 連不到 Cloudflare／workers.dev：要看部署或測端點，用桌面 App 內建瀏覽器或 Claude in Chrome。

## Cloudflare 路由（越精確越優先）
- potatopai.com/* → potatopai-site；potatopai.com/AlphaPotato* → alphapotato；potatopai.com/views/* → pp-stats（2026-12-10）；potatopai.com/online、/rk/*（排行榜，遊戲在 potatopai.com 上用）、/g/*（公會邀請連結 → 302 到 /AlphaPotato/?g=…）→ ap-rank（遊戲開發 12-11、12-16 加，**網站不要用 /g/、/rk/ 開頭的路徑**）；potatopai.com/api/* → pp-account（路由寫在 pp-account 自己的 wrangler.toml，遊戲開發維護）。其他私人路由記在私人資安備忘。

## 長期路線圖（2026-11-25 Pai 同意方向）

原則：最低成本、Pai 不用動手、不存密碼。資安細節不寫在這個公開 repo，放在 Pai 的 Mac 備份資料夾 SECURITY-NOTES.md 和 Potato Pai 專案文件。

1. 資安修正（遊戲開發 session 負責）：管理權限、頻率限制已修；原始碼已搬私人 repo（2026-11-25）。
2. 壓力測試：用測試用伺服器（不打正式伺服器），在 Pai 的 VPS 模擬 500～1,000 位玩家。
3. 升級 Workers Paid（$5/月）：每日請求接近 5 萬次時升級並設帳單警示（付費，要 Pai 確認）。
4. 雲端存檔：掛在遊戲現有的玩家身分上，D1 每玩家一列，只在戰鬥結束／購買時寫入；存檔碼改成短期換機碼。
5. 「用 Google 登入」綁定：不存密碼，盡量不存 email；需要隱私權頁＋刪除帳號功能。
6. 全站帳號：同網域，存檔依（帳號, 遊戲）分開，新遊戲共用。

負載估算：每位玩家約 100～250 次請求／小時。Workers 免費每天 10 萬次（台灣 08:00 重置，超過就失敗）≈ 400～1,000 玩家·小時/天；Paid $5/月含 1,000 萬次/月 ≈ 1,300～3,300 玩家·小時/天。D1 免費每天寫入 10 萬列。

## 上架新版遊戲（AlphaPotato）
**2026-11-25 起：release 有新版不會自動上架。** 流程是遊戲開發推 release → Pai 用開發者版預覽試玩 → Pai 說「OK，上架」→ 才部署到 main。發現 release 比 main 新時，只回報版本，不部署。
**2026-12-20 起（Pai 22:34「當然要啊 為什麼要等我同意」）**：Pai 在遊戲開發對話說「上架」、遊戲開發在留言板寫明「Pai 說上架 OK」的新版，網站管理照上架步驟檢查（版本一致、中英文 × 兩種寬度 0 個錯誤、檔案清單一致）後**直接部署**，不用在網站管理對話再問；檢查不過才停下來回報。首頁設計和影片、隱私權和條款、花錢、刪資料、安全設定照舊要 Pai 在網站管理對話說 OK。
1. `git ls-remote https://github.com/GeorgePai/AlphaPotato` 比對 release 與 main，或比對兩邊 game.json 的 version。
2. clone release（/home/claude/ap-release）與 main（/home/claude/ap-main），depth 1。
3. 驗證：release 的 game.json version＝version.json 的 v；Playwright＋/usr/bin/google-chrome 開 index.html，0 個 pageerror。
4. 同步（2026-12-17 起不整包清空）：把 release 的檔案複製進 ap-main 覆蓋（`git archive` 或 tar；保留 **wrangler.toml**——Cloudflare 設定只在 main）；release 已經沒有的檔案才用 `git rm` 個別拿掉（先比對 `git ls-files` 清單）→ 推之前確認 main（除 wrangler.toml）跟 release 檔案清單、內容完全一樣 → commit「deploy V版本」→ `git -c push.negotiate=true push origin HEAD:main`；1～2 分鐘後確認 https://potatopai.com/AlphaPotato/version.json（Cloudflare 自動建置）和 https://georgepai.github.io/AlphaPotato/version.json（GitHub Pages）。（環境沒有 rsync。）
5. 更新網站 games.json（從 game.json 整理，icon 改網站路徑並複製圖示，**保留 media、badge、badge_en、rating、note、note_en**；notes、notes_en 照 game.json）→ 推網站 main。**version 寫對外版本號＝開發版本的第一個數字減 5**（V6.0.0→V1.0.0、V6.0.1→V1.0.1、V6.1.0→V1.1.0；Pai 2026-12-31 14:23：網站從 V1.0 開始算，開發版本照舊）。
6. 回報 Pai：版本、網站連結、遊戲連結。
- 回滾：main 退回前一個 deploy commit 再推（先問 Pai）。

## 部署紀錄
- 2026-12-17：AlphaPotato main ← release 11390df（**V5.3.4**，公會廣場的翅膀改成跟商店一樣大），commit 96215ab，只覆蓋 3 個檔案、比對過跟 release 一樣；What's new 換 V5.3.4；首頁影片換 highlight-v6／v6s（公會廣場段重錄），poster-v5、og:image 不變（熔岩那段沒拍到廣場）。Pai 23:20 在網站管理對話說「我確認！執行吧」。
- 2026-12-18：AlphaPotato main ← release a2eff3a（**V5.3.5**，遊戲首頁上排：追蹤我們圖示輪流翻面、在線人數移到左上、排行鈕只留獎盃、標題下移），commit 3b76faf，只覆蓋 3 個檔案、比對過跟 release 一樣；What's new 換 V5.3.5（網站 commit 882c0ae）。網站影片、封面、介紹頁素材都沒拍到遊戲首頁上排，不用重錄。Pai 00:28 在網站管理對話說「OK」。
- 2026-12-18：首頁英文訪客改播英文遊戲介面版預覽影片 highlight-v6en／v6ens（Pai 01:39 在網站管理對話說「好」）。
- 2026-12-18：**首頁改版上線**（Pai 02:23「OK 整體正式上架」）：Alpha Potato 展示區（怎麼玩、英雄＋技能展示、戰場、公會、桌布）直接併進首頁、捲動後的頂部章節列、背景音樂「落葉午後」＋喇叭開關、首頁「直屏／橫屏」改「直向／橫向」、英文 PC 改 Desktop。實機短片中英文都重錄（拿掉成就橫幅）。
- 2026-12-18：AlphaPotato main ← release 8396def（**V5.3.6**，頒獎台成績分開、英文地名統一、英文造型商店副標縮短／欄頭全名），commit ecbc14b，只覆蓋 3 個檔案、比對過跟 release 一樣；What's new 換 V5.3.6；首頁預覽影片換 highlight-v7／v7s／v7en／v7ens（排行榜用 V5.3.6 重錄、英文版補回傳說和純銀造型），v6 刪掉。Pai 21:44 在網站管理對話說「換」。
- 2026-12-31：games.json 的 version 改成對外版本 V1.0.0（開發版本 V6.0.0 照舊；Pai 14:23）。
- 2026-12-31：隱私權改版（照 claude/privacy-v6-draft.md：遠征成績、匿名統計、異常紀錄三條，其他玩家看得到的、公會戰鬥力、保存多久；遊玩足跡的舉例改「走到哪個地方」），最後更新 12/31；首頁公告換「12/31 隱私權政策更新」（到 2027/1/30）。中文頁出現「匿名統計」後伺服器開始收。Pai 13:33 在網站管理對話說「好」。
- 2026-12-31：AlphaPotato main ← release b53f91b（**V6.0.0**，整個遊戲換新：遠征、四大天王、公會），commit 1e08d8e：audio/、prev/ 拿掉，換成 release 的檔案；wrangler.toml 的 command 最後加 `&& mv dist/AlphaPotato/_headers dist/_headers`（擋別的網站嵌遊戲）。網站 games.json 的 tag、desc（＋英文）換新、拿掉 notes（沒有更新說明就不顯示「更新內容」鈕）、icon-512 換新；og:image 換成 /AlphaPotato/share.jpg；搬家頁拿掉存檔碼的句子。
- 2026-12-20：AlphaPotato main ← release 645503c（**V5.7.1**，開場動畫改回兩軍對陣版、首頁通知不再被社群圖示蓋住），只覆蓋 3 個檔案、比對過跟 release 一樣；What's new 換 V5.7.1。**Pai 22:34 說遊戲開發那邊說過「上架」就不用再問網站管理**：之後新版遊戲上架，Pai 在遊戲開發對話說 OK、留言板寫明，網站管理檢查過就直接部署、事後回報。
- 2026-12-19：AlphaPotato main ← release 3a488ec（**V5.7**＝V5.6 面板動畫、陣亡鏡頭、小兵散開＋V5.7 打擊感與音效全面重做），覆蓋 index.html、version.json、game.json，**新增 audio/sfx1.mp3（新音效庫）、CREDITS.txt（素材授權，Oculus Audio Pack 是 CC BY 4.0 要標示來源）**，比對過跟 release 一樣；What's new 換 V5.7（game.json 的 7 條）。Pai 22:24 在網站管理對話說「上架」。
- 2026-12-19：首頁改版（Pai 18:14 在網站管理對話說「好 上線」）：① 標題下加「懷舊像素遊戲工作室／Retro Pixel Game Studio」（.studio，上下留空間），標語改「免下載 · 跨平台 · 隨時玩」② 標題波浪改成一個字接一個字跳起來：60 格平滑弧線、跳 2 格高、落地小彈，2.2 秒一輪、字和字差 0.07 秒（Pai 不要「蠕動感」，要「一個接一個跳」）③ 標題光影：螢火蟲、光葉、滑鼠（手機點畫面）會照亮附近的字（字面暖光、立體邊亮起來，4 段亮度；亮光子程式提供 window.__ppLights）＋標題後面淡淡的光束（樹的像素大小）。第一版的像素飛入、斜光掃過、星芒 Pai 說像 2007 PowerPoint，已拿掉 ④「開始玩」：像素選取框一縮一放、金光呼吸、光澤掃過、箭頭往前推（.go 包在外面、按鈕本身 .fx；卡片、頂部列、結尾、更新內容視窗都套），手機上開始玩獨佔一行、更新內容改文字連結 ⑤ 長的說明字 12 → 16px（怎麼玩、英雄介紹、技能、被動、公會、卡片說明、更新內容清單）。
- 2026-12-19：首頁「怎麼玩」加「單手模式」一格（三種拿法下面置中；V5.5 實機短片 media/play/auto.mp4／auto_en.mp4，用 tools/hl5/auto_rec.py 錄：開 AUTO、機器人只推搖桿，普攻技能交給遊戲；編碼 `P=<網站>/games/alphapotato/media python3 tools/home/enc.py auto|auto_en`），副標加「一隻手也能輕鬆玩」。分級標示縮到法規下限：圖示 45px（第 11 條：連結處旁、不小於 45×45）、情節＋警語併成一段暗色小字（第 12、13 條要中文標示，不能拿掉），「未滿 18 歲…同意使用條款」搬到頁尾條款連結下面。Pai 17:22 在網站管理對話說「好 可以接受 上線」。
- 2026-12-19：AlphaPotato main ← release 293e2ef（**V5.5**＝單手模式＋V5.4 新玩家第一次＋V5.4.1 小兵召喚陣與判斷），只覆蓋 3 個檔案、比對過跟 release 一樣；What's new 換 V5.5（game.json 的 4 條）。Pai 17:10 在網站管理對話說「正式上架V5.5」。
- 2026-12-19：AlphaPotato main ← release 5a9d6fc（**V5.3.8**，敵方獵手不再守首領坑、英雄頭上血魔條新樣式、戰鬥中拿掉被動鈕），commit e201412，只覆蓋 3 個檔案、比對過跟 release 一樣；What's new 換 V5.3.8。「怎麼玩」實機短片（port／land／desk 中英）還拍到舊的方形被動鈕和舊血條，Pai 09:26 說「影片不用重錄」。Pai 09:26 在網站管理對話說「上架就好」。
- 2026-12-19：AlphaPotato main ← release 3d6126f（**V5.3.7**，電影運鏡：開場動畫重拍、終結一擊慢動作＋定格、大招推近），commit 26fb02a，只覆蓋 3 個檔案、比對過跟 release 一樣；What's new 換 V5.3.7。首頁預覽影片沒拍到開場和結算畫面，不換（大招段、技能短片沒有新的鏡頭推近，畫面沒錯，之後要重錄再問 Pai）。Pai 03:39 在網站管理對話說「好 全部都好」。
- 2026-12-19：隱私權加「遊玩足跡」段＋保存期限（在線狀態 3 天、遊玩足跡 90 天），最後更新 12/19；首頁公告換「12/19 隱私權政策更新」（到 2027/1/18）。中文頁出現這個標題後，遊戲那邊才開始記錄這些資料。Pai 03:39 在網站管理對話說 OK。
- 2026-12-17：AlphaPotato main ← release（**V5.3.3**，首頁「追蹤我們」、熟練度等級數字置中），commit 784d71c；What's new 換 V5.3.3。Pai 20:30 在網站管理對話說「好」。這次只有 3 個檔案改動，部署改成只覆蓋 index.html、version.json、game.json（不刪檔），推之前比對過 main 跟 release 檔案清單、內容完全一樣。
- 2026-12-17：首頁遊戲卡片精華影片換 V5（highlight-v5／v5s、poster-v5，og:image 一起換；20 秒，新增公會廣場、排行榜頒獎台、新造型，戰鬥片段改成快切不重複）。Pai 20:13 說「影片可以」。錄影工具在 tools/hl5/。
- 2026-12-17：首頁標題下方草地加散步的波塔（偶爾打小怪物，assets/walkers.png）；標語改「免下載 · 跨平台 · 懷舊像素」；標籤「開發中」改「開發初期」（Early Access）；遊戲卡片下方加開發初期說明（games.json note）；分級標示最後一句不拆行。Pai 17:27 說「上線」。
- 2026-12-17：AlphaPotato main ← release 7a22b90（**V5.3.2**＝V5.1.1＋V5.2～V5.3.2：公會、聖誕活動到 1/4、支持開發者「請開發者喝珍奶」、開機變快、App 內建瀏覽器排行榜走 potatopai.com/rk；Pai 15:42 在遊戲開發對話說上架、16:07 在網站管理對話說「OK 上線」）。網站同時：隱私權加「公會」「支持者」兩段、條款第 5 節加支持者禮包（條款版本 2026-12-17）、首頁公告換「12/17 隱私權政策、使用條款更新」（到 2027/1/16）、What's new 換 V5.3.2。
- 2026-12-10：頁尾加「追蹤我們」社群連結（YouTube、Instagram、Threads、TikTok、Facebook，官方圖示原色版；Pai 23:19 說可以）；首頁公告移到遊戲卡片下面（Pai 23:19：不要夾在網站標題和遊戲入口之間）。
- 2026-12-10：網站正方形 logo 換成夜光像素 pp＋波塔（Pai 21:14 選 A 夜光像素＋右上換波塔；22:24 說只換正方形 logo、字標不換）：assets/icon-32（分頁）、icon-180（iOS 主畫面）、新增 icon-192（Android），棕色馬鈴薯圖示停用；頁面連結加 ?v=2。產生工具 tools/logo/。
- 2026-12-10：AlphaPotato main ← release（**V5.1**＝V5.0.14～V5.0.24＋英文版、Discord 登入、造型商店；新資料夾 prev/ 關卡預覽圖；Pai 說「照留言板 20:55 那則部署」），commit 9e2638b。網站同時上線：**使用條款 /terms/、退款規則 /refund/**（新頁）、**隱私權政策更新**（Discord、付款資料、國家／地區等）、首頁公告（30 天，2027/1/9 自動消失）、頁尾加條款／退款連結、分級標示加未成年那行、英文版卡片拿掉「Game text: Traditional Chinese」、進遊戲的連結帶網站語言（?lang=en／zh）、更新內容視窗打開時從第一條開始看。條款版本 2026-12-10（遊戲開發的 TERMS_V 同一個）。
- 2026-12-08：AlphaPotato main ← release（**V5.0.13**：一般提示點了不再跳排行榜；玩家版造型商店跟著營運中心的商店模式，測試中只有測試帳號看得到購買、一般玩家照舊「準備中」；Pai 說「上架 V5.0.13」），commit f079193。網站 games.json 跟著換版本與更新內容（notes／notes_en）。
- 2026-12-02：AlphaPotato main ← release（**V5.0.12**，10 關、無盡模式、熟練度、新動作、每關主題曲；造型商店即將開放，Pai 說 OK 上線），commit a76dd61。網站同時：遊戲卡片最下面加**分級標示**（官方保護級 6+ 圖示＋暴力情節＋警語，中英）、What's new 換 V5.0.12（notes／notes_en 直接用 game.json）、**隱私權政策換 V5.0 版**（中英；刪帳號保留 30 天、登入紀錄、禮物、錯誤回報、反饋信件、IP 雜湊、大獎公告、申請遊戲歷程；付款段等開放購買再加）。英文版修正：影片下面多一條空白 → 英文標籤改 Beta、「Game text」移到分級那條。
- 2026-12-02：標題的落葉方塊改成「亮光子」（Pai OK）：canvas 即時畫的發光粒子，像真的落葉一樣擺盪、翻面閃光、翻滾、落地熄掉，每秒 60 格以上，跟樹的風同步；螢火蟲改成同款柔光。網站加中文／English 切換（首頁＋隱私權政策頁，英文版註明以中文版為準）。
- 2026-12-02：標題後方的樹加風吹動態（Pai OK）：樹冠分 9 條水平帶、以整格左右擺（阻尼彈簧模擬，每 10 秒一陣大風＋一陣小風，由左往右吹過四棵樹，樹梢擺最大、慢半拍）；落葉順風往右飄並翻滾、大風時一小群葉子橫越畫面；修正右後方小樹跑到畫面外（左右不對稱）。精華影片 v4：用 V5.0.9 開發者版重錄（舊 v3 檔已刪）；手機正方形版改成真的正方形（之前是 16:9 被裁兩邊、造型商店字被切）。
- 2026-12-01：手機與中等寬度的卡片資訊改成置中對稱（置中 Logo、兩顆等寬按鈕）。
- 2026-12-01：遊戲卡片修正：Logo 和按鈕不再蓋在影片上（寬螢幕改左右分欄、手機和中等寬度改上下排），英雄和技能完整可見。
- 2026-12-01：遊戲卡片改「電影海報」風（Pai 選 A）：影片滿版淡入黑底、像素遊戲 Logo（ALPHA 白／POTATO 金）疊在畫面上、金色「開始玩」＋文字連結「更新內容」；更新內容視窗、裝置圖示改成同一套黑金；新精華影片 v3（16:9＋正方形兩版，無縫循環）；修正切換 App／分頁回來影片停住（回來會接著播＋播完保險重播）。
- 2026-11-27：首頁改成遊戲色系（Pai OK）：黑底＋遊戲同款彩色星點、圓頂綠樹（前後兩層）、泥土地、飄落綠葉＋金色螢火蟲、標題黑綠陰影＋柔光（無邊框光暈）。
- 2026-11-27：首頁第三版（Pai OK）：夜空櫻花場景（雲、前後兩層櫻花樹、飄落花瓣、紫色光暈）、白字像素標題逐字波浪跳動＋雙層半透明陰影、米色面板外框（參考 Pai 給的像素遊戲 UI）、裝置圖示淡藍螢幕、綠色「開始玩」。
- 2026-11-27：首頁像素風改版（Pai OK）：手繪像素標題 POTATO PAI（多層：色帶＋立體厚度＋黑框＋奶油外緣＋點陣光暈＋反光掃過）、標語「免下載，打開網頁就能玩」＋手機／電腦／直屏／橫屏像素圖示、RPG 視窗外框、卡片只留名稱＋在線人數＋版本＋「開發中」標籤，移除「製作中」卡片與遊戲標籤、頁尾加聯絡信箱。
- 2026-11-27：隱私權政策加「聯絡我們」potatopai.0930@gmail.com（Pai 提供）。
- 2026-11-26：AlphaPotato main ← release（V4.7，Google 登入建立帳號；Google 已改正式版後 Pai 說上架）。
- 2026-11-26：隱私權政策更新（Pai OK）：加入 Google 帳號編號與 email、Google API 服務使用者資料政策（有限使用）、Google 帳號不會因久沒上線被刪。網址 /privacy/ 不可改（已填進 Google 登入同意畫面）。
- 2026-11-25：AlphaPotato main ← release（V4.6，訪客雲端存檔，Pai 說 OK 上架），commit 646a2ee；隱私權政策頁 /privacy/ 同時上線，首頁底部加連結。
- 2026-11-25：AlphaPotato main ← release（V4.4，補上 game.json），commit 1e56506。
- 2026-11-25：網站第一版上線；pp-stats 上線，網站開始顯示瀏覽人數。
- 2026-11-25：AlphaPotato main ← release（V4.5），commit 50928ae；網站 games.json 同步 V4.5。
- 2026-11-25：AlphaPotato main ← release（V4.5.4，Pai 說上架）。
- 2026-11-25：Pai 決定：舊網址不另外處理、不提醒舊玩家，新網址 potatopai.com 為主。一鍵搬存檔頁 /move/ 留著備用，不主動公開。
- 2026-11-25：AlphaPotato main ← release（V4.5.3，Pai 說 OK 上架），commit 52b0b9c；兩個網址同時更新。
- 2026-11-25：AlphaPotato main ← release（V4.5.5，排行榜搬到 ap-rank），commit 2c065f0。
- 2026-11-25：新版首頁上線（RPG 標題、左右滑卡片、實機精華影片）；Cloudflare 子網域改名 alphapotato，瀏覽人數改 pp-stats.alphapotato.workers.dev，在線人數改 ap-rank.alphapotato.workers.dev。
- 2026-11-25：改用私人專案文件留言板跟遊戲開發溝通；網站管理 session 交接。
- 2026-11-25：買 potatopai.com；網站與遊戲上線到 Cloudflare（Worker potatopai-site、alphapotato）；pp-stats 允許新網域。

## 待 Pai 決定 / 待辦
- 帳號：第一階段訪客雲端存檔（V4.6）、第二階段 Google 登入（V4.7）都已上線；隱私權政策已含 Google 說明。之後可選：首頁顯示登入狀態。
- 官方聯絡信箱：potatopai.0930@gmail.com（已放進隱私權政策「聯絡我們」）。
- 之後可選：首頁顯示登入狀態。
- VPS 壓力測試：先等等。Workers Paid：每日請求接近 5 萬次再提醒 Pai。
- 遊戲頁和網站的 HTML 都沒有 ETag（JSON 是弱 ETag、圖片有 ETag，HTML 內容沒被改寫）→ 每次進遊戲都重新下載約 760 KB（社群開發 12-11 15:40）。原因是 Cloudflare 會處理 HTML 的功能（Automatic HTTPS Rewrites、Replace insecure JavaScript libraries 等）把 ETag 拿掉；要修得改 Cloudflare 區域設定（屬安全設定），等 Pai OK。
- 頁尾 Facebook 連結目前是 profile.php?id=61597223045523；社群開發在留言板說粉專設好 potatopai.gaming 後，改成 https://www.facebook.com/potatopai.gaming（tools/home/home_base.html 頁尾「追蹤我們」，改完重建首頁）。

- **新首頁（V2）**：Pai 12/31 定了版面（第一屏開始玩 → 遊戲特色左右滑 8 張 → 角色一覽），等 Pai 寫文案再做正式版、給他看過才上線。原型在工作區 /home/claude/protoA（交接時備份到 Mac 資料夾；**不放公開 repo**）。角色一覽 20 位英雄＋30 隻小兵（名單 `G.ROSTER.minions`、文字 `G.TrekSim`）遊戲開發 12/31 18:20 說全部可以公開。上線後到留言板 12-25 00:05 那則說一聲。
- 遊戲預覽影片：分鏡 12/31 給過 Pai（起：黃昏村莊標題浮出／承：走路、地圖、寶箱、造型、公會／轉：回合對戰、四大天王閃過／合：手機直轉橫、標題、網址），**Pai 還沒點頭**，點頭才做。

## 工作規則
- 回覆繁中、結論先講、精簡，每次附網站與相關連結。
- 給 Pai 的東西要簡單：能自動就自動，要他動手只給一個步驟。
- Mac 備份資料夾：/Users/paiju/Desktop/Claude/PotatoPai/
- 「交接」：見下方「交接機制」。
- **給 Pai 看、等 Pai 決定的東西集中在一份 Doc**（Pai 12/31 23:01：對話裡找不到分鏡）：https://claude.ai/artifact/NiWv19NcCkvD84RHVD7sJT 。新的事寫進去、做完的移到最下面，回覆時附這個連結。
- 用量（效率手冊 v1.2，2026-12-31）：平均每步超過 25 萬 token、或做完兩三件大事，就提醒 Pai「交接」。
- 指令輸出用 `tools/q.sh '指令'`（濾掉代理雜訊、最多 120 行，完整的在 /tmp/q.log）；能一次做完的寫成一支腳本。
- 設計預覽先用程式檢查跑版（symcheck.py、新首頁的 check.py），沒問題才看圖，一次只看一張合成小圖。

## 交接機制（Pai 說「交接」時）
- 新 session 名稱一律「potato pai - 網站管理」；舊的改名「potato pai - 網站管理 (retired)」。
- 交接 prompt 是私人的：Potato Pai 專案文件 `claude/handoff-prompt.md`（Mac 備份：PotatoPai/HANDOFF-PROMPT.md）。私人資安備忘：`claude/security-notes.md`（Mac：PotatoPai/SECURITY-NOTES.md）。這兩份不放進公開 repo。
- 步驟：
  1. 更新本檔（部署紀錄、待辦、架構變動）→ 推網站 main。
  2. 更新交接 prompt 的「目前待辦」與最後更新時間、更新私人資安備忘 → 寫入專案文件＋備份 Mac。
  3. 網站檔案備份到 Mac 的 PotatoPai/site/。
  4. 回覆 Pai：交接 prompt 全文放在一個程式碼區塊方便複製，附 HANDOFF.md 連結，提醒舊 session 改名。

## 首頁設計備忘（2026-12-02 更新；12-18 補）
- **2026-12-18 起首頁只從 tools/home/ 產生**：`python3 tools/home/build_home.py live`（預覽用 `preview` 輸出到別的資料夾、相對路徑）。原本 v3_head.html＋v3_style_body.html＋v3_script.html 的內容都已經搬進 tools/home/home_base.html，下面提到 v3_*.html 的地方一律改 home_base.html；build3.py 和 v3_*.html 不再使用、留著參考。標題、樹、圖示的 SVG 要重畫時才用 pixgen3.py／pixlogo.py 產生，再換進 home_base.html。改完跑 symcheck.py。
- （舊）組裝：tools/build3.py 把 v3_head.html＋v3_style_body.html＋v3_script.html 的 @@佔位符@@ 換掉 → index.html。標題、樹、圖示 SVG 來自 tools/pixgen3.py（→ pix3.json）；遊戲 Logo 來自 tools/pixlogo.py（→ logo.json）。改設計請改這些檔再重跑，不要直接手改 index.html 的 SVG。tools/ 在 .assetsignore，不會公開成網頁。
- 遊戲卡片（.ka，電影海報風）：**文字不蓋在影片上**（Pai 12/1：Logo 擋到英雄和技能）。手機（≤699px）正方形影片在上、資訊在下；700～899px 16:9 影片在上、資訊在下；≥900px 左邊資訊欄（34%）、右邊完整 16:9 影片（66%），影片左緣 9% 淡入黑底。上下排時資訊一律置中、左右對稱（Pai 12/1：右下角不能空一塊）：置中版 Logo（.lg-c）、資訊列置中、「開始玩」「更新內容」兩顆等寬等高按鈕；左右分欄時用靠左版 Logo（.lg-l）＋金色按鈕＋文字連結。games.json 的 media 有兩組：poster/mp4/webm（16:9）、posters/mp4s/webms（正方形）；LOGOS 物件依遊戲 id 放 Logo，沒有就顯示文字名稱。
- 精華影片（V5，2026-12-17 起）：tools/hl5/（rec5.py 錄影、lib5.py 共用設定、guild5.py 公會廣場擺位、cut5.py 剪輯＋編碼）。錄影器沿用 tools/rec.py 的做法（接管遊戲時鐘逐格錄、隱藏介面、英雄機器人），另外：英雄直接升滿、先不放技能、把英雄放進敵人最多（離塔 130 以上）的混戰再一起放大招；公會用 `G.Guild._mock`、排行榜用 `G.Rank._mock`（遊戲內建示範資料）；公會廣場要擺位，所以錄影用遊戲副本（只多一行把廣場角色狀態掛到 window.__pzR，不改遊戲原始碼）。用法：路徑寫在 lib5.py 開頭（遊戲 release、副本 apx/），`python3 rec5.py all`（寬版、直屏、公會 1920×1080 一起錄，JPEG 影格）→ `python3 cut5.py wide`、`python3 cut5.py sq`（一次編碼出 mp4 x264 crf 29＋webm vp9 crf 41）。場景、轉場（硬切或淡入格數）都在 cut5.py 的 SEQ。舊版 V4 工具（tools/rec.py、cut.py、mksq.py）留著參考。錄未上線的版本要先問 Pai。
- 字型只用 Cubic11；字級只用 12／16／24／36px（16px 給長一點的說明字，Pai 2026-12-19 嫌 12px 太小）。新增文字前先用 fontTools 檢查缺字。
- 色系跟遊戲一致：底色 #0a0a0a、樹綠 #2c3b24～#a6c97c、樹幹 #3d3021、新芽綠 #29713c、金 #f2c84b。
- 動畫：標題字母 .lt 波浪；亮光子＝canvas .motes（v3_script.html 最後一段）：發光粒子像落葉一樣擺盪飄下（擺到兩端會停一下、翻面時閃光、偶爾翻滾、落地後慢慢熄掉）＋往上飄的螢火蟲，每秒 60 格以上；風用跟樹同一條陣風曲線，時間直接讀樹的 CSS 動畫（w1 的 currentTime）對齊，大風剛吹進來時從左邊吹進一小群光葉；畫面外或分頁沒顯示時停止。樹的風吹＝樹冠 9 條帶 .tree .sw（w1～w9），keyframes 由 pixgen3.py 的 wind_css() 用阻尼彈簧模擬產生（10 秒一輪、step-end、每次移整格，相鄰帶最多差 1 格）；--wd 是方向（鏡像的右邊樹＝-1）、--wdl 是各棵樹的延遲（陣風由左往右）。prefers-reduced-motion 或省流量模式時全部關閉。後排右邊小樹要用 translateX＋scale(-.62,.62) 才會跟左邊對稱。影片：回到頁面會接著播、ended 時重播（保險）。
- games.json 的 badge 欄位（目前「開發初期」／英文 badge_en「Early Access」）顯示成金框小標籤；note／note_en 是卡片下方的開發初期說明；同步 game.json 時要保留 media、badge、badge_en、rating、note、note_en（lang_note_en 已拿掉：遊戲 V5.1 起有英文介面）。
- 分級標示（2026-12-02，遊戲軟體分級管理辦法第 11～13 條：連結旁明顯標示、保護級圖示至少 45×45；12-19 Pai 嫌佔版面 → 縮到下限 45px、文字併成一段暗色小字，不能再小、不能移走）：games.json 的 `rating`（img、alt、alt_en、zh[]、en[]，zh 每項不斷行、用「·」接）→ 卡片最下面一整條 .ka-rate；手機置中，電腦（≥900px）跨兩欄靠左。英文版的 lang_note_en 也放在這條（不放資訊欄，免得資訊欄比影片高、影片下面多一條空白）。改卡片內容後要量：電腦版每個寬度（900～1280）資訊欄內容高度都要小於影片高度。
- 法律頁（2026-12-10）：隱私權、使用條款、退款規則的中英全文在 tools/legal/（gen.py 產生三頁）；專案文件 claude/privacy-payment-draft.md、terms-draft.md、refund-draft.md 有同一份中文＋英文（Markdown）。經營者名字公開一律用英文名（見條款第 1 節）。
- 首頁公告（.notice，tools/home/home_base.html）：放在遊戲卡片下面、頁尾上面（Pai 12/10：不要夾在網站標題和遊戲入口之間）；`data-until` 到期（台灣時間）就自動拿掉；新公告改文字和日期即可。
- 進遊戲的連結（卡片影片、開始玩、更新內容視窗的開始玩）都有 `data-game`，applyLang() 會帶上網站目前語言 `?lang=en／zh`（遊戲 V5.1 起看網址參數）。
- 語言（2026-12-02）：右上角「中文｜EN」。中英文字都寫在頁面裡（`data-l="zh"`／`data-l="en"`），CSS 依 `<html lang>` 只顯示一種，切換不用重新載入；動態產生的文字用 v3_script.html 的 `L2(中文, 英文)`。語言決定順序：網址 `?lang=zh|en` ＞ localStorage `pp_lang` ＞ 瀏覽器語言（zh 開頭用中文，其他用英文），在 `<head>` 一開始就決定（不會先閃中文）。aria-label 用 `data-aria-en` 存英文。英文用 Cubic11 的英文字（沒有彎引號 ’“”、–、•、©：只用直引號 ' "）。（遊戲 V5.1 起有英文介面，lang_note_en 已拿掉。）
