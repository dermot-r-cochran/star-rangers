"""Script steps of the second Season 23 round (images.md, section 149).

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`. Needs
Python with numpy and Pillow.

    python scripts/blockouts/s23-redo-retouch.py <step> <takes folder>

guides: painted limb shapes on the corridor and archive plates (round 2).
join:   the portrait, round 2: lower half of take 15, sheet edge of take 13.
crops:  painted limb shapes on the corridor plates, cropped (round 3).
paste:  the answers set back into the plates and darkened to the near light.
c04-crop, c04-paste: the same for C4, with one smaller limb (round 3).
eyes:   K's plain eyes in place of the portrait's lidded ones; the third argument is K.
heal:   eyes healed off the portrait and C1; plain strokes on C4's slate, six bars on its badge.
smudge: the dark notch above the eye nearest the box, on take 16; the third argument is take 16. The filed portrait.
c04-bare: take 29 with its limb replaced by the plate it was made on: take 35, the filed picture. The third argument is take 29.
The folder holds the generator's answers under the names used below. The
result is still a generated picture: tag it with
`node scripts/tag-provenance.js <out.jpg> --source generated`.
"""
import sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

STEP, T = sys.argv[1], sys.argv[2].replace('\\', '/').rstrip('/') + '/'


def cat(p,n=60):
    p=[np.array(q,float) for q in p]; p=[2*p[0]-p[1]]+p+[2*p[-1]-p[-2]]; o=[]
    for i in range(1,len(p)-2):
        a,b,c,d=p[i-1:i+3]
        for k in range(n):
            t=k/n; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o
def limb(im,pts,eyes,light=(-.6,-.7),col=(158,162,150),dark=.35):
    a=np.asarray(im,float).copy(); H,W=a.shape[:2]; q=cat(pts); Y,X=np.mgrid[0:H,0:W]
    best=np.full((H,W),9.); nx=np.zeros((H,W)); ny=np.zeros((H,W)); par=np.zeros((H,W))
    for i,(x,y,r) in enumerate(q[::3]):
        r=r*(1+.05*np.sin(i*.5)); x0,x1,y0,y1=int(max(0,x-r)),int(min(W,x+r+1)),int(max(0,y-r)),int(min(H,y+r+1))
        if x0>=x1 or y0>=y1: continue
        dx=(X[y0:y1,x0:x1]-x)/r; dy=(Y[y0:y1,x0:x1]-y)/r; d=np.hypot(dx,dy); m=d<best[y0:y1,x0:x1]
        for A,v in ((best,d),(nx,dx),(ny,dy)): A[y0:y1,x0:x1][m]=v[m]
        par[y0:y1,x0:x1][m]=i
    m=best<1; nz=np.sqrt(np.clip(1-best**2,0,1)); sh=np.clip(.45+.38*nz+.42*(nx*light[0]+ny*light[1]),dark,1.1)*(1+.05*np.sin(par*2.1))
    # soft contact shadow
    s=Image.fromarray((m*255).astype('uint8')).transform((W,H),Image.AFFINE,(1,0,-40,0,1,-50)).filter(ImageFilter.GaussianBlur(45)); a*=(1-.55*np.asarray(s,float)/255)[...,None]
    c=np.array(col)[None,None,:]*sh[...,None]+np.random.default_rng(1).normal(0,5,(H,W,1)); a[m]=c[m]
    for t,ox,oy,r in eyes:
        x,y,R=q[int(t*(len(q)-1))]; ex,ey=x+ox*R,y+oy*R; e=((X-ex)/r)**2+((Y-ey)/(r*.75))**2<1; a[e]=(22,20,20); g=((X-ex+r*.3)**2+(Y-ey+r*.3)**2)<(r*.2)**2; a[g]=(150,150,150)
    return Image.fromarray(np.clip(a,0,255).astype('uint8'))

