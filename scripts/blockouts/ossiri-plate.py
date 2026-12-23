"""Blender model of one Ossiri at a pole of the line, for the survey plate (an
artist's impression; 22 December 2026; story-bible/images.md, section 145). The
body is Plan B with the prow kept.

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`, not
touched by CI. Needs Blender (5.2).

    blender -b -P scripts/blockouts/ossiri-plate.py -- <out> [key=value ...]

It writes no picture for filing. It writes <out>.npy, one row of numbers for
each pixel (what is there, its position, the way its surface faces, the way
the nap lies, and whether it is in shadow), and <out>.png, a plain grey look at the same view.
scripts/ossiri-plate-draw.py draws the plate in ink and wash from the .npy.

Keys: view (0 the plate, 1 a clasp open, 2 a clasp closed round a pole, 3 the
turn of the line), pose (0 the far limb holds the pole above the turn, 1 below
it), az, el (camera, degrees), frame (metres of height in frame), cx, cz, w, h. A large plate
is slow: run it as bands=8 with band=0 to 7, side by side, and the draw script
puts <out>.0.npy to <out>.7.npy back together.

What it changes from ossiri-line.py, and why:
- the line of the body is brought inside the design's 1.35 m;
- each limb is one smooth bow with no elbow and no wrist, and the two bow
  opposite ways, one over the back and one below: limbs hanging side by side
  drew a monkey, and a limb reaching ahead drew a man's arm;
- a clasp is a broad pad behind the thing it holds, with two digits closing
  from one side and one from the other, all three alike: digits all from one
  side drew a hand, and digits curled on a thin cord drew a fist;
- no ground, no stand and no sky: a plate has none.
Units are metres. It prints the lengths it has built.
"""
import bpy, math, sys
import numpy as np
from mathutils import Vector as V

argv = sys.argv[sys.argv.index('--') + 1:]
out = argv[0]; K = dict(view=0, pose=0, az=-14.0, el=4.0, frame=1.75, cx=-0.62, cz=2.0, w=1600, h=900, band=0, bands=1)
for a in argv[1:]:
    k, v = a.split('='); K[k] = float(v)
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene

POLE_R, POLE_H = 0.05, 3.3   # as thick as a forearm, half as tall again as a person
LINE_T = 0.14                # assumed, as in ossiri-b.py
HOLD, BODY = 2.20, 0.92
TIE = HOLD - 0.375           # where the cords are made fast, under the turn
STONE = 2.2                  # how far out a stay's stone lies
Z = V((0, 0, 1))
samples = []                 # (point, tangent, radius) along every part, for the lie of the nap


def spline(keys, n=14):
    k = [keys[0]] + keys + [keys[-1]]; res = []
    def cr(a, b, c, d, t):
        return 0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
    for i in range(1, len(k) - 2):
        for j in range(n):
            res.append(tuple(cr(k[i - 1][q], k[i][q], k[i + 1][q], k[i + 2][q], j / n) for q in range(3)))
    res.append(keys[-1]); return res


def loft(pts, name, up=Z, seg=32, nap=True):
    """Tube through (centre, width radius, height radius), the frame carried
    along the curve so that it cannot twist or pinch."""
    vs, fs = [], []; u = None
    for i, (p, rw, rh) in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)][0] - pts[max(i - 1, 0)][0]).normalized()
        u = (up - t * up.dot(t)).normalized() if u is None else (u - t * u.dot(t)).normalized()
        s = t.cross(u).normalized()
        if nap: samples.append((p.copy(), t, max(rw, rh)))
        for a in range(seg):
            th = 2 * math.pi * a / seg
            vs.append(p + s * math.cos(th) * max(rw, 0.002) + u * math.sin(th) * max(rh, 0.002))
    for i in range(len(pts) - 1):
        for a in range(seg):
            b = (a + 1) % seg
            fs.append((i * seg + a, i * seg + b, (i + 1) * seg + b, (i + 1) * seg + a))
    fs.append(tuple(reversed(range(seg)))); fs.append(tuple((len(pts) - 1) * seg + a for a in range(seg)))
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs], [], fs); me.update()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    for f in me.polygons: f.use_smooth = True
    return o


