# 正方形 logo（pp＋波塔）像素版：p 用 Pixelify Sans 700 的字形換算成 11×15 格點陣（1 格＝44 字型單位），
# 每個尺寸都用整數像素畫，兩個 p 完全一樣、不糊；波塔用遊戲原始像素整數倍放大。
import os
from PIL import Image
POTA = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pota_native.png')).convert('RGBA')
FG, SH, BG, RING = '#f3ecdc', '#3e392f', '#0d0d0c', '#2c2a26'
# 由字形座標換算（x: 61,149,188,414,453,542；y: 467,381,331,125,74,-11,-177）
P11 = [
    '..#######..',
    '..#######..',
    '###########',
    '###.....###',
    '###.....###',
    '###.....###',
    '###.....###',
    '###.....###',
    '###########',
    '#########..',
    '#########..',
    '###........',
    '###........',
    '###........',
    '###........',
]
# 32px 用的小 p（6×8），同一個字形縮一半
P6 = [
    '.####.',
    '######',
    '##..##',
    '##..##',
    '######',
    '#####.',
    '##....',
    '##....',
]
ADV11, ADV6 = 14, 7          # 字距（603 字型單位 ≈ 13.7 格）

def bitmap_rects(rows, ox, oy, u, fill):
    out = []
    for y, row in enumerate(rows):
        x = 0
        while x < len(row):
            if row[x] != '#': x += 1; continue
            x2 = x
            while x2 + 1 < len(row) and row[x2 + 1] == '#': x2 += 1
            out.append(f'<rect x="{ox + x * u}" y="{oy + y * u}" width="{(x2 - x + 1) * u}" height="{u}" fill="{fill}"/>')
            x = x2 + 1
    return ''.join(out)

def pota_rects(ox, oy, k):
    out = []
    for y in range(POTA.height):
        x = 0
        while x < POTA.width:
            c = POTA.getpixel((x, y))
            if c[3] == 0: x += 1; continue
            x2 = x
            while x2 + 1 < POTA.width and POTA.getpixel((x2 + 1, y)) == c: x2 += 1
            out.append(f'<rect x="{ox + x * k}" y="{oy + y * k}" width="{(x2 - x + 1) * k}" height="{k}" fill="#{c[0]:02x}{c[1]:02x}{c[2]:02x}"/>')
            x = x2 + 1
    return ''.join(out)

def icon(size, rounded=True, ring=True, small=False):
    if small:   # 32px：小 p、波塔原尺寸
        rows, adv, u, k, sh = P6, ADV6, 1, 1, 1
    else:
        rows, adv = P11, ADV11
        u = max(1, round(size * 0.5 * 44 / 1000)); k = max(1, round(size / 64)); sh = max(1, round(u * 0.75))
    pw, ph = POTA.width * k, POTA.height * k
    gw, gh = len(rows[0]) * u, len(rows) * u          # 一個 p 的寬高
    tw = adv * u + gw                                   # pp 寬
    # 波塔站在第二個 p 上（中心在第二個 p 的 0.58 字寬處，跟 Pai 看過的設計一樣）
    fu = 88 if small else 44                             # 一格＝幾個字型單位
    lsb = 61 / fu * u                                    # 左側留白（字型單位換算）
    def pota_x(x2): return round(x2 - lsb + (603 / fu * u) * 0.58 - pw / 2)
    if small:   # 小尺寸：pp＋波塔整組置中
        x_rel = pota_x(adv * u)
        left, right = min(0, x_rel), max(tw, x_rel + pw)
        x1 = round((size - (right - left)) / 2) - left
    else:       # 跟原設計一樣：pp 置中，波塔往右上突出
        x1 = round((size - tw) / 2)
    x2 = x1 + adv * u
    top = round((size - (gh + ph)) / 2)
    oy = top; py = top + ph                                # 波塔腳底＝p 頂端
    ox = pota_x(x2)
    r = round(size * 0.22) if rounded else 0
    bw = max(1, round(size / 128))
    bg = f'<rect width="{size}" height="{size}" rx="{r}" fill="{BG}"/>'
    if rounded and ring:
        bg += f'<rect x="{bw*2}" y="{bw*2}" width="{size-bw*4}" height="{size-bw*4}" rx="{max(0, r-bw*2)}" fill="none" stroke="{RING}" stroke-width="{bw*2}"/>'
    gcx, gcy, gr = ox + pw / 2, oy + ph * 0.55, ph * 1.0
    glow = (f'<defs><radialGradient id="gi"><stop offset="0" stop-color="#ffd75e" stop-opacity=".42"/>'
            f'<stop offset=".55" stop-color="#f2c84b" stop-opacity=".12"/><stop offset="1" stop-color="#f2c84b" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="{gcx}" cy="{gcy}" r="{gr}" fill="url(#gi)"/>')
    pp_sh = bitmap_rects(rows, x1 + sh, py + sh, u, SH) + bitmap_rects(rows, x2 + sh, py + sh, u, SH)
    pp = bitmap_rects(rows, x1, py, u, FG) + bitmap_rects(rows, x2, py, u, FG)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}" role="img" aria-label="Potato Pai">'
            f'{bg}{glow}<g shape-rendering="crispEdges">{pp_sh}{pp}{pota_rects(ox, oy, k)}</g></svg>'), dict(u=u, k=k, x1=x1, x2=x2, py=py, ox=ox, oy=oy, tw=tw)
