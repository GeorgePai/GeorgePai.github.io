import os, json
from playwright.sync_api import sync_playwright
REC = open('/home/claude/georgepai.github.io/tools/rec.py').read()
INIT = REC.split("INIT = r'''")[1].split("'''")[0]
SETUP = REC.split("SETUP = r'''")[1].split("'''")[0]
BATTLE = REC.split("BATTLE = r'''")[1].split("'''")[0]
BOT = REC.split("BOT = r'''")[1].split("'''")[0]
HTML = 'file:///home/claude/hl5/apx/index.html' + ('?lang=' + os.environ['GLANG'] if os.environ.get('GLANG') in ('zh', 'en') else '')  # GLANG=en 錄英文介面； 錄影用副本：只多掛 window.__pzR（公會廣場角色狀態），方便擺位
# 錄影期間固定在 1 月 20 日晚上（非聖誕活動期，影片放整年都不違和）
NOWJS = '''(() => { const off = Date.parse("2027-01-20T21:00:00+08:00") - Date.now(); const OD = Date; const dn = OD.now.bind(OD);
  window.Date = class extends OD { constructor(...a) { super(...(a.length ? a : [dn() + off])); } static now() { return dn() + off; } }; })()'''
def page(b, vw, vh, dpr=1, mobile=False):
    pg = b.new_page(viewport={'width': vw, 'height': vh}, device_scale_factor=dpr, is_mobile=mobile, has_touch=mobile); pg._errs = []
    pg.on('pageerror', lambda e: pg._errs.append(str(e)[:200]))
    pg.add_init_script(INIT); pg.add_init_script(NOWJS); pg.goto(HTML)
    for _ in range(90): pg.evaluate('__step(1000/60)')
    pg.evaluate(SETUP); pg.evaluate(BOT)
    pg.evaluate('(() => { const T = G.Team.get(); for (const h of G.HEROES) if (!G.Team.owns(h.name)) G.Team.add && G.Team.add(h.name); G.Team.sanitize = () => {}; return T.owned; })()')
    return pg
def step(pg, n=1):
    pg.evaluate(f'(() => {{ for (let i = 0; i < {n}; i++) {{ if (window.__tick && G.UI.screen === "battle") window.__tick(1/30); __step(1000/60); __step(1000/60); }} }})()')
def shot(pg, path, q=92):
    if path.endswith('.jpg'): pg.locator('#game').screenshot(path=path, type='jpeg', quality=q)
    else: pg.locator('#game').screenshot(path=path)
def browser(p):
    return p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
