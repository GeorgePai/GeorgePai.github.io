# 上線前檢查：預覽影片和角色短片在各種手機狀況下會不會自己播（一般、減少動態、手機擋自動播放、沒有解碼器的舊手機、讀不到檔頭）
# python3 tools/home2/playcheck.py  →  「手機擋自動播放」那段的「按鈕」要是 False、畫布要在動
import asyncio,os,mimetypes,sys
from playwright.async_api import async_playwright
R='/home/claude/georgepai.github.io'
async def serve(r):
    u=r.request.url.split('?')[0].replace('https://potatopai.com','')
    if u.startswith('/views'): return await r.fulfill(json={'ok':True,'views':1234})
    if u=='/online': return await r.fulfill(json={'ok':True,'n':3})
    if u.endswith('/'): u+='index.html'
    if os.path.isfile(R+u): return await r.fulfill(path=R+u,content_type=mimetypes.guess_type(u)[0] or 'application/octet-stream')
    await r.fulfill(status=404,body='nf')
BLOCK="HTMLMediaElement.prototype.play=function(){return this.closest('.lb')?Promise.resolve():Promise.reject(new DOMException('no','NotAllowedError'))};"
CASES={'正常':'','手機擋自動播放':BLOCK,'擋＋沒有解碼器（舊手機）':BLOCK+'delete window.VideoDecoder;','讀不到檔頭':"HTMLMediaElement.prototype.play=function(){return new Promise(()=>{})};Object.defineProperty(HTMLMediaElement.prototype,'readyState',{get(){return 0}});"}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for name,inj in CASES.items():
            for rm in (['no-preference','reduce'] if name=='正常' else ['no-preference']):
                c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='zh-TW',reduced_motion=rm); await c.route('https://potatopai.com/**',serve); pg=await c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:200])); pg.on('console',lambda m:er.append(m.text[:200]) if m.type=='error' else 0)
                if inj: await pg.add_init_script(inj)
                await pg.goto('https://potatopai.com/'); await pg.wait_for_timeout(8500 if '檔頭' in name else 3000); q=pg.evaluate
                st="""(()=>{const B=document.querySelector('.pvb'),v=B.querySelector('video'),c=B.querySelector('canvas');let h=0;if(c&&!c.hidden){const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;for(let i=0;i<d.length;i+=997)h=(h*31+d[i])>>>0}return {按鈕:B.classList.contains('np'),影片在播:!v.paused&&v.currentTime>0,畫布:c?(c.hidden?'藏':c.width+'x'+c.height+' '+h):'無'}})()"""
                a=await q(st); await pg.wait_for_timeout(700); a2=await q(st); print('\n##',name,rm,a,a2['畫布'],'動' if a!=a2 else '')
                await (await pg.query_selector('.pvb')).screenshot(path=f'/tmp/p_{list(CASES).index(name)}.png')
                await pg.click('.pvb'); await pg.wait_for_timeout(400); x=await q(st); await pg.wait_for_timeout(300); y=await q(st); print(' 放大時背後停：',x['畫布']==y['畫布']); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(500); x=await q(st); await pg.wait_for_timeout(300); y=await q(st); print(' 關掉後繼續：',x['畫布']!=y['畫布'] or y['影片在播'],y['按鈕'])
                await q("document.querySelector('.dex').scrollIntoView()"); await pg.wait_for_timeout(2500)
                print(' 角色短片：',await q("""(()=>{const v=document.querySelector('.view video'),c=document.querySelector('.view canvas');return [v.paused,v.currentTime,c&&!c.hidden,c&&c.width]})()"""))
                await (await pg.query_selector('.dcard')).screenshot(path=f'/tmp/d_{list(CASES).index(name)}.png')
                await pg.click('.sks li:nth-child(2)'); await pg.wait_for_timeout(900); print(' 換技能：',await q("""(()=>{const c=document.querySelector('.view canvas');return [document.querySelector('.view video').poster.slice(-16),c&&!c.hidden]})()"""))
                await pg.click('[data-set=en]'); await q("scrollTo(0,0)"); await pg.wait_for_timeout(1500); print(' 切英文：',await q(st),'錯誤',er); await c.close()
        await b.close()
asyncio.run(main())
