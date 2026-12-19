# 首頁＝首頁本體（home_base.html）＋ Alpha Potato 展示區（tpl.html：玩法、英雄、技能、戰場、公會、桌布）合成同一頁 → 網站的 index.html
# Pai 2026-12-18：展示直接放首頁，滑下去就看得到全部（不要藏在「了解更多」）。
# ★ 改首頁：首頁本體（標題、遊戲卡片、公告、頁尾、背景音樂）改 home_base.html；展示區改 tpl.html／page_data.json → 再跑這支。不要直接改 index.html（下次重建會被蓋掉）
# 用法（在網站 repo 根目錄）：python3 tools/home/build_home.py live      → index.html（展示區素材在 /games/alphapotato/media/）
#                             python3 tools/home/build_home.py preview   → /home/claude/homeprev/index.html（預覽，素材放同一層）
# 改完跑 python3 tools/home/symcheck.py <資料夾>：13 種寬度 × 中英文檢查「該置中的有沒有歪、每列左右留白、同排格子寬度」
import json, os, re, sys
mode = sys.argv[1]
TOOLS = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(os.path.dirname(TOOLS))
home = open(f'{TOOLS}/home_base.html').read()
assert 'id="ap"' not in home, 'home_base.html 應該是沒有展示區的首頁本體'
tpl = open(f'{TOOLS}/tpl.html').read()
logo = open(f'{TOOLS}/logo.html').read()
logo_c = logo[logo.find('<span class="lg-c">') + len('<span class="lg-c">'):]
logo_c = logo_c[:logo_c.rfind('</span>')]
data = json.load(open(f'{TOOLS}/page_data.json'))
M = 'media/' if mode == 'preview' else '/games/alphapotato/media/'

# ---------- CSS：展示區的樣式全部包在 #ap 底下，不影響首頁原本的樣式 ----------
css = tpl[tpl.index('<style>') + 7:tpl.index('</style>')]
css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
def blocks(s):
    out, i, depth, start = [], 0, 0, 0
    while i < len(s):
        if s[i] == '{':
            if depth == 0: pre, bstart = s[start:i].strip(), i + 1
            depth += 1
        elif s[i] == '}':
            depth -= 1
            if depth == 0: out.append((pre, s[bstart:i])); start = i + 1
        i += 1
    return out
DROP = re.compile(r'^(\*|html|body|\.sr|\.lang|\.top|\.home|\.sec-nav|\.prog|\.hero|\.tag|\.pitch|\.cta|\.rate|footer|\.dot|\.cr|\.copy|\.follow|\.fl|html:not|html\[lang="en"\] \.tag|html\[lang="en"\] \.lang)')
def scope_sel(sel):
    sel = sel.strip()
    if sel == ':root': return '#ap'
    if sel.startswith('html'):
        h, rest = sel.split(' ', 1)
        return f'{h} #ap {rest}'
    return '#ap ' + sel
def rule(pre, body):
    sels = [x for x in pre.split(',')]
    if all(DROP.match(x.strip()) for x in sels): return ''
    sels = [scope_sel(x) for x in sels if not DROP.match(x.strip())]
    return ','.join(sels) + '{' + body.strip() + '}'
out = []
for pre, body in blocks(css):
    if pre.startswith('@font-face'): continue
    if pre.startswith('@media'):
        if 'prefers-reduced-motion' in pre: continue
        inner = ''.join(rule(p, b) for p, b in blocks(body))
        if inner: out.append(pre + '{' + inner + '}')
    else:
        r = rule(pre, body)
        if r: out.append(r)