def length(p): return sum((p[i + 1][0] - p[i][0]).length for i in range(len(p) - 1))


parts = []
DR = 0.0290                  # half the thickness of a digit


def clasp(c, axis, n, ra, rb, come, open_=False):
    """A pad on the side `n` of a thing running along `axis` through `c`, with
    three digits alike: the outer two close from one side, the middle one from
    the other. ra, rb: half-breadths of what they close on, across and through.
    `come` is the way the limb arrives. Returns the point the limb runs to."""
    axis = axis.normalized(); n = (n - axis * n.dot(axis)).normalized(); s = axis.cross(n)
    pc = c + n * (rb + 0.030)
    if s.dot(come) < 0: s = -s      # +s is the side the limb comes from... the two digits run the other way
    wide = 0.122                    # half the pad's breadth along the thing held
    # the pad: broad, soft, thickest in the middle
    prof = [(-0.092, 0.35), (-0.078, 0.72), (-0.036, 0.97), (0.0, 1.0), (0.036, 0.97), (0.078, 0.72), (0.092, 0.35)]
    parts.append(loft(spline([(pc + s * d, wide * k, 0.034 * k ** 0.6) for d, k in prof], 5), 'pad', up=n, seg=36, nap=False))
    samples.append((pc, s, 0.05))
    for q, sg in ((-1, -1), (0, 1), (1, -1)):
        pts = []
        if open_:
            for j in range(9):
                f = j / 8; d = 0.045 + 0.245 * f
                pts.append((pc + axis * q * (0.074 + 0.030 * f) + s * sg * d - n * (0.004 + 0.030 * f * f), DR * (1.05 - 0.10 * f + 0.65 * max(0, 1 - f / 0.35) ** 2), DR * (1.0 - 0.1 * f)))
        else:
            A, B = ra + DR * 0.9, rb + DR * 0.9
            for j in range(13):
                f = j / 12; t = math.radians(28 + 200 * f)
                pts.append((c + axis * q * (0.076 + 0.016 * f) + n * math.cos(t) * B + s * sg * math.sin(t) * A, DR * (1.05 - 0.10 * f + 0.45 * max(0, 1 - f / 0.35) ** 2), DR * (0.95 - 0.1 * f)))
        e = (pts[-1][0] - pts[-2][0]).normalized()
        pts += [(pts[-1][0] + e * 0.012, DR * 0.80, DR * 0.72), (pts[-1][0] + e * 0.019, DR * 0.42, DR * 0.40)]
        parts.append(loft(spline(pts, 4), 'digit', up=axis, seg=18))
    return pc + n * 0.018


roots = []


def limb(root, bow, end, up=Z, r0=0.150):
    """Thick at the root, one even bow with no elbow, hardly narrowing, and
    broadening into the pad. `bow` is how far, and which way, it stands out
    from a straight reach."""
    keys = []
    for i in range(9):
        f = i / 8; k = 0.064 + 0.050 * (1 - f) ** 1.3 + (r0 - 0.114) * max(0, 1 - f / 0.22) ** 1.5
        keys.append((root.lerp(end, f) + bow * math.sin(math.pi * f ** 0.92), k, k * (1 - 0.18 * f ** 6)))
    q = spline(keys, 7); parts.append(loft(q, 'limb', up=up, seg=28)); roots.append(keys[1][0]); return length(q)


# --- trunk and line: one continuous mass; the pole stands at the origin ------
y0 = -(POLE_R + LINE_T / 2); h = LINE_T / 2
x1 = -0.33; x0 = x1 - BODY; allp = None
stay = [V((0, 0, TIE)), V((-STONE, -0.10, 0.10))]


