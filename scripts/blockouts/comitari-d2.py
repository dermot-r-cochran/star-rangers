"""Blender blockout of the Comitari body, Plan D2 (ruled 19 December 2026);
story-bible/species-design.md, Plan D2.

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`, not
touched by CI. Needs Blender (5.2).

    blender -b -P scripts/blockouts/comitari-d2.py -- <pair|alone> <out.png> [<save.blend>]

It holds what sixteen frames from words alone could not: exactly three limbs,
two behind side by side and one ahead on the centre line, under an upright
slab with a level top and a blank leading edge; the eyes on the flanks. Units
are metres. Figures from the section: limbs about 1.3 m, the slab 0.7 m deep
at its base, stature 2.2 m; in the facing lean each body is tilted 15 degrees
about its hind feet, the bearing ridges meet about 1.9 m up, the two pairs of
feet stand about 2.5 m apart. The script prints what it built.
"""
import bpy, math, sys
from mathutils import Vector as V, Matrix

argv = sys.argv[sys.argv.index('--') + 1:]
mode, out = argv[0], argv[1]
save = argv[2] if len(argv) > 2 else None
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene

DEPTH, TOP, BASE, HALFW = 0.70, 2.20, 1.15, 0.13   # slab: x 0..DEPTH, z BASE..TOP, y +-HALFW
LEAN = math.radians(15)


def mat(name, rgb, rough=0.85):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    return m


hide = mat('hide', (0.42, 0.40, 0.38)); eye = mat('eye', (0.01, 0.01, 0.01), 0.2)
wood = mat('wood', (0.45, 0.33, 0.20)); ground = mat('ground', (0.30, 0.33, 0.27), 1.0)
weave = mat('weave', (0.55, 0.45, 0.28))


def spline(keys, n=12):
    k = [keys[0]] + keys + [keys[-1]]; res = []
    def cr(a, b, c, d, t):
        return 0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
    for i in range(1, len(k) - 2):
        for j in range(n):
            t = j / n
            res.append(tuple(cr(k[i - 1][q], k[i][q], k[i + 1][q], k[i + 2][q], t) for q in range(2)))
    res.append(keys[-1]); return res


def tube(pts, name, m, seg=24):
    """pts: list of (Vector, radius)."""
    vs, fs = [], []
    for i, (p, r) in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)][0] - pts[max(i - 1, 0)][0]).normalized()
        up = V((0, 1, 0)) if abs(t.y) < 0.9 else V((1, 0, 0))
        s = t.cross(up).normalized(); u = s.cross(t).normalized()
        for a in range(seg):
            th = 2 * math.pi * a / seg
            vs.append(p + (s * math.cos(th) + u * math.sin(th)) * max(r, 0.003))
    for i in range(len(pts) - 1):
        for a in range(seg):
            b = (a + 1) % seg
            fs.append((i * seg + a, i * seg + b, (i + 1) * seg + b, (i + 1) * seg + a))
    fs.append(tuple(reversed(range(seg)))); fs.append(tuple((len(pts) - 1) * seg + a for a in range(seg)))
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs], [], fs); me.update()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); me.materials.append(m)
    return o


def limb(points, radii):
    pts = spline([(V(p), r) for p, r in zip(points, radii)])
    return tube(pts, 'limb', hide)


def plen(points):
    return sum((V(points[i + 1]) - V(points[i])).length for i in range(len(points) - 1))


def pad(c, normal, r=0.11, digits=4, dlen=0.07, curl=0.0):
    """A broad round pad facing `normal`, with `digits` blunt digits round its rim."""
    parts = []
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=c)
    o = bpy.context.object; o.scale = (r, r, r * 0.32)
    o.rotation_euler = V(normal).to_track_quat('Z', 'Y').to_euler(); o.data.materials.append(hide); parts.append(o)
    n = V(normal).normalized(); s = n.cross(V((0.3, 0.2, 0.9)).normalized()).normalized(); u = n.cross(s)
    for k in range(digits):
        a = 2 * math.pi * (k + 0.5) / digits
        rad = s * math.cos(a) + u * math.sin(a)
        p0 = V(c) + rad * r * 0.85
        p1 = p0 + rad * dlen + n * (0.03 + curl)
        p2 = p1 + rad * dlen * 0.5 + n * (0.02 + curl * 1.5)
        parts.append(tube(spline([(p0, 0.030), (p1, 0.026), (p2, 0.018)], 6), 'digit', hide, seg=14))
    return parts