AP_CSS = '\n'.join(out).replace('.rule', '.ap-rule')
AP_CSS = '''
/* ===== Alpha Potato 展示區（玩法、英雄、戰場、公會、桌布）：樣式都包在 #ap 底下 ===== */
html{scroll-behavior:smooth;scroll-padding-top:100px}
@media (min-width:900px){html{scroll-padding-top:68px}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
#ap{width:100%;font-family:var(--px);font-size:12px;line-height:1.75;color:var(--paper);-webkit-font-smoothing:none;-moz-osx-font-smoothing:unset}
''' + AP_CSS + '''
/* 捲到展示區才出現的頂部列：遊戲名＋章節＋開始玩，下面一條金色捲動進度 */
#ap .apbar{position:fixed;left:0;right:0;top:0;z-index:50;background:#0a0a0a;border-bottom:2px solid var(--line);transform:translateY(-110%);visibility:hidden;transition:transform .2s,visibility .2s}
#ap .apbar.show{transform:none;visibility:visible}
#ap .apbar-in{display:grid;grid-template-columns:auto 1fr auto auto;align-items:center;gap:6px 10px;max-width:1200px;margin:0 auto;padding:calc(8px + env(safe-area-inset-top)) var(--pad) 8px}
#ap .apbar-t{grid-column:1;grid-row:1;color:#fff;white-space:nowrap}
#ap .apnav{grid-column:1/-1;grid-row:2;display:grid;grid-template-columns:repeat(5,1fr);margin:0 calc(var(--pad)*-1) -8px;border-top:2px solid var(--line)}
#ap .apnav a{display:flex;align-items:center;justify-content:center;height:36px;text-decoration:none;color:#a9a294;white-space:nowrap}
#ap .apnav a.cur{color:var(--gold);box-shadow:inset 0 -2px 0 var(--gold)}
#ap .apbar .snd{grid-column:3;grid-row:1;width:36px;height:36px}
#ap .apbar .btn{grid-column:4;grid-row:1;height:36px;padding:0 16px;font-size:12px}
@media (min-width:900px){#ap .apbar-in{gap:6px 16px;padding:calc(10px + env(safe-area-inset-top)) var(--pad) 10px}#ap .apnav{grid-column:2;grid-row:1;display:flex;justify-content:center;gap:28px;margin:0;border:0}}
#ap .apbar .prog{position:absolute;left:0;bottom:-2px;height:2px;width:100%;background:var(--gold);transform-origin:0 0;transform:scaleX(0)}
@media (prefers-reduced-motion:reduce){#ap .apbar{transition:none}}
/* ===== 展示區結束 ===== */
'''

# ---------- HTML：展示區（從「怎麼玩」到結尾的開始玩），外面包一層 #ap ----------
body = tpl[tpl.index('<section class="sec" id="play">'):tpl.index('</main>')].rstrip()
body = body.replace('class="rule"', 'class="ap-rule"')
BAR = '''<nav class="apbar" aria-label="Alpha Potato"><div class="apbar-in">
    <span class="apbar-t">Alpha Potato</span>
    <div class="apnav"><a href="#play"><span data-l="zh">玩法</span><span data-l="en">Gameplay</span></a><a href="#heroes"><span data-l="zh">英雄</span><span data-l="en">Heroes</span></a><a href="#stages"><span data-l="zh">戰場</span><span data-l="en">Stages</span></a><a href="#guild"><span data-l="zh">公會</span><span data-l="en">Guilds</span></a><a href="#walls"><span data-l="zh">桌布</span><span data-l="en">Wallpapers</span></a></div>
    SND_BTN
    <a class="btn gold px fx" href="/AlphaPotato/" data-game><span data-l="zh">開始玩</span><span data-l="en">Play</span></a>
  </div><i class="prog" aria-hidden="true"></i></nav>'''
m_snd = re.search(r'<button class="snd".*?</button>', home)
BAR = BAR.replace('SND_BTN', m_snd.group(0) if m_snd else '')
AP_HTML = f'\n<div id="ap">\n{BAR}\n{body}\n</div>\n'
AP_HTML = AP_HTML.replace('{{LOGO}}', logo_c).replace('{{M}}', M)

