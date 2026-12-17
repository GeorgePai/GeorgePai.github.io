# 公會廣場：全畫面廣場（不含右側按鈕面板），成員擺位到營火邊、長椅上，其他人往營火走
GUILD = r'''(hi, keep) => { window.__noUI = false; G.Guild._mock('in', {});
  // keep：只留這幾位成員（{名字: [英雄, 造型, 翅膀, 小兵...]}）——Pai 12-17：寧可少而清楚，不要人多擠成一團
  if (keep) G.Guild.me.mem = G.Guild.me.mem.filter(m => keep[m.name]).map(m => Object.assign({}, m, {lk: keep[m.name]}));
  G.GuildUI.open(); const R = G.Render;
  G.Menus.guild = e => { G.Plaza.draw(e, 0, 0, R.uw, R.uh, G.Guild.me.g, G.Guild.me.mem, {M: G.Menus.ui, key: 'home', hi: hi}); };
  return [R.uw, R.uh]; }'''
ARRANGE = r'''(cfg) => {
  const R = G.Render, g = G.Guild.me.g, {P, G0} = G.GScene.props(R.uw, R.uh, g), ag = window.__pzR.home, now = performance.now() / 1000;
  const seats = []; for (let e = 0; e < 5; e++) { const o = e / 5 * Math.PI * 2 + .4; seats.push([G0.fx + 26 * Math.cos(o), G0.fy + 14 * Math.sin(o), 'fire']); }
  const benches = []; for (const a of P) if (a.kind === 'bench') { benches.push([a.x + 6, a.y + 3, 'bench']); benches.push([a.x + 16, a.y + 3, 'bench']); }
  const A = Object.values(ag).filter(a => a.st !== 'sleep');
  const by = n => A.find(a => a.m.name === n);
  const place = (a, x, y, face) => { a.x = x; a.y = y; a.face = face; a.mins.forEach((m, t) => { m.x = x - face * (9 + 7 * t); m.y = y + t % 2; m.face = face; m.mov = false; }); };
  const out = [];
  (cfg.fire || []).forEach(([n, si, hold, face]) => { const a = by(n); if (!a) return; const s = seats[si]; place(a, s[0], s[1], face || (s[0] < G0.fx ? 1 : -1)); a.st = 'rest'; a.seat = s; a.until = now + hold; out.push(n); });
  (cfg.bench || []).forEach(([n, si, hold]) => { const a = by(n); if (!a || !benches[si]) return; const s = benches[si]; place(a, s[0], s[1], 1); a.st = 'rest'; a.seat = s; a.until = now + hold; out.push(n); });
  (cfg.at || []).forEach(([n, dx, dy, face, hold]) => { const a = by(n); if (!a) return; place(a, G0.fx + dx, G0.fy + dy, face); a.st = 'rest'; a.seat = [G0.fx + dx, G0.fy + dy, 'fire']; a.until = now + hold; out.push(n); });
  (cfg.walk || []).forEach(([n, x, y, tx, ty, sp]) => { const a = by(n); if (!a) return; place(a, x, y, tx < x ? -1 : 1); a.st = 'walk'; a.tx = tx; a.ty = ty; a.sp = sp; a.seat = null; out.push(n); });
  return {fire: [G0.fx, G0.fy], seats: seats.map(s => s.map(v => typeof v === 'number' ? Math.round(v) : v)), benches, names: Object.values(ag).map(a => a.m.name + ':' + a.st + '@' + Math.round(a.x) + ',' + Math.round(a.y)), out, wx: [8, R.uw - 8]};
}'''
EMO = r'''([n, k]) => { const a = Object.values(window.__pzR.home).find(a => a.m.name === n); if (a) a.emo = {k, t0: performance.now() / 1000}; return !!a; }'''
