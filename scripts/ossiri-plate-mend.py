#!/usr/bin/env python3
"""Puts one contour back into a generator's finish of the Ossiri survey plate:
the line of the back where it passes in front of the far limb. The generator
ran the two together, so that the limb seemed to grow from the top of the back.
story-bible/images.md, section 145 (22 December 2026).

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`, not
touched by CI. Needs numpy and Pillow.

    python scripts/ossiri-plate-mend.py <plate from the draw script> <finish.jpg> <out.jpg> <x0> <x1> <y0> <y1>

x0 to x1 is the root of the far limb, y0 to y1 the band that holds the line,
in pixels of the 2752 x 1536 plate. Tag the output `composite-ai`.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

plate, finish, out = sys.argv[1:4]; x0, x1, y0, y1 = map(int, sys.argv[4:8]); S = 4
a = np.asarray(Image.open(plate).convert('L')).astype(float)[y0:y1]
xs = np.arange(x0 + 8, x1 - 12); ys = a[:, xs].argmin(0) + y0
for _ in range(4):                      # the darkest line, with the stray strokes thrown out
    p = np.polyfit(xs - x0, ys, 2); ok = np.abs(np.polyval(p, xs - x0) - ys) < 3; xs, ys = xs[ok], ys[ok]
at = lambda x: np.polyval(p, x - x0)
im = Image.open(finish).convert('RGB'); b = (x0 - 20, y0 - 40, x1 + 20, y1 + 10); c = im.crop(b)
def layer(draw, blur):
    m = Image.new('L', (c.width * S, c.height * S), 0); draw(ImageDraw.Draw(m)); return m.filter(ImageFilter.GaussianBlur(blur * S)).resize(c.size, Image.LANCZOS)
P = [((x - b[0]) * S, (at(x) - b[1]) * S) for x in range(x0, x1 + 1, 2)]
back = np.asarray(layer(lambda d: d.polygon(P + [((x1 - b[0]) * S, 9999), ((x0 - b[0]) * S, 9999)], fill=255), .4)).astype(float) / 255
shade = np.asarray(layer(lambda d: d.line([(x + 6 * S * (1 if i < 3 else -1 if i > len(P) - 4 else 0), y - 5 * S) for i, (x, y) in enumerate(P)], fill=190, width=9 * S), 4)).astype(float) / 255 * (1 - back)
ink = np.asarray(layer(lambda d: d.line(P, fill=235, width=int(2.6 * S)), .5)).astype(float) / 255
v = np.asarray(c).astype(float); v *= (1 - .42 * shade)[..., None]; v = v * (1 - ink[..., None]) + np.array([44, 35, 31]) * ink[..., None]
im.paste(Image.fromarray(v.clip(0, 255).astype(np.uint8)), b[:2]); im.save(out, quality=95, subsampling=0)
print('line from y %.0f to %.0f' % (at(x0), at(x1)))
