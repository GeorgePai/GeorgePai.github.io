import sys, os, shutil; sys.path.insert(0, '.')
from lib5 import *
# 單手模式短片（V5.5 起）：手機直向、開 AUTO，英雄只負責走，普攻和技能由遊戲自動放；保留遊戲介面，6 秒 30fps
OUT = os.environ.get('OUT', '/home/claude/intro/play')

# 單手模式機器人：只用搖桿走位（朝敵人靠近，到了就繞著打），普攻、技能全交給遊戲的 AUTO
JOYBOT = r"""(() => {
  const C = G.Ctl; let ph = 0, side = 1;
  window.__tick = dt => {
    const W = G.W, h = W && W.hero; if (!h) return;
    h.hp = h.st.hp; while (W.autoLevel && W.autoLevel());
    const e = W.nearestEnemy(h, 600) || W.nearestEnemy(h, 9000); const r = C.rect('joy');
    if (!e) { C.joyEnd(); return; }
    let dx = e.x - h.x, dy = e.y - h.y; const d = Math.hypot(dx, dy) || 1; dx /= d; dy /= d;
    ph += dt; if (ph > 1.6) { ph = 0; side = -side; }
    let vx = dx, vy = dy;
    if (d < 95) { vx = -dy * side + dx * 0.25; vy = dx * side + dy * 0.25; }
    const m = Math.hypot(vx * G.AX, vy * G.AY) || 1, R = r.w / 2 - 6;
    if (!C.J.on) C.joyStart(r.cx, r.cy);
    C.joyMove(r.cx + vx * G.AX / m * R, r.cy + vy * G.AY / m * R);
  };
})()"""
ARGS = [int(os.environ.get('ST', 3)), os.environ.get('HERO', 'necroleafy'), os.environ.get('SKIN', 'necro_lg'), os.environ.get('WING', 'phoenix'), 50, 1.0, {"exp0": 99999, "park": True, "tp": True}]
N = int(os.environ.get('N', 180)); name = 'auto' + os.environ.get('SUF', '')
with sync_playwright() as p:
    b = browser(p); d = f'{OUT}/{name}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    pg = page(b, 540, 960, mobile=True); pg.evaluate(BOT5)
    pg.evaluate('G.Ach && (G.Ach.notify = () => {}, G.Ach.queueBanner = () => {})')
    pg.evaluate('(() => { G.Ach.P().nbDone = 1; G.Newbie.need = () => false; G.Newbie.hintNow = () => null; })()')   # V5.4 起新玩家會被帶去第 1 關、跳操作提示，錄影時關掉
    print('stagego', pg.evaluate('(() => { let i = 0; for (; i < 900 && G.StageGo.active(); i++) __step(1000/60); return [i, G.StageGo.active(), G.UI.screen]; })()'))   # 等新玩家轉場跑完，免得蓋掉錄影的戰場
    print(pg.evaluate('(() => { G.Auto.set(true); return [G.Auto.on(), G.Ctl.get().mode]; })()'))
    print(pg.evaluate(BATTLE5, ARGS))
    pg.evaluate('(() => { window.__noUI = false; window.__hold = true; if (G.Auto.tip) G.Auto.tip = () => {}; })()'); pg.evaluate(JOYBOT); step(pg, int(os.environ.get('PRE', 40)))
    for i in range(N): step(pg); shot(pg, f'{d}/{i:04d}.jpg')
    print(name, 'done', pg._errs[:2], flush=True); b.close()
