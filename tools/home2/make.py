# 新首頁：python3 make.py <輸出資料夾> live|preview　（live＝正式網址路徑；preview＝全部相對路徑，給私人預覽頁用）
import re,json,os,shutil,sys
P='/home/claude/protoA/'; R='/home/claude/georgepai.github.io/'; out,mode=sys.argv[1],sys.argv[2]; live=mode=='live'
A='/games/alphapotato/home/' if live else 'h/'; AS='/assets/' if live else 'assets/'; VER='1'
s=open(P+'index.html').read(); hb=open(R+'tools/home/home_base.html').read(); g=json.load(open(R+'games.json'))['games'][0]
L=lambda z,e:f'<span data-l="zh">{z}</span><span data-l="en">{e}</span>'
def sub(a,b,n=1):
    global s; assert s.count(a)>=1,a[:80]; s=s.replace(a,b) if n==0 else s.replace(a,b,n)
# ---- head ----
lang=hb[hb.index('<script>/* 語言'):hb.index('</script>',hb.index('<script>/* 語言'))+9]
head=f'''<meta charset="utf-8">
{lang}
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Potato Pai</title>
<meta name="description" content="Alpha Potato：回合制RPG × 探索冒險。超豐富的角色種類，打造你的 Alpha 戰隊。" data-en="Alpha Potato: a turn-based RPG of exploration. So many characters. Build your own Alpha squad.">
<meta name="theme-color" content="#0d0b14">
<meta property="og:title" content="Potato Pai">
<meta property="og:image" content="https://potatopai.com/AlphaPotato/share.jpg">
<link rel="alternate" hreflang="zh-Hant" href="https://potatopai.com/?lang=zh">
<link rel="alternate" hreflang="en" href="https://potatopai.com/?lang=en">
<link rel="alternate" hreflang="x-default" href="https://potatopai.com/">
<link rel="icon" type="image/png" sizes="32x32" href="{AS}icon-32.png?v=2">
<link rel="icon" type="image/png" sizes="192x192" href="{AS}icon-192.png?v=2">
<link rel="apple-touch-icon" href="{AS}icon-180.png?v=2">
<link rel="preload" href="{AS}cubic11.woff2" as="font" type="font/woff2" crossorigin>
'''
i=s.index('<style>'); s='<!doctype html>\n<html lang="zh-Hant">\n<head>\n'+head+s[i:]
# ---- 語言、右上角、頁尾的樣式 ----
css='''
html[lang="en"] [data-l="zh"],html:not([lang="en"]) [data-l="en"]{display:none!important}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.tools{display:flex;align-items:center;gap:8px}
.lang button{position:relative;height:28px;padding:0 10px;border:0;background:none;font:inherit;font-size:12px;line-height:1;color:var(--dim);cursor:pointer}
.lang button::after,.snd::after{content:"";position:absolute;inset:-8px 0}
.lang button[aria-pressed="true"]{background:var(--g3);color:#2a160a}
.snd{position:relative;flex:none;display:grid;place-items:center;width:32px;height:32px;padding:0;border:2px solid rgba(201,162,90,.7);background:rgba(27,24,40,.7);color:var(--dim);cursor:pointer}
.snd svg{width:18px;height:18px}.snd .on,.snd[aria-pressed="true"] .off{display:none}.snd[aria-pressed="true"] .on{display:block}.snd[aria-pressed="true"]{color:var(--g3)}
:focus-visible{outline:2px solid var(--g3);outline-offset:2px}
html[lang="en"] .tag{white-space:normal;text-wrap:balance}html[lang="en"] .tag .nb{white-space:nowrap}
.foot{padding:28px 20px calc(36px + env(safe-area-inset-bottom));gap:20px}
.foot p{margin:0;line-height:1.6}
.ntc{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:8px 12px;color:var(--cream)}
.ntc b{font-weight:normal;padding:2px 8px;border:2px solid var(--g3);color:var(--g3)}
.ntc a{color:var(--g3)!important}
.fl{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:4px;width:min(100%,400px)}
.fl a{display:flex;flex-direction:column;align-items:center;gap:8px;padding:4px 0;color:var(--dim);text-decoration:none}
.fl a:hover{color:#fff}.fl i{height:32px;display:flex;align-items:center}.fl img{display:block;height:32px;width:auto}.fl img.yt{height:25px}
.foot .rt{justify-content:center;max-width:360px;text-align:left}.foot .rt img{width:45px;height:45px;flex:none}.nw{white-space:nowrap}
.foot .min{max-width:460px;color:#8f8672;text-wrap:balance}
.foot nav a{padding:6px 0}.foot nav{gap:2px 18px}
.meta{display:flex;flex-wrap:wrap;justify-content:center;gap:4px 14px;color:#8f8672}.meta svg{width:9px;height:9px;margin-right:6px;vertical-align:-1px}
@media(min-width:900px){.foot .rt{max-width:none}}
.dhead .ph{margin:6px 0 0;width:auto;text-align:left;text-wrap:wrap}
'''
s=s.replace('</style>',css+'</style>',1)
snd=re.search(r'<button class="snd".*?</button>',hb,re.S).group(0)
sub('<span class="lang"><span class="on">中文</span><span>EN</span></span>',f'<span class="tools">{snd}<span class="lang" role="group" aria-label="語言 Language"><button type="button" data-set="zh">中文</button><button type="button" data-set="en">EN</button></span></span>')
# ---- 第一屏 ----
GO='href="#"'; game='data-game href="/AlphaPotato/"' if live else 'data-game href="https://potatopai.com/AlphaPotato/"'
sub('超豐富的角色種類，打造你的 <i>Alpha</i> 戰隊',L('超豐富的角色種類，打造你的 <i>Alpha</i> 戰隊','<span class="nb">So many characters.</span> <span class="nb">Build your own <i>Alpha</i> squad.</span>'))
sub('<li><span>回合制RPG</span></li><li><span>探索冒險</span></li>',f'<li><span>{L("回合制RPG","Turn-Based RPG")}</span></li><li><span>{L("探索冒險","Exploration")}</span></li>')
s=s.replace('<a class="btn" href="#">',f'<a class="btn" {game}>').replace('</svg>開始玩</a>','</svg>'+L('開始玩','Play')+'</a>').replace('</i>觀看預覽</button>','</i>'+L('觀看預覽','Watch Preview')+'</button>')
# ---- 特色 ----
sub('<h2>遊戲特色</h2>','<h2>'+L('遊戲特色','Features')+'</h2>'); sub('<h2>角色一覽</h2>','<h2>'+L('角色一覽','Characters')+'</h2>')
sub('aria-label="上一張"','aria-label="上一張" data-aria-en="Previous"'); sub('aria-label="下一張"','aria-label="下一張" data-aria-en="Next"'); sub('aria-label="關閉"','aria-label="關閉" data-aria-en="Close"')
F=[('探索世界','Explore the World'),('回合對戰','Turn-Based Battles'),('挑戰四大天王','Fight the Four Kings'),('開寶箱免課金，|抽傳說英雄','Free chests.| Legendary heroes.'),('豐富的角色造型','Plenty of Skins'),('多人公會','Guilds'),('多人排行榜','Leaderboards'),('直向橫向|都能玩','Portrait or Landscape')]
nb=lambda t:''.join(f'<span class="nb">{q.strip()}</span>'+(' ' if re.match('[A-Z]',q.strip()) else '') for q in t.split('|')).strip()
for z,e in F: sub(f'<h3>{nb(z)}</h3>',f'<h3>{L(nb(z),nb(e))}</h3>')
for z,e in (('探索世界','Explore the World'),('回合對戰','Turn-Based Battles'),('挑戰四大天王','Fight the Four Kings'),('寶箱','Chests'),('造型','Skins'),('多人公會','Guilds'),('多人排行榜','Leaderboards'),('直向橫向都能玩','Portrait or Landscape')): sub(f'aria-label="{z}"',f'aria-label="{z}" data-aria-en="{e}"')
# 有介面文字的圖，英文版換英文介面
EN=[f[:-4] for f in os.listdir('/home/claude/v2/en') if f.endswith('.jpg')] if os.path.isdir('/home/claude/v2/en') else []
def pic(m):
    t=m.group(0); names=re.findall(r'a/f/([\w-]+)\.jpg',t)
    if not names or not all(n in EN for n in names): return t
    e=re.sub(r'a/f/([\w-]+)\.jpg',r'a/f/en_\1.jpg',t); k=t.index('<',0)
    return t.replace('<picture','<picture data-l="zh"',1)+e.replace('<picture','<picture data-l="en"',1)
