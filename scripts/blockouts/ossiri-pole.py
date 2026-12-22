"""Blender blockout of one Ossiri at work on a set pole, in open rock and full
daylight, for the lore page's portrait (22 December 2026). The body is Plan B
with the prow kept; story-bible/species-design.md, Round 5. ossiri-b.py is the
round 5 study and is left as it was.

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`, not
touched by CI. Needs Blender (5.2).

    blender -b -P scripts/blockouts/ossiri-pole.py -- <out.png> [key=value ...]

Keys: az (camera round toward the prow, degrees), frame (metres of height in
frame), dist (metres to the camera), cx, cz (middle of the frame), samples.

What it changes from ossiri-b.py, and why: no stand, since nobody has been in
one; the eyes are upright closed lines and not dark balls, which drew a seal;
the free end of the line tapers and hangs, so that the turn reads as one turn
and not as two stubs; one clasp holds the pole and the other has the stay cord
through it, with the prow bowed to the cord, since a closed eye has no gaze.
Units are metres. It prints the lengths it has built.
"""
import bpy, math, sys, random
from mathutils import Vector as V

argv = sys.argv[sys.argv.index('--') + 1:]
out = argv[0]; K = dict(az=28.0, frame=2.35, dist=30.0, cx=-0.45, cz=1.90, samples=48, line_az=50.0)
for a in argv[1:]:
    k, v = a.split('='); K[k] = float(v)
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene

POLE_R, POLE_H = 0.05, 3.3   # as thick as a forearm, about twice a person's height
LINE_T = 0.14                # assumed, as in ossiri-b.py
HOLD = 2.50                  # height of the hold
BODY = 0.90
TIE = 2.16                   # where the cords are made fast, just under the hold
STONE = V((-3.05, 0.10, 0.05))


def mat(name, rgb, rough=0.95):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    return m


hide = mat('hide', (0.105, 0.045, 0.042)); wood = mat('pole', (0.20, 0.165, 0.13)); dark = mat('slit', (0.004, 0.003, 0.003), 0.6)
cordm = mat('cord', (0.42, 0.36, 0.28)); rock = mat('rock', (0.44, 0.42, 0.42)); slab = mat('stone', (0.24, 0.24, 0.23)); far = mat('stand', (0.085, 0.080, 0.078))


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
R = POLE_R + LINE_T / 2; y0 = -R; h = LINE_T / 2
x1 = -(POLE_R + 0.19); x0 = x1 - BODY
# (along, width radius, height radius): deep and broad, the prow blunt and wide
prof = [(0.00, 0.085, 0.050), (0.012, 0.142, 0.088), (0.05, 0.176, 0.118), (0.16, 0.200, 0.150), (0.34, 0.212, 0.182),
        (0.52, 0.204, 0.194), (0.68, 0.165, 0.165), (0.80, 0.118, 0.124), (0.90, 0.088, 0.092)]
trunk = [(V((x0 + s, y0 - 0.02 * (1 - s / BODY), HOLD + 0.05 - 0.23 * max(0, 1 - s / 0.70) ** 2)), w, hh) for s, w, hh in prof]
line = [(V((x1 * 0.5, y0, HOLD + 0.045)), h * 1.10, h * 1.10)]
DROP = 0.235
for d in range(0, 331, 30):
    a = math.radians(-90 + d); f = d / 360; g = h * (1.05 - 0.30 * f)
    r = POLE_R + g
    line.append((V((r * math.cos(a), r * math.sin(a), HOLD + 0.035 - DROP * f)), g, g))
# the free end: across the face of the pole, then hanging clear of it
e = line[-1][0]
line += [(V((0.020, -0.128, HOLD - 0.222)), h * 0.74, h * 0.74), (V((0.095, -0.160, HOLD - 0.262)), h * 0.68, h * 0.68),
         (V((0.155, -0.170, HOLD - 0.325)), h * 0.60, h * 0.60), (V((0.172, -0.170, HOLD - 0.365)), h * 0.42, h * 0.42), (V((0.176, -0.170, HOLD - 0.378)), 0.010, 0.010)]
