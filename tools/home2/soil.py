# 「挖下去」的土：預先算好的高解析圖（高度圖＋打光），兩張：土、挖開的地道（透明底）。python3 soil.py m|d
import sys,math,json
import numpy as np
from scipy import ndimage as nd
from PIL import Image,ImageDraw
M=sys.argv[1]; W,T,AMP,LAM=(450,1150,96,540) if M=='m' else (1600,1180,300,760)
K=2 if M=='m' else 1    # 輸出倍率
rng=np.random.default_rng(11 if M=='m' else 23); R=27; TOP=46; YE=T-292; FL=T-112
def noise(s,seed,sy=None):
    r=np.random.default_rng(seed); sy=sy or s; h,w=int(T/sy)+4,int(W/s)+4; g=r.random((h,w)); y=np.arange(T)/sy; x=np.arange(W)/s
    return nd.map_coordinates(g,np.meshgrid(y+1,x+1,indexing='ij'),order=3,mode='reflect')
def fbm(s,seed,o=4): return sum(noise(max(1.6,s/2**i),seed+i)*.5**i for i in range(o))/sum(.5**i for i in range(o))
Y,X=np.mgrid[0:T,0:W].astype(float)
px=lambda y:W/2+AMP*np.sin((y-TOP)/LAM*2*math.pi)*np.clip((y-TOP)/70,0,1)*(1-np.clip((y-YE+40)/120,0,1)*.35)
# ---- 高度圖：土塊（大小兩種）＋細砂 ----
def clod(n,seed):
    r=np.random.default_rng(seed); p=np.ones((T,W),bool); ys=r.integers(0,T,n); xs=r.integers(0,W,n); p[ys,xs]=False; d,idx=nd.distance_transform_edt(p,return_indices=True); 
    lab=idx[0].astype(np.int64)*W+idx[1]; rr=math.sqrt(T*W/n/math.pi); return np.clip(1-(d/rr/1.25)**2,0,1),(lab*2654435761%1000)/1000
c1,l1=clod(int(T*W/190),3); c2,l2=clod(int(T*W/36),5); big=fbm(90,7); fine=noise(1.7,90)
H=c1*3.6*(.45+l1*.9)+c2*1.5+fine*1.2+big*10
# ---- 顏色：三層土，交界歪歪的 ----
dep=(Y-TOP)/(YE-TOP)+(fbm(130,31)-.5)*.34; pal=np.array([[104,66,44],[92,54,42],[70,48,62],[44,33,54]],float); q=np.clip(dep*3,0,2.999); i0=q.astype(int); f=(q-i0); f=np.clip((f-.5)*3.4+.5,0,1)[...,None]
col=pal[i0]*(1-f)+pal[i0+1]*f; col=col*(.86+.28*l1[...,None]*.8+.16*(l2[...,None]-.5))*(.9+.34*(big[...,None]-.5))
# ---- 石頭、樹根 ----
used=[]; beds=[]
for i,fr in enumerate((.56 if M=='m' else .677,)):   # 一個小洞，鬧鐘波豆在裡面睡覺
    y=TOP+(YE-TOP)*fr; s=-1 if M=='d' or px(y)>W/2 else 1; beds.append((float(np.clip(px(y)+s*(R+30),34,W-34)),float(y),s))
stone=np.zeros((T,W)); scol=np.zeros((T,W,3)); ns=noise(7,55)
def free(x,y,r): return abs(x-px(y))>R+r+9 and all(math.hypot(x-b[0],y-b[1]+10)>R+r+8 for b in beds) and all(math.hypot(x-u[0],y-u[1])>r+u[2]+10 for u in used)
n=0
for _ in range(4000):
    if n>=(17 if M=='m' else 46): break
    r=5+rng.random()**2.4*(19 if M=='m' else 24); x=rng.random()*W; y=TOP+34+rng.random()*(YE-TOP-70)
    if not free(x,y,r): continue
    a=rng.random()*math.pi; e=.62+.3*rng.random(); dx,dy=X-x,Y-y; u=(dx*math.cos(a)+dy*math.sin(a))/r; v=(-dx*math.sin(a)+dy*math.cos(a))/(r*e); d=np.maximum(0,(np.abs(u)**2.5+np.abs(v)**2.5)**(1/2.5)+(ns-.5)*.34); d=np.maximum(d,0)
    m=d<1; stone=np.where(m,np.maximum(stone,0)+0,stone); hh=np.sqrt(np.clip(1-d**2.2,0,1))*r*.62; fac=np.floor((hh+ns*3)/2.6)*2.6; H=np.where(m,fac*.55+hh*.45+7+fine*.8,H); b=.82+.36*rng.random(); dd=np.clip((y-TOP)/(YE-TOP),0,1); base=np.array([118,104,98])*(1-dd)+np.array([92,82,112])*dd
    col=np.where(m[...,None],base*b*(.93+.14*l2[...,None]),col); stone=np.where(m,1,stone); used.append((x,y,r)); n+=1
