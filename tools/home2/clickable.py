# 每個連結、按鈕的正中間真的點得到自己（特效層不可以蓋住）：在 repo 根目錄跑 python3 tools/home2/clickable.py
import asyncio,os,mimetypes
from playwright.async_api import async_playwright
R=os.getcwd()
async def serve(r):
    u=r.request.url.split('?')[0].replace('https://potatopai.com','')
    if u.startswith('/views'): return await r.fulfill(json={'ok':True,'views':1234})
    if u=='/online': return await r.fulfill(json={'ok':True,'n':3})
    if u.endswith('/'): u+='index.html'
    if os.path.isfile(R+u): return await r.fulfill(path=R+u,content_type=mimetypes.guess_type(u)[0] or 'application/octet-stream')
    await r.fulfill(status=404,body='nf')
JS="""async()=>{const o=[];let n=0;scrollTo(0,document.querySelector('.dex').offsetTop);await new Promise(r=>setTimeout(r,900));for(const e of document.querySelectorAll('a,button')){if(e.closest('.lb'))continue;if(!e.closest('.top')&&!e.offsetParent)continue;e.scrollIntoView({block:'center',inline:'center',behavior:'instant'});await new Promise(r=>setTimeout(r,60));const r=e.getBoundingClientRect();if(!r.width)continue;n++;const t=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);if(!t||!e.contains(t))o.push((e.className||e.tagName)+':'+(e.textContent.trim().slice(0,10)||e.getAttribute('aria-label')))}return [n,o]}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h in ((390,844),(1440,860)):
            c=await b.new_context(viewport={'width':w,'height':h}); await c.route('https://potatopai.com/**',serve); pg=await c.new_page(); await pg.goto('https://potatopai.com/?lang=zh'); await pg.wait_for_timeout(1000)
            n,bad=await pg.evaluate(JS); print(w,'檢查',n,'個','OK' if not bad else bad); await c.close()
        await b.close()
asyncio.run(main())