allp = spline(trunk + line); parts = [loft(allp, 'trunk', hide)]
cut = min(range(len(allp)), key=lambda i: (allp[i][0] - trunk[-1][0]).length)
print('MEASURE fore-body %.2f  line %.2f  pole %.2f' % (length(allp[:cut + 1]), length(allp[cut:]), POLE_R * 2))


# --- limbs and clasps --------------------------------------------------------
def limb(root, sh, mids, wrist):
    p = [(root, 0.090, 0.090), (sh, 0.082, 0.082)] + [(V(m), r, r) for m, r in mids] + [(wrist, 0.043, 0.043)]
    q = spline(p); parts.append(loft(q, 'limb', hide, up=V((0.2, 1, 0.1)).normalized(), seg=24)); return length(q[14:])


def clasp(wrist, c, axis, r):
    """A broad pad and three equal digits closing round a bar of radius r at c,
    two from one side and one, between them, from the other."""
    axis = axis.normalized(); d = c - wrist; d -= axis * d.dot(axis); d.normalize(); s = axis.cross(d).normalized()
    palm = c - d * (r + 0.040)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=palm)
    o = bpy.context.object; o.scale = (0.044, 0.078, 0.092)
    from mathutils import Matrix
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Matrix((d, s, axis)).transposed().to_quaternion()
    o.data.materials.append(hide); parts.append(o)
    parts.append(loft(spline([(palm, 0.054, 0.054), (wrist, 0.046, 0.046)], 8), 'wrist', hide, up=s, seg=24))
    rad = r + 0.032; end = 205 if r > 0.03 else 235
    for k, z in ((1, 0.062), (-1, 0.0), (1, -0.062)):
        q = []
        for j in range(8):
            th = math.radians(35 + (end - 35) * j / 7); g = 0.034 * (1 - 0.25 * j / 7)
            q.append((c - d * math.cos(th) * rad + s * k * math.sin(th) * rad + axis * z, g, g))
        q.append((q[-1][0] + (q[-1][0] - q[-2][0]).normalized() * 0.016, 0.008, 0.008))
        parts.append(loft(spline(q, 5), 'digit', hide, up=axis, seg=16))
    return (c - wrist).length


top = V((-POLE_R - 0.01, -0.01, TIE)); stay = (STONE - top)
cc = top + stay * 0.345                       # the working clasp, on the stay cord
wc = cc + V((0.055, 0.050, 0.145))
# the far limb works the cord and the near one holds the pole, so that from
# the camera the two never cross
fr = limb(V((x0 + 0.42, y0 + 0.07, HOLD - 0.02)), V((x0 + 0.43, y0 + 0.190, HOLD - 0.085)),
          [((x0 + 0.44, y0 + 0.290, HOLD - 0.31), 0.064), ((x0 + 0.37, y0 + 0.310, HOLD - 0.54), 0.053), ((x0 + 0.25, y0 + 0.260, HOLD - 0.71), 0.046)], wc) + clasp(wc, cc, stay, 0.012)
pc = V((0, 0, 1.66)); wp = pc + V((-0.120, -0.055, 0.055))
near = limb(V((x0 + 0.46, y0 - 0.07, HOLD - 0.02)), V((x0 + 0.47, y0 - 0.190, HOLD - 0.085)),
            [((x0 + 0.52, y0 - 0.290, HOLD - 0.32), 0.064), ((x0 + 0.62, y0 - 0.290, HOLD - 0.55), 0.053), ((x0 + 0.79, y0 - 0.180, HOLD - 0.72), 0.047)], wp) + clasp(wp, pc, V((0, 0, 1)), POLE_R)
print('MEASURE limbs near %.2f far %.2f' % (near, fr))


def on(s):
    return allp[min(range(len(allp)), key=lambda i: abs((allp[i][0].x - x0) - s))]


