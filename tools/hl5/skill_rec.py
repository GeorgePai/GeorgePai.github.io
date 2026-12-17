import sys, json, os, shutil; sys.path.insert(0, '.')
from lib5 import *
# 介紹頁的技能展示：每位英雄每一招一段，3 秒、30fps、640×360
OUT = '/home/claude/intro/skills'
STAGE = {'leafy': 1, 'quickleafy': 2, 'spearleafy': 7, 'splashleafy': 5, 'muscleleafy': 1, 'eliteleafy': 7,
         'elitequickleafy': 8, 'elitespearleafy': 3, 'cannonleafy': 5, 'berserkerleafy': 8, 'necroleafy': 1}
# 乾淨的展示場：停止出兵、清掉其他單位，英雄站在離塔遠的空地，前方擺幾隻打不死的敵人
SETUP = r'''([st, nfoe, allies]) => {
  const W = G.W, h = W.hero;
  const kinds = W.units.filter(u => u.alive && u.side === 1 && u.kind === 'creep').map(u => u.name).filter((k, i, arr) => arr.indexOf(k) === i);
  W.waveT = [1e9, 1e9]; W.camps = [];
  W.units = W.units.filter(u => u.static || u === h);
  const [a, b] = W.spawnPt; let best = null, bd = -1;
  for (let f = 0.26; f <= 0.42; f += 0.02) { /* 我方這一半，避開中間的河 */ const x = a[0] + (b[0] - a[0]) * f, y = a[1] + (b[1] - a[1]) * f;
    let m = 1e9; for (const u of W.units) if (u.static) m = Math.min(m, Math.hypot(u.x - x, u.y - y));
    if (m > bd) { bd = m; best = [x, y]; } }
  h.x = h.px = best[0] - 40; h.y = h.py = best[1] + 10; h.cmd = null; h.path = null; h.face = 1;
  const foes = [];
  for (let i = 0; i < nfoe; i++) { const ang = -0.8 + 1.6 * i / Math.max(1, nfoe - 1), r = 84 + 16 * (i % 2);
    const u = W.add(new G.Unit(W, kinds[i % kinds.length], 1, h.x + Math.cos(ang) * r, h.y + Math.sin(ang) * r * 0.75, 3, 'creep'));
    u.st.hp = u.hp = 999999; u.face = -1; foes.push(u); }
  for (let i = 0; i < allies; i++) { const u = W.add(new G.Unit(W, ['leafblower', 'seedshooter', 'twinflower'][i % 3], 0, h.x - 30 - 14 * i, h.y + (i % 2 ? 16 : -14), 3, 'creep')); u.face = 1; }
  G.Render.cam.follow = true; G.Render.cam.x = h.x + 30; G.Render.cam.y = h.y;
  return {at: best.map(Math.round), towerDist: Math.round(bd), kinds};
}'''
ONE = r'''([k, pre]) => { const W = G.W, h = W.hero; window.__hold = true;
  for (const p of pre) { h.mp = h.st.mp; W.trySkill(p); }
  return true; }'''
CASTK = r'''(k) => { const W = G.W, h = W.hero; h.mp = h.st.mp; const r = W.trySkill(k); return r; }'''
jobs = json.loads(sys.argv[1])   # [[hero, k], ...]
with sync_playwright() as p:
    b = browser(p)
    for hero, k in jobs:
        d = f'{OUT}/{hero}_{k}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
        pg = page(b, 640, 360); pg.evaluate(BOT5)
        st = STAGE[hero]
        opt = {"exp0": 99999, "hold": True, "park": True, "tp": True}
        r = pg.evaluate(BATTLE5, [st, hero, 'base', 'none', 24, 2.0, {"exp0": 99999, "hold": True, "park": True}])
        r = pg.evaluate(SETUP, [st, 5, 3 if hero == 'necroleafy' else 0]); step(pg, 4)
        pre = []
        if hero == 'necroleafy' and k == 2:
            pre = [1]   # 分身術要先有召喚物：先放血契支配
        if pre:
            pg.evaluate(ONE, [k, pre]); step(pg, 60)
        res = None
        for i in range(90):
            if i == 9: res = pg.evaluate(CASTK, k)
            pg.evaluate('G.Render.cam.zoom = 2.0'); step(pg); shot(pg, f'{d}/{i:04d}.jpg')
        print(hero, k, r, res, pg._errs[:1], flush=True); pg.close()
    b.close()
