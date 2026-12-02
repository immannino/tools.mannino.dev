# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy", "pillow"]
# ///
"""Render Winter Grain wallpapers (Beacon, Eclipse, Signal Tree) as JPEGs.

Usage: uv run https://tools.mannino.dev/python/winter-grain-wallpapers.py [phone|desktop|ultrawide ...]
Writes to ./walls/ in the current directory. Sizes are 2160x4680, 3840x2160, 5120x2160.
"""
import os
os.makedirs('walls', exist_ok=True)
import numpy as np, sys
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom
F=np.float32
def C(h): return np.array([int(h[i:i+2],16)/255 for i in (1,3,5)],F)
SIZES={'phone':(2160,4680),'desktop':(3840,2160),'ultrawide':(5120,2160)}
def noise(rng,H,W,cell):
    a=rng.standard_normal((H//cell+4,W//cell+4))
    return zoom(a,cell,order=3)[:H,:W].astype(F)
class S:
    def __init__(s,fmt,bg,seed):
        s.W,s.H=SIZES[fmt]; s.rng=np.random.default_rng(seed); s.fmt=fmt
        s.U=min(s.W,s.H)
        s.y,s.x=np.mgrid[0:s.H,0:s.W].astype(F)
        s.img=np.ones((s.H,s.W,3),F)*C(bg)
    def mix(s,col,m):
        m=np.clip(m,0,1)[...,None]; s.img+= (C(col)-s.img)*m
    def add(s,col,m):  # screen blend: light
        m=np.clip(m,0,1)[...,None]; s.img=1-(1-s.img)*(1-C(col)*m)
    def smear(s,col,cx,cy,rx,ry,ang,op,wob=0.06):
        t=np.radians(ang); u=s.x-cx; v=s.y-cy
        a=u*np.cos(t)+v*np.sin(t); b=-u*np.sin(t)+v*np.cos(t)
        b=b+np.sin(a/(s.U*0.33)+cx)*s.U*wob
        s.mix(col,np.exp(-(((a/rx)**2+(b/ry)**2))**1.2)*op)
    def star(s,cx,cy,r,col='#fff4dc',streak=1.0):
        U=s.U; dx=np.abs(s.x-cx); dy=np.abs(s.y-cy); d=np.hypot(dx,dy)
        s.add(col,np.exp(-d/(r*.55))*.55)
        s.add(col,np.exp(-dx/(U*.0016))*np.exp(-dy/(r*1.5)))
        s.add(col,np.exp(-dy/(U*.0016))*np.exp(-dx/(r*1.5*streak)))
        s.add('#ffffff',np.exp(-(d/(r*.09))**2))
    def snow(s,n):
        for size,count,op in ((0.0011,n,.55),(0.0022,n//4,.7),(0.006,n//40,.28)):
            r=max(1.0,s.U*size); k=int(r*4)+1
            yy,xx=np.mgrid[-k:k+1,-k:k+1]; dot=np.exp(-((xx**2+yy**2)/r**2)**1.5).astype(F)
            for _ in range(int(count*s.W*s.H/8e6)):
                px=s.rng.integers(k,s.W-k); py=s.rng.integers(k,s.H-k)
                a=(dot*op*s.rng.uniform(.2,1))[...,None]
                sl=s.img[py-k:py+k+1,px-k:px+k+1]; sl+=(1-sl)*a
    def save(s,name):
        v=np.hypot((s.x-s.W/2)/s.W,(s.y-s.H/2)/s.H)
        s.img*= (1-0.38*np.clip((v-.25)/.45,0,1))[...,None]
        g=gaussian_filter(s.rng.standard_normal((s.H,s.W)).astype(F),0.7); g/=g.std()
        lum=s.img.mean(axis=2)
        s.img+=(g*(0.030+0.07*np.sqrt(np.clip(lum*(1-lum),0,.25))))[...,None]
        Image.fromarray((np.clip(s.img,0,1)*255).astype(np.uint8)).save(f'walls/{name}-{s.fmt}.jpg',quality=92,subsampling=0)

def beacon(fmt):
    s=S(fmt,'#01040a',4); W,H,U=s.W,s.H,s.U; p=fmt=='phone'
    sx,sy=(W*.5,H*.40) if p else (W*.68,H*.30)
    s.smear('#06463a',W*.3,H*.52,U*.9,U*.13,-22,.9)
    s.smear('#0fbf82',W*.78,H*.40,U*.7,U*.05,-24,.6)
    s.smear('#7a0b22',W*.15,H*.70,U*.8,U*.16,-12,.75)
    s.smear('#2a1a6e',W*.85,H*.62,U*.8,U*.2,-18,.7)
    s.snow(520)
    R=U*(1.35 if p else 1.9); px=W*.5 if p else W*.42; py=H*(.76 if p else .72)+R
    d=np.hypot(s.x-px,s.y-py)-R; side=np.clip((s.x-px)/(U*.75)+.5,0,1)[...,None]
    rim=C('#ff2b3d')*(1-side)+C('#27f0a0')*side
    atm=np.where(d>0,np.exp(-d/(U*.05))*.9+np.exp(-d/(U*.18))*.35,0)[...,None]
    s.img=1-(1-s.img)*(1-np.clip(rim*atm,0,1))
    inside=np.clip(.5-d,0,1)
    s.mix('#010206',inside*.97)
    s.img=1-(1-s.img)*(1-np.clip(rim*(np.where(d<=0,np.exp(d/(U*.035)),0)*.55)[...,None],0,1))
    s.add('#fff3e0',np.exp(-(d/(U*.0022))**2)*.9*np.exp(-((s.x-sx)/(U*.8))**2))
    s.star(sx,sy,U*.17,streak=2.6)
    s.add('#ffd48a',np.exp(-(((s.x-sx)/(U*.0018))**2))*np.clip((s.y-sy)/(U*.2),0,1)*np.clip(-d/(U*.01)+1,0,1)*np.where(d>0,1,0)*.28)
    s.save('beacon')

def eclipse(fmt):
    s=S(fmt,'#050104',9); W,H,U=s.W,s.H,s.U; p=fmt=='phone'
    cx,cy=(W*.5,H*.57) if p else (W*.66,H*.54); R=U*(.33 if p else .29)
    s.smear('#8c0719',cx-U*.35,cy+U*.15,U*.75,U*.22,-28,.95)
    s.smear('#056b3c',cx+U*.4,cy-U*.2,U*.7,U*.2,-32,.95)
    s.smear('#c8861a',cx+U*.1,cy+U*.38,U*.9,U*.04,-18,.65)
    s.smear('#ff2038',cx-U*.3,cy-U*.05,U*.35,U*.05,-30,.6)
    s.snow(380)
    # hanging filament
    s.add('#ffd996',np.exp(-((s.x-cx)/(U*.0013))**2)*np.where(s.y<cy-R*1.12,1,0)*.55)
    def ring(front):
        t=np.radians(-17); u=s.x-cx; v=s.y-cy
        a=u*np.cos(t)+v*np.sin(t); b=-u*np.sin(t)+v*np.cos(t)
        A,B=R*1.75,R*.36
        q=np.sqrt((a/A)**2+(b/B)**2)+1e-6
        d=np.abs(q-1)*q/np.sqrt((a/A**2)**2+(b/B**2)**2+1e-12)
        m=(np.exp(-(d/(U*.0022))**2)+np.exp(-d/(U*.016))*.3)
        return m*np.clip((b if front else -b)/(U*.02)+.5,0,1)
    s.add('#ffc766',ring(False)*.6)
    dx=(s.x-cx)/R; dy=(s.y-cy)/R; r=np.hypot(dx,dy); d=(r-1)*R
    halo=np.where(d>0,np.exp(-d/(U*.035)),0)
    ang=np.clip((dx-dy)*.5+.5,0,1)
    s.add('#2dffa0',halo*ang*.8); s.add('#ff2740',halo*(1-ang)*.85)
    s.mix('#030106',np.clip(.5-d,0,1))
    nz=np.sqrt(np.clip(1-r**2,0,1)); inside=np.clip(.5-d,0,1)
    fres=(1-nz)**2.6*inside
    s.add('#35ffa8',fres*np.clip(dx*.8-dy*.6,0,1)*1.1)
    s.add('#ff2e45',fres*np.clip(-dx*.8+dy*.3,0,1)*1.2)
    s.add('#ffbf55',fres*np.clip(dy*.9+dx*.3,0,1)*.9)
    # faceted latitude lines
    lat=np.arcsin(np.clip(dy+0.22*dx*0.3-0.18*(1-dx**2),-1,1))
    s.add('#ffd48a',np.exp(-((np.abs(lat-.12)*R)/(U*.0018))**2)*inside*.55*nz)
    s.add('#ffd48a',np.exp(-((np.abs(lat-.24)*R)/(U*.0012))**2)*inside*.35*nz)
    # cap
    cap=np.clip(1-np.maximum(np.abs(s.x-cx)-R*.14,np.abs(s.y-(cy-R*1.05))-R*.075),0,1)
    s.mix('#6b4a16',cap); s.add('#ffe2a0',cap*np.exp(-((s.x-cx+R*.06)/(R*.05))**2)*.8)
    s.add('#ffc766',ring(True)*.95)
    s.star(cx-R*.52,cy-R*.52,U*.075,streak=1.8)
    s.save('eclipse')

def tree(fmt):
    s=S(fmt,'#010605',12); W,H,U=s.W,s.H,s.U; p=fmt=='phone'
    cx=W*.5 if p else W*.64
    base=H*(.80 if p else .85); top=H*(.40 if p else .17)
    wid=U*(.37 if p else .31); h=base-top
    s.smear('#04563a',cx,base-h*.4,U*.55,U*.35,-70,.7)
    s.smear('#6e0820',cx-U*.6,base,U*.9,U*.1,-5,.85)
    s.smear('#123a8c',cx+U*.6,base-h*.15,U*.8,U*.09,-12,.7)
    s.smear('#8a5a10',cx,base+U*.03,U*.5,U*.04,0,.8,0)
    s.snow(420)
    s.add('#7dffc4',np.exp(-((s.x-cx)/(U*.006))**2)*np.clip((s.y-top)/(U*.04),0,1)*np.clip((base-s.y)/(U*.04),0,1)*.35)
    n=15; cols=['#ff3348','#ffc455','#ffffff']
    for i in range(n):
        f=i/(n-1); y0=base-h*.95*f; A=wid*(1-f*.92); B=A*.17
        a=s.x-cx; b=s.y-y0
        q=np.sqrt((a/A)**2+(b/B)**2)+1e-6
        d=np.abs(q-1)*q/np.sqrt((a/A**2)**2+(b/B**2)**2+1e-12)
        front=np.clip(b/(U*.012)+.5,0,1)
        s.add('#2bf59a',(np.exp(-(d/(U*.0019))**2)+np.exp(-d/(U*.012))*.28)*(.28+.72*front))
        for k in range(3):
            th=i*2.4+k*2.09
            nx,ny=cx+A*np.cos(th),y0+B*np.sin(th)
            rr=U*.0048*(1.0 if np.sin(th)>0 else .6); m=int(U*.05)
            xa,xb,ya,yb=int(nx)-m,int(nx)+m,int(ny)-m,int(ny)+m
            dd=np.hypot(s.x[ya:yb,xa:xb]-nx,s.y[ya:yb,xa:xb]-ny)
            L=np.clip(np.exp(-(dd/rr)**2)+np.exp(-dd/(rr*2.6))*.55,0,1)[...,None]
            sl=s.img[ya:yb,xa:xb]; sl[:]=1-(1-sl)*(1-C(cols[(i+k)%3])*L)
    s.star(cx,top-U*.02,U*.13,streak=1.6)
    s.save('tree')

fmts=sys.argv[1:] or list(SIZES)
for f in fmts:
    for fn in (beacon,eclipse,tree): fn(f)
