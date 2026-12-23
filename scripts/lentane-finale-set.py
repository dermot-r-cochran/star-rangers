#!/usr/bin/env python3
"""Sets the parts of the two Season 21 finale chapter pictures together, at true
scale. Every part is generated (Gemini, from the blockouts of
scripts/blockouts/lentane-finale.py); nothing here is drawn or photographed.
story-bible/images.md, section 147.

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`. Needs
Pillow and numpy. It re-encodes, so tag the result afterwards:
    node scripts/tag-provenance.js   (source: generated)

    c01        <frame> <figure crop edit> <heads crop edit> <post crop edit> <out>
        puts the re-made head and mask, the other three heads, and the re-made
        bottles, back into the frame
    c02-place  <plate> <near take> <out crop> <out frame>
        shrinks the two listeners and the horn, and the far man, to the size
        their distance gives, sets them on the empty plate, and cuts out the
        part to be blended by an edit
    c02-back   <plate> <blended crop> <near take> <out> [x0,y0,x1,y1,down]
        puts the blended figures on the empty plate, sets the far man there
        straight from the near take, and evens out the far band
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

FIG, HEADS, POST = (2000, 790, 2752, 1210), (1080, 860, 2000, 1374), (420, 985, 1020, 1320)     # c01, crops of the frame
HEAD = (45, 13, 62, 36)     # c02, his head in its cut from the near take
BLEND = (1090, 768, 2466, 1536)                                 # c02, the blended part
HORIZON, F, EYE = 912, 2383, 2.9        # c02 plate: px, px, metres (the plate looks from a little above head height)


def load(p): return Image.open(p).convert('RGB')


def feather(size, box, r, ellipse=False):
    m = Image.new('L', size, 0); d = ImageDraw.Draw(m); (d.ellipse if ellipse else d.rectangle)(box, fill=255)
    return m.filter(ImageFilter.GaussianBlur(r))


def match(part, base, mask):
    """Shift part so that, over the mask's soft edge, it has base's mean colour."""
    a, b, m = (np.asarray(x, float) for x in (part, base, mask))
    edge = (m > 20) & (m < 235)
    return Image.fromarray(np.clip(a + (b[edge].mean(0) - a[edge].mean(0)), 0, 255).astype('uint8'))


def put(frame, part, box, area, r, ellipse=False):
    size = (box[2] - box[0], box[3] - box[1]); part = part.resize(size, Image.LANCZOS); base = frame.crop(box)
    m = feather(size, area, r, ellipse); frame.paste(match(part, base, m), box[:2], m)


mode, *a = sys.argv[1:]
if mode == 'c01':
    f = load(a[0])
    put(f, load(a[1]), FIG, (125, 105, 285, 300), 7)
    for box in ((40, 45, 118, 120), (538, 24, 606, 93), (762, 62, 830, 156)): put(f, load(a[2]), HEADS, box, 4)
    put(f, load(a[3]), POST, (90, 185, 590, 325), 5)
    f.save(a[4], quality=96, subsampling=0)
elif mode == 'c02-place':
    f, n = load(a[0]), load(a[1])
    def place(src, foot, px, dist, x, r):   # src: box in the near take; px: a person's height there, for 1.64 or 1.78 m
        k = (1.64 if px > 400 else 1.78) * F / dist / px
        p = n.crop(src); p = p.resize((round(p.width * k), round(p.height * k)), Image.LANCZOS)
        y = round(HORIZON + F * EYE / dist - (foot - src[1]) * k); x = round(x - p.width / 2)
        g = np.asarray(p.convert('L'), float); m = Image.fromarray(np.where(g < 118, 255, 0).astype('uint8'))
        m = m.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(r))
        f.paste(p, (x, y), m); print('placed at', x, y, p.size)
    place((1800, 690, 2560, 1385), 1378, 630, 15, 1880, .8)     # Vantry, the horn, Maalouf
    place((1325, 850, 1430, 1056), 1052, 192, 58, 1290, .5)     # Strozzi
    f.save(a[3], quality=96, subsampling=0); f.crop(BLEND).save(a[2])
elif mode == 'c02-back':
    f, p = load(a[0]), load(a[1])
    put(f, p, BLEND, (640, 318, 960, 640), 12)      # the two and the horn; the edits' long shadows end at the soft edge
    box = (1700, 1070, 2060, 1205); c, o = (np.asarray(i.crop(box), float) for i in (f, load(a[0])))
    halo = c.mean(2) > np.maximum(o.mean(2) + 10, 186); w = Image.fromarray(np.where(halo, 255, 0).astype('uint8')).filter(ImageFilter.MaxFilter(3))
    f.paste(load(a[0]).crop(box), box[:2], w.filter(ImageFilter.GaussianBlur(.6)))      # the edits left a pale outline: the plate's own rock goes back there, above the horn
    box = (1984, 1150, 2014, 1194); c = f.crop(box); q = c.filter(ImageFilter.MedianFilter(15)).filter(ImageFilter.GaussianBlur(3))
    f.paste(q, box[:2], feather(c.size, (5, 5, 24, 38), 1.5))      # and stray pale marks on Maalouf's pack
    k = 1.78 * F / 58 / 192; m = load(a[2]).crop((1325, 846, 1430, 1056)); g = np.asarray(m.convert('L'), float)
    on = np.zeros(g.shape, bool); on[44:206, 18:92] = g[44:206, 18:92] < 118; on = Image.fromarray(np.where(on, 255, 0).astype('uint8'))
    ImageDraw.Draw(on).ellipse(HEAD, fill=255)      # the far man: his grey head is too light for the threshold
    size = (round(m.width * k), round(m.height * k)); on = on.filter(ImageFilter.GaussianBlur(1)).resize(size, Image.LANCZOS)
    f.paste(m.resize(size, Image.LANCZOS), (1270, round(HORIZON + F * EYE / 58 - (1052 - 846) * k)), on)
    if len(a) > 4: x0, y0, x1, y1, down = map(int, a[4].split(',')); f.paste(f.crop((x0, y0, x1, y1)), (x0, y0 + down))     # the far rail, brought down to the frame
    band = (1075, 872, f.width, 914); c = f.crop(band); q = np.asarray(c, float); n = 90
    q = np.pad(q, ((0, 0), (n, n), (0, 0)), 'reflect').cumsum(1); q = (q[:, 2 * n:] - q[:, :-2 * n]) / (2 * n)
    q += np.random.default_rng(1).normal(0, 2.2, q.shape[:2])[..., None]
    f.paste(Image.fromarray(np.clip(q, 0, 255).astype('uint8')), band[:2], feather(c.size, (24, 5, c.width + 40, c.height - 5), 3))
    f.save(a[3], quality=96, subsampling=0)
