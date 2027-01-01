# 左上角 POTATO PAI 字標：跟遊戲標題同一套字型（Cinzel Decorative Bold，OFL）轉成外框，存成 SVG
import math,sys,json
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import glob
F=lambda w,fam:TTFont(glob.glob(f'/home/claude/fonts/x_*/package/files/{fam}-latin-{w}-normal.woff2')[0])
def text(font,runs,track):   # runs=[(字,大小)]
    gs=font.getGlyphSet(); cm=font.getBestCmap(); x=0; d=[]; up=font['head'].unitsPerEm; top=0
    for ch,sz in runs:
        k=sz/up
        if ch==' ': x+=sz*.34; continue
        g=cm[ord(ch)]; p=SVGPathPen(gs,ntos=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')); gs[g].draw(TransformPen(p,(k,0,0,-k,x,0))); d.append(p.getCommands())
        b=BoundsPen(gs); gs[g].draw(b); top=max(top,b.bounds[3]*k); x+=gs[g].width*k+track
    return ' '.join(d),x-track,top
def flower(cx,cy,r):   # 五瓣的馬鈴薯花，跟遊戲標題上面那朵同一種
    o=[]
    for i in range(5):
        a=-math.pi/2+i*2*math.pi/5; P=lambda rr,da:(cx+rr*math.cos(a+da),cy+rr*math.sin(a+da)); f=lambda q:f'{q[0]:.2f} {q[1]:.2f}'
        o.append(f'M{f(P(r*.2,0))}C{f(P(r*.5,-.62))} {f(P(r*.86,-.56))} {f(P(r,0))}C{f(P(r*.86,.56))} {f(P(r*.5,.62))} {f(P(r*.2,0))}Z')
    return o
if __name__=='__main__':
    f=F(700,'cinzel-decorative'); d,w,top=text(f,[('P',23),*[(c,17) for c in 'OTATO'],(' ',17),('P',23),*[(c,17) for c in 'AI']],1.1)
    print(round(w,1),round(top,1)); json.dump([d,w,top],open('word.json','w'))
