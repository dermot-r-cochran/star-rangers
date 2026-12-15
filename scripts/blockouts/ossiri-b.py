"""Blender blockout of the Ossiri body, Plan B (two clasps and a line), ruled
15 December 2026; story-bible/species-design.md, The image study of Plan B.

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`, not
touched by CI. Needs Blender (5.2).

    blender -b -P scripts/blockouts/ossiri-b.py -- <out.png> [<save.blend>]

It holds what twelve frames from words alone could not: exactly two limbs,
the fore-body clear of the stem, the line passing in front of the stem and
turning once round it, and a prow with no neck, cheek or chin. Units are
metres. The script prints the lengths it has built, so they can be checked
against the design (fore-body about 0.90, line at most 1.35, each limb longer
than the fore-body).
"""
import bpy, math, sys
from mathutils import Vector as V

argv = sys.argv[sys.argv.index('--') + 1:]
out = argv[0]; save = argv[1] if len(argv) > 1 else None
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene

STEM_R = 0.08      # the held stem is 0.16 thick: see the arithmetic in species-design.md
LINE_T = 0.14      # thickness of the line where it grips (assumed; none is on record)
GAP = 0.15         # clear air between the end of the fore-body and the stem
BODY = 0.90


def mat(name, rgb, rough=0.9):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    return m


hide = mat('hide', (0.085, 0.034, 0.034)); stem = mat('stem', (0.42, 0.36, 0.36))
eye = mat('eye', (0.01, 0.008, 0.008), 0.15); cord = mat('cord', (0.75, 0.70, 0.58))


def spline(keys, n=14):
    """Catmull-Rom through (position, width radius, height radius)."""
    k = [keys[0]] + keys + [keys[-1]]; res = []
    def cr(a, b, c, d, t):
        return 0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
    for i in range(1, len(k) - 2):
        for j in range(n):
            t = j / n
            res.append(tuple(cr(k[i - 1][q], k[i][q], k[i + 1][q], k[i + 2][q], t) for q in range(3)))
    res.append(keys[-1]); return res


def loft(pts, name, m, up=V((0, 0, 1)), seg=32):
    vs, fs = [], []
    for i, (p, rw, rh) in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)][0] - pts[max(i - 1, 0)][0]).normalized()
        s = t.cross(up).normalized(); u = s.cross(t).normalized()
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


def length(pts): return sum((pts[i + 1][0] - pts[i][0]).length for i in range(len(pts) - 1))


# --- trunk and line: one continuous mass -----------------------------------
R = STEM_R + LINE_T / 2; y0 = -R; x1 = -(STEM_R + GAP); x0 = x1 - BODY
# A deep, broad trunk with a blunt taper: a streamlined one read as a seal.
prof = [(0.00, 0.010, 0.010), (0.012, 0.100, 0.050), (0.05, 0.160, 0.084), (0.16, 0.198, 0.122), (0.34, 0.215, 0.168),
        (0.52, 0.205, 0.182), (0.68, 0.165, 0.160), (0.80, 0.120, 0.124), (0.90, 0.092, 0.094)]
trunk = [(V((x0 + s, y0, 0.07 - 0.20 * (1 - s / BODY) ** 2)), w, h) for s, w, h in prof]
h = LINE_T / 2
line = [(V((x1 * 0.45, y0, 0.055)), h * 1.12, h * 1.12)]
for d in range(0, 361, 30):
    a = math.radians(-90 + d)
    line.append((V((R * math.cos(a), R * math.sin(a), 0.045 - 0.21 * d / 360)), h * (1.05 - 0.18 * d / 360), h * (1.05 - 0.18 * d / 360)))
tip = line[-1][0]
line += [(tip + V((0.09, -0.015, -0.005)), h * 0.80, h * 0.80), (tip + V((0.12, -0.027, 0.0)), h * 0.62, h * 0.62), (tip + V((0.138, -0.033, 0.003)), 0.008, 0.008)]
allp = spline(trunk + line)
parts = [loft(allp, 'trunk', hide)]
cut = min(range(len(allp)), key=lambda i: (allp[i][0] - trunk[-1][0]).length)
print('MEASURE fore-body %.2f  line %.2f  stem diameter %.2f  line thickness %.2f  clear gap %.2f' % (length(allp[:cut + 1]), length(allp[cut:]), STEM_R * 2, LINE_T, GAP))

