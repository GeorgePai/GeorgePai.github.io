# 產生倒角金框、六角框、左上角字標（貼進 page.html 的那幾段）；改框的粗細、倒角就改這裡
import json,sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fr import frame,GOLD
def hexring(h,p,w=2):   # 六角形（左右尖）的外框：clip-path 挖空，斜邊跟直邊一樣粗
    m=h/2; d=w*math.hypot(p,m)/m; x=p*(1-w/m)+d; f=lambda v:f'{v:.2f}px'
    return f'polygon(evenodd,{p}px 0,calc(100% - {p}px) 0,100% 50%,calc(100% - {p}px) 100%,{p}px 100%,0 50%,{p}px 0,{f(x)} {w}px,{f(d)} 50%,{f(x)} calc(100% - {w}px),calc(100% - {f(x)}) calc(100% - {w}px),calc(100% - {f(d)}) 50%,calc(100% - {f(x)}) {w}px,{f(x)} {w}px)'
def diaring(w=2):
    d=w*2**.5; return f'polygon(evenodd,50% 0,100% 50%,50% 100%,0 50%,50% 0,50% {d:.2f}px,{d:.2f}px 50%,50% calc(100% - {d:.2f}px),calc(100% - {d:.2f}px) 50%,50% {d:.2f}px)'
VARS=f'''--fr-big:{frame(20,[(0,2,'rgba(201,162,90,.42)'),(2,4,'#0d0b14'),(6,2,'url(#g)')],24,GOLD)};
--fr-dim:{frame(10,[(0,2,'rgba(201,162,90,.5)')],14)};
--fr-sm:{frame(8,[(0,2,'rgba(201,162,90,.42)')],12)};
--fr-on:{frame(8,[(0,2,'#ecca88')],12)};
--fr-sel:{frame(11,[(0,2,'rgba(252,240,210,.55)'),(4,2,'#fcf0d2')],16)};
--hx34:{hexring(34,12)};--hx40:{hexring(40,13)};--hx30:{hexring(30,10)};--dia:{diaring()}'''
if __name__=='__main__': print(VARS)