def slab():
    """Upright blade: rounded box via a remeshed cube."""
    bpy.ops.mesh.primitive_cube_add(location=(DEPTH / 2, 0, (BASE + TOP) / 2))
    o = bpy.context.object; o.scale = (DEPTH / 2, HALFW, (TOP - BASE) / 2); o.data.materials.append(hide)
    bpy.ops.object.transform_apply(scale=True)
    bv = o.modifiers.new('bv', 'BEVEL'); bv.width = 0.16; bv.segments = 8
    return o


def person(fore, tag):
    """Build one body in its own frame (facing +x, hind feet at x=0). `fore` is
    the list of points of the fore limb from its root. Returns parts."""
    parts = [slab()]
    for side in (-1, 1):
        pts = [(0.10, side * 0.08, BASE + 0.05), (0.07, side * 0.12, BASE - 0.30), (0.05, side * 0.15, 0.60), (0.03, side * 0.17, 0.25), (0.02, side * 0.18, 0.06)]
        parts.append(limb(pts, [0.085, 0.075, 0.065, 0.058, 0.055]))
        parts += pad((0.02, side * 0.18, 0.035), (0, 0, -1), r=0.10, dlen=0.05, curl=0.0)
        print('MEASURE %s hind limb %.2f' % (tag, plen([p for p in pts])))
    parts.append(limb(fore, [0.090, 0.078, 0.068, 0.060, 0.055][:len(fore)]))
    print('MEASURE %s fore limb %.2f' % (tag, plen(fore)))
    return parts


def finish(parts, name, world_matrix):
    bpy.ops.object.select_all(action='DESELECT')
    for o in parts: o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    for o in parts:
        for m in o.modifiers:
            bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier=m.name)
    bpy.ops.object.select_all(action='DESELECT')
    for o in parts: o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); b = bpy.context.object; b.name = name
    m = b.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = 0.012; m.use_smooth_shade = True
    m = b.modifiers.new('s', 'SMOOTH'); m.factor = 0.5; m.iterations = 6
    # grain and creases: a fine noise displacement, so the surface is not a clean render
    tex = bpy.data.textures.new(name + 'grain', 'CLOUDS'); tex.noise_scale = 0.05; tex.noise_depth = 3
    m = b.modifiers.new('d', 'DISPLACE'); m.texture = tex; m.strength = 0.008
    tex2 = bpy.data.textures.new(name + 'fold', 'STUCCI'); tex2.noise_scale = 0.18
    m = b.modifiers.new('d2', 'DISPLACE'); m.texture = tex2; m.strength = 0.012
    b.matrix_world = world_matrix
    # eyes: one on each flank, a hand's breadth behind the leading edge, a third of the way down
    for side in (-1, 1):
        loc = world_matrix @ V((DEPTH - 0.11, side * (HALFW + 0.005), TOP - (TOP - BASE) / 3))
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=0.026, location=loc)
        e = bpy.context.object; e.scale = (1.0, 0.45, 0.55); e.data.materials.append(eye)
        e.rotation_euler = world_matrix.to_euler()
    return b


def tilt_about_feet(angle, x_feet, facing):
    """facing +1: body faces +x and leans toward +x; facing -1: mirrored, leans toward -x."""
    M = Matrix.Translation((x_feet, 0, 0)) @ Matrix.Rotation(angle * facing, 4, "Y")
    if facing < 0:
        M = M @ Matrix.Scale(-1, 4, (1, 0, 0))
    return M


# ground
bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0)); bpy.context.object.data.materials.append(ground)

