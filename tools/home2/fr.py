# 倒角框：一張 SVG 當 border-image，四個角切 45 度，線粗細每一段都一樣
import urllib.parse
def frame(c,lines,S,grad=None):
    """c＝最外層倒角幾 px；lines＝[(離外緣多遠, 線粗, 顏色)]；S＝九宮格的角有多大"""
    W=S*3; o=[]
    for off,w,col in lines:
        e=off+w/2; k=c-e*(2-2**.5); a,b=e,W-e; p=[(a+k,a),(b-k,a),(b,a+k),(b,b-k),(b-k,b),(a+k,b),(a,b-k),(a,a+k)]
        o.append(f"<path d='M{' '.join(f'{x:.2f} {y:.2f}' for x,y in p)}Z' fill='none' stroke='{col}' stroke-width='{w}' stroke-linejoin='miter'/>")
    g=f"<linearGradient id='g' x1='0' y1='0' x2='0' y2='1'>{grad}</linearGradient>" if grad else ''
    s=f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{W}' viewBox='0 0 {W} {W}'>{g}{''.join(o)}</svg>"
    return 'url("data:image/svg+xml,'+urllib.parse.quote(s,safe="=:/ '<>,.-").replace('<','%3C').replace('>','%3E').replace('#','%23')+f'") {S}/{S}px'
GOLD="<stop offset='0' stop-color='#fcf0d2'/><stop offset='.5' stop-color='#ecca88'/><stop offset='1' stop-color='#a87434'/>"
if __name__=='__main__':
    print(len(frame(10,[(0,2,'url(#g)')],14,GOLD)))