def c1(src,out,dx=0):
    im=Image.open(src).convert('RGB').resize((2752,1536))
    im=limb(im,[(2860,820,170),(2640,790,160),(2440,870,140),(2310,1040,125),(2290,1240,120),(2350,1420,130),(2430,1660,140)],[(.30,-.35,-.55,15),(.47,-.6,-.25,14),(.72,-.65,0,15)],light=(-.8,-.45),col=(140,146,138))
    im=limb(im,[(2880,1090,190),(2680,1110,175),(2500,1230,150),(2380,1420,140),(2250,1680,150)],[(.33,-.45,-.45,15),(.66,-.6,-.35,14)],light=(-.8,-.45),col=(135,141,133)); im.save(out,quality=95)

def c4(src,out):
    im=Image.open(src).convert('RGB').resize((2752,1536))
    im=limb(im,[(-220,1010,270),(160,1060,235),(520,1130,190),(850,1130,155),(1110,1200,130),(1230,1350,115),(1190,1540,115),(1100,1720,120)],[(.30,.1,-.62,16),(.45,.25,-.55,15),(.57,.45,-.35,14)],light=(.55,-.6),col=(150,146,134),dark=.18); im.save(out,quality=95)

def heal(a,c,r,off,ry=None):
    ry=ry or r; x,y=c; p=12; X0,X1,Y0,Y1=x-r-p,x+r+p,y-ry-p,y+ry+p
    d=a[Y0:Y1,X0:X1].copy(); s=a[Y0+off[1]:Y1+off[1],X0+off[0]:X1+off[0]].copy()
    yy,xx=np.mgrid[Y0:Y1,X0:X1]; m=((xx-x)/r)**2+((yy-y)/ry)**2<1; e=d-s; e[m]=e[~m].mean(0)
    for _ in range(5000):
        b=(np.roll(e,1,0)+np.roll(e,-1,0)+np.roll(e,1,1)+np.roll(e,-1,1))/4; e[m]=b[m]
    d[m]=(s+e)[m]; a[Y0:Y1,X0:X1]=d
def portrait(src,out,spots):
    a=np.asarray(Image.open(src).convert('RGB'),float).copy()
    for s in spots: heal(a,*s)
    Image.fromarray(np.clip(a,0,255).astype('uint8')).save(out,quality=95)
def slate(src,out,quad,badge,rows=13):
    im=Image.open(src).convert('RGB'); W,H=im.size; k=3
    q=[np.array(p,float) for p in quad]; A=[];b=[]
    for (u,v),(x,y) in zip(((0,0),(1,0),(1,1),(0,1)),q): A+=[[u,v,1,0,0,0,-u*x,-v*x],[0,0,0,u,v,1,-u*y,-v*y]]; b+=[x,y]
    h=np.linalg.solve(np.array(A),np.array(b)); M=lambda u,v:tuple((h[3*i]*u+h[3*i+1]*v+h[3*i+2])/(h[6]*u+h[7]*v+1) for i in (0,1))
    xs=[p[0] for p in quad];ys=[p[1] for p in quad]; bx=(int(min(xs))-6,int(min(ys))-6,int(max(xs))+6,int(max(ys))+6); c=im.crop(bx); w,hh=c.size
    P=lambda u,v:tuple((np.array(M(u,v))-bx[:2])*k)
    mk=Image.new('L',(w*k,hh*k),0); ImageDraw.Draw(mk).polygon([P(.004,-.03),P(.996,-.03),P(.998,1.005),P(.002,1.005)],fill=255); mk=mk.resize((w,hh),3)
    a=np.asarray(c,float); med=np.asarray(Image.fromarray(a.astype('uint8')).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(12)),float)
    med=np.minimum(med,np.percentile(a.reshape(-1,3),45,axis=0)+8)*.92
    a2=med+np.random.default_rng(2).normal(0,2.2,(hh,w,1)); m=np.asarray(mk,float)[...,None]/255; a=a*(1-m)+a2*m
    st=Image.new('L',(w*k,hh*k),0); d=ImageDraw.Draw(st)
    for r in range(rows):
        v=.06+(r+.5)*.88/rows; u=.03+random.uniform(0,.01); n=0; end=.97 if r<rows-1 else .42
        while u<end:
            t=random.uniform(-.0009,.0009); l=random.uniform(.38,.5)*.88/rows*.85; vv=v+random.uniform(-.004,.004)
            d.line([P(u+t,vv-l),P(u-t,vv+l)],fill=random.randint(150,235),width=4); n+=1; u+=random.uniform(.0095,.0125)
            if n%5==0: u+=random.uniform(.008,.013)
    s=np.asarray(st.resize((w,hh),3).filter(ImageFilter.GaussianBlur(.6)),float)[...,None]/255*.9; a=a*(1-s)+np.array([188,186,176])*s
    im.paste(Image.fromarray(np.clip(a,0,255).astype('uint8')),bx[:2])
    if badge:
        x0,y0,x1,y1=badge; w,hh=x1-x0,y1-y0; B=Image.new('RGB',(w*4,hh*4),(176,170,160)); d=ImageDraw.Draw(B)
        for cx in (.10,.60):
            for ry in (.2,.45,.7): d.rounded_rectangle((cx*w*4,ry*hh*4,(cx+.36)*w*4,(ry+.13)*hh*4),6,fill=(112,118,104))
        B=B.resize((w,hh),3).filter(ImageFilter.GaussianBlur(.7)); mm=Image.new('L',(w,hh),0); ImageDraw.Draw(mm).rectangle((1,1,w-2,hh-2),fill=255); im.paste(B,(x0,y0),mm.filter(ImageFilter.GaussianBlur(.7)))
    im.save(out,quality=95)

