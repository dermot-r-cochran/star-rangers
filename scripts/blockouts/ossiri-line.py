"""Blender blockout of one Ossiri going over the line of poles: the corrected
model, after the candidates from ossiri-pole.py failed (22 December 2026;
story-bible/images.md, section 144). The body is Plan B with the prow kept.

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`, not
touched by CI. Needs Blender (5.2).

    blender -b -P scripts/blockouts/ossiri-line.py -- <out.png> [key=value ...]

Keys: az (camera round the pole, degrees; below zero the front turns away),
frame (metres of height in frame), dist, cx, cz (middle of the frame), samples.

What it changes from ossiri-pole.py, and why:
- the body lies level along the cord between two poles, with one limb reaching
  ahead of the front and the other braced back to the pole: two limbs hanging
  from a bowed back drew a monkey;
- more of the line is in the open, between the fore-body and the pole;
- a clasp is a flat pad with three long digits laid open over what it holds,
  with no narrowing behind it: digits closed on a thin cord drew a fist;
- the eye is a flat slit laid on the surface, with no swelling, and the brow a
  low rise in the body: a swelling drew a lid and so a sleeping face, and a
  ledge drew the peak of a cap;
- the stand is built of stems and crowns: a plain box drew a wall.
Units are metres. It prints the lengths it has built.
"""
import bpy, math, sys, random
from mathutils import Vector as V

argv = sys.argv[sys.argv.index('--') + 1:]
out = argv[0]; K = dict(az=-20.0, frame=3.10, dist=30.0, cx=-1.15, cz=1.37, samples=48)
for a in argv[1:]:
    k, v = a.split('='); K[k] = float(v)
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene

POLE_R, POLE_H = 0.05, 3.3   # as thick as a forearm, about twice a person's height
LINE_T = 0.14                # assumed, as in ossiri-b.py
HOLD = 2.50                  # height of the hold
BODY = 0.90
TIE = 2.16                   # where the cords are made fast, just under the hold


def mat(name, rgb, rough=0.95):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    return m


hide = mat('hide', (0.085, 0.055, 0.047)); wood = mat('pole', (0.20, 0.165, 0.13)); dark = mat('slit', (0.004, 0.003, 0.003), 0.6)
cordm = mat('cord', (0.42, 0.36, 0.28)); rock = mat('rock', (0.44, 0.42, 0.42)); slab = mat('stone', (0.24, 0.24, 0.23)); far = mat('stand', (0.36, 0.34, 0.335))    # pale with distance: darker, it came back as a near wood


def spline(keys, n=14):
    k = [keys[0]] + keys + [keys[-1]]; res = []
    def cr(a, b, c, d, t):
        return 0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
    for i in range(1, len(k) - 2):
        for j in range(n):
            res.append(tuple(cr(k[i - 1][q], k[i][q], k[i + 1][q], k[i + 2][q], j / n) for q in range(3)))
    res.append(keys[-1]); return res


def loft(pts, name, m, up=V((0, 0, 1)), seg=32):
    """Tube through (centre, width radius, height radius), the frame carried
    along the curve so that it cannot twist or pinch."""
    vs, fs = [], []; u = None
    for i, (p, rw, rh) in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)][0] - pts[max(i - 1, 0)][0]).normalized()
        u = (up - t * up.dot(t)).normalized() if u is None else (u - t * u.dot(t)).normalized()
        s = t.cross(u).normalized()
        for a in range(seg):
            th = 2 * math.pi * a / seg
            vs.append(p + s * math.cos(th) * max(rw, 0.002) + u * math.sin(th) * max(rh, 0.002))
    for i in range(len(pts) - 1):
        for a in range(seg):
            b = (a + 1) % seg
            fs.append((i * seg + a, i * seg + b, (i + 1) * seg + b, (i + 1) * seg + a))
    fs.append(tuple(reversed(range(seg)))); fs.append(tuple((len(pts) - 1) * seg + a for a in range(seg)))
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs], [], fs); me.update()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); me.materials.append(m)
    for f in me.polygons: f.use_smooth = True
    return o


def length(p): return sum((p[i + 1][0] - p[i][0]).length for i in range(len(p) - 1))


