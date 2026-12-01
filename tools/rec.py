# Frame-stepped gameplay recorder for the Potato Pai homepage highlight video.
# Takes over the game's clock (performance.now + requestAnimationFrame), drives the hero with a bot,
# hides the HUD, and saves exact 30fps PNG frames per scene.  Usage: python3 rec.py <scene|all>
import sys, os, json, shutil
from playwright.sync_api import sync_playwright

HTML = 'file://' + os.environ['GAME_HTML']   # 遊戲 build 出來的 index.html（絕對路徑）
VW, VH = int(os.environ.get('VW', 960)), int(os.environ.get('VH', 540))
OUT = os.environ.get('OUT', '/home/claude/rec/frames')
FPS = 30

INIT = r'''(() => {
  let vt = 0; const q = [];
  performance.now = () => vt;
  window.requestAnimationFrame = cb => { q.push(cb); return q.length; };
  window.__step = ms => { vt += ms; if (window.G) G.lastIn = vt; const c = q.splice(0); for (const f of c) f(vt); };
  let s = 20261201; Math.random = () => { s = (s * 1664525 + 1013904223) % 4294967296; return s / 4294967296; };
})();'''

SETUP = r'''(() => {
  localStorage.clear(); localStorage.setItem('ap_dev', '0');
  localStorage.setItem('ap_coach', JSON.stringify({ team: 1, rank: 1, save: 1, stages: 1 }));
  G.Team.v = null; G.Team.get(); G.Team.setDev(true);
  G.Ach.P().games = 9;
  if (G.Intro && G.Intro.skip) G.Intro.skip();
  G.UI.goTitle();
  G.Shop = G.Shop || {};
  G.Shop.ownS = G.SKINS.map(s => s.id).concat((G.MSKINS || []).map(s => s.id));
  G.Shop.own = G.WINGS.map(w => w.id);
  const ou = G.UI.draw;
  G.UI.draw = function (dt) {
    if (window.__noUI) { const u = G.Render.uctx; u.clearRect(0, 0, u.canvas.width, u.canvas.height); G.Render.hi = []; return; }
    return ou.call(this, dt);
  };
  window.__bot = { t: 0 };
  return 'ok';
})()'''

# Start a battle with a hero, legend skin, wing and minion skins; fast-forward `ff` seconds with the bot.
BATTLE = r'''(([stage, hero, skin, wing, ff, zoom]) => {
  const T = G.Team.get(); T.hero = Math.max(0, G.HEROES.findIndex(x => x.name === hero));
  if (G.Mastery) G.Mastery.equip(hero, skin);
  if (G.Cos) G.Cos.equip(wing);
  if (G.MSkin) { const used = {}; for (const s of G.MSKINS) if (!used[s.h]) { used[s.h] = 1; G.MSkin.equip(s.h, s.id); } }
  G.UI.start(stage);
  window.__noUI = true;
  const W = G.W; W.__z = zoom;
  for (let i = 0; i < ff * 60 && !W.over; i++) { window.__tick(1 / 60); W.update(1 / 60); }
  if (W.endless) for (let i = 0; i < 60 * 90 && !(W.eW.ph === 'fight' && W.eW.ft > 14); i++) { window.__tick(1 / 60); W.update(1 / 60); }
  G.Render.cam.follow = true; if (W.hero) { G.Render.cam.x = W.hero.x; G.Render.cam.y = W.hero.y; }
  G.Render.cam.zoom = zoom;
  return { hero: W.hero && W.hero.name, t: Math.round(W.time), over: W.over ? W.over.why : null };
})'''

BOT = r'''(() => {
  window.__tick = dt => {
    const W = G.W, h = W && W.hero, B = window.__bot; if (!h) return;
    h.hp = h.st.hp;                                           // 錄影用：英雄不會倒
    if ((B.t -= dt) > 0) return; B.t = 0.2;
    while (W.autoLevel && W.autoLevel());
    if (h.pp > 0 && G.POT) for (const it of G.POT) if (W.canPot(it.id)) { W.upPot(it.id); break; }
    if (W.endless && G.Build && (W.eBuild > 0 || W.eParts > 0)) G.Build.bot(W);
    const c = W.holy && W.holy[0];
    let e = W.nearestEnemy(h, W.endless ? 340 : 420);
    if (e) { for (let k = 0; k < h.skills.length; k++) W.trySkill(k); if (!h.cmd || h.cmd.t !== e) W.cmdAttack(e); }
    else if (W.endless && c) { if (G.d2(h.x, h.y, c.x, c.y) > 200 * 200) W.cmdMove(c.x, c.y + 40, true); }
    else { const f = W.nearestEnemy(h, 9000); if (f) W.cmdMove(f.x, f.y, true); }
  };
})()'''

def scene(pg, name, frames, setup_js, args=None, ui=False):
    d = os.path.join(OUT, name); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    r = pg.evaluate(setup_js, args) if args is not None else pg.evaluate(setup_js)
    pg.evaluate(f'window.__noUI = {"false" if ui else "true"}')
    if ui:
        for _ in range(50): pg.evaluate('__step(1000/60)')
    cyc = ['leafy_lg', 'eq_lg', 'cannon_lg', 'necro_lg', 'splash_lg']
    for i in range(frames):
        if ui and i and i % 24 == 0: pg.evaluate(f"G.CosUI.openWardrobe('hero', '{cyc[(i // 24) % len(cyc)]}')")
        pg.evaluate('(() => { if (window.__tick && G.UI.screen === "battle") window.__tick(1/30); __step(1000/60); __step(1000/60); })()')
        pg.locator('#game').screenshot(path=f'{d}/{i:04d}.png')
    print(name, frames, r, flush=True)

SCENES = {
  'farm':    (95, BATTLE, [1, 'elitequickleafy', 'eq_lg', 'phoenix', 14, 1.3]),
  'bamboo':  (95, BATTLE, [3, 'splashleafy', 'splash_lg', 'seraph', 22, 1.3]),
  'endless': (125, BATTLE, [11, 'cannonleafy', 'cannon_lg', 'diamond', 150, 0.85]),
  'storm':   (95, BATTLE, [9, 'necroleafy', 'necro_lg', 'phoenix', 18, 1.3]),
  'abyss':   (100, BATTLE, [10, 'berserkerleafy', 'berserk_lg', 'diamond', 58, 1.3]),
  'desert':  (90, BATTLE, [5, 'spearleafy', 'spear_lg', 'seraph', 16, 1.3]),
}
WARD = r'''(() => { window.__noUI = false; G.UI.goTitle(); if (G.Menus.devAsk) G.Menus.devAsk(false); G.Menus.ui.go('team'); G.CosUI.openWardrobe('hero', 'leafy_lg'); return G.UI.screen; })()'''

def main():
    want = sys.argv[1] if len(sys.argv) > 1 else 'all'
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
        for name, spec in list(SCENES.items()) + [('wardrobe', (96, WARD, None))]:
            if want != 'all' and name not in want.split(','): continue
            pg = b.new_page(viewport={'width': VW, 'height': VH}); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.add_init_script(INIT); pg.goto(HTML)
            for _ in range(90): pg.evaluate('__step(1000/60)')
            pg.evaluate(SETUP); pg.evaluate(BOT)
            frames, js, args = spec
            scene(pg, name, frames, js, args, ui=(name == 'wardrobe'))
            if errs: print('PAGEERR', name, errs[:2])
            pg.close()
        b.close()
main()
