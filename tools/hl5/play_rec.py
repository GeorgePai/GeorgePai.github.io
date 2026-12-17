import sys, json, os, shutil; sys.path.insert(0, '.')
from lib5 import *
# 實機三種玩法短片：保留遊戲介面，6 秒、30fps
OUT = os.environ.get('OUT', '/home/claude/intro/play')
CLIPS = {
  'port': {"w": 540, "h": 960, "mobile": True, "args": [7, "splashleafy", "splash_lg", "seraph", 50, 1.0, {"exp0": 99999, "park": True, "tp": True}]},
  'land': {"w": 960, "h": 444, "mobile": True, "args": [2, "spearleafy", "spear_lg", "leaf", 50, 1.0, {"exp0": 99999, "park": True, "tp": True}]},
  'desk': {"w": 960, "h": 540, "args": [5, "cannonleafy", "cannon_gd", "diamond", 50, 1.0, {"exp0": 99999, "park": True, "tp": True}]},
}
names = sys.argv[1].split(',') if len(sys.argv) > 1 else list(CLIPS)
with sync_playwright() as p:
    b = browser(p)
    for n in names:
        c = CLIPS[n]; d = f'{OUT}/{n}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
        pg = page(b, c['w'], c['h'], mobile=c.get('mobile', False)); pg.evaluate(BOT5)
        pg.evaluate('G.Ach && (G.Ach.notify = () => {}, G.Ach.queueBanner = () => {})')   # 成就橫幅會蓋住畫面，錄影時不跳
        print(n, pg.evaluate(BATTLE5, c['args'])); pg.evaluate('window.__noUI = false'); step(pg, 8)
        for i in range(180): step(pg); shot(pg, f'{d}/{i:04d}.jpg')
        print(n, 'done', pg._errs[:2], flush=True); pg.close()
    b.close()