if mode == 'pair':
    # the fore limb lifted and reaching forward-down into the arch, holding a basket handle
    # in body frame (before the 15-degree tilt): root at front base of the slab
    MA = tilt_about_feet(LEAN, 0.0, +1); inv = MA.inverted()
    # the fore limb in world terms: from the foot of the leading edge, down and back
    # to an elbow, then forward and up to hold the work under the arch (folded, since
    # the root stands only about 0.27 m from the arch's centre line)
    root_w = MA @ V((0.66, 0.0, BASE + 0.02))
    fore_w = [root_w, root_w + V((-0.05, 0, -0.30)), root_w + V((0.02, 0, -0.55)), root_w + V((0.17, 0, -0.42)), root_w + V((0.13, 0, -0.27))]
    fore = [tuple(inv @ p) for p in fore_w]
    A = person(fore, 'left')
    hA = MA @ V((fore[-1])); a = finish(A + pad(fore[-1], tuple(inv.to_3x3() @ V((1, 0, 0.3))), r=0.08, dlen=0.045, curl=0.08), 'left', MA)
    B = person(fore, 'right'); feetB = 2 * (MA @ V((DEPTH, 0, TOP))).x
    MB = tilt_about_feet(LEAN, feetB, -1)
    b = finish(B + pad(fore[-1], tuple(inv.to_3x3() @ V((1, 0, 0.3))), r=0.08, dlen=0.045, curl=0.08), 'right', MB)
    ridge = MA @ V((DEPTH, 0, TOP))
    print('MEASURE bearing ridge height %.2f  feet apart %.2f  hands at %.2f' % (ridge.z, feetB, hA.z))
    # a woven basket slung between the two hands
    mid = V((feetB / 2, 0, hA.z - 0.28))
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.22, depth=0.24, location=mid)
    bk = bpy.context.object; bk.data.materials.append(weave)
    tube(spline([(hA + V((0, 0, -0.02)), 0.012), (mid + V((-0.15, 0, 0.30)), 0.012), (mid + V((0, 0, 0.20)), 0.012), (mid + V((0.15, 0, 0.30)), 0.012), (MB @ V(fore[-1]) + V((0, 0, -0.02)), 0.012)], 8), 'cord', weave, seg=10)
    # a carved post for scale
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.06, depth=1.0, location=(feetB + 0.9, 0.9, 0.5)); bpy.context.object.data.materials.append(wood)
    aim = V((feetB / 2, 0, 1.15)); cam_loc = V((feetB / 2 + 1.4, -6.4, 1.45))
else:
    # alone, on three: fore limb planted ahead on the centre line, the pad flat
    fore = [(0.66, 0.0, BASE + 0.02), (0.92, 0.0, BASE - 0.25), (1.12, 0.0, 0.70), (1.24, 0.0, 0.30), (1.28, 0.0, 0.06)]
    A = person(fore, 'alone'); MA = Matrix.Identity(4)
    finish(A + pad((1.28, 0.0, 0.035), (0, 0, -1), r=0.11, dlen=0.08, curl=0.0), 'alone', MA)
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.06, depth=1.0, location=(-0.9, 1.3, 0.5)); bpy.context.object.data.materials.append(wood)
    aim = V((0.62, 0, 1.05)); cam_loc = V((5.4, -4.6, 2.6))

cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); bpy.context.collection.objects.link(cam)
cam.location = cam_loc; cam.data.lens = 50; scn.camera = cam
cam.rotation_euler = (aim - cam.location).to_track_quat('-Z', 'Y').to_euler()
sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); bpy.context.collection.objects.link(sun)
sun.data.energy = 3.0; sun.rotation_euler = (math.radians(62), 0, math.radians(-35))
w_ = bpy.data.worlds.new('w'); scn.world = w_; w_.use_nodes = True
bg = w_.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (0.78, 0.82, 0.88, 1); bg.inputs['Strength'].default_value = 0.7
scn.render.engine = 'CYCLES'; scn.cycles.samples = 32; scn.cycles.use_denoising = True; scn.cycles.device = 'CPU'
scn.render.resolution_x, scn.render.resolution_y = 1600, 900
scn.render.filepath = out; scn.render.image_settings.file_format = 'PNG'
if save: bpy.ops.wm.save_as_mainfile(filepath=save)
bpy.ops.render.render(write_still=True)
