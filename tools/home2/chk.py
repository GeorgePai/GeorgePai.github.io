# python3 chk.py <資料夾> [出圖]　中英 × 10 種寬度：橫向捲軸、超出螢幕、字被切、左右不對稱（折行的話每一行都要置中）；特色 8 張逐張看
import asyncio,subprocess,sys,time
from playwright.async_api import async_playwright
from PIL import Image
D=sys.argv[1]; W=[(320,640),(344,720),(360,740),(390,844),(430,932),(768,1024),(844,390),(1024,768),(1440,900),(1920,1080)]
JS="""()=>{const W=innerWidth,b=[];if(document.documentElement.scrollWidth>W)b.push('橫向捲軸 '+document.documentElement.scrollWidth);
document.querySelectorAll('h1,h2,h3,p,li,a,button,span,b,div.rt,div.meta').forEach(e=>{if(!e.offsetParent||e.closest('.btn,.bgs,.trk .sl:not(.on),.lb[hidden],.sr,.dlist'))return;const r=e.getBoundingClientRect();if(r.width&&(r.right>W+.5||r.left<-.5))b.push('超出 '+e.tagName+':'+e.textContent.trim().slice(0,16));if(e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflow!=='visible')b.push('字被切 '+e.tagName+':'+e.textContent.trim().slice(0,16))});
const two=W>=900;for(const q of [...(two?[]:['.hero .title','.hero .tag','.hero .tags','.hgo','.pvb']),'.sl.on h3','.end .title','.fl','.foot .rt','.meta']){const e=document.querySelector(q);if(!e||!e.offsetParent)continue;const r=e.getBoundingClientRect(),c=(r.left+r.right)/2;if(Math.abs(c-document.documentElement.clientWidth/2)>2)b.push('沒置中 '+q+' '+(c-W/2).toFixed(1))}for(const q of ['.tags','.dtabs','.foot nav','.fl','.meta']){const P=document.querySelector(q);if(!P||!P.offsetParent)continue;const m=P.getBoundingClientRect(),mid=(m.left+m.right)/2,R={};[...P.children].forEach(e=>{const r=e.getBoundingClientRect();if(r.width)(R[Math.round(r.top/8)]=R[Math.round(r.top/8)]||[]).push(r)});for(const k in R){const c=(Math.min(...R[k].map(r=>r.left))+Math.max(...R[k].map(r=>r.right)))/2;if(Math.abs(c-mid)>3)b.push('這一行沒置中 '+q+' '+(c-mid).toFixed(0))}}
const wr=(a,c)=>{const x=document.querySelector(a),y=document.querySelector(c);if(!x||!y)return;const r=x.getBoundingClientRect(),t=y.getBoundingClientRect();if(r.right>t.left-4&&r.bottom>t.top&&r.top<t.bottom)b.push('太擠 '+a+' '+c)};wr('.brand','.tools');return [...new Set(b)].slice(0,8)}"""
async def main():
    srv=subprocess.Popen(['python3','-m','http.server','8803','-d',D],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(.8); bad=0; I=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for en in (0,1):
            for w,h in W:
                pg=await b.new_page(viewport={'width':w,'height':h}); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:140])); pg.on('response',lambda r:er.append(f'{r.status} {r.url[-50:]}') if r.status>=400 else 0)
                await pg.goto(f'http://localhost:8803/?lang={"en" if en else "zh"}'); await pg.wait_for_timeout(500); r=await pg.evaluate(JS)
                for i in range(8):
                    await pg.evaluate(f"(()=>{{const T=document.querySelector('.trk'),e=T.children[{i}];T.scrollTo({{left:e.offsetLeft+e.offsetWidth/2-T.clientWidth/2,behavior:'instant'}})}})()"); await pg.wait_for_timeout(260)
                    r+=await pg.evaluate("()=>{const h=document.querySelector('.sl.on h3'),s=[...h.children].find(x=>x.offsetParent),r=s.getBoundingClientRect(),n=Math.round(h.getBoundingClientRect().height/parseFloat(getComputedStyle(h).lineHeight));return r.left<8||r.right>innerWidth-8||n>2?['特色字 '+h.textContent+' 行'+n]:[]}")
                await pg.evaluate("document.querySelector('.dex').scrollIntoView()"); await pg.wait_for_timeout(900); r+=await pg.evaluate(JS)
                if r or er: bad+=1; print('en' if en else 'zh',w,sorted(set(r))[:6],sorted(set(er))[:3])
                if len(sys.argv)>2 and w in (390,1440):
                    for sel in ('.hero','.feats','.dex','.foot'): await pg.evaluate(f"(()=>{{const e=document.querySelector('{sel}');scrollTo({{top:e.getBoundingClientRect().top+scrollY+(e.matches('.foot')?-200:0),behavior:'instant'}})}})()"); await pg.wait_for_timeout(700); f=f'/tmp/k_{en}{w}{sel}.png'; await pg.screenshot(path=f); I.append((w,Image.open(f).convert('RGB')))
                await pg.close()
        await b.close()
    srv.kill(); print('OK' if not bad else f'{bad} 種有問題')
    if I:
        H=400; I=[m.resize((round(m.width*H/m.height),H),Image.LANCZOS) for _,m in sorted(I,key=lambda q:q[0])]; rows=[[]]; x=0
        for m in I:
            if x+m.width>1900: rows.append([]); x=0
            rows[-1].append(m); x+=m.width+6
        c=Image.new('RGB',(1900,(H+6)*len(rows)),'white')
        for j,r in enumerate(rows):
            x=0
            for m in r: c.paste(m,(x,j*(H+6))); x+=m.width+6
        c.save(sys.argv[2],quality=80)
asyncio.run(main())