# V5 戰鬥場景：英雄直接升滿、可選擇保留技能到開錄才放、快轉到敵人夠多的混戰
BATTLE5 = r'''(([stage, hero, skin, wing, ff, zoom, opt]) => {
  opt = opt || {};
  const T = G.Team.get(); T.hero = Math.max(0, G.HEROES.findIndex(x => x.name === hero));
  if (G.Mastery) G.Mastery.equip(hero, skin);
  if (G.Cos) G.Cos.equip(wing);
  if (G.MSkin) { const used = {}; const ms = G.MSKINS.slice(); if (opt.mseed) ms.reverse(); for (const s of ms) if (!used[s.h]) { used[s.h] = 1; G.MSkin.equip(s.h, s.id); } }
  G.UI.start(stage);
  window.__noUI = true; window.__hold = !!opt.hold;
  const W = G.W; const h = W.hero;
  const near = () => { let n = 0; for (const u of W.units || []) if (u.alive && u.side !== 0 && !u.static && G.d2(u.x, u.y, h.x, h.y) < 230 * 230) n++; return n; };
  for (const k in G) { const o = G[k]; if (o && typeof o === 'object' && typeof o.openLv === 'function') { o.openLv = () => {}; o.lvUp = null; } }   // 錄影時不要自動跳出升級面板
  if (opt.exp0) { W.gainExp(h, opt.exp0); while (W.autoLevel && W.autoLevel()); }
  window.__park = !!opt.park;
  let i = 0;
  for (; i < ff * 60 && !W.over; i++) { window.__tick(1 / 60); W.update(1 / 60); }
  if (opt.crowd) for (let j = 0; j < 60 * 60 && near() < opt.crowd; j++) { window.__tick(1 / 60); W.update(1 / 60); i++; }
  if (opt.camp) {
    const c = W.camps.find(c => c.def.unit === opt.camp && c.u && c.u.alive);
    if (c) { const b = c.u; h.x = b.x + (opt.cdx || -70); h.y = b.y + (opt.cdy || 25); h.px = h.x; h.py = h.y; h.cmd = null; h.path = null; window.__tgt = b; window.__boss = b; window.__park = false;
      if (opt.bhp) { b.hp = Math.round(b.st.hp * opt.bhp); } }
  }
  if (opt.tp) {
    let best = null, bn = -1;
    for (const u of W.units) { if (!u.alive || u.side === 0 || u.static || u.kind === 'boss') continue; if (W.units.some(t => t.alive && t.static && G.d2(u.x, u.y, t.x, t.y) < 130 * 130)) continue; let n = 0; for (const v of W.units) if (v.alive && !v.static && G.d2(u.x, u.y, v.x, v.y) < 110 * 110) n++; if (n > bn) { bn = n; best = u; } }
    if (best) { h.x = best.x - 30; h.y = best.y + 10; h.px = h.x; h.py = h.y; h.cmd = null; h.path = null; h.target = null; }
    window.__park = false;
  }
  if (opt.exp) { W.gainExp(h, opt.exp); while (W.autoLevel && W.autoLevel()); for (const e of W.effects) e.t = 99; W.lvFx.length = 0; }
  if (W.endless) for (let j = 0; j < 60 * 90 && !(W.eW.ph === 'fight' && W.eW.ft > (opt.eft || 14)); j++) { window.__tick(1 / 60); W.update(1 / 60); }
  G.Render.cam.follow = true; G.Render.cam.x = h.x; G.Render.cam.y = h.y; G.Render.cam.zoom = zoom;
  return { hero: h.name, lv: h.level, t: Math.round(W.time), near: near(), over: W.over ? W.over.why : null };
})'''
BOT5 = r'''(() => {
  window.__tick = dt => {
    const W = G.W, h = W && W.hero, B = window.__bot; if (!h) return;
    h.hp = h.st.hp; if (window.__mp) h.mp = h.st.mp;
    if (window.__park) { h.cmd = null; return; }
    if ((B.t -= dt) > 0) return; B.t = 0.2;
    while (W.autoLevel && W.autoLevel());
    if (h.pp > 0 && G.POT) for (const it of G.POT) if (W.canPot(it.id)) { W.upPot(it.id); break; }
    if (W.endless && G.Build && (W.eBuild > 0 || W.eParts > 0)) G.Build.bot(W);
    const c = W.holy && W.holy[0];
    let e = window.__tgt && window.__tgt.alive ? window.__tgt : W.nearestEnemy(h, W.endless ? 340 : 420);
    if (e) { if (!window.__hold) for (let k = 0; k < h.skills.length; k++) W.trySkill(k); if (!h.cmd || h.cmd.t !== e) W.cmdAttack(e); }
    else if (W.endless && c) { if (G.d2(h.x, h.y, c.x, c.y) > 200 * 200) W.cmdMove(c.x, c.y + 40, true); }
    else { const f = W.nearestEnemy(h, 9000); if (f) W.cmdMove(f.x, f.y, true); }
  };
})()'''
CAST = r'''(() => { const W = G.W, h = W.hero; window.__hold = false; h.mp = h.st.mp; const r = []; for (let k = h.skills.length - 1; k >= 0; k--) { h.mp = h.st.mp; r.push(W.trySkill(k)); } return r; })()'''
