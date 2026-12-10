# 輸出像素版正方形 logo PNG：python3 tools/logo/render_px.py <輸出資料夾>；網站用 icon-32（無外框）、icon-180（滿版）、icon-192
import asyncio, os, sys
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import icon_px
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
os.makedirs(OUT, exist_ok=True)
JOBS = [  # 檔名, 尺寸, 參數
    ('icon-32.png', 32, dict(rounded=True, ring=False, small=True)),
    ('icon-32-ring.png', 32, dict(rounded=True, ring=True, small=True)),
    ('icon-180.png', 180, dict(rounded=False)),          # iOS 主畫面：滿版，iOS 自己切圓角
    ('icon-192.png', 192, dict(rounded=True)),           # Android
    ('icon-512.png', 512, dict(rounded=True)),
]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(device_scale_factor=1)
        for name, size, kw in JOBS:
            svg, info = icon_px.icon(size, **kw)
            open(f'{OUT}/{name[:-4]}.svg', 'w').write(svg)
            await pg.set_viewport_size({'width': size, 'height': size})
            await pg.set_content(f'<html><body style="margin:0;background:transparent">{svg}</body></html>')
            await pg.screenshot(path=f'{OUT}/{name}', omit_background=True, clip={'x': 0, 'y': 0, 'width': size, 'height': size})
            print(name, info)
        await b.close()
asyncio.run(main())