def body():
    global allp
    # (along, width radius, height radius): deep and broad, the prow blunt and wide
    prof = [(0.00, 0.040, 0.030), (0.008, 0.098, 0.076), (0.030, 0.150, 0.120), (0.075, 0.188, 0.154), (0.16, 0.211, 0.178), (0.32, 0.216, 0.188),
            (0.52, 0.208, 0.182), (0.68, 0.176, 0.156), (0.81, 0.130, 0.124), (0.92, 0.096, 0.098)]
    trunk = [(V((x0 + s, y0, HOLD + 0.115 - max(hh, 0.186 if s < 0.5 else 0.0) - 0.045 * max(0, 1 - s / 0.42) ** 2)), w, hh) for s, w, hh in prof]
    line = [(V((x1 * 0.55, y0, HOLD + 0.022)), h * 1.12, h * 1.12), (V((x1 * 0.22, y0, HOLD + 0.022)), h * 1.05, h * 1.05)]
    DROP = 0.205
    for d in range(0, 331, 30):
        a = math.radians(-90 + d); f = d / 360; g = h * (1.02 - 0.24 * f); r = POLE_R + g
        line.append((V((r * math.cos(a), r * math.sin(a), HOLD + 0.018 - DROP * f)), g, g))
    line += [(V((0.018, -0.124, HOLD - 0.200)), h * 0.76, h * 0.76), (V((0.085, -0.142, HOLD - 0.222)), h * 0.70, h * 0.70),
             (V((0.140, -0.140, HOLD - 0.216)), h * 0.60, h * 0.60), (V((0.168, -0.136, HOLD - 0.208)), h * 0.42, h * 0.42), (V((0.178, -0.134, HOLD - 0.205)), 0.010, 0.010)]
    allp = spline(trunk + line); parts.append(loft(allp, 'trunk'))
    cut = min(range(len(allp)), key=lambda i: (allp[i][0] - trunk[-1][0]).length)
    print('MEASURE fore-body %.2f  line %.2f  pole %.2f' % (length(allp[:cut + 1]), length(allp[cut:]), POLE_R * 2))
    # the near limb: out of the flank, bowing ahead and down to the stay cord
    sd = (stay[1] - stay[0]).normalized(); at = stay[0] + sd * 0.80
    n = V((-0.52, 0.55, 0.65))
    end = clasp(at, sd, n, 0.045, 0.036, V((-1, 0, 0.6)))
    near = limb(V((x0 + 0.47, y0 - 0.062, HOLD - 0.035)), V((-0.255, -0.105, -0.030)), end, V((0, 1, 0)))
    if K['pose'] == 0:      # the far limb: over the back, to the pole above the turn
        pc = V((0, 0, HOLD + 0.47)); end = clasp(pc, Z, V((-0.62, 0.78, 0)), POLE_R, POLE_R, V((-1, 0, 0)))
        far = limb(V((x0 + 0.45, y0 + 0.120, HOLD - 0.030)), V((-0.130, 0.185, 0.245)), end)
    else:                   # or under the body, to the pole below the ties
        pc = V((0, 0, HOLD - 0.72)); end = clasp(pc, Z, V((-0.85, 0.52, 0)), POLE_R, POLE_R, V((-1, 0, 0)))
        far = limb(V((x0 + 0.60, y0 + 0.060, HOLD - 0.050)), V((-0.130, 0.130, -0.225)), end)
    print('MEASURE limbs near %.2f far %.2f (root to pad, without the digits)' % (near, far))


if K['view'] == 0: body()
elif K['view'] == 1:         # the inner side of an open pad, toward us
    end = clasp(V((0, 0, 2)), Z, V((0, 1, 0)), 0.05, 0.05, V((-1, 0, 0)), True)
    limb(V((-0.50, 0.42, 1.52)), V((0.05, 0.03, -0.05)), end, V((0, 1, 0)), 0.114)
elif K['view'] == 2:
    end = clasp(V((0, 0, 2)), Z, V((-0.62, 0.78, 0)), POLE_R, POLE_R, V((-1, 0, 0)))
    limb(V((-0.60, 0.06, 1.62)), V((-0.06, 0.02, 0.10)), end, Z, 0.114)
elif K['view'] == 3: body()

