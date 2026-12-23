#!/usr/bin/env python3
"""Sets Nakagawa, and the line of poles with the two of the stand's people on it,
into a plate of the empty camp ground on Lentane, at true size (S21E07C02).
story-bible/images.md, section 147.

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`. Needs
Pillow, numpy and scipy.

    python scripts/lentane-camp-set.py <plate> <take> <take cleaned> <line.png> <out> [key=value ...]

  <plate>         a generated photograph of the ground, with nobody on it
  <take>          a generated photograph with the person, and <take cleaned>
                  the same with the person taken away: the difference cuts them out
  <line.png>      from scripts/blockouts/lentane-camp-line.py, with its horizon,
                  focal length and sun
Keys: n (metres from the camera to the person), nx (their column), hor, f, eye,
sel and saz (the sun, as in the line's render), tall (the person's height, m),
box (the part of the take that holds the person: x0,y0,x1,y1), cool (0 to 1:
takes the warmth out of the plate's low sky), neutral (the same for the rock), veil (haze on the far stand), flip (turns the person round), mirror=1 (a line
rendered with off above zero, which runs away to the right), dark (the strength of shadows).

It re-encodes: tag the result afterwards (composite-ai). It prints the scale it
has set, measured in the finished picture.
"""
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd, sparse as sp
from scipy.sparse.linalg import spsolve

plate, take, clean, line, out = sys.argv[1:6]
K = dict(n=14.5, nx=2060, hor=625, f=3240, eye=1.62, sel=62, saz=-135, tall=1.70, cool=.0, neutral=.55, veil=.45, flip=0, mirror=0, dark=.42, box='1800,480,2200,1240', px=1000, dist=44)
for a in sys.argv[6:]: k, v = a.split('='); K[k] = v if k == 'box' else float(v)
rgb = lambda p: np.asarray(Image.open(p).convert('RGB'), float)
P = rgb(plate); H, W = P.shape[:2]; f, hor, eye = K['f'], K['hor'], K['eye']
rng = np.random.default_rng(5)

g = P.mean(2, keepdims=True); P = g + (P - g) * np.where(np.arange(H) > hor - 50, 1 - K['neutral'], 1)[:, None, None] + np.where(np.arange(H) > hor, K['neutral'], 0)[:, None, None] * np.array([-1.5, 0, 1.5])     # the rock a cooler, neutral grey
if K['cool']:       # the low sky a little less warm: midday, not evening
    sky = np.clip((hor - 40 - np.arange(H)) / 60, 0, 1)[:, None] * K['cool']; g = P.mean(2)
    P = P * (1 - sky[..., None]) + sky[..., None] * np.stack([np.minimum(P[..., 0], g - 2), g, np.maximum(P[..., 2], g + 4)], 2)

# the far stand is 3.6 km off: a little paler and bluer with the air between
r = np.arange(H); w = np.clip((r - hor + 62) / 8, 0, 1) * np.clip((hor + 14 - r) / 8, 0, 1); dk = np.clip((165 - nd.gaussian_filter(P.mean(2), 1)) / 40, 0, 1)
P = P + (np.array([196, 206, 218.]) - P) * (K['veil'] * w[:, None] * dk)[..., None]