# --- trunk and line: one continuous mass; the pole stands at the origin ------
y0 = -(POLE_R + LINE_T / 2); h = LINE_T / 2
x1 = -0.40; x0 = x1 - BODY
# (along, width radius, height radius): deep and broad, the prow blunt and wide
prof = [(0.00, 0.080, 0.050), (0.012, 0.140, 0.092), (0.05, 0.180, 0.130), (0.14, 0.204, 0.158), (0.32, 0.212, 0.168),
        (0.52, 0.206, 0.166), (0.68, 0.172, 0.146), (0.80, 0.128, 0.120), (0.90, 0.094, 0.096)]
# the back is one level line from the front to the pole; only the front third dips
trunk = [(V((x0 + s, y0, HOLD + 0.115 - max(hh, 0.150 if s < 0.5 else 0.0) - 0.075 * max(0, 1 - s / 0.42) ** 2)), w, hh) for s, w, hh in prof]
line = [(V((x1 * 0.62, y0, HOLD + 0.030)), h * 1.14, h * 1.14), (V((x1 * 0.28, y0, HOLD + 0.034)), h * 1.08, h * 1.08)]
DROP = 0.225
for d in range(0, 331, 30):
    a = math.radians(-90 + d); f = d / 360; g = h * (1.04 - 0.26 * f); r = POLE_R + g
    line.append((V((r * math.cos(a), r * math.sin(a), HOLD + 0.030 - DROP * f)), g, g))
line += [(V((0.020, -0.126, HOLD - 0.212)), h * 0.76, h * 0.76), (V((0.100, -0.150, HOLD - 0.240)), h * 0.68, h * 0.68),
         (V((0.180, -0.150, HOLD - 0.235)), h * 0.56, h * 0.56), (V((0.225, -0.145, HOLD - 0.222)), h * 0.36, h * 0.36), (V((0.236, -0.144, HOLD - 0.218)), 0.008, 0.008)]
allp = spline(trunk + line); parts = [loft(allp, 'trunk', hide)]
cut = min(range(len(allp)), key=lambda i: (allp[i][0] - trunk[-1][0]).length)
print('MEASURE fore-body %.2f  line %.2f  pole %.2f' % (length(allp[:cut + 1]), length(allp[cut:]), POLE_R * 2))


def limb(root, mids, end, flat):
    """Thick at the root, one smooth curve, widening again into the flat pad."""
    p = [(root, 0.118, 0.118)] + [(V(m), r, r) for m, r in mids] + [(end, 0.056, 0.048)]
    q = spline(p); parts.append(loft(q, 'limb', hide, up=flat, seg=28)); return length(q)


def pad(end, way, across, face, digits):
    """A broad flat pad from the limb's end along `way`; `face` is its thin
    direction. Each digit is a list of points, long, blunt and even."""
    q = [(end - way * 0.05, 0.056, 0.052), (end, 0.066, 0.049), (end + way * 0.050, 0.082, 0.042), (end + way * 0.125, 0.096, 0.033), (end + way * 0.165, 0.080, 0.024)]
    parts.append(loft(spline(q, 8), 'pad', hide, up=face, seg=28))
    for d in digits:
        r = [0.030] * (len(d) - 1) + [0.027]
        e = d[-1] + (d[-1] - d[-2]).normalized() * 0.014
        parts.append(loft(spline([(V(p), k, k * 0.72) for p, k in zip(d, r)] + [(e, 0.010, 0.009)], 6), 'digit', hide, up=face, seg=16))


Z = V((0, 0, 1)); X = V((1, 0, 0)); Y = V((0, 1, 0))
# the near limb leaves the flank low and well back, and runs ahead under the
# front; its pad lies flat on top of the cord, seen edge on, and the
# three equal digits lie long and side by side, so that from here
# they are one blunt blade: every view of the digits fanned out drew a human hand
c = V((x0 - 0.36, 0.0, TIE - 0.022)); way = V((-1, 0.03, -0.06)).normalized()
face = V((0, -0.06, 1.0)); side = V((0, 1.0, 0.06)); face = (face - way * face.dot(way)).normalized()
end = c + V((0.12, -0.012, 0.052)); dg = []
for k in (-1, 0, 1):
    a0 = end + way * 0.090 + side * k * 0.066; o = (way + side * k * 0.05).normalized(); dn = V((0, 0, -1))
    dg.append([a0, a0 + o * 0.075, a0 + o * 0.150 + dn * 0.006, a0 + o * 0.200 + dn * 0.022])