s=re.sub(r'<picture><source media="\(min-width:900px\)".*?</picture>',pic,s,flags=re.S)
if 'H_home' in EN and 'm_home' in EN: s=re.sub(r'<img src="a/f/([Hm])_home\.jpg" alt="" loading="lazy">',lambda m:f'<img data-l="zh" src="a/f/{m[1]}_home.jpg" alt="" loading="lazy"><img data-l="en" src="a/f/en_{m[1]}_home.jpg" alt="" loading="lazy">',s)
# ---- 角色一覽 ----
sub('data-t="h">英雄<','data-t="h">'+L('英雄','Heroes')+'<'); sub('data-t="m">小兵<','data-t="m">'+L('小兵','Minions')+'<')
sub("P='a/dex/',lang=0;","P='a/dex/';let lang=document.documentElement.lang==='en'?1:0;"); sub('<b>特性</b>',"<b>${['特性','Trait'][lang]}</b>"); sub('<b>能力</b>',"<b>${['能力','Ability'][lang]}</b>")
sub("btn.scrollIntoView({block:'nearest',inline:'center',behavior:'smooth'});","if(btn.offsetParent)L.scrollTo({left:btn.offsetLeft+btn.offsetWidth/2-L.clientWidth/2,behavior:'smooth'});")
sub("new IntersectionObserver((e,o)=>{if(!e[0].isIntersecting)return;o.disconnect();fetch(P+'dex.json')","addEventListener('pp-lang',()=>{lang=document.documentElement.lang==='en'?1:0;if(D){[...L.children].forEach((b,i)=>b.firstChild.alt=D[tab][i].n[lang]);const i=D[tab].indexOf(cur);pick(cur,L.children[i<0?0:i])}});\nnew IntersectionObserver((e,o)=>{if(!e[0].isIntersecting)return;o.disconnect();fetch(P+'dex.json')")
# ---- 頁尾 ----
fl=re.search(r'<nav class="fl".*?</nav>',hb,re.S).group(0); fl=fl.replace(' aria-labelledby="flH"',' aria-label="追蹤我們" data-aria-en="Follow us"').replace('<span class="fl-i">','<i>').replace('"></span><span>','"></i><span>').replace('/assets/',AS)
r=g['rating']; dot='<span aria-hidden="true">·</span>'
rate=f'<div class="rt"><img src="{r["img"].replace("/assets/",AS)}" width="45" height="45" alt="{r["alt"]}" data-alt-en="{r["alt_en"]}"><p>{L(dot.join(f"<span class=nw>{t}</span>" for t in r["zh"]),". ".join(r["en"])+".")}</p></div>'
until=re.search(r'data-until="([^"]+)"',hb).group(1); u=lambda p:p if live else 'https://potatopai.com'+p
copy=re.search(r'<svg class="copy".*?</svg>',hb,re.S).group(0)
foot=f'''<footer class="foot">
  <div class="ntc" id="notice" data-until="{until}"><b>{L("公告","Notice")}</b>{L("12/31 隱私權政策更新","Dec 31: Privacy Policy updated")}<a href="{u("/privacy/")}">{L("看內容","Read it")}</a></div>
  <p>{L("追蹤我們","Follow us")}</p>
  {fl}
  {rate}
  <p class="min">{L("未滿 18 歲請由家長或法定代理人閱讀、瞭解並同意使用條款後再使用；條款修改時亦同。","Under 18: a parent or legal guardian must read, understand and agree to the Terms of Use first, and again when they change.")}</p>
  <nav><a href="{u("/terms/")}">{L("使用條款","Terms of Use")}</a><a href="{u("/refund/")}">{L("退款規則","Refund Policy")}</a><a href="{u("/privacy/")}">{L("隱私權政策","Privacy Policy")}</a><a href="mailto:potatopai.0930@gmail.com">{L("聯絡我們","Contact")} <span class="nw">potatopai.0930@gmail.com</span></a></nav>
  <div class="meta"><span>{copy}<span class="sr">©</span>2026 Potato Pai</span><span id="on" hidden>{L("在線 ","")}<b style="font-weight:normal"></b>{L(" 人"," online")}</span><span id="vw" hidden>{L("瀏覽 ","")}<b style="font-weight:normal"></b>{L(" 次"," views")}</span></div>
</footer>'''
s=re.sub(r'<footer class="foot">.*?</footer>',lambda m:foot,s,flags=re.S)
# ---- 預覽影片：英文版播英文介面那支 ----
en_film=os.path.exists('/home/claude/v2/preview-en.mp4')
sub('<video src="a/preview.mp4" poster="a/preview.jpg"',f'<video data-zh="a/preview.mp4?v={VER}" data-en="a/{"preview-en" if en_film else "preview"}.mp4?v={VER}" data-pzh="a/preview.jpg" data-pen="a/{"preview-en" if en_film else "preview"}.jpg"')
sub("document.querySelector('.pvb').onclick=()=>{L.hidden=false;V.currentTime=0;V.play().catch(()=>{})}","document.querySelector('.pvb').onclick=()=>{const k=document.documentElement.lang==='en'?'en':'zh';if(V.dataset.k!==k){V.dataset.k=k;V.poster=V.dataset['p'+k];V.src=V.dataset[k]}else V.currentTime=0;L.hidden=false;dispatchEvent(new Event('pp-film'));V.play().catch(()=>{})}")
sub("x=()=>{L.hidden=true;V.pause()}","x=()=>{L.hidden=true;V.pause();dispatchEvent(new Event('pp-film-end'))}")
# ---- 共用程式：語言、公告到期、在線／瀏覽、背景音樂 ----
bgm=hb[hb.index('(() => {\n  const SRC = "/assets/bgm/afternoon.mp3?v=2"'):]; bgm=bgm[:bgm.index('\n})();')+6]
bgm=bgm.replace('closest("[data-snd]")) return; start(); };','closest("[data-snd],.pvb,a")) return; start(); };').replace('  paint();\n})();','''  // 看預覽影片的時候先停，關掉再接著播
  let film = false; addEventListener("pp-film", () => { film = playing; if (playing) stop(); arm(false); }); addEventListener("pp-film-end", () => { if (film) start(); else if (want) arm(true); });
  paint();
})();''')
js='''<script>
// 語言：只改 <html lang>，文字靠 CSS 切換；進遊戲的連結帶同一個語言
(()=>{const H=document.documentElement,Q=q=>document.querySelectorAll(q),D=document.querySelector('meta[name="description"]'),zh=D.content;
function ap(){const en=H.lang==='en';Q('a[data-game]').forEach(a=>{a.dataset.b=a.dataset.b||a.getAttribute('href').split('?')[0];a.href=a.dataset.b+'?lang='+(en?'en':'zh')});
Q('[data-aria-en]').forEach(e=>{if(e.dataset.ariaZh==null)e.dataset.ariaZh=e.getAttribute('aria-label')||'';e.setAttribute('aria-label',en?e.dataset.ariaEn:e.dataset.ariaZh)});
Q('img[data-alt-en]').forEach(e=>{if(e.dataset.altZh==null)e.dataset.altZh=e.alt;e.alt=en?e.dataset.altEn:e.dataset.altZh});
Q('.lang [data-set]').forEach(b=>b.setAttribute('aria-pressed',String((b.dataset.set==='en')===en)));D.content=en?D.dataset.en:zh;dispatchEvent(new Event('pp-lang'))}
document.querySelector('.lang').onclick=e=>{const b=e.target.closest('[data-set]');if(!b)return;H.lang=b.dataset.set==='en'?'en':'zh-Hant';try{localStorage.setItem('pp_lang',b.dataset.set)}catch(x){}ap()};ap();
const n=document.getElementById('notice');if(n&&Date.now()>Date.parse(n.dataset.until+'T23:59:59+08:00'))n.remove()})();
</script>
'''+('''<script>
// 在線人數、瀏覽人次：走同網域（社群 App 內建瀏覽器會擋跨網域）；拿不到就不顯示
(()=>{if(location.hostname!=='potatopai.com')return;const J=async(u,o)=>{const r=await fetch(u,o);if(!r.ok)throw 0;return r.json()},show=(id,v)=>{const e=document.getElementById(id);e.querySelector('b').textContent=(+v).toLocaleString('en-US');e.hidden=false},W=t=>new Promise(r=>setTimeout(r,t));
@@VIEWS@@
const on=async()=>{if(document.hidden)return;try{const j=await J('/online',{cache:'no-store'});if(j.ok&&Number.isFinite(+j.n))show('on',j.n)}catch(e){}};on();setInterval(on,30000)})();
</script>
''' if live else '')+'<script>\n// 網站背景音樂「落葉午後」：第一次點畫面淡入；右上角喇叭可以關（記住選擇）\n'+bgm+'\n</script>\n'
v=hb[hb.index('async function views(){'):]; v=v[:v.index('\n}')+2]
js=js.replace('@@VIEWS@@',(v.rstrip()+'\nviews();').replace('getJSON(','J(').replace('STATS_URL',"'/views'").replace('wait(','W(')); js=re.sub(r'\$\("#views"\)\.textContent = .*?\$\("#vwDot"\)\.hidden = false;',"show('vw',j.views);",js)
s=s.replace('<canvas id="motes"></canvas>',js+'<canvas id="motes"></canvas>',1)
# ---- 路徑、檔案 ----
s=re.sub(r'url\(a/cubic11\.woff2\) format\("woff2"\)',f'url({AS}cubic11.woff2) format("woff2");font-display:swap',s); s=s.replace('/assets/bgm/',AS+'bgm/')
used=set(re.findall(r'a/((?:f|b)/[\w.-]+|[\w.-]+\.(?:jpg|png|mp4))',s)); s=re.sub(r'(["\'(=,\s])a/',lambda m:m[1]+A,s)
open(f'{out}/index.html','w').write(s)
dst=out+(A if live else '/'+A); os.makedirs(dst+'f',exist_ok=True); os.makedirs(dst+'b',exist_ok=True)
for f in sorted(used):
    src=f'/home/claude/v2/en/{f[5:]}' if f.startswith('f/en_') else '/home/claude/v2/'+f if f.startswith('preview-en') else P+'a/'+f
    assert os.path.exists(src),src; shutil.copy(src,dst+f)
