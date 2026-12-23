"""Small script retouches on Season 23 takes (images.md, section 148).

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`. Needs
Python with numpy and Pillow.

    python scripts/blockouts/s23-retouch.py <step> <take.jpg> <out.jpg>

c01: the loose board off the left wall, one eye out of each close pair.
c02: the generator's false script off the slate, plain tally strokes in its place.
c04: one white fleck off the body; plain strokes on the slate in place of keys.
plate: the brown smear off the near plate in the mess (save as .png, so no other pixel changes).
jamb: a smooth door jamb for the mess, and a closer crop. tint: a little green back into
the portrait's skin. crop-c01, crop-c02, crop-c04: the closer frames sent to round 4.
The result is still a generated picture: tag it with
`node scripts/tag-provenance.js <out.jpg> --source generated`.
"""
import sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

random.seed(23)


def fill(im, mask, shift):
    """fill the mask smoothly from its rim, then lay grain from `shift` away over it"""
    ys, xs = np.where(np.asarray(mask) > 0); pad = 12
    box = (int(xs.min())-pad, int(ys.min())-pad, int(xs.max())+pad, int(ys.max())+pad)
    a = np.asarray(im.crop(box), float).copy(); m = np.asarray(mask.crop(box)) > 0
    a[m] = a[~m].mean(0)
    for _ in range(4000):
        b = (np.roll(a, 1, 0) + np.roll(a, -1, 0) + np.roll(a, 1, 1) + np.roll(a, -1, 1))/4; a[m] = b[m]
    s = im.crop((box[0]+shift[0], box[1]+shift[1], box[2]+shift[0], box[3]+shift[1]))
    g = np.asarray(s, float) - np.asarray(s.filter(ImageFilter.GaussianBlur(5)), float)
    a[m] += g[m]; im.paste(Image.fromarray(np.clip(a, 0, 255).astype('uint8')), box[:2])


def region(im, poly=None, disc=None):
    m = Image.new('L', im.size, 0); d = ImageDraw.Draw(m)
    if poly: d.polygon(poly, fill=255)
    if disc: x, y, r = disc; d.ellipse((x-r, y-r, x+r, y+r), fill=255)
    return m


def c01(im):
    fill(im, region(im, poly=[(928, 436), (1002, 450), (1002, 788), (948, 862), (936, 862)]), (-110, 0))
    for x, y, r, s in ((1419, 939, 22, (45, 20)), (1623, 1260, 24, (-60, 25)), (2369, 1248, 24, (-15, 60))):
        fill(im, region(im, disc=(x, y, r)), s)