near = limb(V((x0 + 0.58, y0 - 0.060, HOLD - 0.090)),
            [((x0 + 0.50, y0 - 0.170, HOLD - 0.200), 0.100), ((x0 + 0.30, y0 - 0.215, HOLD - 0.300), 0.080), ((x0 + 0.02, y0 - 0.115, HOLD - 0.325), 0.066)], end, face)
pad(end, way, side, face, dg)

# the far limb braces back to the pole; its pad lies flat along the pole and
# the three digits go round the side that is seen, well apart
pz = 1.74; pc = V((0, 0, pz)); rp = POLE_R + 0.028
pd = V((-0.62, -0.78, 0)).normalized()        # the pad faces the pole from here
end2 = pc + pd * (rp + 0.006) + Z * 0.075; way2 = V((0.02, 0, -1)).normalized(); dg = []
a0 = math.atan2(pd.y, pd.x)
for z, dz in ((0.075, 0.006), (-0.010, 0.0), (-0.095, -0.006)):
    dg.append([pc + V((math.cos(a0 + q) * rp, math.sin(a0 + q) * rp, z + dz * j)) for j, q in enumerate([math.radians(v) for v in (0, 42, 84, 126, 168)])])
far_ = limb(V((x0 + 0.62, y0 + 0.050, HOLD - 0.090)),
            [((x0 + 0.68, y0 + 0.120, HOLD - 0.230), 0.100), ((x0 + 0.86, y0 + 0.110, HOLD - 0.420), 0.078), ((x0 + 1.10, y0 + 0.030, HOLD - 0.580), 0.062)], end2, pd)
pad(end2, way2, Y, pd, dg)
print('MEASURE limbs near %.2f far %.2f' % (near + 0.12, far_ + 0.12))


def on(s): return allp[min(range(len(allp)), key=lambda i: abs((allp[i][0].x - x0) - s))]


# the brow: a low rise in the body from side to side, sunk so that no edge shows
bq = []
for a in range(-100, 101, 10):
    f = math.sin(math.radians(a * 0.9)); s = 0.105 + 0.070 * (1 - math.cos(math.radians(a * 0.9)))
    q, ww, hq = on(s); g = max(0.3, 1 - (abs(a) / 100) ** 2)
    bq.append((V((q.x, q.y + ww * 0.76 * f, q.z + hq * 0.50)), 0.050 * g, 0.034 * g))
parts.append(loft(bq, 'brow', hide, seg=16))

bpy.ops.object.select_all(action='DESELECT')
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); b = bpy.context.object; b.name = 'ossiri'
m = b.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = 0.006; m.use_smooth_shade = True
m = b.modifiers.new('s', 'SMOOTH'); m.factor = 0.5; m.iterations = 10
bpy.ops.object.convert(target='MESH'); b = bpy.context.object

# the eyes: one flat upright slit each, laid on the surface
q, w, hh = on(0.115)
for side in (-1, 1):
    pts = []
    for j in range(9):
        f = j / 8; o0 = V((q.x + 0.006 * f, q.y + side * 0.6, q.z + hh * 0.36 - 0.074 * f))
        hit, loc, nrm, _ = b.ray_cast(b.matrix_world.inverted() @ o0, V((0, -side, 0)))
        if hit: pts.append((loc + nrm * 0.0005, 0.0052 * math.sin(math.pi * (0.06 + 0.88 * f)), 0.0016, nrm))
    loft([p[:3] for p in pts], 'slit', dark, up=pts[4][3], seg=10)

# --- poles, cords, stones ----------------------------------------------------
az = math.radians(K['az']); view = V((math.sin(az), math.cos(az), 0))
run = V((-1, 0, 0))
random.seed(4)
def rope(pts, r=0.011): loft(spline([(V(q), r, r) for q in pts], 8), 'cord', cordm, up=V((0.31, 0.2, 0.9)).normalized(), seg=10)
def pole(at, hgt=POLE_H):
    bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=POLE_R * 1.04, radius2=POLE_R * 0.93, depth=hgt + 0.3, location=at + V((0, 0, hgt / 2 - 0.15)))
    o = bpy.context.object; o.data.materials.append(wood)
    for f in o.data.polygons: f.use_smooth = len(f.vertices) == 4
def stone(at, rz):
    bpy.ops.mesh.primitive_cube_add(size=1, location=at); o = bpy.context.object
    o.scale = (0.44, 0.30, 0.11); o.rotation_euler = (0.03, 0.04, rz); o.data.materials.append(slab)
    m = o.modifiers.new('b', 'BEVEL'); m.width = 0.04; m.segments = 3