# --- the cord --------------------------------------------------------------
cx, cy = x0 + 0.06, y0
def rope(pts, r=0.011): loft(spline([(V(p), r, r) for p in pts], 6), 'cord', cord, up=V((0.3, 1, 0)).normalized(), seg=12)
rope([(cx + 0.015, cy, -0.385), (cx, cy, -0.46), (cx, cy, -0.50), (cx, cy, -0.62), (cx + 0.01, cy, -0.80), (cx, cy, -1.05), (cx + 0.01, cy, -1.4)])
for z in (-0.535, -0.86, -0.95, -1.04, -1.13):
    for tilt in (0.5, -0.5):
        bpy.ops.mesh.primitive_torus_add(location=(cx + 0.005, cy, z), rotation=(tilt, tilt, 0), major_radius=0.017, minor_radius=0.011)
        bpy.context.object.data.materials.append(cord)

# --- limbs and clasps ------------------------------------------------------
def limb(side, wrist, bow):
    root = V((x0 + 0.47, y0 + side * 0.07, -0.05)); sh = V((x0 + 0.46, y0 + side * 0.19, -0.11))
    p = [(root, 0.085, 0.085), (sh, 0.080, 0.080), (V(bow[0]), 0.060, 0.060), (V(bow[1]), 0.052, 0.052), (V(bow[2]), 0.046, 0.046), (wrist, 0.044, 0.044)]
    q = spline(p); parts.append(loft(q, 'limb', hide, up=V((0.2, 1, 0.1)).normalized(), seg=24))
    return length(q[14:])


def clasp(wrist, c, axis=V((0, 0, 1))):
    """A broad pad with three equal digits closing on the cord at c: two from
    above and below on one side, one between them from the other."""
    d = (c - wrist); d -= axis * d.dot(axis); d.normalize(); s = axis.cross(d).normalized()
    palm = c - d * 0.066
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=palm)
    o = bpy.context.object; o.scale = (0.046, 0.082, 0.088)
    o.rotation_euler = d.to_track_quat('X', 'Z').to_euler(); o.data.materials.append(hide); parts.append(o)
    ball = [(palm, 0.056, 0.056), (wrist, 0.050, 0.050)]
    parts.append(loft(spline(ball, 8), 'wrist', hide, up=V((0.1, 1, 0.2)).normalized(), seg=24))
    for k, z in ((1, 0.054), (-1, 0.0), (1, -0.054)):
        q = [(palm + s * k * 0.040 + axis * z, 0.036, 0.036), (c + s * k * 0.064 + d * 0.004 + axis * z, 0.033, 0.033),
             (c + s * k * 0.054 + d * 0.044 + axis * z, 0.032, 0.032), (c + s * k * 0.012 + d * 0.060 + axis * z, 0.030, 0.030), (c - s * k * 0.026 + d * 0.056 + axis * z, 0.022, 0.022), (c - s * k * 0.036 + d * 0.052 + axis * z, 0.008, 0.008)]
        parts.append(loft(spline(q, 8), 'digit', hide, up=axis, seg=16))
    return (c - wrist).length


# near limb (camera side) holds below the knot; far limb holds above it
w1 = V((cx + 0.17, cy - 0.12, -0.70)); w2 = V((cx + 0.15, cy + 0.14, -0.40))
L1 = limb(-1, w1, [(x0 + 0.52, y0 - 0.30, -0.34), (x0 + 0.48, y0 - 0.32, -0.58), (x0 + 0.33, y0 - 0.22, -0.68)]) + clasp(w1, V((cx, cy, -0.68)))
L2 = limb(1, w2, [(x0 + 0.53, y0 + 0.31, -0.32), (x0 + 0.49, y0 + 0.33, -0.52), (x0 + 0.33, y0 + 0.24, -0.50)]) + clasp(w2, V((cx + 0.015, cy, -0.395)))
print('MEASURE limbs %.2f %.2f' % (L1, L2))