def c02(im):
    q = [(797, 1208), (1057, 1173), (1267, 1302), (950, 1360)]      # the face of the slate
    face = [(802, 1209), (1056, 1174), (1070, 1186), (1082, 1200), (1104, 1205), (1254, 1300), (950, 1353), (838, 1264), (811, 1240), (819, 1233), (818, 1221)]      # clear of the fingers
    a = np.asarray(im, float); inside = np.asarray(region(im, poly=face)) > 0
    ys, xs = np.where(inside & (a.mean(2) < np.percentile(a.mean(2)[inside], 45))); X = np.c_[xs, ys, np.ones(len(xs))]      # the bare slate between the marks
    ys2, xs2 = np.where(inside); flat = a.copy(); X2 = np.c_[xs2, ys2, np.ones(len(xs2))]
    g = np.random.default_rng(23).normal(0, 2.2, len(xs2))
    for c in range(3): flat[ys2, xs2, c] = X2 @ np.linalg.lstsq(X, a[ys, xs, c], rcond=None)[0] + g
    soft = region(im, poly=face).filter(ImageFilter.GaussianBlur(2))
    im.paste(Image.fromarray(np.clip(flat, 0, 255).astype('uint8')), (0, 0), Image.fromarray((np.asarray(soft)*inside).astype('uint8')))
    b = np.asarray(im, float); odd = (b.mean(2) > 125) & (b[..., 0] - b[..., 2] < 32) & (np.asarray(region(im, poly=[(803, 1210), (822, 1210), (822, 1236), (808, 1236)])) > 0)
    if odd.any(): fill(im, Image.fromarray((odd*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)), (60, 40))      # two last specks by the thumb
    A = []; B = []
    for (u, v), (x, y) in zip(((0, 0), (1, 0), (1, 1), (0, 1)), q):
        A += [[u, v, 1, 0, 0, 0, -u*x, -v*x], [0, 0, 0, u, v, 1, -u*y, -v*y]]; B += [x, y]
    h = np.linalg.solve(np.array(A, float), np.array(B, float))
    P = lambda u, v: (4*((h[0]*u + h[1]*v + h[2])/(h[6]*u + h[7]*v + 1) - 760), 4*((h[3]*u + h[4]*v + h[5])/(h[6]*u + h[7]*v + 1) - 1130))
    L = Image.new('L', (560*4, 280*4), 0); d = ImageDraw.Draw(L); R = random.uniform
    for r in range(17):
        v0 = 0.07 + r*0.052
        for k in range(66):
            if k % 6 == 5 or (r == 16 and k > 25): continue
            u = 0.06 + k*0.0134 + R(-.0016, .0016); t = R(-.003, .003)
            d.line([P(u, v0 + R(-.003, .003)), P(u + t, v0 + 0.033 + R(-.004, .004))], fill=int(R(150, 225)), width=5)
    L = L.resize((560, 280), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.5))
    full = Image.new('L', im.size, 0); full.paste(L, (760, 1130)); f = np.asarray(full).copy(); f[~inside] = 0
    im.paste((208, 206, 196), (0, 0), Image.fromarray(f))


def c04(im):
    fill(im, region(im, poly=[(396, 1196), (452, 1200), (450, 1222), (432, 1236), (408, 1226)]), (-10, -70))
    # the slate drew itself keys, like a keyboard: a plain sheet again, with fine strokes
    TL, TR, BR, BL = (1468, 696), (1660, 700), (1634, 721), (1440, 717); S = 6
    im.paste(Image.new('RGB', im.size, (43, 42, 52)), (0, 0), region(im, poly=[TL, TR, BR, BL]).filter(ImageFilter.GaussianBlur(1)))
    L = Image.new('L', (300*S, 60*S), 0); d = ImageDraw.Draw(L); R = random.uniform
    def P(u, v):
        a, b = [TL[c] + (TR[c]-TL[c])*u for c in (0, 1)], [BL[c] + (BR[c]-BL[c])*u for c in (0, 1)]
        return tuple((a[c] + (b[c]-a[c])*v - (1400, 680)[c])*S for c in (0, 1))
    for r in range(6):
        for k in range(72):
            if k % 6 == 5 or (r == 5 and k > 30): continue
            u = 0.05 + k*0.0125 + R(-.0015, .0015); d.line([P(u, 0.10 + r*0.14), P(u + R(-.002, .002), 0.18 + r*0.14)], fill=int(R(110, 180)), width=5)
    L = L.resize((300, 60), Image.LANCZOS); im.paste((190, 186, 180), (1400, 680), L)


def plate(im):
    q = [(1976, 1092), (1984, 1086), (2010, 1084), (2054, 1086), (2066, 1098), (2080, 1108), (2080, 1115), (2058, 1122), (2032, 1120), (2004, 1114), (1978, 1105)]
    x0, y0, x1, y1 = box = (1960, 1072, 2100, 1134); soft = np.asarray(region(im, poly=q).filter(ImageFilter.GaussianBlur(1.6)).crop(box), float)[..., None]/255
    a = np.asarray(im, float); left = a[1093:1100, 1969:1975].mean((0, 1)); right = a[1096:1112, 2084:2100].mean((0, 1))
    t = np.clip((np.arange(x0, x1) - 1974)/112, 0, 1)[None, :, None]; new = np.repeat(left*(1 - t) + right*t, y1 - y0, 0)      # bare plate on the left to bare plate on the right
    c = im.crop((2084, 1094, 2120, 1112)); g = np.asarray(c, float) - np.asarray(c.filter(ImageFilter.GaussianBlur(2)), float)
    n = np.random.default_rng(23).normal(0, 1, (y1 - y0, x1 - x0)); n = n + np.roll(n, 1, 0) + np.roll(n, 1, 1) + np.roll(n, (1, 1), (0, 1))
    new = new + (n/n.std()*g.mean(2).std())[..., None]      # grain as strong as the plate's own
    b = a[y0:y1, x0:x1]; im.paste(Image.fromarray(np.clip(np.rint(b*(1 - soft) + new*soft), 0, 255).astype('uint8')), box[:2])