def root(x,y,ang,w,L):
    global H,col
    im=Image.new('L',(W,T)); d=ImageDraw.Draw(im); pts=[]; 
    for i in range(L):
        ww=w*(1-i/L)+.8; d.ellipse((x-ww,y-ww,x+ww,y+ww),fill=255); pts.append((x,y,ww)); ang+=(rng.random()-.5)*.36+(math.pi/2-ang)*.02; x+=math.cos(ang)*1.6; y+=math.sin(ang)*1.6
        if i>L*.35 and rng.random()<.02 and w>2.2: root(x,y,ang+(.7 if rng.random()<.5 else -.7),ww*.6,int((L-i)*.55))
    m=(np.asarray(im)>0)&(stone==0); dt=nd.distance_transform_edt(m); H=np.where(m,np.sqrt(dt)*4+8,H); col=np.where(m[...,None],np.array([136,98,66])*(.9+.2*l2[...,None]),col)
for _ in range(5 if M=='m' else 15):
    x=rng.random()*W
    if abs(x-px(TOP+40))<R+34: continue
    root(x,TOP+2,math.pi/2+(rng.random()-.5)*.9,3.1+rng.random()*1.8,int(60+rng.random()*90))
# ---- 打光：光從左上 ----
def light(H,L=(-.5,-.72,.62),k=.62):
    gy,gx=np.gradient(nd.gaussian_filter(H,.55)); nx,ny,nz=-gx*k,-gy*k,np.ones_like(H); l=np.sqrt(nx*nx+ny*ny+1); L=np.array(L)/np.linalg.norm(L); return np.clip((nx*L[0]+ny*L[1]+nz*L[2])/l,0,1)
lit=light(H); ao=np.clip(1-(nd.gaussian_filter(H,5)-H)*.07,.55,1.08); shade=(.34+lit*1.02)*ao; shade=np.round(shade*13)/13*.55+shade*.45
warm=np.array([1.08,1.0,.9]); cool=np.array([.86,.88,1.08]); tint=cool+(warm-cool)*np.clip(shade,0,1)[...,None]; soil=col*shade[...,None]*tint
dark=1-.46*np.clip((Y-TOP)/(YE-TOP),0,1)**.8; soil*=dark[...,None]
ed=np.minimum(X,W-X)/W; soil*=(.72+.28*np.clip(ed/.22,0,1))[...,None] if M=='d' else (.84+.16*np.clip(ed/.16,0,1))[...,None]
# ---- 埋在土裡的小東西 ----
ART={'bone':['.ww.....ww.','wwww...wwww','.wwwwwwwww.','.wssssssss.','wwww...wwww','.ss.....ss.'],'key':['.ggg.......','gY.Yg......','g...ggggggY','gY.dd..g.g.','.ggd...d.g.'],'gem':['..cWWc..','.cWWCCc.','cCCCCCCd','.cCCCCd.','..cCCd..','...dd...'],'fossil':['..ssss..','.sw..ws.','sw.ss.ws','s.sw.s.s','s.s..w.s','sw..ss.s','.sw...s.','..ssss..'],'coin':['.gYg.','gYYgg','gYggd','gggdd','.gdd.']}
C=dict(w=(232,222,200),s=(176,160,142),g=(226,172,78),Y=(255,236,168),d=(120,84,48),c=(70,128,170),C=(112,190,222),W=(232,250,255))
S2=2; items=[]
for k,fr,sd in (('bone',.12,-1),('coin',.31,1),('key',.5,1),('gem',.72,-1),('fossil',.9,1)) if M=='m' else (('bone',.13,-1),('fossil',.24,1),('coin',.38,-1),('key',.5,1),('gem',.66,-1),('bone',.8,1),('coin',.92,-1)):
    for _ in range(600):
        y=TOP+(YE-TOP)*fr+rng.random()*50-25; x=px(y)+sd*(R+34+rng.random()*(W*.34)); 
        if 22<x<W-34 and free(x,y,13): break
    else: continue
    used.append((x,y,13)); A=ART[k]; x0,y0=int(x-len(A[0])*S2/2),int(y-len(A)*S2/2); bed=np.zeros((T,W)); 
    for j,r in enumerate(A):
        for i,ch in enumerate(r):
            if ch!='.': bed[y0+j*S2:y0+j*S2+S2,x0+i*S2:x0+i*S2+S2]=1
    halo=nd.gaussian_filter(bed,3.2); soil*=(1-.62*np.clip(halo*1.7,0,1)*(1-bed))[...,None]
    for j,r in enumerate(A):
        for i,ch in enumerate(r):
            if ch!='.': soil[y0+j*S2:y0+j*S2+S2,x0+i*S2:x0+i*S2+S2]=np.array(C[ch])*(.94-.3*fr)
