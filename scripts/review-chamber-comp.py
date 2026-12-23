# LOCAL AUTHORING TOOL (S03E01C02, 23 December 2026; story-bible/image-prompts.md). put the changed officers and chairs of a take back into the filed frame.
# Everything outside the changed areas, and all of the centre (Shepherd, her chair,
# the man speaking, the slate, the window), is the filed frame's own pixels.
import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
S=(1600,893); F=sys.argv[1]; out=sys.argv[2]
rd=lambda f:Image.open(f).convert('RGB')
A=np.asarray(rd(F)).astype(float)
def blur(m,r): return np.asarray(Image.fromarray((np.clip(m,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(float)/255
def grow(m,k): return np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(k)))>127
def shrink(m,k): return np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MinFilter(k)))>127
def match(f):
    im=rd(f).resize(S,3); B=np.asarray(im).astype(float)
    R=np.zeros(S[::-1],bool); R[40:340]=1; R[500:740,700:900]=1; R[380:470,780:900]=1
    o=B.copy()
    for c in range(3):
        b,a=B[...,c][R],A[...,c][R]; xs,ys=[],[]
        for q in range(8,250,6):
            s=(b>=q-3)&(b<q+3)
            if s.sum()>300: xs.append(b[s].mean()); ys.append(np.median(a[s])-b[s].mean())
        o[...,c]=B[...,c]+np.interp(B[...,c],xs,ys)
    return np.clip(o,0,255)
G=match(sys.argv[3])
# optional move: argv 4 = take with the seat empty, 5 = pixels left, 6 = x range of the figure
if len(sys.argv)>4:
    E=match(sys.argv[4]); d=int(sys.argv[5]); x0,x1=map(int,sys.argv[6].split(','))
    top,edge=360,int(sys.argv[7])
    D=np.zeros(S[::-1],bool); diff=np.asarray(Image.fromarray(abs(G-E).max(2).clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)))
    # figure = dark olive, dark hair or skin against pale wall; the empty chair is pale
    D[top:edge,x0:x1]=diff[top:edge,x0:x1]>14
    D&=~((G.mean(2)>150)&((G[...,0]-G[...,2])<45))
    D=shrink(grow(D,9),9); D=grow(shrink(D,5),5)
    # largest piece, holes filled
    im=Image.fromarray((~D*255).astype('uint8')).copy(); ImageDraw.floodfill(im,(0,0),128); D=np.asarray(im)!=128
    a=blur(D,0.9); a[edge:]=0
    H=G.copy()
    # clear the old place: seat, step, wall and under the table from the empty take
    m=np.zeros(S[::-1]); m[top-20:,x0-8:x1+8]=1; 
    lowx=int(sys.argv[8]); m[edge+90:,:lowx]=0
    m=blur(m,3)[...,None]; H=E*m+H*(1-m)
    a2=np.roll(a,-d,1)[...,None]; H=np.roll(G,-d,1)*a2+H*(1-a2)
    G=H
    Image.fromarray((a*255).astype('uint8')).save(out+'.matte.png')
d_=abs(np.asarray(Image.fromarray(G.astype('uint8')).filter(ImageFilter.GaussianBlur(3))).astype(float)-np.asarray(Image.fromarray(A.astype('uint8')).filter(ImageFilter.GaussianBlur(3)))).max(2)
C=d_>13; C[:350]=0
C=grow(shrink(C,5),41)
P=Image.new('L',S,0); p=ImageDraw.Draw(P)
p.polygon([(745,30),(860,30),(860,350),(885,380),(925,470),(930,580),(955,582),(955,615),(912,640),(935,780),(918,892),(680,892),(664,770),(690,640),(676,600),(690,560),(735,460),(760,430),(745,400)],fill=255)
P=np.asarray(P)>0
m=blur(C,7)*(1-blur(P,2.5))
m[P]=0
R=A*(1-m[...,None])+G*m[...,None]
Image.fromarray(R.round().astype('uint8')).save(out,quality=95,subsampling=0)
Image.fromarray((m*255).astype('uint8')).save(out+'.mask.png')
print(out,'pixels kept as filed: %.0f%%'%(100*(m==0).mean()))
