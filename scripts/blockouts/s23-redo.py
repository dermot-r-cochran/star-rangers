"""Blender blockout for the second portrait of Merovai (images.md, *Merovai's portrait, C1 and C4 again*).

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`, not
touched by CI. Needs Blender (5.2 used, 23 December 2026).

    blender -b -P scripts/blockouts/s23-redo.py -- file <out.png> [samples]

Two limbs and a set of sheets, and nothing else of the body in frame. The
materials, the limb and the camera are those of `s23-humans-file.py`, read up
to its first scene, so the two scripts must stay side by side.
"""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 's23-humans-file.py'), encoding='utf-8').read()
head, tail = src.split('\ndef merovai():', 1)
exec(compile(head, 's23-humans-file.py', 'exec'))


def file():
    # a desk, a box of dark sheets on edge seen three-quarter, one sheet half drawn up by a limb laid across it
    # with the tip gone round its far edge, and a second limb lying near; both come from the left, the body out of frame
    box((0, 0.1, 0.40), (3.6, 1.5, 0.06), PALE, 0.025)
    box((0, 2.4, 1.2), (8, 0.05, 3.6), TAUPE, 0)
    box((1.55, 2.3, 1.0), (0.85, 0.12, 2.6), PALE, 0.02)
    yaw = -30; w = Vector((math.cos(math.radians(yaw)), math.sin(math.radians(yaw)), 0)); s = Vector((-w.y, w.x, 0))
    c = Vector((0.32, 0.12, 0))
    box((c.x, c.y, 0.46), (0.46, 0.52, 0.07), TAUPE, 0.02, yaw)
    for k in range(13):
        q = c + s*(-0.20 + k*0.034); up = 0.25 if k == 5 else 0
        o = box((q.x, q.y, 0.60 + up), (0.38, 0.009, 0.27), SLATE, 0.002, yaw, random.uniform(-7, -3))
        if k == 5: mid = q + Vector((0, 0, 0.85))
    f = -s*0.052
    P = lambda a, z, d=1.0: tuple(mid + w*a + f*d + Vector((0, 0, z)))
    cerebraun('m', [], [], [
        ([(-1.70, 0.60, 0.70), (-1.15, 0.50, 1.02), (-0.62, 0.38, 1.16), P(-0.36, 0.17), P(-0.16, 0.07), P(0.04, 0.01), P(0.17, -0.01, 0.9), P(0.225, -0.02, 0.0), P(0.18, -0.02, -1.0)], 0.165, 0.040),
        ([(-1.80, -0.10, 0.60), (-1.10, -0.42, 0.56), (-0.62, -0.50, 0.53), (-0.22, -0.40, 0.49), (0.00, -0.24, 0.485), (0.06, -0.06, 0.49)], 0.16, 0.052)],
        eye_sides={0: (0.2, -0.8, 0.2), 1: (0.5, 0.1, 0.8)}, res=0.016)
    light((2.2, -0.9, 1.7), (0.1, 0.1, 0.7), (0.7, 1.2), 95, (1, 0.96, 0.9)); light((-1.5, -1.8, 2.4), (-0.3, 0.2, 0.7), (1, 1), 26); ambient(0.12)
    camera((0.42, -1.85, 1.20), (0.06, 0.2, 0.76), 46)


file()
exec(compile(tail[tail.index("scn.render.engine"):], 's23-humans-file.py', 'exec'))