def jamb(im):
    W,H=im.size
    def curve(x_bot,x_mid,x_top,ymid):  # smooth line from bottom up then bending right into the lintel
        P=[(x_bot,1.02),(x_mid+(x_bot-x_mid)*.45,.6),(x_mid,ymid),(x_mid+.012,ymid-.10),(x_top-.045,.035),(x_top+.02,-.03)]
        P=[P[0]]+P+[P[-1]];o=[]
        for i in range(1,len(P)-2):
            a,b,c,d=P[i-1:i+3]
            for k in range(30):
                t=k/30;o.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in(0,1)))
        return [(x*W,y*H) for x,y in o]+[(P[-1][0]*W,P[-1][1]*H)]
    def mask(line,soft):
        m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon([(-50,H+50)]+line+[(-50,-50)],fill=255);return m.filter(ImageFilter.GaussianBlur(soft))
    inner=curve(.196,.172,.245,.24);outer=curve(.128,.092,.175,.22)
    im.paste(Image.new('RGB',(W,H),(98,79,72)),(0,0),mask(inner,7))
    im.paste(Image.new('RGB',(W,H),(20,16,15)),(0,0),mask(outer,16))
    x0,y0,s=.055,.03,.85
    return im.crop((int(x0*W),int(y0*H),int((x0+s)*W),int((y0+s)*H))).resize((2752,1536),Image.LANCZOS)


def tint(im):
    W,H=im.size
    k=W/2576
    P=[(585,530),(640,525),(850,570),(1050,522),(1340,466),(1480,408),(1590,402),(1700,390),(1830,470),(2100,455),(2330,620),(2420,740),(2400,930),(2200,1190),(1960,1215),(1800,1140),(1650,1120),(1590,1130),(1360,1010),(1130,990),(912,922),(889,858),(903,820),(940,803),(975,806),(1060,865),(1370,800),(1342,720),(1352,640),(1150,650),(920,740),(640,825),(600,824),(556,806),(543,772),(566,742),(640,706),(700,690),(860,655),(600,600)]
    m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon([(x*k,y*k) for x,y in P],fill=255)
    ImageDraw.Draw(m).polygon([(x*k,y*k) for x,y in [(862,798),(1030,788),(1056,862),(985,845),(930,805),(890,830),(885,880),(872,880)]],fill=0)
    m=np.asarray(m.filter(ImageFilter.GaussianBlur(3)),float)/255
    a=np.asarray(im,float);b=np.asarray(im.filter(ImageFilter.GaussianBlur(6)),float);L=b.mean(2)
    c=m*np.clip((0.21-(b[...,0]-b[...,2])/(L+8))/0.06,0,1)
    t=np.array([0.945,1.015,0.985]);out=a*(1+c[...,None]*(t-1))
    return Image.fromarray(np.clip(out,0,255).astype('uint8'))


def crop(im, x, y, w):
    """a closer frame, in pixels of the 2576-wide view the takes were judged at"""
    k = im.size[0]/2576
    return im.crop(tuple(int(v*k) for v in (x, y, x + w, y + w*9/16))).resize((2752, 1536), Image.LANCZOS)


STEPS = {'c01': c01, 'c02': c02, 'c04': c04, 'plate': plate, 'jamb': jamb, 'tint': tint,
         'crop-c01': lambda im: crop(im, 430, 185, 1960), 'crop-c02': lambda im: crop(im, 500, 5, 1770), 'crop-c04': lambda im: crop(im, 60, 120, 2320)}
im = Image.open(sys.argv[2]).convert('RGB'); (STEPS[sys.argv[1]](im) or im).save(sys.argv[3], quality=95)