# ---------- JS：展示區的程式包成一個函式，不跟首頁的變數打架；語言跟著首頁的切換走 ----------
js = tpl[tpl.index('<script>\nconst D') + 8:tpl.rindex('</script>')]
def cut(s, a, b):   # 拿掉從 a 開始到 b（含）的那段
    i = s.index(a); j = s.index(b, i) + len(b); return s[:i] + s[j:]
js = cut(js, 'document.querySelector(".lang").addEventListener', '});\n')
js = cut(js, '// 首屏影片', '})();\n')
js = cut(js, '// 章節導覽', '})();\n')
js = js.replace('document.querySelectorAll("[data-aria-en]")', 'document.querySelectorAll("#ap [data-aria-en]")').replace('document.querySelectorAll("[data-alt-en]")', 'document.querySelectorAll("#ap [data-alt-en]")')
js = js.replace('  document.querySelectorAll(".lang [data-set]").forEach(b => b.setAttribute("aria-pressed", String((b.dataset.set === "en") === isEN())));\n', '')
js = js.replace('document.querySelectorAll("a[data-game]")', 'document.querySelectorAll("#ap a[data-game]")')
NAV = '''// 頂部列：捲到展示區才出現；目前所在章節變金色＋捲動進度
(() => {
  const ap = document.getElementById("ap"), bar = ap.querySelector(".apbar"), prog = bar.querySelector(".prog");
  const links = [...bar.querySelectorAll(".apnav a")], secs = links.map(a => document.querySelector(a.getAttribute("href")));
  const f = () => {
    const top = ap.getBoundingClientRect().top + scrollY, h = document.documentElement.scrollHeight - innerHeight;
    bar.classList.toggle("show", scrollY > top - 80);
    prog.style.transform = `scaleX(${h > 0 ? Math.min(1, scrollY / h) : 0})`;
    const y = scrollY + innerHeight * .35; let k = -1; secs.forEach((s, i) => { if (s.getBoundingClientRect().top + scrollY <= y) k = i; });
    links.forEach((a, i) => a.classList.toggle("cur", i === k));
  };
  addEventListener("scroll", f, {passive: true}); addEventListener("resize", f); f();
})();
'''
js = js.replace('// 技能說明裡的強調字', NAV + '\n// 技能說明裡的強調字')
js = js.replace('{{DATA}}', json.dumps(data, ensure_ascii=False, separators=(',', ':'))).replace('{{M}}', M).replace('{{V}}', '')
js = js.replace('relang.forEach(f => f());', '''relang.forEach(f => f());
// 首頁右上角切換語言時（改 <html lang>），展示區跟著換
new MutationObserver(() => relang.forEach(f => f())).observe(document.documentElement, {attributes: true, attributeFilter: ["lang"]});''')
AP_JS = '<script>\n/* Alpha Potato 展示區 */\n(() => {\n' + js.strip() + '\n})();\n</script>\n'

assert '{{' not in AP_CSS + AP_HTML + AP_JS, re.findall(r'\{\{[A-Z]+\}\}', AP_CSS + AP_HTML + AP_JS)
out = home.replace('</style>', AP_CSS + '</style>', 1)
anchor = '<main id="games" aria-label="遊戲" data-aria-en="Games"></main>\n'
assert anchor in out
out = out.replace(anchor, anchor + AP_HTML, 1)
i = out.rindex('</body>')
out = out[:i] + AP_JS + out[i:]
if mode == 'preview':
    out = out.replace('"/assets/', '"assets/').replace('url(/assets/', 'url(assets/').replace('fetch("/games.json"', 'fetch("games.json"')
    out = out.replace('href="/', 'href="https://potatopai.com/').replace('"https://potatopai.com/AlphaPotato/?lang=" + q', '"https://potatopai.com/AlphaPotato/?lang=" + q')
    out = out.replace('a.href = "/AlphaPotato/?lang="', 'a.href = "https://potatopai.com/AlphaPotato/?lang="')
    dst = '/home/claude/homeprev/index.html'
else:
    dst = f'{SITE}/index.html'
open(dst, 'w').write(out)
print('ok', dst, len(out))