def beads(src,out,ref,spots):
    """each lidded eye healed with the limb's own skin, then one of K's plain eyes set in its place"""
    a=np.asarray(Image.open(src).convert('RGB'),float).copy(); k=np.asarray(Image.open(ref).convert('RGB'),float)
    for (x,y),r,off,z in spots:
        heal(a,(x,y),r,off); R=int(22*z); n=R+12; m=int(n/z); s=np.asarray(Image.fromarray(k[1472-m:1472+m,2164-m:2164+m].astype('uint8')).resize((2*n,2*n),3),float)
        d=a[y-n:y+n,x-n:x+n].copy(); yy,xx=np.mgrid[-n:n,-n:n]; mk=np.hypot(xx,yy)<R; e=d-s; e[mk]=e[~mk].mean(0)
        for _ in range(3000):
            b=(np.roll(e,1,0)+np.roll(e,-1,0)+np.roll(e,1,1)+np.roll(e,-1,1))/4; e[mk]=b[mk]
        d[mk]=(s+e)[mk]; q=np.clip((17*z-np.hypot(xx,yy*1.12))/3,0,1)[...,None]; a[y-n:y+n,x-n:x+n]=d*(1-.68*q)
    Image.fromarray(np.clip(a,0,255).astype('uint8')).save(out,quality=95)


A = [(2900, 985, 165), (2640, 955, 140), (2390, 1000, 105), (2235, 1125, 86), (2285, 1265, 80), (2450, 1340, 88), (2640, 1480, 100), (2780, 1660, 110)]
B = [(2900, 1200, 130), (2660, 1175, 118), (2450, 1235, 92), (2290, 1390, 76), (2200, 1680, 84)]

C=[(-160,1150,185),(150,1130,165),(480,1120,135),(800,1085,112),(1020,1120,100),(1120,1260,92),(1090,1440,95),(1010,1640,100)]


def mask():
    z=Image.new('RGB',(2752,1536),(0,0,0)); m=np.zeros((1536,2752))
    Y,X=np.mgrid[0:1536,0:2752]
    for p in (A,B):
        for x,y,r in cat(p)[::4]: m[(X-x)**2+(Y-y)**2<(r*1.04)**2]=255
    return Image.fromarray(m.astype('uint8'))


if STEP == 'guides':
    c1(T+'c1-cl1/v1.jpg', T+'g-c1a.jpg'); c1(T+'c1-cl3/v1.jpg', T+'g-c1b.jpg'); c4(T+'c4-plate/v1.jpg', T+'g-c4a.jpg'); c4(T+'c4-plate/v3.jpg', T+'g-c4b.jpg')
