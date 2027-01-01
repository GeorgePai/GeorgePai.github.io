首頁（2027-01-01 起）：改文字、版面改 page.html（版型）或 make.py（中英文、頁尾、共用程式），再跑 make.py <資料夾> live 產生 index.html 和 games/alphapotato/home/。
chk.py＝中英 × 10 種寬度檢查排版；live.py＝用本機檔案當 potatopai.com 跑一次。playcheck.py＝模擬手機不准影片自動播放等五種狀況，預覽影片和角色短片都要自己播。clickable.py＝每個按鈕真的點得到（特效層要 pointer-events:none）。fr.py、gen.py＝倒角框和六角框；brand.py＝左上角字標；soil.py＝土的圖。素材原檔在備份的 protoA、v2。tools/home 裡只有 home_base.html 還要用（公告到期日、社群連結、人數的程式從那裡拿），其他是舊首頁的工具。
推上線以前：npm i ignore 後在 repo 根目錄跑 node tools/home2/ignore_check.cjs，看哪些檔案會公開（.assetsignore 不分大小寫，資料夾名字前面要加 /，不然同名的子資料夾也會被擋）。上線以後：用瀏覽器把頁面上每個檔案抓一次，全部要是 200。
