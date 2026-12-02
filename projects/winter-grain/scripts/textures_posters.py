import numpy as np, sys
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom, map_coordinates
W,H=1280,1600
def hexc(h): return np.array([int(h[i:i+2],16) for i in (1,3,5)],float)/255
def lown(rng,cells):
    a=rng.standard_normal((cells[1]+3,cells[0]+3))
    z=zoom(a,(H/cells[1],W/cells[0]),order=3)[:H,:W]
    return z
def render(name,bg,blobs,seed,warp=90,grain=0.085):
    rng=np.random.default_rng(seed)
    yy,xx=np.mgrid[0:H,0:W].astype(float)
    dx=lown(rng,(3,4))*warp; dy=lown(rng,(3,4))*warp
    X=(xx+dx)/W; Y=(yy+dy)/H
    img=np.ones((H,W,3))*hexc(bg)
    # blob: colour, cx, cy, rx, ry, angle(deg), opacity
    for c,cx,cy,rx,ry,ang,op in blobs:
        t=np.radians(ang); u=(X-cx)*W; v=(Y-cy)*H
        a=u*np.cos(t)+v*np.sin(t); b=-u*np.sin(t)+v*np.cos(t)
        m=np.exp(-(((a/(rx*W))**2+(b/(ry*W))**2))**1.35)*op
        img=img*(1-m[...,None])+hexc(c)*m[...,None]
    for k in range(3): img[...,k]=gaussian_filter(img[...,k],14)
    # film grain: fine, luminance-led, a touch of chroma
    g=gaussian_filter(rng.standard_normal((H,W)),0.6); g/=g.std()
    ch=rng.standard_normal((H,W,3))
    lum=img.mean(axis=2,keepdims=True)
    amt=grain*(0.55+0.9*np.sqrt(np.clip(lum*(1-lum),0,.25)))
    img=img+(g[...,None]+0.3*ch)*amt*0.75
    Image.fromarray((np.clip(img,0,1)*255).astype(np.uint8)).save(f'tex/{name}.jpg',quality=88)
render('polar','#02060d',[
 ('#1b2fd0',.15,.78,.75,.30,-20,.95),('#16d9a0',.70,.45,.85,.11,-32,.95),('#b8ffd9',.80,.38,.42,.035,-32,.8),
 ('#7a3cff',.35,.66,.80,.12,-24,.85),('#0b8fb0',.95,.62,.5,.2,-30,.7),('#02060d',.25,.12,.9,.35,-15,.9)],3)
render('cranberry','#100206',[
 ('#8c0a24',.5,.75,.95,.45,8,.95),('#ff2338',.85,.52,.65,.17,-14,.95),('#ff7a45',1.0,.46,.35,.07,-14,.9),
 ('#ff5c8a',.08,.80,.45,.14,18,.8),('#ffd3a1',.92,.47,.2,.03,-14,.8),('#100206',.2,.18,.85,.34,10,.92),('#2a0210',.4,.99,.9,.14,0,.6)],11)
render('evergreen','#020d09',[
 ('#0a5a3c',.2,.72,.8,.4,35,.95),('#2fbf63',.75,.25,.65,.14,48,.9),('#c9f26b',.9,.12,.35,.06,48,.85),
 ('#ffb43a',.92,.80,.45,.17,-38,.95),('#e8322a',1.02,.93,.45,.14,-35,.9),('#1d4fa8',-.02,.55,.45,.09,18,.7),('#020d09',.25,.18,.7,.3,40,.85)],7)
render('frost','#e9eef8',[
 ('#7ea6ff',.1,.2,.55,.35,60,.9),('#c6b4ff',.75,.35,.75,.18,-18,.9),('#ffffff',.45,.52,.9,.12,-18,.9),
 ('#8fd6ee',.85,.75,.6,.28,-25,.9),('#3f63e0',.05,.98,.65,.24,12,.85),('#f4c9e4',.15,.68,.5,.14,-20,.8)],21,warp=110,grain=0.07)
render('hearth','#0c0402',[
 ('#6e1405',.5,.92,1.0,.5,0,.95),('#ff5a0a',.45,.86,.55,.25,-8,.95),('#ffc247',.5,.93,.3,.14,0,.95),('#fff0c4',.52,.98,.17,.07,0,.9),
 ('#d1123f',.05,.66,.4,.2,55,.8),('#ff7a1a',.8,.62,.14,.42,16,.6),('#7b1e6e',1.0,.45,.4,.18,70,.55)],5,warp=140)
render('midnight','#01030b',[
 ('#1b22e8',.35,.62,1.0,.28,-6,.95),('#ff3d8f',.95,.52,.6,.13,-9,.95),('#ffb0c4',.9,.50,.35,.035,-9,.85),
 ('#6a2cf0',.25,.80,.7,.15,-4,.85),('#2a6bff',.1,.48,.55,.05,-8,.8),('#01030b',.55,.71,.7,.028,-7,.85),('#1b22e8',.6,1.0,.9,.18,0,.8),('#01030b',.3,.1,.9,.35,-5,.92)],9,warp=45)
