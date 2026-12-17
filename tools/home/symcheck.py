# 對稱／置中檢查：很多寬度 × 中英文，找出「應該置中卻偏一邊」的東西（排版大忌：歪、不對稱）
# 用法：python3 symcheck.py <資料夾> [port]
import sys, subprocess, time, json
from playwright.sync_api import sync_playwright
root = sys.argv[1]; port = sys.argv[2] if len(sys.argv) > 2 else '8870'
srv = subprocess.Popen([sys.executable, '-m', 'http.server', port, '-d', root], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
CHECK = r'''() => {
  const bad = [], cx = r => (r.left + r.right) / 2, R = e => e.getBoundingClientRect();
  const near = (a, b, tag) => { if (Math.abs(a - b) > 1) bad.push(tag + ' 偏 ' + (a - b).toFixed(1) + 'px'); };
  // 1) 置中排的區塊：每個子元素的中心要對齊容器中心
  const groups = [['#ap .way', '.dev,.mon,.stand,h3,figcaption'], ['#ap .mon', '.dev,.stand'], ['#ap .sh', 'h2,.ap-rule,p'], ['#ap .end', '.logo,p,.btn'],
                  ['#ap .stagebox', 'canvas,.skin-t,.skin-n'], ['#ap .wall', 'a.thumb,figcaption,.dl'], ['#ap .sname', ':scope'], ['.hero-text', '.pitch,.rule,.devices']];
  for (const [gs, cs] of groups) document.querySelectorAll(gs).forEach((g, i) => {
    const c = cx(R(g)); if (!R(g).width) return;
    g.querySelectorAll(cs).forEach(e => { if (e.closest(gs) !== g && cs !== ':scope') return; const r = R(e); if (r.width && r.height) near(cx(r), c, gs + '#' + i + ' ' + ((typeof e.className === 'string' ? e.className : (e.className && e.className.baseVal)) || e.tagName)); });
  });
  // 2) 換行排的按鈕列：每一列左右留白要一樣
  for (const gs of ['#ap .picker', '#ap .sgrid', '#ap .walls', '#ap .ways', '#ap .skins', '.devices']) document.querySelectorAll(gs).forEach(g => {
    const gr = R(g), rows = {};
    [...g.children].forEach(e => { const r = R(e); if (!r.width) return; const k = Math.round(r.top); (rows[k] = rows[k] || []).push(r); });
    for (const k in rows) { const rs = rows[k]; const L = Math.min(...rs.map(r => r.left)) - gr.left, Rr = gr.right - Math.max(...rs.map(r => r.right)); near(L, Rr, gs + ' 列@' + k + ' 左右留白'); }
  });
  // 3) 同一列的格子寬度要一樣（不對稱的粗細）
  for (const gs of ['#ap .picker', '#ap .sgrid', '#ap .skins', '#ap .dl', '#ap .apnav']) document.querySelectorAll(gs).forEach(g => { if (getComputedStyle(g).display !== 'grid' && gs === '#ap .apnav') return;
    const ws = [...g.children].map(e => R(e).width).filter(w => w); if (ws.length && Math.max(...ws) - Math.min(...ws) > 1) bad.push(gs + ' 格子寬度不一 ' + ws.map(w => w.toFixed(0)).join('/'));
  });
  return bad;
}'''
WIDTHS = [(360, 780), (375, 812), (390, 844), (414, 896), (430, 932), (600, 900), (700, 900), (768, 1024), (812, 375), (932, 430), (1024, 768), (1280, 720), (1440, 900)]
total = 0
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for lang in ['zh', 'en']:
        for w, h in WIDTHS:
            mob = w < 1000 and h != 768
            pg = b.new_page(viewport={'width': w, 'height': h}, is_mobile=mob, has_touch=mob); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:150]))
            pg.goto(f'http://localhost:{port}/index.html?lang={lang}'); pg.wait_for_timeout(1200)
            for y in range(0, 14000, 900): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(60)
            pg.wait_for_timeout(400)
            bad = pg.evaluate(CHECK); total += len(bad)
            if bad or errs: print(lang, w, h, bad[:12], errs)
            pg.close()
    b.close()
srv.terminate()
print('total', total)