elif STEP == 'join':
    a=Image.open(T+'m-2/v3.jpg').convert('RGB'); b=Image.open(T+'m-2/v1.jpg').convert('RGB').resize(a.size)
    A=np.asarray(a,float);B=np.asarray(b,float); k=a.size[0]/1200
    m=Image.new('L',a.size,0); m.paste(255,(int(330*k),int(40*k),int(860*k),int(290*k))); m=m.filter(ImageFilter.GaussianBlur(14*k/2.3))
    box=(slice(int(60*k),int(110*k)),slice(int(100*k),int(300*k)))
    B=B*(A[box].mean((0,1))/B[box].mean((0,1)))
    w=np.asarray(m,float)[...,None]/255; Image.fromarray(np.clip(A*(1-w)+B*w,0,255).astype('uint8')).save(T+'m-comp.jpg',quality=95)
elif STEP == 'crops':
    for a, n in (('c1-cl1', 'a'), ('c1-cl3', 'b')):
        im = Image.open(T+a+'/v1.jpg').convert('RGB').resize((2752, 1536))
        im = limb(im, A, [(.27, -.3, -.62, 13), (.42, -.7, -.2, 12)], light=(-.8, -.5), col=(150, 154, 144))
        im = limb(im, B, [(.42, -.35, -.6, 13), (.68, -.7, -.2, 12)], light=(-.8, -.5), col=(150, 154, 144))
        im.crop((1240, 685, 2752, 1536)).save(T+'g2-c1%s.jpg' % n, quality=95)
elif STEP == 'paste':
    L=mask(); near=L.filter(ImageFilter.MaxFilter(81)).filter(ImageFilter.GaussianBlur(22)); lm=np.asarray(L.filter(ImageFilter.GaussianBlur(4)),float)[...,None]/255
    for pl,d,n in (('c1-cl1','c1-3a',3),('c1-cl3','c1-3b',2)):
        P0=Image.open(T+pl+'/v1.jpg').convert('RGB').resize((2752,1536))
        for v in range(1,n+1):
            c=Image.open(T+'%s/v%d.jpg'%(d,v)).convert('RGB').resize((1512,851),3)
            g=P0.copy(); g.paste(c,(1240,685)); a=np.asarray(g.filter(ImageFilter.GaussianBlur(1.1)),float); b=np.asarray(P0,float)
            X=np.arange(2752)[None,:,None]; Y=np.arange(1536)[:,None,None]
            gain=np.clip(.86-.30*(X-2150)/600-.10*(Y-1000)/536,.42,.86)
            a=a*(1-lm)+(a*gain*np.array([.97,1.0,.99]))*lm+np.random.default_rng(v).normal(0,2.5,(1536,2752,1))*lm
            w=np.asarray(near,float)[...,None]/255
            Image.fromarray(np.clip(b*(1-w)+a*w,0,255).astype('uint8')).save(T+'%s/c%d.jpg'%(d,v),quality=95)
elif STEP == 'heal':
    random.seed(23); E = (2382, 921)
    portrait(T+'m-3/v1.jpg', T+'m-3/h1.jpg', [((1267, 424), 66, (-45, 125)), ((354, 1348), 62, (135, -50)), ((232, 966), 34, (75, 45))])
    far, bend = ((2590, 900), 20, (E[0]-2590, E[1]-900), 16), ((2181, 1097), 19, (38, -14), 17)
    portrait(T+'c1-3a/c3.jpg', T+'c1-3a/h3.jpg', [far, bend, ((2383, 1083), 28, (62, -62)), ((2405, 1350), 28, (-55, 70))])
    portrait(T+'c1-3b/c2.jpg', T+'c1-3b/h2.jpg', [far, bend])
    quad, badge = [(1309, 755), (1722, 763), (1803, 896), (1207, 884)], (2063, 585, 2085, 621)
    slate(T+'c4-2b/v1.jpg', T+'c4-2b/h1.jpg', quad, badge); slate(T+'c4-2b/v2.jpg', T+'c4-2b/h2.jpg', quad, badge)
    slate(T+'c4-2a/v2.jpg', T+'c4-2a/h2.jpg', [(1458, 836), (1840, 841), (1860, 893), (1438, 887)], None, 11)