# one shallow ledge of brow, straight across from eye to eye
bq = []
for a in range(-100, 101, 10):
    f = math.sin(math.radians(a * 0.9)); s = 0.016 + 0.075 * (1 - math.cos(math.radians(a * 0.9)))
    q, ww, hq = on(s); g = max(0.25, 1 - (abs(a) / 100) ** 4)
    bq.append((V((q.x, q.y + ww * 0.93 * f, q.z + hq * 0.52)), 0.030 * g, 0.024 * g))
parts.append(loft(bq, 'brow', hide, seg=12))

bpy.ops.object.select_all(action='DESELECT')
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); b = bpy.context.object; b.name = 'ossiri'
m = b.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = 0.006; m.use_smooth_shade = True
m = b.modifiers.new('s', 'SMOOTH'); m.factor = 0.5; m.iterations = 8

# the eyes: each a low swelling of the same hide, closed to one upright line
p, w, hh = on(0.045)
for side in (-1, 1):
    n = V((-0.62, side * 0.78, 0)).normalized(); c = p + V((-0.012, side * w * 0.90, hh * 0.06))
    rot = n.to_track_quat('Y', 'Z')
    # the far eye's line would show only as a nick on the outline, so it is left out
    for sc, off, mt in (((0.036, 0.018, 0.034), 0.0, hide), ((0.0042, 0.006, 0.030), 0.0155, dark))[:1 if side > 0 else 2]:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=c + n * off); o = bpy.context.object
        o.scale = sc; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = rot; o.data.materials.append(mt)
        for f in o.data.polygons: f.use_smooth = True

# --- poles, cords, stones ----------------------------------------------------
az = math.radians(K['az']); view = V((math.sin(az), math.cos(az), 0))
la = math.radians(K['az'] + K['line_az']); run = V((math.sin(la), math.cos(la), 0))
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
for i in range(0, 60):
    at = run * (3.0 * i); pole(at, POLE_H + random.uniform(-0.06, 0.06))
    if i: rope([at - run * 3.0 + V((0, 0, TIE)), at - run * 1.5 + V((0, 0, TIE - 0.03)), at + V((0, 0, TIE))])
    for q in range(3):
        if i == 0 and q == 0: s = STONE; rz = 0.2
        else:
            ang = math.atan2(STONE.y, STONE.x) + math.radians(120 * q) + (0.25 if i else 0); s = at + V((math.cos(ang), math.sin(ang), 0)) * 2.4 + V((0, 0, 0.05)); rz = ang
        if i > 12: continue
        stone(s, rz); t0 = at + V((0, 0, TIE)); 
        if i == 0 and q == 0: rope([top, cc, STONE + V((0, 0, 0.05))])
        else: rope([t0, (t0 + s) / 2, s + V((0, 0, 0.05))])
for z in (0.0, 0.028, -0.028):
    bpy.ops.mesh.primitive_torus_add(location=(0, 0, TIE + z), major_radius=POLE_R + 0.008, minor_radius=0.013); bpy.context.object.data.materials.append(cordm)

# --- the rock and the far line of the stand ----------------------------------
bpy.ops.mesh.primitive_grid_add(x_subdivisions=400, y_subdivisions=400, size=90, location=(view.x * 20, view.y * 20, 0)); g = bpy.context.object; g.data.materials.append(rock)
tx = bpy.data.textures.new('n', 'VORONOI'); tx.noise_scale = 3.2; tx.distance_metric = 'DISTANCE'
mo = g.modifiers.new('d', 'DISPLACE'); mo.texture = tx; mo.strength = 0.10; mo.mid_level = 0.6
bpy.ops.mesh.primitive_plane_add(size=9000, location=(0, 0, -0.07)); bpy.context.object.data.materials.append(rock)
bpy.ops.mesh.primitive_cube_add(size=1, location=view * 3600 + V((0, 0, 25))); o = bpy.context.object
o.scale = (3000, 60, 50); o.rotation_euler = (0, 0, -az); o.data.materials.append(far)

# --- a long lens at the shelter wall, at standing eye height -----------------
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); bpy.context.collection.objects.link(cam); scn.camera = cam
right = V((math.cos(az), -math.sin(az), 0)); aim = right * K['cx'] + V((0, 0, K['cz']))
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