bpy.ops.object.select_all(action='DESELECT')
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); b = bpy.context.object; b.name = 'ossiri'
m = b.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = 0.0045; m.use_smooth_shade = True
m = b.modifiers.new('s', 'SMOOTH'); m.factor = 0.5; m.iterations = 20
bpy.ops.object.convert(target='MESH'); b = bpy.context.object
if roots and allp:           # where a limb leaves the body: skin drawn smooth over the root
    vg = b.vertex_groups.new(name='root'); P = [r for r in roots]
    for v in b.data.vertices:
        w = max(1 - (v.co - r).length / 0.24 for r in P)
        if w > 0: vg.add([v.index], min(1, w * 2), 'REPLACE')
    m = b.modifiers.new('s2', 'SMOOTH'); m.factor = 0.5; m.iterations = 110; m.vertex_group = 'root'
    bpy.ops.object.convert(target='MESH'); b = bpy.context.object

if allp:                     # the brow: a low swell from side to side, with no edge
    me = b.data; co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    no = np.empty_like(co).ravel(); me.vertices.foreach_get('normal', no); no = no.reshape(-1, 3)
    s = co[:, 0] - x0; top = HOLD + 0.115 - 0.045; zz = co[:, 2] - (HOLD + 0.018)
    lift = 0.018 * np.exp(-((zz - 0.034) / 0.032) ** 2) * np.exp(-((s - 0.10) / 0.12) ** 2) * (s < 0.4)
    sink = -0.009 * np.exp(-((zz + 0.034) / 0.036) ** 2) * np.exp(-((s - 0.095) / 0.045) ** 2)
    me.vertices.foreach_set('co', (co + no * (lift + sink)[:, None]).ravel()); me.update()

# --- what is held ------------------------------------------------------------
def rope(p, q, r=0.010, sag=0.0): return loft(spline([(p, r, r), ((p + q) / 2 - Z * sag, r, r), (q, r, r)], 10), 'cord', up=V((0.31, 0.2, 0.9)).normalized(), seg=12, nap=False)
bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=POLE_R * 1.05, radius2=POLE_R * 0.95, depth=POLE_H, location=(0, 0, POLE_H / 2)); pole = bpy.context.object
for f in pole.data.polygons: f.use_smooth = len(f.vertices) == 4
if K['view'] == 1: bpy.data.objects.remove(pole); pole = None
cords = []; stones = []
if K['view'] in (0, 3):
    for e in (stay[1], V((1.05, 0.9 * STONE, 0.10)), V((1.75, -0.75, 0.10))):
        d = (e - V((0, 0, TIE))).normalized(); cords.append(rope(V((d.x * POLE_R, d.y * POLE_R, TIE)), e))
    cords.append(rope(V((POLE_R, 0, TIE + 0.028)), V((3.0, 0.1, TIE + 0.028)), 0.010, 0.03))
    cords.append(rope(V((-POLE_R, 0.02, TIE + 0.028)), V((-3.0, 0.1, TIE + 0.028)), 0.010, 0.03))
    for z in (0.0, 0.026, 0.052):
        bpy.ops.mesh.primitive_torus_add(location=(0, 0, TIE + z), major_radius=POLE_R + 0.008, minor_radius=0.012, major_segments=64); o = bpy.context.object; cords.append(o)
        for f in o.data.polygons: f.use_smooth = True

# --- the camera, a long way off ----------------------------------------------
az, el = math.radians(K['az']), math.radians(K['el'])
view = V((math.sin(az) * math.cos(el), math.cos(az) * math.cos(el), -math.sin(el))); right = V((math.cos(az), -math.sin(az), 0)); up = right.cross(view)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); bpy.context.collection.objects.link(cam); scn.camera = cam
cam.data.type = 'ORTHO'; W, H = int(K['w']), int(K['h']); cam.data.ortho_scale = K['frame'] * max(1, W / H)
aim = right * K['cx'] + Z * K['cz']; cam.location = aim - view * 20; cam.rotation_euler = view.to_track_quat('-Z', 'Y').to_euler(); cam.data.clip_end = 100