# --- the person, cut out by what changed when they were taken away -----------
x0, y0, x1, y1 = map(int, K['box'].split(',')); A, C = rgb(take)[y0:y1, x0:x1], rgb(clean)[y0:y1, x0:x1]
d = nd.gaussian_filter(np.abs(A - C).max(2), 1.2); on = d > 26
lum = A.mean(2); sat = A.max(2) - A.min(2)
lab, n = nd.label(nd.binary_opening(on, iterations=2)); big = np.isin(lab, 1 + np.where(nd.sum(on, lab, range(1, n + 1)) > 1500)[0])
big = nd.binary_fill_holes(nd.binary_closing(big, iterations=6))
core = nd.binary_opening(big, structure=np.ones((3, 3)), iterations=7); big &= nd.binary_dilation(core, iterations=4)      # no slivers of cracked rock
# the edge itself: a random walk from what is surely the person and surely the ground
big = nd.binary_opening(big, structure=np.ones((3, 3)), iterations=3); lab, n = nd.label(big); big = lab == (1 + np.argmax(nd.sum(big, lab, range(1, n + 1))))
r0 = np.where(big.any(1))[0][0]; sm = nd.gaussian_filter(A, (.6, .6, 0)); rock = (sm.mean(2) > 150) & (sm.max(2) - sm.min(2) < 24)
rock[:r0 + 300] &= ~nd.binary_erosion(big, iterations=3)[:r0 + 300]      # a lit shoulder is not rock
sure = nd.binary_erosion(big, iterations=6) & ~rock; ground = ~nd.binary_dilation(big, iterations=7) | rock
ground[:r0 + 95] &= ~nd.binary_dilation(big, iterations=2)[:r0 + 95]
seed = np.where(sure, 1, np.where(ground, 0, -1)); feat = np.dstack([sm.mean(2), 6 * (sm[..., 1] - sm[..., 0]), 1.5 * (sm[..., 0] - sm[..., 2])])
hh, ww = seed.shape; idx = np.arange(hh * ww).reshape(hh, ww); ij, w_ = [], []
for q1, q2, d_ in ((idx[:, :-1], idx[:, 1:], feat[:, 1:] - feat[:, :-1]), (idx[:-1], idx[1:], feat[1:] - feat[:-1])):
    ij.append((q1.ravel(), q2.ravel())); w_.append((np.exp(-(d_ ** 2).sum(2) / 220) + 1e-4).ravel())
q1 = np.r_[ij[0][0], ij[1][0]]; q2 = np.r_[ij[0][1], ij[1][1]]; w_ = np.r_[w_[0], w_[1]]
Wm = sp.coo_matrix((np.r_[w_, w_], (np.r_[q1, q2], np.r_[q2, q1])), shape=(hh * ww,) * 2).tocsr(); Lp = sp.diags(np.asarray(Wm.sum(1)).ravel()) - Wm
sd = seed.ravel(); un = np.where(sd < 0)[0]; kn = np.where(sd >= 0)[0]; pr = sd.astype(float); pr[un] = spsolve(Lp[un][:, un].tocsc(), -Lp[un][:, kn] @ sd[kn]); big = pr.reshape(hh, ww) > .5
big = nd.gaussian_filter(big.astype(float), 1.6) > .5
thin = big & ~nd.binary_dilation(nd.binary_opening(big, structure=np.ones((3, 3)), iterations=4), iterations=2); thin[:r0 + 150] = thin[-90:] = False; big &= ~thin      # the last slivers of cracked rock
lab, n = nd.label(big); big = lab == (1 + np.argmax(nd.sum(big, lab, range(1, n + 1)))); rows = np.where(big.any(1))[0]
# the shadow on the ground is part of what changed: below the ankle keep only what is as dark as a boot
foot = rows[-1]
low = np.arange(len(big)) > foot - 62
big[low] &= (nd.gaussian_filter(lum, .8)[low] < K.get('boot', 98)); big[foot + 1:] = False
lab, n = nd.label(big); s = nd.sum(big, lab, range(1, n + 1)); big = np.isin(lab, 1 + np.where(s > 250)[0])
big = nd.binary_fill_holes(big); m = np.clip(nd.gaussian_filter(nd.binary_erosion(big, iterations=2).astype(float), .9) * 1.25 - .1, 0, 1)
if K['flip']: A, m, big = A[:, ::-1], m[:, ::-1], big[:, ::-1]
rows = np.where(big.any(1))[0]; cols = np.where(big.any(0))[0]; px = rows[-1] - rows[0] + 1
k = f * K['tall'] / K['n'] / px; size = (round(A.shape[1] * k), round(A.shape[0] * k))
fig = np.asarray(Image.fromarray((A * 1).clip(0, 255).astype('uint8')).resize(size, Image.LANCZOS), float); fm = np.asarray(Image.fromarray((m * 255).astype('uint8')).resize(size, Image.LANCZOS), float) / 255
fy = hor + f * eye / K['n']; ox = round(K['nx'] - (cols[0] + cols[-1]) / 2 * k); oy = round(fy - rows[-1] * k)

