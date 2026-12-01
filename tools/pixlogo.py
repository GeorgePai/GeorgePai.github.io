# Pixel-art "ALPHA / POTATO" game logo: white ALPHA over gold POTATO, 2-cell extrusion, ink outline, soft drop shadow.
import json, sys
G = {
 'A': [".#####.","#######","##...##","##...##","#######","#######","##...##","##...##","##...##"],
 'L': ["##....","##....","##....","##....","##....","##....","##....","######","######"],
 'P': ["######.","#######","##...##","##...##","#######","######.","##.....","##.....","##....."],
 'H': ["##...##","##...##","##...##","##...##","#######","#######","##...##","##...##","##...##"],
 'O': [".#####.","#######","##...##","##...##","##...##","##...##","##...##","#######",".#####."],
 'T': ["######","######","..##..","..##..","..##..","..##..","..##..","..##..","..##.."],
}
GAP = 1
WHITE = ["#ffffff","#ffffff","#fbfaf6","#f4f1ea","#ece8de","#e4dfd2","#dcd6c7","#d3ccbb","#c9c1ae"]
GOLD  = ["#fff4c2","#ffe680","#ffd650","#ffc63c","#fbab33","#f3932b","#e47a23","#d0641d","#b9521a"]
EXT = {'w': ["#8f8878", "#6b6557"], 'g': ["#a8461a", "#7a3010"]}
INK = "#120a04"

def runs(cells):
    rows = {}
    for (x, y) in cells: rows.setdefault(y, []).append(x)
    out = []
    for y, xs in sorted(rows.items()):
        xs.sort(); s = p = xs[0]
        for x in xs[1:] + [None]:
            if x is not None and x == p + 1: p = x; continue
            out.append((s, y, p - s + 1))
            if x is not None: s = p = x
    return out
def rects(cells, color, extra=""):
    r = runs(cells)
    return (f'<g fill="{color}"{extra}>' + ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="1"/>' for x, y, w in r) + '</g>') if r else ''
N8 = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)]
def dil(s): return s | {(x+dx, y+dy) for (x, y) in s for dx, dy in N8}

def logo(lines, align='left', cls='alogo'):
    # lines: [(text, palette_key)]
    LH = 9 + 2 + 2 + 1
    M = 2
    cells = {}       # (x,y) -> (row, pal)
    widths = [sum(len(G[c][0]) for c in t) + GAP*(len(t)-1) for t, _ in lines]
    W = max(widths)
    for li, (t, pk) in enumerate(lines):
        x = M + (0 if align == 'left' else (W - widths[li]) // 2)
        for c in t:
            for r, row in enumerate(G[c]):
                for cx, ch in enumerate(row):
                    if ch == '#': cells[(x+cx, M + li*LH + r)] = (r, pk)
            x += len(G[c][0]) + GAP
    base = set(cells)
    X = {}
    for k in (1, 2):
        for (x, y) in base:
            q = (x, y+k)
            if q not in base and q not in X: X[q] = (k, cells[(x, y)][1])
    solid = base | set(X)
    ink = dil(solid) - solid
    body = solid | ink
    shadow = {(x+1, y+2) for (x, y) in body} - body
    w, h = W + 2*M + 2, len(lines)*LH + 2*M + 1
    parts = [rects(shadow, "#000000", ' opacity=".45"'), rects(ink, INK)]
    for pk in ('w', 'g'):
        for k in (1, 2):
            parts.append(rects({p for p, v in X.items() if v == (k, pk)}, EXT[pk][k-1]))
        pal = WHITE if pk == 'w' else GOLD
        for r in range(9):
            cs = {p for p, v in cells.items() if v == (r, pk)}
            right = {(x, y) for (x, y) in cs if (x+1, y) not in base}
            parts.append(rects(cs - right, pal[r]))
            parts.append(rects(right, pal[min(8, r+2)]))
    hi = {(x, y) for (x, y), (r, pk) in cells.items() if r == 0 and (x-1, y) not in base}
    parts.append(rects(hi, "#ffffff"))
    return (f'<svg class="{cls}" viewBox="0 0 {w} {h}" shape-rendering="crispEdges" aria-hidden="true" style="--w:{w};--h:{h}">'
            + ''.join(parts) + '</svg>')

out = {'stack': logo([("ALPHA", 'w'), ("POTATO", 'g')], 'left'),
       'stackc': logo([("ALPHA", 'w'), ("POTATO", 'g')], 'center'),
       'line': logo([("ALPHA", 'w')], 'left')}
json.dump(out, open(sys.argv[1], 'w'))
import re
for k, v in out.items(): print(k, re.search(r'viewBox="([^"]+)"', v).group(1))