# --- one ray for each pixel, and the numbers it brings back ------------------
dg = bpy.context.evaluated_depsgraph_get(); dg.update()
from mathutils.bvhtree import BVHTree
sun = (right * -0.45 + up * 0.72 - view * 0.53).normalized()
things = [(1, b)] + ([(2, pole)] if pole else []) + [(3, c) for c in cords]
res = np.zeros((H, W, 11), np.float32); res[..., 1] = 1e3
pts = np.array([tuple(p) for p, _, _ in samples]); tan = np.array([tuple(t) for _, t, _ in samples]); rad = np.array([r for *_, r in samples])
px = K['frame'] / H if W >= H else K['frame'] / H
trees = []
for idn, o in things:
    vs = [o.matrix_world @ v.co for v in o.data.vertices]; trees.append((vs, BVHTree.FromPolygons(vs, [tuple(p.vertices) for p in o.data.polygons])))
for (idn, o), (vs, bv) in zip(things, trees):
    me = o.data; mw = o.matrix_world
    vn = [(mw.to_3x3() @ v.normal).normalized() for v in me.vertices]
    a = np.array([tuple(v) for v in vs]) - np.array(aim); X = a @ np.array(right) / px + W / 2; Y = H / 2 - a @ np.array(up) / px
    for j in range(max(0, int(Y.min())), min(H, int(Y.max()) + 2)):
        if j % int(K['bands']) != K['band']: continue
        for i in range(max(0, int(X.min())), min(W, int(X.max()) + 2)):
            og = cam.location + right * ((i + 0.5 - W / 2) * px) + up * ((H / 2 - j - 0.5) * px)
            loc, nrm, fi, dist = bv.ray_cast(og, view)
            if loc is None or dist >= res[j, i, 1]: continue
            p = me.polygons[fi]
            if p.use_smooth:
                n = V((0, 0, 0))
                for q in p.vertices: n += vn[q] / ((vs[q] - loc).length + 1e-5)
                n.normalize()
            else: n = nrm
            t = view; dark = n.dot(sun) > 0 and any(x.ray_cast(loc + n * 0.006, sun)[0] is not None for _, x in trees)
            if idn == 1:
                k = int(np.argmin(np.linalg.norm(pts - np.array(loc), axis=1) - rad * 0.9)); t = V(tan[k])
            elif idn == 2: t = Z
            res[j, i] = (idn, dist, n.dot(right), n.dot(up), -n.dot(view), t.dot(right), -t.dot(up), loc.x, loc.y, loc.z, float(dark))
    print('cast', o.name, flush=True)

# the eye: closed to one upright line; its place on the near side of the prow
extra = []
if allp and K['view'] == 0:
    me = b.data; bv = BVHTree.FromPolygons([v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    for sg in (-1, 1):
        for j in range(17):
            f = j / 16; loc, nrm, *_ = bv.ray_cast(V((x0 + 0.103 - 0.006 * f, y0 + sg * 0.6, HOLD + 0.018 - 0.080 * f)), V((0, -sg, 0)))
            if loc is None: continue
            d = loc - aim; hit = bv.ray_cast(loc - view * 5, view)
            extra.append((sg, f, d.dot(right) / px + W / 2, H / 2 - d.dot(up) / px, float((hit[0] - loc).length < 0.01)))
if K['bands'] > 1: np.save('%s.%d.npy' % (out, K['band']), res[int(K['band'])::int(K['bands'])])
else: np.save(out + '.npy', res)
if K['band'] == 0: np.save(out + '-eye.npy', np.array(extra, np.float32))

if K['bands'] > 1: print('WROTE', out); sys.exit()      # no grey look from one band
L = np.array([-0.45, 0.72, 0.53], np.float32); g = np.clip(res[..., 2:5] @ L, 0, 1) * 0.6 + 0.25; g[res[..., 0] == 0] = 0.95; g[res[..., 0] == 1] *= 0.6
for sg, f, x, y, vis in extra:
    if vis: g[max(0, int(y) - 1):int(y) + 2, max(0, int(x) - 1):int(x) + 2] = 0.05
im = bpy.data.images.new('g', W, H); a = np.ones((H, W, 4), np.float32); a[..., :3] = g[::-1, :, None]; im.pixels.foreach_set(a.ravel()); im.filepath_raw = out + '.png'; im.file_format = 'PNG'; im.save()
print('WROTE', out)