shutil.copytree(P+'a/dex',dst+'dex',dirs_exist_ok=True)
if not live:
    for f in ('cubic11.woff2','icon-32.png','icon-192.png','icon-180.png','rating-6plus.png','bgm/afternoon.mp3','social/youtube.svg','social/instagram.png','social/threads.svg','social/tiktok.png','social/facebook.svg'): os.makedirs(os.path.dirname(f'{out}/assets/{f}'),exist_ok=True); shutil.copy(R+'assets/'+f,f'{out}/assets/{f}')
print('完成',len(s),sorted(used)); print('沒換到的',re.findall(r'.{30}@@.{30}',s)[:3], re.findall(r'["\'(]a/[\w/.-]+',s)[:5])
if not live:   # 私人預覽頁一次只能放 256 個檔案：角色的小圖包成一包，動畫一個角色一包
    import base64,glob
    dx=dst+'dex/'; D=json.load(open(dx+'dex.json')); b=lambda f:base64.b64encode(open(dx+f,'rb').read()).decode()
    T={f:('data:image/'+{'jpg':'jpeg'}.get(f.rsplit('.',1)[1],f.rsplit('.',1)[1])+';base64,'+b(f)) for f in sorted(os.listdir(dx)) if f.endswith(('_t.jpg','_idle.webp','.png'))}
    pk=out+'/h/x/'; os.makedirs(pk,exist_ok=True); json.dump({'d':D,'t':T},open(pk+'base.json','w'),ensure_ascii=False)
    for c in D['h']+D['m']:
        vs=[q['v'] for q in c['sk']] if c.get('sk') else [c['v']]; json.dump({v:['data:image/jpeg;base64,'+b(v+'_p.jpg'),'data:video/mp4;base64,'+b(v+'.mp4')] for v in vs},open(pk+c['k']+'.json','w'))
    shutil.rmtree(dx)
    def r1(a,b_):
        global s; assert a in s,a; s=s.replace(a,b_)
    r1("V.poster=P+v+'_p.jpg';V.src=P+v+'.mp4';V.play().catch(()=>{})","const c=cur;(Q[c.k]=Q[c.k]||fetch('h/x/'+c.k+'.json').then(r=>r.json())).then(j=>{if(c!==cur)return;V.poster=j[v][0];V.src=j[v][1];V.play().catch(()=>{})})")
    r1("fetch(P+'dex.json').then(r=>r.json()).then(j=>{D=j;list()})","fetch('h/x/base.json').then(r=>r.json()).then(j=>{I=j.t;D=j.d;list()})")
    r1("let D=null,tab='h',cur=null;","let D=null,tab='h',cur=null,I={};const Q={};"); r1("$('.port img').src=P+c.k+'_idle.webp'","$('.port img').src=I[c.k+'_idle.webp']"); r1('<img src="${P+sk.ic}"','<img src="${I[sk.ic]}"'); r1('<img src="${P+c.k}_t.jpg"','<img src="${I[c.k+\'_t.jpg\']}"')
    open(f'{out}/index.html','w').write(s)
