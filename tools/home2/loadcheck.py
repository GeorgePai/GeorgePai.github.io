# 上線前檢查：角色短片的「載入中」只在慢的時候出現、等待時看得到封面、點第二招不用等、每個角色的英文不超框
import asyncio
src=open(__file__.replace('loadcheck','playcheck')).read().split('CASES=')[0]; exec(src)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for nm,delay,inj in (('快',0,''),('慢 1.5 秒',1.5,''),('慢＋手機擋自動播放',1.5,BLOCK)):
            for lang in ('zh','en'):
                c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='zh-TW')
                async def sv(r):
                    if delay and '/dex/' in r.request.url and '.mp4' in r.request.url: await asyncio.sleep(delay)
                    try: await serve(r)
                    except Exception: pass
                await c.route('https://potatopai.com/**',sv); pg=await c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:200]))
                await pg.add_init_script(inj+"window.__l=[];addEventListener('DOMContentLoaded',()=>{const w=document.querySelector('.view');new MutationObserver(()=>__l.push([w.classList.contains('ldg')?'出現':'消失',Math.round(performance.now())])).observe(w,{attributes:true,attributeFilter:['class']})})")
                await pg.goto('https://potatopai.com/?lang='+lang); await pg.wait_for_timeout(700); await pg.evaluate("document.querySelector('.dex').scrollIntoView()"); await pg.wait_for_timeout(1100 if delay else 2500)
                if delay:
                    f=f'/tmp/ld_{len(inj)>0:d}_{lang}.png'; await (await pg.query_selector('.view')).screenshot(path=f); import PIL.Image as I; m=sum(I.open(f).convert('L').resize((40,26)).getdata())/1040; print('等待時亮度',round(m),'OK' if m>45 else '★黑的')
                await pg.wait_for_timeout(5500); a=await pg.evaluate('__l.splice(0)'); t=await pg.evaluate('performance.now()'); await pg.click('.sks li:nth-child(2)'); await pg.wait_for_timeout(2500); k2=await pg.evaluate("[__l.splice(0),document.querySelector('.view video').src.slice(0,30)]")
                await pg.click('.dlist button:nth-child(5)'); await pg.wait_for_timeout(300); await pg.click('.dlist button:nth-child(6)'); await pg.wait_for_timeout(4000); k3=await pg.evaluate("[__l.splice(0),document.querySelector('.view').className,document.querySelector('.view video').poster.slice(-22)]")
                print(nm,lang,'第一支',a,'｜第二招（已先抓好）',k2,'｜連點兩個角色',k3,er); await c.close()
        # 每個角色的英文都不能超框
        for w in (320,360,390,1280):
            pg=await (await b.new_context(viewport={'width':w,'height':900})).new_page(); await pg.route('https://potatopai.com/**',serve); await pg.goto('https://potatopai.com/?lang=en'); await pg.evaluate("document.querySelector('.dex').scrollIntoView()"); await pg.wait_for_timeout(1200)
            r=await pg.evaluate("""async()=>{const o=[];let mx=0;for(const t of ['h','m']){document.querySelector('.dtabs [data-t='+t+']').click();const B=[...document.querySelectorAll('.dlist button')];for(const b of B){b.click();const d=document.querySelector('.dcard'),R=d.getBoundingClientRect();mx=Math.max(mx,R.height);d.querySelectorAll('h3,p,.sks li,.sks b,.sks span').forEach(e=>{const q=e.getBoundingClientRect();if(q.width&&(q.left<R.left-1||q.right>R.right+1||e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline'))o.push(document.querySelector('.dhead h3').textContent+' '+e.tagName+' '+e.textContent.slice(0,30))})}}return[o.slice(0,6),o.length,mx]}"""); print('寬',w,r)
        await b.close()
asyncio.run(main())
