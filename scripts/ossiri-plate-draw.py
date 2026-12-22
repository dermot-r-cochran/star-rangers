#!/usr/bin/env python3
"""Draws a survey plate of one Ossiri in ink and wash from the numbers that
scripts/blockouts/ossiri-plate.py writes (an artist's impression; 22 December
2026; story-bible/images.md, section 144). Every contour comes from the model,
so nothing can be added to the body: the image generators kept turning its
limbs into arms.

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`, not
touched by CI. Needs numpy, scipy and Pillow.

    python scripts/ossiri-plate-draw.py <out.png> <part.npy>:<x>,<y>[:<fade>] ...

Each part is drawn with its left top corner at <x>,<y>, in pixels of the
finished plate, and is given at twice its finished size. <fade> is `main` (the
pole and cords thin out toward the edges) or `round` (a small study that thins
out all round). The output has no provenance tag: tag it `card`
(digitalCreation), or `composite-ai` once a generator has worked on it.
"""
import glob
import os
import sys
os.environ['OPENBLAS_NUM_THREADS'] = '2'
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

W, H, SS = 2752, 1536, 2
PAPER = np.array([245, 246, 245], float)            # plain, pale and new
INK = (44, 35, 31)
rng = np.random.default_rng(22)


def noise(shape, *scales):
    out = np.zeros(shape, np.float32)
    for s, a in scales:
        g = rng.standard_normal((int(shape[0] / s) + 3, int(shape[1] / s) + 3)).astype(np.float32)
        z = np.asarray(Image.fromarray(g).resize((shape[1], shape[0]), Image.BICUBIC))
        out[:z.shape[0], :z.shape[1]] += a * z
    return out


