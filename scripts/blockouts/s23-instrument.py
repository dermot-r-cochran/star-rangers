"""Sets the redrawn translating instrument into Season 23's take K (images.md, section 148).

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`. Needs
Python with numpy and Pillow.

    py scripts/blockouts/s23-instrument.py <c02-K.jpg> <edit.jpg> <out.png>

<edit.jpg> is a generator's edit of K's pixels (0, 1086)-(800, 1536), in which
the block is redrawn too large. The old block is filled from K's own wood, and
only the new object and its shadow are laid in, at a smaller size. Every other
pixel stays K's own, and the script prints the box that changed.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OX, OY = 0, 1086                     # the crop's corner in K
SCALE, LEFT, BASE = 0.82, 68, 288    # the object's size, left edge and lowest point, in crop pixels
G = ImageFilter.GaussianBlur

K = Image.open(sys.argv[1]).convert('RGB')
crop = K.crop((OX, OY, OX + 800, OY + 450))
k = np.asarray(crop, float)
rng = np.random.default_rng(23)

# 1. the old block and its shadow out, K's own wood in
old = Image.new('L', crop.size, 0)
ImageDraw.Draw(old).rounded_rectangle((38, 136, 284, 306), 40, fill=255)
m = np.asarray(old.filter(G(5)), float)[..., None]/255
sx, sy = 238, 36                     # wood to the right, clear of the sleeve and its shadow
src = np.roll(k, (-sy, -sx), (0, 1))
yy, xx = np.mgrid[0:450, 0:800]
ring = (np.asarray(old.filter(ImageFilter.MaxFilter(25))) > 0) & (np.asarray(old) == 0) & (yy > 136)
B = np.c_[xx[ring], yy[ring], np.ones(ring.sum())]
A = np.c_[xx.ravel(), yy.ravel(), np.ones(xx.size)]
gain = np.stack([(A @ np.linalg.lstsq(B, (k[ring, c] - src[ring, c]), rcond=None)[0]).reshape(450, 800) for c in range(3)], 2)
plate = k*(1 - m) + (src + gain)*m

# 2. the new object, cut from the edit
E = Image.open(sys.argv[2]).convert('RGB').resize((3200, 1800), Image.LANCZOS)
e = np.asarray(E, float).copy()
spark = e[890:1000, 1030:1066]; spark *= np.minimum(1, 66/np.maximum(spark.mean(2, keepdims=True), 1))      # the glint in the seam could be taken for a lamp
poly = Image.new('L', (800, 450), 0)
ImageDraw.Draw(poly).rectangle((60, 134, 330, 310), fill=255)
near = np.asarray(poly.resize(E.size)) > 0
limit = np.where(np.arange(1800) < 1070, 158, 96)[:, None]    # the top is light; low down, what is lighter is shadow on the wood
dark = (e.mean(2) < limit) & near
obj = Image.fromarray((dark*255).astype('uint8')).filter(ImageFilter.MedianFilter(9))
ImageDraw.Draw(obj).ellipse((906, 656, 1158, 740), fill=255)    # the stone, as light as the wood, breaks the outline
f = obj.filter(ImageFilter.MaxFilter(9)); ImageDraw.floodfill(f, (0, 0), 128)      # and the well is filled from inside
solid = Image.fromarray(((np.asarray(f) != 128)*255).astype('uint8')).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MedianFilter(31))
s = np.asarray(solid) > 0
ys, xs = np.where(s); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
wood = np.median(e[(~near) & (np.mgrid[0:1800, 0:3200][0] > 700) & (np.mgrid[0:1800, 0:3200][1] < 1700)], 0)
tint = np.median(k[190:400, 300:420].reshape(-1, 3), 0)/wood
pad = 160
box = (x0 - pad, y0 - pad, x1 + pad, y1 + pad)
r = SCALE/4
size = (round((box[2]-box[0])*r), round((box[3]-box[1])*r))
def fit(a, mode): return np.asarray(Image.fromarray(a.astype(mode)).crop(box).resize(size, Image.LANCZOS), float)
col = np.stack([fit(np.clip(e[..., c]*tint[c], 0, 255), 'uint8') for c in range(3)], 2)
al = np.clip(np.asarray(solid.filter(G(3)).crop(box).resize(size, Image.LANCZOS), float)/255, 0, 1)
# a soft contact shadow, thrown right and down from the object's own outline
hard = Image.fromarray((al*255).astype('uint8'))
def cast(dx, dy, blur, depth):
    c = Image.new('L', size, 0); c.paste(hard, (dx, dy)); return 1 - depth*np.asarray(c.filter(G(blur)), float)/255
shade = np.minimum(cast(3, 4, 4, .50), cast(9, 6, 8, .26))
px, py = LEFT - round(pad*r), BASE - size[1] + round(pad*r)
low_rows = np.clip((np.arange(size[1]) - size[1]*.42)/(size[1]*.2), 0, 1)[:, None]
shade = 1 - (1 - shade)*low_rows
col += rng.normal(0, 2.0, size[::-1])[..., None]
out = plate.copy()
w = out[py:py+size[1], px:px+size[0]]
w[:] = w*shade[..., None]*(1 - al[..., None]) + col*al[..., None]
done = np.asarray(K).copy()
new = np.clip(np.rint(out), 0, 255).astype('uint8')
touched = (m[..., 0] > 0); touched[py:py+size[1], px:px+size[0]] |= (al > .004) | (shade < .996)
part = done[OY:OY+450, OX:OX+800]; part[touched] = new[touched]
Image.fromarray(done).save(sys.argv[3])
d = np.abs(done.astype(int) - np.asarray(K).astype(int)).max(2); ys, xs = np.where(d)
print('changed box', xs.min(), ys.min(), xs.max(), ys.max(), 'pixels', len(xs), 'of', d.size, 'object', (x1-x0)*r, 'x', (y1-y0)*r)