for i in range(-1, 60):
    at = run * (3.0 * i); pole(at, POLE_H + random.uniform(-0.06, 0.06))
    if i > -1: rope([at - run * 3.0 + V((0, 0, TIE)), at - run * 1.5 + V((0, 0, TIE - 0.03)), at + V((0, 0, TIE))])
    for q in range(3):
        if i > 12: continue
        ang = math.radians(75 + 120 * q) + random.uniform(-0.1, 0.1); s = at + V((math.cos(ang), math.sin(ang), 0)) * 1.7 + V((0, 0, 0.04))
        stone(s, ang); t0 = at + V((0, 0, TIE)); rope([t0, (t0 + s) / 2, s + V((0, 0, 0.05))])
for z in (0.0, 0.028, -0.028):
    bpy.ops.mesh.primitive_torus_add(location=(0, 0, TIE + z), major_radius=POLE_R + 0.008, minor_radius=0.013); bpy.context.object.data.materials.append(cordm)

# --- the rock and the far line of the stand ----------------------------------
bpy.ops.mesh.primitive_grid_add(x_subdivisions=400, y_subdivisions=400, size=90, location=(view.x * 20, view.y * 20, 0)); g = bpy.context.object; g.data.materials.append(rock)
tx = bpy.data.textures.new('n', 'VORONOI'); tx.noise_scale = 3.2; tx.distance_metric = 'DISTANCE'
mo = g.modifiers.new('d', 'DISPLACE'); mo.texture = tx; mo.strength = 0.10; mo.mid_level = 0.6
bpy.ops.mesh.primitive_plane_add(size=9000, location=(0, 0, -0.07)); bpy.context.object.data.materials.append(rock)
# the stand: stems with crowns, in twelve rows, 3.6 km off
right = V((math.cos(az), -math.sin(az), 0)); vs, fs = [], []
for row in range(12):
    x = -520.0
    while x < 520:
        at = view * (3600 + row * 7) + right * x; hgt = random.uniform(44, 58); n = len(vs)
        for z, r in ((-3, 0.35), (hgt - 9, 0.20), (hgt, random.uniform(2.2, 3.4))):
            for a in range(5): vs.append(tuple(at + V((r * math.cos(a * 1.2566), r * math.sin(a * 1.2566), z))))
        for s in range(2):
            for a in range(5): fs.append((n + s * 5 + a, n + s * 5 + (a + 1) % 5, n + s * 5 + 5 + (a + 1) % 5, n + s * 5 + 5 + a))
        x += random.uniform(1.5, 4.0)
me = bpy.data.meshes.new('stand'); me.from_pydata(vs, [], fs); o = bpy.data.objects.new('stand', me); bpy.context.collection.objects.link(o); me.materials.append(far)

# --- a long lens at the shelter wall, at standing eye height -----------------
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); bpy.context.collection.objects.link(cam); scn.camera = cam
aim = right * K['cx'] + V((0, 0, K['cz']))
cam.location = right * K['cx'] - view * K['dist'] + V((0, 0, 1.62)); cam.data.clip_end = 20000
cam.data.sensor_fit = 'VERTICAL'; cam.data.angle = 2 * math.atan(K['frame'] / 2 / K['dist'])
cam.rotation_euler = (aim - cam.location).to_track_quat('-Z', 'Y').to_euler()
L = bpy.data.objects.new('L', bpy.data.lights.new('L', 'SUN')); bpy.context.collection.objects.link(L)
L.data.energy = 2.6; L.data.angle = 0.12
ld = view * 0.55 + right * 0.60 + V((0, 0, -0.95)); L.rotation_euler = ld.to_track_quat('-Z', 'Y').to_euler()
wd = bpy.data.worlds.new('w'); scn.world = wd; wd.use_nodes = True
bg = wd.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (0.86, 0.88, 0.92, 1); bg.inputs['Strength'].default_value = 0.75
scn.render.engine = 'CYCLES'; scn.cycles.samples = int(K['samples']); scn.cycles.use_denoising = True; scn.cycles.device = 'CPU'
scn.view_settings.view_transform = 'Standard'
scn.render.resolution_x, scn.render.resolution_y = 1600, 900
scn.render.filepath = out; scn.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(write_still=True)