# the continuous brow: one shallow ledge straight across from eye to eye
bq = []
for a in range(-100, 101, 10):
    s = 0.020 + 0.11 * (1 - math.cos(math.radians(a * 0.9))); i = min(range(len(allp)), key=lambda i: abs((allp[i][0].x - x0) - s))
    q, ww, hq = allp[i]; f = math.sin(math.radians(a * 0.9))
    bq.append((V((q.x, q.y + ww * 0.93 * f, q.z + hq * 0.50)), 0.022 * max(0.25, 1 - (abs(a) / 100) ** 4), 0.018 * max(0.25, 1 - (abs(a) / 100) ** 4)))
parts.append(loft(bq, 'brow', hide, seg=12))

# --- one skin --------------------------------------------------------------
bpy.ops.object.select_all(action='DESELECT')
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); b = bpy.context.object; b.name = 'ossiri'
m = b.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = 0.006; m.use_smooth_shade = True
m = b.modifiers.new('s', 'SMOOTH'); m.factor = 0.5; m.iterations = 8

# --- eyes: at the outer edges of the prow, facing the way the body points ---
def on_prow(s):
    i = min(range(len(allp)), key=lambda i: abs((allp[i][0].x - x0) - s)); return allp[i]
p, w, hh = on_prow(0.075)
for side in (-1, 1):
    # deep-set: a socket is cut first, then the eye sits well inside it
    e = p + V((-0.026, side * w * 0.93, hh * 0.10))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.040, location=e); cut_ = bpy.context.object
    cut_.scale = (1.0, 1.0, 0.62); cut_.hide_render = True
    m = b.modifiers.new('socket', 'BOOLEAN'); m.operation = 'DIFFERENCE'; m.object = cut_
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=0.027, location=e + V((0.020, -side * 0.020, 0))); bpy.context.object.data.materials.append(eye)
m = b.modifiers.new('s2', 'SMOOTH'); m.factor = 0.5; m.iterations = 4

# --- the stand -------------------------------------------------------------
def col(x, y, r, lean=(0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=r, depth=14, location=(x, y, 0), rotation=(lean[0], lean[1], 0))
    o = bpy.context.object; o.data.materials.append(stem)
    for f in o.data.polygons: f.use_smooth = len(f.vertices) == 4
col(0, 0, STEM_R)
for x, y, r, l in ((-2.5, 1.6, .13, 0), (-1.55, 3.2, .12, .02), (-0.75, 2.4, .10, -.02), (0.75, 1.9, .12, .02), (1.5, 3.0, .14, 0), (-3.2, 4, .15, 0), (-2.1, 5, .13, .01),
                   (0.2, 4.6, .12, 0), (2.4, 4.4, .13, -.02), (-1.1, 6.2, .14, 0), (0.9, 6.5, .14, 0), (-4.2, 6.5, .15, 0), (3.5, 6.5, .15, 0)):
    col(x, y, r, (0, l))

cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); bpy.context.collection.objects.link(cam)
aim = V((-0.56, y0, -0.28)); cam.location = V((-1.55, -2.75, 0.95)); cam.data.lens = 50; scn.camera = cam
cam.rotation_euler = (aim - cam.location).to_track_quat('-Z', 'Y').to_euler()
L = bpy.data.objects.new('L', bpy.data.lights.new('L', 'AREA')); bpy.context.collection.objects.link(L)
L.location = (-2.4, -2.0, 2.6); L.data.size = 1.2; L.data.energy = 260; L.rotation_euler = (aim - L.location).to_track_quat('-Z', 'Y').to_euler()
w_ = bpy.data.worlds.new('w'); scn.world = w_; w_.use_nodes = True
bg = w_.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (0.80, 0.85, 0.9, 1); bg.inputs['Strength'].default_value = 0.6
scn.render.engine = 'CYCLES'; scn.cycles.samples = 32; scn.cycles.use_denoising = True; scn.cycles.device = 'CPU'
scn.render.resolution_x, scn.render.resolution_y = 1600, 900
scn.render.filepath = out; scn.render.image_settings.file_format = 'PNG'
if save: bpy.ops.wm.save_as_mainfile(filepath=save)
bpy.ops.render.render(write_still=True)