def step(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


dens = np.zeros((H * SS, W * SS, 3), np.float32)     # how much pigment lies on each pixel
ink = Image.new('L', (W * SS, H * SS), 0); pen = ImageDraw.Draw(ink)


def part(path, x0, y0, fade):
    bands = sorted(glob.glob(path.replace('.npy', '.*.npy')), key=lambda p: int(p.split('.')[-2]))
    if bands:
        rows = [np.load(p, mmap_mode='r') for p in bands]; a = np.empty((sum(len(q) for q in rows),) + rows[0].shape[1:], np.float32)
        for k, q in enumerate(rows): a[k::len(rows)] = q
    else: a = np.load(path)
    h, w = a.shape[:2]; full = w
    if fade == 'main': a = a[:, :int(w * .73)].copy(); w = a.shape[1]     # nothing is drawn past there
    ox, oy = x0 * SS, y0 * SS
    idn, dist = a[..., 0], a[..., 1]; n = a[..., 2:5]; flow = a[..., 5:7]; loc = a[..., 7:10]; cast = a[..., 10]
    body, pole, cord = idn == 1, idn == 2, idn == 3
    yy, xx = np.arange(h, dtype=np.float32)[:, None], np.arange(w, dtype=np.float32)[None]
    rag = noise((h, w), (300, 0.010), (60, 0.003))
    if fade == 'main':
        ex = np.minimum(xx / full, 1) + rag; ey = yy / h + rag
        keep = step(ex, 0.10, 0.24) * (1 - step(ex, 0.60, 0.72)) * step(ey, 0.0, 0.13) * (1 - step(ey, 0.82, 0.99))
        keep = np.where(body, 1, keep)
    else:
        keep = 1 - step(np.hypot(xx / w - .5, yy / h - .5) + rag * .7, 0.34, 0.49)
    L = np.array([-0.45, 0.72, 0.53]); L = (L / np.linalg.norm(L)).astype(np.float32)
    lam = np.clip(n @ L, 0, 1); lam = lam * (1 - 0.75 * nd.gaussian_filter(cast, 4))
    back = np.clip(n @ np.array([0.5, -0.75, 0.2], np.float32), 0, 1) ** 2      # light thrown back into the shade
    tone = np.where(idn > 0, 1 - np.clip(lam * 0.95 + 0.34 * back + 0.05, 0, 1), 0)
    if fade == 'main':          # the brow: one low band of tone, right across, with no line to it
        s, z = loc[..., 0] + 1.25, loc[..., 2] - 2.218
        brow = np.exp(-((z - .018) / .019) ** 2) * np.exp(-((s - .03) / .17) ** 2)
        tone = np.where(body, np.clip(tone + .22 * brow - .16 * np.exp(-((z - .070) / .028) ** 2) * np.exp(-((s - .05) / .21) ** 2), 0, 1), tone)
    else: brow = 0
    inside = nd.binary_erosion(body, iterations=2)
    tone = np.where(inside, nd.gaussian_filter(np.where(body, tone, 0), 5) / np.maximum(nd.gaussian_filter(body.astype(np.float32), 5), .05), tone)

    # a thin light line is left where one part of the body passes behind another
    dn = np.where(idn > 0, dist, 60.0).astype(np.float32); nb = np.where(body, dist, -60.0); jump = body & (np.maximum.reduce([np.roll(nb, s, x) for s in (-1, 1) for x in (0, 1)]) - dn > .022)
    halo = body & nd.binary_dilation(jump, iterations=8) & (dn - nd.minimum_filter(dn, 17) > .010)
    soft = nd.gaussian_filter(halo.astype(np.float32), 1.5)

    # --- wash: three quiet layers, each with a soft edge and a little pooling
    grain = 1 + noise((h, w), (220, .05), (60, .05), (7, .035), (2, .03))
    wob = tone + noise((h, w), (70, .035), (25, .02))
    d = 0.62 + 0.42 * step(wob, .40, .62) + 0.42 * step(wob, .66, .88)
    d += 0.10 * np.exp(-((wob - .52) / .03) ** 2) + 0.10 * np.exp(-((wob - .78) / .03) ** 2)
    d += .42 * brow
    rim = nd.distance_transform_edt(body); d *= 1 + 0.16 * np.exp(-rim / 5)
    d = np.where(body, d * (1 - .62 * soft), 0)
    dp = np.where(pole, 0.34 + 0.34 * step(wob, .45, .9) + 0.05 * np.sin(loc[..., 2] * 3), 0)
    dc = np.where(cord, 0.26 + 0.28 * step(tone, .4, .9), 0)
    out = nd.gaussian_filter(d * grain * keep, 1.6)[..., None] * np.array([.86, 1.0, 1.09], np.float32) \
        + nd.gaussian_filter(dp * grain * keep, 1.6)[..., None] * np.array([.86, 1.0, 1.13], np.float32) \
        + nd.gaussian_filter(dc * grain * keep, 1.2)[..., None] * np.array([.75, 1.0, 1.35], np.float32)
    ys, xs = slice(max(0, oy), min(H * SS, oy + h)), slice(max(0, ox), min(W * SS, ox + w))
    dens[ys, xs] += out[ys.start - oy:ys.stop - oy, xs.start - ox:xs.stop - ox]

    # --- contour: wherever one surface passes in front of another
    dd = np.where(idn > 0, dist, 60.0); far = np.maximum.reduce([np.roll(dd, s, x) for s in (-1, 1) for x in (0, 1)])
    edge = (idn > 0) & (far - dd > 0.012)
    nn = sum((np.roll(n, s, x) * n).sum(-1) for s in (-3, 3) for x in (0, 1)) / 4
    fold = inside & (nn < 0.86) & ~nd.binary_dilation(edge, iterations=4)
    width = noise((h, w), (160, .22), (40, .12)) + 1
    seen = ink.load()
    for m, base in ((fold, .9), (edge, 1.0)):
        for y, x in zip(*np.nonzero(m)):
            k = keep[y, x]
            if width[y, x] + 1.2 * tone[y, x] < 0.86 and m is edge: continue     # the line lifts where the light falls
            if k < 0.10: continue
            i = idn[y, x]; r = base * width[y, x] * ((0.75 + 2.5 * tone[y, x] ** 1.3) if i == 1 else (0.7 + 1.4 * tone[y, x]) if i == 2 else (0.9 + 0.9 * tone[y, x]))
            r = max(.7, r * (0.45 + 0.55 * k)); v = int(235 * min(1, k * 1.25)) if m is edge else 150
            X, Y = x + ox, y + oy; pen.ellipse((X - r, Y - r, X + r, Y + r), fill=v)

    for k in (0, 1): flow[..., k] = np.where(body, nd.gaussian_filter(np.where(body, flow[..., k], 0), 16), flow[..., k])

    # --- the nap, and the grain of the pole: short strokes that follow the form
    mag = np.hypot(flow[..., 0], flow[..., 1])
    def strokes(mask, gap, lens, prob, turn, wide, dark, loose=.13):
        for gy in np.arange(0, h, gap):
            for gx in np.arange(0, w, gap):
                x, y = gx + rng.uniform(-.6, .6) * gap, gy + rng.uniform(-.6, .6) * gap; i, j = int(y), int(x)
                if not (0 <= i < h and 0 <= j < w) or not mask[i, j]: continue
                t = tone[i, j]
                if rng.random() > prob(t) * keep[i, j]: continue
                ln = rng.uniform(*lens) * (0.35 + 0.65 * mag[i, j]); bend = turn + rng.normal(0, loose); pts = [(x, y)]
                for _ in range(5):
                    f = flow[i, j]; m = np.hypot(*f) + 1e-6; c, s = np.cos(bend), np.sin(bend)
                    x += (f[0] * c - f[1] * s) / m * ln / 5; y += (f[0] * s + f[1] * c) / m * ln / 5
                    p, q = int(y), int(x)
                    if not (0 <= p < h and 0 <= q < w) or not mask[p, q] or abs(dist[p, q] - dist[i, j]) > .02: break
                    i, j = p, q; pts.append((x, y))
                if len(pts) < 3: continue
                v = int(np.clip(dark * (0.55 + 0.6 * t) * rng.uniform(.7, 1.15), 30, 245)); wd = wide * (0.7 + 0.7 * t)
                for k in range(len(pts) - 1):
                    pen.line([(pts[k][0] + ox, pts[k][1] + oy), (pts[k + 1][0] + ox, pts[k + 1][1] + oy)], fill=v, width=max(1, int(round(wd * (1 - .65 * k / len(pts))))))
    strokes(body & ~halo, 7.5, (22, 46), lambda t: .10 + .85 * step(t, .15, .9), 0.0, 2.4, 190)
    strokes(body & ~halo, 9, (20, 38), lambda t: .75 * step(t, .55, .9), 0.42, 2.2, 190)
    strokes(pole, 10, (60, 170), lambda t: .10 + .45 * step(t, .3, .9), 0.0, 1.8, 130, .035)

    # --- the lay of the cords
    if cord.any():
        along = np.linalg.norm(loc - np.array([0, 0, 1.825]), axis=-1)
        side = n[..., 0] * 0.7 + n[..., 1] * 0.7
        lay = cord & (np.mod(along / 0.021 + side * 0.55, 1) < 0.20) & (keep > .15) & (np.linalg.norm(loc[..., :2], axis=-1) > .075)
        arr = np.asarray(ink).copy(); sub = arr[ys, xs]; l = (nd.gaussian_filter(lay.astype(np.float32), 1.3) * 170 * keep).astype(np.uint8)[ys.start - oy:ys.stop - oy, xs.start - ox:xs.stop - ox]
        arr[ys, xs] = np.maximum(sub, l); ink.paste(Image.fromarray(arr))

    # --- the eye, closed to one upright line in the nap
    eye = np.load(path.replace('.npy', '-eye.npy'))
    pts = [e for e in eye if e[4] > .5] if len(eye) else []
    for sg in (-1, 1):
        q = [e for e in pts if e[0] == sg]
        if len(q) < 10: continue
        b, e = q[0], q[-1]; q = [(sg, k / 16, b[2] + (e[2] - b[2]) * k / 16, b[3] + (e[3] - b[3]) * k / 16) for k in range(17)]
        for u, v in zip(q, q[1:]):
            for t in np.linspace(0, 1, 8):
                f = u[1] + (v[1] - u[1]) * t; r = 0.8 + 4.6 * np.sin(np.pi * (.04 + .92 * f)) ** .8
                X, Y = u[2] + (v[2] - u[2]) * t + ox, u[3] + (v[3] - u[3]) * t + oy; pen.ellipse((X - r * .8, Y - r, X + r * .8, Y + r), fill=255)


for spec in sys.argv[2:]:
    drive = spec[:2] if spec[1:2] == ':' else ''; f = spec[len(drive):].split(':'); x, y = map(int, f[1].split(','))
    part(drive + f[0], x, y, f[2] if len(f) > 2 else 'main'); print('drew', f[0], flush=True)

tooth = 1 + noise((H * SS, W * SS), (3, .006), (6, .005), (400, .004))[..., None]
im = PAPER.astype(np.float32) * tooth.astype(np.float32) * np.exp(-dens); del dens, tooth
k = (np.asarray(ink).astype(np.float32) / 255 * (0.92 + noise((H * SS, W * SS), (2, .05))))[..., None].clip(0, 1)
im = im * (1 - k) + np.array(INK, np.float32) * k
Image.fromarray(im.clip(0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS).save(sys.argv[1])
print('wrote', sys.argv[1])