# --- shadow of the person: every point of them, thrown on the rock by the sun
ys, xs = np.where(fm > .5); h = (rows[-1] * k - ys) * K['n'] / f; h = np.maximum(h, 0); l = h / np.tan(np.radians(K['sel'])); a = np.radians(K['saz'])
ahead, side = -np.cos(a) * l, -np.sin(a) * l; D = K['n'] + ahead; X = (xs + ox - W / 2) * K['n'] / f + side
sx, sy = W / 2 + X * f / D, hor + f * eye / D
sh = np.zeros((H, W)); ii = (sy > 0) & (sy < H - 1) & (sx > 0) & (sx < W - 1); sh[sy[ii].astype(int), sx[ii].astype(int)] = 1
sh = nd.gaussian_filter(nd.binary_closing(nd.binary_dilation(sh > 0, iterations=1), iterations=3).astype(float), (1.8, 2.6))
con = np.zeros((H, W)); bx = xs[ys > rows[-1] * k - 9]        # and where a boot meets the rock
for x, y in zip(bx, ys[ys > rows[-1] * k - 9]): con[min(H - 1, y + oy + 2), x + ox] = 1
con = np.clip(nd.gaussian_filter(con, (2.2, 4)) * 2.2, 0, 1)
tint = np.array([1.0, .96, .86])        # a shadow under an open sky is a little blue
R = P * (1 - (np.clip(sh * K['dark'] + con * .35, 0, .7))[..., None] * tint)

# --- the line, softened to the plate's own sharpness, paler with distance ----
L = np.asarray(Image.open(line).convert('RGBA'), float)
al = L[..., 3] / 255; col = L[..., :3]
pm = np.dstack([col * al[..., None], al * 255]); pm = nd.gaussian_filter(pm, (.75, .75, 0)); al = pm[..., 3] / 255; col = pm[..., :3] / np.maximum(al, 1e-3)[..., None]
off = np.radians(abs(K.get('off', 8))); vx = K['px'] - f * np.tan(off)              # the vanishing point's column
c = np.arange(W)
if K['mirror']: c = 2 * K['px'] - c      # the line runs away to the right
depth = np.where(c > K['px'], K['dist'], K['dist'] * (K['px'] - vx) / np.maximum(c - vx, .4)); depth = np.clip(depth, K['dist'], 3600)
haze = (1 - np.exp(-depth / 650))[None, :, None]; air = P[int(hor) + 6:int(hor) + 40].mean((0, 1))
col = col * (1 - haze) + air * haze; al = al * (1 - np.clip((depth - 900) / 2700, 0, .75))[None, :]
S = R * (1 - al[..., None]) + col.clip(0, 255) * al[..., None]
gr = nd.gaussian_filter(rng.normal(0, 1, (H, W)), .7); gr /= gr.std(); S += (gr * 3.0)[..., None] * np.clip(al * 1.0, 0, 1)[..., None]

# --- the person, in front ----------------------------------------------------
g = (slice(max(0, oy), min(H, oy + size[1])), slice(max(0, ox), min(W, ox + size[0]))); u = (slice(g[0].start - oy, g[0].stop - oy), slice(g[1].start - ox, g[1].stop - ox))
q = fm[u][..., None]; S[g] = S[g] * (1 - q) + (fig[u] + (gr[g] * 2.0)[..., None]) * q
Image.fromarray(S.clip(0, 255).round().astype('uint8')).save(out, quality=96, subsampling=0)
hp = np.where(al[:, int(K['px']) - 2:int(K['px']) + 3].max(1) > .5)[0]; ph = hp[-1] - hp[0] + 1
print(f"person {px * k:.0f} px at {K['n']} m; last pole {ph} px at {K['dist']:.0f} m = {ph * K['dist'] / f:.2f} m tall; person = {px * k * K['n'] / f:.2f} m")
b1, b2 = np.arctan((K['nx'] - W / 2) / f), np.arctan((K['px'] - W / 2) / f); D1, D2 = K['n'] / 1, K['dist']
p1, p2 = np.array([D1 * np.tan(b1), D1]), np.array([D2 * np.tan(b2), D2]); print('from the person to the last pole %.1f m' % np.hypot(*(p1 - p2)))