elif STEP == 'eyes':
    beads(T+'m-3/h1.jpg', T+'m-3/b1.jpg', sys.argv[3], [((889,785),44,(70,95),1),((183,1249),42,(100,10),1),((684,1118),42,(-75,75),1),((1306,1137),44,(115,38),1),((1541,1258),46,(110,22),1),((2174,1241),42,(-120,4),.95)])
elif STEP == 'c04-crop':
    im = limb(Image.open(T+'c4-plate/v3.jpg').convert('RGB').resize((2752, 1536)), C, [(.24, .1, -.62, 13), (.38, .25, -.55, 13), (.5, .45, -.35, 12)], light=(.55, -.6), col=(150, 146, 134), dark=.18)
    im.crop((0, 685, 1512, 1536)).save(T+'g4-c4b.jpg', quality=95)
elif STEP == 'c04-paste':
    im=Image.open(T+'c4-plate/v3.jpg').convert('RGB').resize((2752,1536)); P0=np.asarray(im,float)
    Y,X=np.mgrid[0:1536,0:2752]
    def msk(f):
        m=np.zeros((1536,2752))
        for i,(x,y,r) in enumerate(cat(C)[::3]):
            r=r*(1+.05*np.sin(i*.5))*f; m[(X-x)**2+(Y-y)**2<r*r]=1
        return m
    m=np.asarray(Image.fromarray((msk(.975)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(2.5)),float)[...,None]/255
    # shadow: the plate darkened under and to the left of the limb, none of the painted shape
    s=Image.fromarray((msk(1)*255).astype('uint8')).transform((2752,1536),Image.AFFINE,(1,0,30,0,1,-42)); s1=np.asarray(s.filter(ImageFilter.GaussianBlur(42)),float)/255; s2=np.asarray(Image.fromarray((msk(1.03)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(12)),float)/255
    B=P0*(1-.5*s1-.35*s2*(s1>.2)*np.clip(s1*2,0,1))[...,None]
    for v in (1,2):
        c=np.asarray(Image.open(T+'c4-3b/v%d.jpg'%v).convert('RGB').resize((1512,851),3),float); L=np.zeros_like(P0); L[685:,:1512]=c
        g=np.clip(.34+.50*X/1100-.10*(Y-1050)/480,.3,.84)[...,None]*np.array([1.0,.965,.90])
        o=B*(1-m)+L*g*m; Image.fromarray(np.clip(o,0,255).astype('uint8')).save(T+'c4-3b/c%d.jpg'%v,quality=95)
        slate(T+'c4-3b/c%d.jpg'%v,T+'c4-3b/h%d.jpg'%v,[(1309,755),(1722,763),(1803,896),(1207,884)],(2063,585,2085,621))
elif STEP == 'smudge':
    im = Image.open(sys.argv[3]).convert('RGB'); a = np.asarray(im, float); m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).polygon([(2139, 1212), (2170, 1208), (2203, 1205), (2203, 1217), (2139, 1219)], fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(1)), float)[..., None]/255; m[1224:] = 0
    Image.fromarray((a*(1-m) + np.roll(a, (-6, 60), (0, 1))*m + .5).astype('uint8')).save(T+'m16h.png')
elif STEP == 'c04-bare':
    im = Image.open(sys.argv[3]).convert('RGB'); m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).polygon([(0, 690), (900, 760), (1150, 900), (1200, 930), (1700, 1060), (1800, 1536), (0, 1536)], fill=255)
    Image.composite(Image.open(T+'c4-plate/v3.jpg').convert('RGB').resize(im.size), im, m.filter(ImageFilter.GaussianBlur(35))).save(T+'c04-35.png')
else:
    sys.exit('unknown step ' + STEP)
