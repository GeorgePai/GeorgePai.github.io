import asyncio,os,mimetypes
from playwright.async_api import async_playwright
R=['/home/claude/georgepai.github.io']; hits=[]
async def serve(r):
    u=r.request.url.split('?')[0].replace('https://potatopai.com',''); hits.append((r.request.method,u))
    if u.startswith('/views'): return await r.fulfill(json={'ok':True,'views':1234})
    if u=='/online': return await r.fulfill(json={'ok':True,'n':3})
    if u.endswith('/'): u+='index.html'
    for d in R:
        if os.path.isfile(d+u): return await r.fulfill(path=d+u,content_type=mimetypes.guess_type(u)[0] or 'application/octet-stream')
    await r.fulfill(status=404,body='nf')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); c=await b.new_context(viewport={'width':390,'height':844},locale='zh-TW'); await c.route('https://potatopai.com/**',serve); pg=await c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:160])); pg.on('response',lambda r:er.append(f'{r.status} {r.url}') if r.status>=400 else 0)
        await pg.goto('https://potatopai.com/'); await pg.wait_for_timeout(1200); q=lambda j:pg.evaluate(j)
        print('首頁先下載',sum(1 for h in hits if '/home/' in h[1]),'個素材；',await q("[document.documentElement.lang,document.querySelector('.meta').innerText,document.querySelector('.btn').href,!!document.getElementById('notice')]"))
        await pg.click('[data-set=en]'); await pg.wait_for_timeout(300); print(await q("[document.documentElement.lang,document.querySelector('.meta').innerText,document.querySelector('.btn').href,document.querySelector('.tag').innerText]"))
        await pg.click('.pvb'); await pg.wait_for_timeout(800); print('影片',await q("(()=>{const v=document.querySelector('.lb video');return [v.src.slice(-30),v.paused,document.querySelector('.snd').getAttribute('aria-pressed')]})()")); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
        await q("document.querySelector('.dex').scrollIntoView()"); await pg.wait_for_timeout(1500); await pg.click('.dtabs [data-t=m]'); await pg.wait_for_timeout(800); await pg.click('.dlist button:nth-child(3)'); await pg.wait_for_timeout(1200); print('角色',await q("[document.querySelector('.dhead h3').textContent,document.querySelector('.view video').src.slice(-28),document.querySelectorAll('.dlist button').length]"))
        await pg.click('[data-set=zh]'); await pg.wait_for_timeout(500); print(await q("document.querySelector('.dhead h3').textContent")); print('錯誤',er, '音樂',await q("document.querySelector('.snd').getAttribute('aria-pressed')"))
        for u in ('/privacy/','/terms/','/refund/','/games/alphapotato/home/preview.mp4'): print(u,(await c.request.get('https://potatopai.com'+u)).status if 0 else any(os.path.exists(d+u+('index.html' if u.endswith('/') else '')) for d in R),end=' ')
        await b.close()
asyncio.run(main())