# ---- 地底下的空間＋地面 ----
edge=YE+16*(fbm(46,77)-.5)*2+7*(noise(9,78)-.5)*2-np.abs(X-W/2)/W*34; cav=np.clip((Y-edge),0,None)
g=np.exp(-(((X-W/2)/(W*(.46 if M=='m' else .26)))**2+((Y-(YE+FL)/2-16)/120)**2)); cave=np.array([17,13,25])+np.array([74,50,56])*(g*.92)[...,None]; cave*=np.clip(.35+cav/46,0,1)[...,None]
wall=np.clip((lit-.55)*26,-7,16)[...,None]*np.clip(1-cav/210,0,1)[...,None]*.5; cave=cave+wall
flo=FL+3.2*(fbm(40,81)-.5)*2; fm=Y>flo; fd=np.clip((Y-flo)/70,0,1); floor=np.array([128,92,74])*(.3+lit*.9)[...,None]*(1-fd)[...,None]**1.3*(.35+.75*np.exp(-((X-W/2)/(W*(.44 if M=='m' else .24)))**2))[...,None]+np.array([13,11,20])*fd[...,None]
rim=((Y-flo)>=0)&((Y-flo)<2); floor=np.where(rim[...,None],floor*1.5+14,floor); under=np.where(fm[...,None],floor,cave); mix=(Y>edge)[...,None]; out=np.where(mix,under,soil)
lip=(np.abs(Y-edge)<2.2)[...,None]&~mix; out=np.where(lip,out*.5,out); end=np.clip((Y-(T-64))/58,0,1)[...,None]; out=out*(1-end)+np.array([13,11,20])*end
# ---- 草皮：跟第一屏傍晚的草同色，上緣透明 ----
al=np.ones((T,W)); gr=TOP+4.5*(fbm(38,61)-.5)*2; al[Y<gr]=0; top=np.clip((Y-gr)/15,0,1); gc=np.array([66,46,50])*(.5+lit*.75)[...,None]; out=np.where((Y>=gr)[...,None]&(top<1)[...,None],gc*(1-top)[...,None]**.6+out*(1-(1-top)[...,None]**.6),out)
im=Image.new('RGBA',(W,T)); d=ImageDraw.Draw(im)
for _ in range(int(W*2.5)):
    x=rng.random()*W; y0=gr[0,min(W-1,int(x))]+2+rng.random()*5; h=5+rng.random()**1.7*19; b=(rng.random()-.5)*9; t=rng.random(); c=(int(58+t*64),int(40+t*34),int(46+t*6)) if t<.86 else (196,128,70); d.line([(x,y0),(x+b*.4,y0-h*.55),(x+b,y0-h)],fill=c+(255,),width=1 if h>14 or rng.random()<.6 else 2)
# ---- 地道（透明底）＋夥伴睡覺的小洞 ----
dy=1.0; slope=np.gradient(px(np.arange(T)))[:,None]; dist=np.abs(X-px(Y))/np.sqrt(1+slope**2); dist=np.where(Y<TOP-6,1e3,dist)
bedm=np.full((T,W),1e3)
for bx,by,s in beds: bedm=np.minimum(bedm,np.hypot((X-bx)/1.12,Y-by+14)+1)
wob=(noise(13,91)-.5)*7+(noise(4,92)-.5)*3; RB=25
def hole(dd,rad):
    e=rad+wob-dd; m=e>0; back=col*.30*(.55+lit*.5)[...,None]*np.array([.9,.86,1.12]); inner=np.clip(e/13,0,1); tl=np.clip(nd.shift(e,(7,5),mode='nearest')/12,0,1); c=back*(.42+.58*tl[...,None])*(.75+.25*inner[...,None]); c=c*dark[...,None]**.5+np.array([7,5,11])
    rimm=(e<=0)&(e>-3.4); rl=np.clip(.55+(Y*0+1)*.25,0,1); return m,rimm,c
mt,rt,ct=hole(np.minimum(dist,np.where(Y<YE+30,1e3,1e3)) if 0 else dist,R); mb,rb,cb=hole(bedm,RB); mt&=(Y<edge)&(Y>gr-1); rt&=(Y<edge)&(Y>gr+5)
lower=light(nd.gaussian_filter(np.where(mt|mb,0,16.),1.6),k=.5)
base=out.copy(); base=np.where(mb[...,None],cb,base); base=np.where((rb&~mb)[...,None],base*(.55+lower[...,None]*1.1),base)
A=np.asarray(im).astype(float); ga=A[...,3:]/255; base=base*(1-ga)+A[...,:3]*ga; al=np.maximum(al,ga[...,0])
al*=np.clip((T-Y)/2,0,1)
def save(rgb,a,f,q):
    g=np.dstack([rgb,a*255]).clip(0,255).astype('uint8'); i=Image.fromarray(g,'RGBA'); i=i.resize((W*K,T*K),Image.NEAREST) if K>1 else i; i.save(f,quality=q,method=6,alpha_quality=90); import os; print(f,i.size,os.path.getsize(f)//1024,'KB')
save(base,al,f'fx_soil_{M}.webp',80)
tun=np.where(mt[...,None],ct,base*(.55+lower[...,None]*1.1)); ta=(mt|(rt&~mb)).astype(float); ta=np.where(rt&~mt,.85*ta,ta); save(tun,ta,f'fx_tun_{M}.webp',76)
json.dump(dict(W=W,T=T,AMP=AMP,LAM=LAM,TOP=TOP,YE=YE,FL=FL,R=R,beds=beds),open(f'geo_{M}.json','w'))
