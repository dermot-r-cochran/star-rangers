#!/usr/bin/env python3
"""Draws the line of poles and cord into the picture of a stand's edge on
Lentane (src/images/lore/planets/lentane.jpg), at true scale. The generator drew
the poles about twice too large in every round, so they were taken out of the
take and are drawn here instead. story-bible/images.md, section 144.

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`, not
touched by CI. Needs Pillow.

    python scripts/lentane-poles.py <take.jpg> <out.jpg>

<take.jpg> is round 4, take 3, at its generated size of 2752 x 1536; every
figure below is in its pixels. The output has no provenance tag: file it with
    scripts/import-image.ps1 -MaxEdge 1600 -Provenance composite-ai
"""
import random
import sys
from PIL import Image, ImageDraw, ImageFilter

SIZE = (2752, 1536)
SS = 4                      # drawn at four times size, then reduced
POLE = 75                   # px: the grown stems are 1,140 px for about 50 m, 23 px a metre; a pole is 3.3 m
SPACING = 36                # px: three metres, foreshortened, since the line runs away at an angle
FIRST, TOP, FOOT = 2191, 1150, 1330

im = Image.open(sys.argv[1]).convert('RGB')
if im.size != SIZE:
    sys.exit('expected a %d x %d take, got %d x %d' % (SIZE + im.size))
random.seed(3)
box = (FIRST - 16, TOP, im.width, FOOT)
crop = im.crop(box)
layer = Image.new('RGBA', (crop.width * SS, crop.height * SS), (0, 0, 0, 0))
d = ImageDraw.Draw(layer)
x, ties = FIRST, []
while x < im.width + 60:
    f = (x - FIRST + 6) / (im.width - FIRST + 6)
    k = 1 + 0.22 * f        # a little nearer toward the right
    foot = 1272 + 16 * f + random.uniform(-1, 1)
    h = POLE * k * random.uniform(.98, 1.02)
    lean = random.uniform(-.6, .6)
    X, Y = (x - box[0]) * SS, (foot - box[1]) * SS
    d.line([(X, Y), (X + lean * SS, Y - h * SS)], fill=(92, 78, 72, 235), width=int(2.6 * k * SS))
    ties.append((X + lean * SS * .7, Y - h * SS * .68))
    for dx in (-15 * k, 13 * k):    # the stays, kept short of the next pole's
        d.line([(X, Y - h * SS * .68), (X + dx * SS, Y + random.uniform(-3, 5) * SS)], fill=(98, 84, 78, 150), width=4)
    x += SPACING * k
for a, b in zip(ties, ties[1:]):
    d.line([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 2 * SS), b], fill=(84, 70, 64, 255), width=6)
layer = layer.resize(crop.size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6))
crop = crop.convert('RGBA')
crop.alpha_composite(layer)
im.paste(crop.convert('RGB'), box[:2])
im.save(sys.argv[2], quality=95, subsampling=0)
