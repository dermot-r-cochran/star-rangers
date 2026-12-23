"""Blender blockouts for Season 23, The Humans File (images.md, section 148).

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`, not
touched by CI. Needs Blender (5.2 used, 23 December 2026).

    blender -b -P scripts/blockouts/s23-humans-file.py -- <scene> <out.png> [samples]

Scenes: merovai, c01, c02, c03, c04. Everything is in metres. The Cerebraun
body is the metaball method of `hevoran.py`, at a scale that sits in a room
with people (about 1.5 m across, limbs apart), and a limb is always a smooth
curve with no elbow. The people are plain mannequins: they hold a place, a
size, a direction and a count, and nothing else.
"""
import bpy, math, sys, random
from mathutils import Vector
from mathutils.bvhtree import BVHTree

args = sys.argv[sys.argv.index('--') + 1:]
SCENE, OUT = args[0], args[1]
SAMPLES = int(args[2]) if len(args) > 2 else 64
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
random.seed(23)


def mat(name, rgb, rough=0.85, grain=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    if grain:
        n, l = nt.nodes, nt.links; fine, coarse, strength = grain
        tc = n.new('ShaderNodeTexCoord'); nz = n.new('ShaderNodeTexNoise')
        nz.inputs['Scale'].default_value = fine; nz.inputs['Detail'].default_value = 8
        vo = n.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = coarse
        l.new(tc.outputs['Object'], nz.inputs['Vector']); l.new(tc.outputs['Object'], vo.inputs['Vector'])
        mx = n.new('ShaderNodeMath'); mx.operation = 'MULTIPLY_ADD'
        l.new(vo.outputs['Distance'], mx.inputs[0]); mx.inputs[1].default_value = 0.6; l.new(nz.outputs['Fac'], mx.inputs[2])
        bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = strength; bp.inputs['Distance'].default_value = 0.012
        l.new(mx.outputs['Value'], bp.inputs['Height']); l.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


def emit(name, rgb, s):
    m = mat(name, rgb); b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Emission Color'].default_value = (*rgb, 1); b.inputs['Emission Strength'].default_value = s
    return m


SKIN = mat('hide', (0.195, 0.245, 0.215), 0.95, (170.0, 10.0, 0.7))   # dull verdigris, matte
EYE = mat('eye', (0.015, 0.015, 0.015), 0.45)
SAND = mat('sand', (0.50, 0.43, 0.32), 0.9)
TAUPE = mat('taupe', (0.20, 0.155, 0.135), 0.85)
PALE = mat('pale', (0.55, 0.53, 0.49), 0.85)
ASH = mat('ash', (0.58, 0.47, 0.34), 0.7)
SLATE = mat('slate', (0.03, 0.033, 0.04), 0.8)
MARK = mat('mark', (0.6, 0.6, 0.55), 0.8)
DARK = mat('dark', (0.0, 0.0, 0.0), 1.0)
CERAMIC = mat('ceramic', (0.05, 0.048, 0.045), 0.7)
FACE = mat('face', (0.45, 0.27, 0.19), 0.6)
FACE2 = mat('face2', (0.16, 0.085, 0.055), 0.6)
HAIR = mat('hair', (0.015, 0.012, 0.012), 0.6)
HAIR2 = mat('hair2', (0.30, 0.28, 0.26), 0.7)
OLIVE = mat('olive', (0.075, 0.08, 0.04), 0.9)
GRAPH = mat('graphite', (0.07, 0.075, 0.085), 0.9)
BLUE = mat('blue', (0.06, 0.09, 0.14), 0.9)
RUST = mat('rust', (0.30, 0.10, 0.05), 0.9)
CREAM = mat('cream', (0.55, 0.48, 0.36), 0.9)
TEAL = mat('teal', (0.04, 0.15, 0.15), 0.9)
FOOD = mat('food', (0.24, 0.09, 0.04), 0.6)
GREEN = mat('green', (0.07, 0.18, 0.04), 0.8)
CRESCENT = emit('crescent', (0.5, 0.8, 0.6), 1.2)


def smooth(c, n=8):
    c = [c[0]*2 - c[1]] + c + [c[-1]*2 - c[-2]]; o = []
    for i in range(1, len(c)-2):
        a, b, d, e = c[i-1], c[i], c[i+1], c[i+2]
        for k in range(n):
            t = k/n
            o.append(0.5*((2*b) + (d-a)*t + (2*a - 5*b + 4*d - e)*t*t + (3*b - a - 3*d + e)*t**3))
    return o + [c[-2]]


def cerebraun(name, blobs, lower, upper, eye_sides=None, res=0.02):
    """blobs: (centre, radius, (sx, sy, sz)); lower, upper: (points, r0, r1)"""
    mb = bpy.data.metaballs.new(name); mb.resolution = res*1.6; mb.render_resolution = res; mb.threshold = 0.6
    body = bpy.data.objects.new(name, mb); scn.collection.objects.link(body); body.data.materials.append(SKIN)
    def ball(p, r, sq=None):
        e = mb.elements.new(); e.co = Vector(p); e.radius = r
        if sq:
            e.type = 'ELLIPSOID'; e.size_x, e.size_y, e.size_z = sq
    for p, r, sq in blobs: ball(p, r*1.42, (sq[0]*1.12, sq[1]*1.12, sq[2]))
    paths = []
    for pts, r0, r1 in lower + upper:
        q = smooth([Vector(p) for p in pts]); total = sum((q[i+1]-q[i]).length for i in range(len(q)-1)); d = 0
        ph = random.uniform(0, 6.28)
        for i in range(len(q)-1):
            a, b = q[i], q[i+1]; seg = (b-a).length; n = max(1, int(seg/0.045))
            for k in range(n):
                s = (d + seg*k/n)/total
                ball(a.lerp(b, k/n) + Vector((0, 0, 0.018*math.sin(ph + s*9))), 1.35*(r0 + (r1-r0)*s)*(1 + 0.08*math.sin(ph*2 + s*13)))
            d += seg
        ball(q[-1], 1.35*r1*1.02); paths.append((q, total))
    bpy.context.view_layer.objects.active = body; body.select_set(True)
    bpy.ops.object.convert(target='MESH'); body = bpy.context.object
    for p in body.data.polygons: p.use_smooth = True
    for nm, sc, st, kind in (('lumps', 0.45, 0.05, 'CLOUDS'), ('folds', 0.18, 0.018, 'WOOD')):
        t = bpy.data.textures.new(nm, kind); t.noise_scale = sc
        if kind == 'WOOD': t.wood_type = 'BANDNOISE'; t.turbulence = 5.0
        dm = body.modifiers.new(nm, 'DISPLACE'); dm.texture = t; dm.strength = st; dm.mid_level = 0.5; dm.texture_coords = 'GLOBAL'
    dg = bpy.context.evaluated_depsgraph_get(); me = body.evaluated_get(dg).to_mesh()
    tree = BVHTree.FromPolygons([v.co.copy() for v in me.vertices], [tuple(f.vertices) for f in me.polygons])
    for j, (q, total) in enumerate(paths):
        isl = j < len(lower); n = 1 if isl else 5
        side0 = Vector((eye_sides or {}).get(j - len(lower), (0, 0, 1)))
        for k in range(n):
            want = (0.35 + 0.6*(k + random.uniform(0.2, 0.8))/n)*total; d = 0
            for i in range(len(q)-1):
                seg = (q[i+1]-q[i]).length
                if d + seg >= want: break
                d += seg
            p = q[i].lerp(q[i+1], (want-d)/seg); ax = (q[i+1]-q[i]).normalized()
            side = side0 + Vector((random.uniform(-.4, .4), random.uniform(-.4, .4), random.uniform(0, .4)))
            nout = (side - ax*side.dot(ax)).normalized()
            hit, nrm, _, _ = tree.ray_cast(p + nout*0.4, -nout)
            if hit is None: continue
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.013, location=hit - nrm*0.006)
            bpy.context.object.data.materials.append(EYE)
    return body


def human(name, x, y, yaw, shell, skin=FACE, hair=HAIR, sit=0.45, h=1.0, lean=0.05, look=None, hands=None, floor=0.0, step=0.0, hairlen=0.0):
    """yaw in degrees, 0 faces +x. sit: seat height, or None to walk. hands: two world points."""
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    W = lambda f, l, z: Vector((x + f*c - l*s, y + f*s + l*c, floor + z*h))
    parts = {}
    def cap(key, m, a, b, r0, r1):
        if key not in parts:
            mb = bpy.data.metaballs.new(name + key); mb.resolution = 0.025; mb.render_resolution = 0.014; mb.threshold = 0.6
            ob = bpy.data.objects.new(name + key, mb); scn.collection.objects.link(ob); mb.materials.append(m); parts[key] = mb
        n = max(1, int((b-a).length/0.03))
        for k in range(n+1):
            e = parts[key].elements.new(); e.co = a.lerp(b, k/n); e.radius = 1.4*(r0 + (r1-r0)*k/n)*h
    hip = (sit + 0.10)/h if sit is not None else 0.95
    sh = hip + 0.46
    for l in (-0.09, 0.09):
        cap('t', shell, W(0, l, hip), W(lean, l*1.25, sh - 0.05), 0.12, 0.115)
    cap('t', shell, W(lean, -0.17, sh), W(lean, 0.17, sh), 0.07, 0.07)
    cap('t', shell, W(lean, 0, sh), W(lean + 0.01, 0, sh + 0.08), 0.055, 0.05)
    for l, st in ((-0.10, step), (0.10, -step)):
        if sit is not None:
            cap('t', shell, W(0, l, hip), W(0.42, l*1.2, hip - 0.02), 0.085, 0.065)
            cap('t', shell, W(0.42, l*1.2, hip - 0.02), W(0.38, l*1.2, 0.08), 0.06, 0.045)
        else:
            cap('t', shell, W(0, l, hip), W(0.10 + st*0.45, l, 0.50), 0.085, 0.06)
            cap('t', shell, W(0.10 + st*0.45, l, 0.50), W(st*0.9 - 0.02, l, 0.08 + (0.10 if st < 0 else 0)), 0.055, 0.045)
            cap('t', shell, W(st*0.9 - 0.02, l, 0.05 + (0.10 if st < 0 else 0)), W(st*0.9 + 0.14, l, 0.04), 0.04, 0.035)
    for i, l in enumerate((-0.2, 0.2)):
        a = W(lean, l, sh - 0.01)
        if hands and hands[i] is not None:
            g = Vector(hands[i]); mid = a.lerp(g, 0.5) + Vector((0, 0, -0.10)) + (W(0, l, 0) - W(0, 0, 0))*0.3
            if g.z > a.z: mid = a.lerp(g, 0.4) + (W(0.16, l*0.5, 0) - W(0, 0, 0)) - Vector((0, 0, 0.26))
        else:
            sw = (-step if l < 0 else step)*0.6
            mid = W(lean + sw*0.4, l*1.15, sh - 0.28); g = W(lean + sw + 0.05, l*1.1, sh - 0.52)
        cap('t', shell, a, mid, 0.05, 0.042); cap('t', shell, mid, mid.lerp(g, 0.8), 0.042, 0.034)
        cap('f', skin, mid.lerp(g, 0.85), g, 0.036, 0.034)
    hc = W(lean + 0.05, 0, sh + 0.25)
    ly = math.radians(look if look is not None else yaw); f = Vector((math.cos(ly), math.sin(ly), 0))
    cap('f', skin, hc + Vector((0, 0, 0.03)), hc + f*0.025 - Vector((0, 0, 0.06)), 0.095, 0.075)
    cap('f', skin, hc + f*0.085, hc + f*0.10 - Vector((0, 0, 0.015)), 0.02, 0.022)
    cap('f', skin, hc - Vector((0, 0, 0.07)), hc - Vector((0, 0, 0.17)), 0.055, 0.055)
    cap('h', hair, hc - f*0.035 + Vector((0, 0, 0.055)), hc - f*0.045 - Vector((0, 0, 0.02)), 0.10, 0.09)
    if hairlen: cap('h', hair, hc - f*0.08 - Vector((0, 0, 0.05)), hc - f*0.10 - Vector((0, 0, 0.05 + hairlen)), 0.05, 0.03)


def box(loc, dims, m, bevel=0.02, rz=0.0, rx=0.0):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object
    o.scale = tuple(d/2 for d in dims); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.rotation_euler = (math.radians(rx), 0, math.radians(rz)); o.data.materials.append(m)
    if bevel:
        bv = o.modifiers.new('b', 'BEVEL'); bv.width = bevel; bv.segments = 6
        for p in o.data.polygons: p.use_smooth = True
    return o


def sweep(profile, path, m, closed=False):
    """profile: (lateral, z) points; path: (x, y, z, heading) stations"""
    vs, fs, n = [], [], len(profile)
    for px, py, pz, hd in path:
        lx, ly = -math.sin(hd), math.cos(hd)
        vs += [(px + a*lx, py + a*ly, pz + b) for a, b in profile]
    for i in range(len(path)-1):
        for k in range(n if closed else n-1):
            a, b = i*n + k, i*n + (k+1) % n
            fs.append((a, b, b+n, a+n))
    if closed: fs += [tuple(range(n)), tuple(range(len(vs)-n, len(vs)))]
    me = bpy.data.meshes.new('sweep'); me.from_pydata(vs, [], fs); me.update()
    o = bpy.data.objects.new('sweep', me); scn.collection.objects.link(o); me.materials.append(m)
    for p in me.polygons: p.use_smooth = True
    md = o.modifiers.new('e', 'EDGE_SPLIT'); md.split_angle = math.radians(40)
    return o


def rrect(w, h, r, z0=0.0, n=6):
    """rounded rectangle, points (lateral, z)"""
    o = []
    for cx, cz, a0 in ((w/2-r, z0+r, -90), (w/2-r, z0+h-r, 0), (-w/2+r, z0+h-r, 90), (-w/2+r, z0+r, 180)):
        o += [(cx + r*math.cos(math.radians(a0 + 90*k/n)), cz + r*math.sin(math.radians(a0 + 90*k/n))) for k in range(n+1)]
    return o


def slab_marks(cx, cy, z, w, d, rz, rows, m=MARK):
    """rows of short strokes on a dark sheet: a texture, never a count"""
    c, s = math.cos(math.radians(rz)), math.sin(math.radians(rz))
    for r in range(rows):
        n = int(w/0.012)
        for k in range(n):
            if (k + 1) % 6 == 0 or (r == rows-1 and k > n*0.4): continue
            u, v = -w/2 + 0.012*(k+0.5), d/2 - d*(r+0.5)/rows
            box((cx + u*c - v*s, cy + u*s + v*c, z), (0.003, d/rows*0.55, 0.001), m, 0, rz)


def light(loc, target, size, energy, col=(1, 0.96, 0.9)):
    bpy.ops.object.light_add(type='AREA', location=loc); L = bpy.context.object
    L.data.shape = 'RECTANGLE'; L.data.size, L.data.size_y = size; L.data.energy = energy; L.data.color = col
    L.rotation_euler = (Vector(target) - L.location).to_track_quat('-Z', 'Y').to_euler(); L.visible_camera = False


def camera(loc, target, lens):
    bpy.ops.object.camera_add(location=loc); cam = bpy.context.object; scn.camera = cam
    cam.rotation_euler = (Vector(target) - cam.location).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens


def ambient(v):
    w = bpy.data.worlds.new('w'); scn.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Strength'].default_value = v


def port(cx, y, cz, r, crescent=True):
    """a deep round port in a wall that faces -y"""
    bpy.ops.mesh.primitive_torus_add(location=(cx, y - 0.02, cz), rotation=(math.radians(90), 0, 0), major_radius=r*1.18, minor_radius=r*0.2, major_segments=64)
    bpy.context.object.data.materials.append(TAUPE)
    bpy.ops.mesh.primitive_cylinder_add(radius=r*1.05, depth=0.02, location=(cx, y - 0.03, cz), rotation=(math.radians(90), 0, 0), vertices=64)
    bpy.context.object.data.materials.append(DARK)
    if crescent:
        R = r*0.5; vs = []; N = 40
        for k in range(N+1):
            a = math.radians(-90 + 180*k/N); vs.append((cx + 0.15*r + R*math.cos(a), y - 0.045, cz + R*math.sin(a)))
        for k in range(N+1):
            a = math.radians(90 - 180*k/N); vs.append((cx + 0.15*r + R*0.72*math.cos(a), y - 0.045, cz + R*math.sin(a)))
        me = bpy.data.meshes.new('c'); me.from_pydata(vs, [], [(k, k+1, 2*N-k, 2*N+1-k) for k in range(N)]); me.update()
        o = bpy.data.objects.new('c', me); scn.collection.objects.link(o); me.materials.append(CRESCENT)


def heap(bx, by, up, s=1.0, lift=0.0, eyes=None):
    """Merovai as in the portrait, elsewhere: the same heaped mass and lower limbs, limbs in the body's own frame"""
    P = lambda x, y, z: (bx + x*s, by + y*s, z*s + lift)
    bz = 0.42
    blobs = [((0, 0, bz), 1.0, (0.70, 0.80, 0.42)), ((0.22, -0.12, bz+0.16), 0.8, (0.56, 0.58, 0.38)), ((-0.12, 0.28, bz+0.16), 0.8, (0.55, 0.55, 0.36)),
             ((-0.02, -0.36, bz+0.02), 0.78, (0.58, 0.5, 0.34)), ((0.35, 0.25, bz+0.02), 0.7, (0.5, 0.55, 0.32))]
    low = []
    for ang, g in ((200, 1.0), (265, 1.05), (330, 0.95), (100, 1.0)):
        a = math.radians(ang); dx, dy = math.cos(a), math.sin(a); f = lift/s
        low.append(([P(0.3*dx, 0.3*dy, bz-0.05), P(0.62*dx, 0.62*dy, 0.24), P(0.78*dx-0.1*dy, 0.78*dy+0.1*dx, 0.19-f*0.6), P(0.72*dx-0.3*dy, 0.72*dy+0.3*dx, 0.16-f)], 0.18*g*s, 0.12*g*s))
    cerebraun('m', [(P(*c), r*s, tuple(q*s for q in e)) for c, r, e in blobs], low, [([q[1] if q[0] == 'w' else P(*q) for q in pts], a*s, b*s) for pts, a, b in up], eyes)


def merovai():
    # the liaison office: body at the right on a low platform, desk to the left, a lit doorway beyond
    bx, by, bz = 0.75, 0.1, 0.42
    # heaped, with no waist: a slim body with limbs at both ends read as a person sprawled over the desk
    blobs = [((bx, by, bz), 1.0, (0.70, 0.80, 0.42)), ((bx+0.22, by-0.12, bz+0.16), 0.8, (0.56, 0.58, 0.38)),
             ((bx-0.12, by+0.28, bz+0.16), 0.8, (0.55, 0.55, 0.36)), ((bx-0.02, by-0.36, bz+0.02), 0.78, (0.58, 0.5, 0.34)), ((bx+0.35, by+0.25, bz+0.02), 0.7, (0.5, 0.55, 0.32))]
    low = []
    for ang, g in ((200, 1.0), (265, 1.05), (330, 0.95), (100, 1.0)):
        a = math.radians(ang); dx, dy = math.cos(a), math.sin(a)
        low.append(([(bx+0.3*dx, by+0.3*dy, bz-0.05), (bx+0.62*dx, by+0.62*dy, 0.24), (bx+0.78*dx-0.1*dy, by+0.78*dy+0.1*dx, 0.19), (bx+0.72*dx-0.3*dy, by+0.72*dy+0.3*dx, 0.18)], 0.18*g, 0.12*g))
    TZ = 0.46
    # the upper limbs root high and close together and cross the body before they leave it: roots at the
    # corners read as shoulders and hips
    up = [([(bx+0.12, by-0.05, bz+0.30), (bx+0.20, by-0.42, 0.90), (bx-0.10, by-0.80, 0.74), (bx-0.62, by-0.92, 0.62), (bx-1.12, by-0.80, TZ+0.10), (bx-1.40, by-0.48, TZ+0.08), (bx-1.38, by-0.16, TZ+0.07)], 0.165, 0.068),
          ([(bx-0.05, by+0.15, bz+0.32), (bx-0.18, by-0.12, 0.98), (bx-0.55, by-0.10, 0.90), (bx-1.0, by+0.22, 0.72), (bx-1.45, by+0.42, TZ+0.10), (bx-1.82, by+0.32, TZ+0.075), (bx-1.95, by+0.1, TZ+0.07)], 0.155, 0.066),
          ([(bx+0.05, by+0.3, bz+0.28), (bx-0.10, by+0.75, 0.86), (bx-0.5, by+1.1, 0.66), (bx-1.05, by+1.25, TZ+0.10), (bx-1.6, by+1.2, TZ+0.10), (bx-1.95, by+1.3, TZ+0.17)], 0.155, 0.075),
          ([(bx+0.25, by+0.1, bz+0.28), (bx+0.66, by+0.0, 0.80), (bx+0.78, by-0.42, 0.56), (bx+0.46, by-0.80, 0.42), (bx+0.0, by-0.86, 0.33), (bx-0.34, by-0.72, 0.26)], 0.165, 0.09)]
    cerebraun('m', blobs, low, up, {0: (0.3, 0.6, 0.6), 1: (0.2, -0.6, 0.7), 2: (-0.5, 0.2, 0.7), 3: (0, -0.5, 0.8)})
    box((bx+0.05, by, 0.05), (1.9, 2.3, 0.1), TAUPE, 0.045)
    box((-0.95, 0.35, TZ-0.05), (1.5, 2.7, 0.10), PALE, 0.045); box((-0.95, 0.35, 0.2), (0.8, 1.8, 0.4), PALE, 0.05)
    # the first part of the reading, then two sheets with nothing on them
    box((-0.63, 0.02, TZ+0.004), (0.40, 0.28, 0.008), SLATE, 0.003, 90)
    slab_marks(-0.63, 0.02, TZ+0.009, 0.24, 0.34, 0, 11)
    box((-1.12, 0.02, TZ+0.004), (0.40, 0.28, 0.008), SLATE, 0.003, 90)
    box((-1.46, 0.02, TZ+0.004), (0.40, 0.28, 0.008), SLATE, 0.003, 90)
    bpy.ops.mesh.primitive_plane_add(size=12); bpy.context.object.data.materials.append(TAUPE)
    WY, H = 2.9, 2.7; dx0, dx1, dh = -2.5, -1.45, 2.05
    for x0, x1, z0, z1 in ((-6, dx0, 0, H), (dx1, 6, 0, H), (dx0, dx1, dh, H)):
        box(((x0+x1)/2, WY+0.15, (z0+z1)/2), (x1-x0, 0.3, z1-z0), TAUPE, 0)
    box((0, 0.5, H+0.05), (12, 6, 0.1), TAUPE, 0)
    box((3.1, 0.5, 1.4), (0.2, 6, 2.8), TAUPE, 0)
    box((-2, 4.6, 1.4), (4, 0.1, 3), PALE, 0)
    light((-2.0, 3.9, 2.3), (-2.0, 3.6, 0), (0.9, 0.9), 45, (1, 0.98, 0.95))
    light((-1.98, 3.1, 1.3), (0.2, 0.2, 0.4), (0.9, 1.7), 60, (1, 0.98, 0.95))
    light((-1.2, -2.6, 2.4), (0.5, 0, 0.4), (0.7, 0.6), 75); ambient(0.24)
    camera((-0.85, -3.55, 1.66), (-0.02, 0.35, 0.52), 33)


def c01():
    # a corridor whose floor rises with the ring; Merovai in the near right, limbs drawn in; two people coming on
    R = 42.0; path = [(0, y, R - math.sqrt(R*R - y*y), math.pi/2) for y in [(-3 + 0.5*k) for k in range(48)]]
    sweep(rrect(2.6, 2.45, 0.55), path, PALE, True).data.flip_normals()
    for y in (4.2, 8.4, 12.6):
        z = R - math.sqrt(R*R - y*y)
        sweep(rrect(2.58, 2.43, 0.54, 0.01, 16), [(0, y, z, math.pi/2), (0, y+0.10, z, math.pi/2)], TAUPE, True).data.flip_normals() if False else None
    # the whole heap in the near right, every upper limb drawn in over it, one tip still lifted down the corridor
    heap(0.30, 1.75, [
        ([(0.10, -0.05, 0.72), (0.10, -0.45, 0.92), (-0.30, -0.74, 0.70), (-0.66, -0.56, 0.48), (-0.80, -0.16, 0.36), (-0.70, 0.2, 0.30)], 0.165, 0.09),
        ([(-0.05, 0.15, 0.74), (-0.42, -0.02, 0.98), (-0.66, 0.24, 0.86), (-0.62, 0.62, 0.84), (-0.42, 0.95, 0.98)], 0.155, 0.075),
        ([(0.05, 0.3, 0.70), (0.30, 0.10, 1.00), (0.12, -0.20, 1.02), (-0.16, -0.24, 0.98)], 0.15, 0.085),
        ([(0.25, 0.1, 0.70), (0.66, 0.0, 0.80), (0.78, -0.42, 0.56), (0.46, -0.80, 0.42), (0.0, -0.86, 0.33), (-0.34, -0.72, 0.26)], 0.165, 0.09)],
        s=0.88, lift=0.05, eyes={0: (-0.6, -0.4, 0.6), 1: (-0.4, 0.5, 0.7), 2: (0, 0.2, 0.9), 3: (0, -0.5, 0.8)})
    for nm, x, y, shell, skin, hair, st, h in (('pa', -0.80, 6.6, OLIVE, FACE2, HAIR, 0.34, 1.06), ('pb', -0.08, 8.3, GRAPH, FACE, HAIR2, -0.12, 0.90)):
        human(nm, x, y, -90, shell, skin, hair, sit=None, h=h, lean=0.10, step=st, floor=R - math.sqrt(R*R - y*y))
    for y in (1.5, 6, 10.5, 15): light((0, y, 2.25 + y*y/84), (0, y, 0), (1.2, 2.2), 26, (0.95, 0.98, 1))
    ambient(0.12); box((-1.30, 4.6, 1.25), (0.05, 1.5, 1.0), TAUPE, 0.02)      # one flush panel, on one side only
    camera((-0.80, -1.9, 1.60), (0.0, 6, 0.70), 30)


def c02():
    # the review chamber, looking to its door end: table, Tamura turning the slate, one limb to it, one eyeing the door
    prof = [(2.3*math.cos(math.radians(a)) if a not in (0, 180) else (2.3 if a == 0 else -2.3), 3.6*math.sin(math.radians(a))) for a in range(0, 181, 6)]
    path = [(0, y, 0, math.pi/2) for y in (-3, 0, 2, 4)]
    sweep(prof, path, SAND)
    bpy.ops.mesh.primitive_plane_add(size=14); bpy.context.object.data.materials.append(SAND)
    for x0, x1, z0, z1 in ((-3, 0.30, 0, 4), (1.30, 3, 0, 4), (0.30, 1.30, 2.05, 4)):
        box(((x0+x1)/2, 4.1, (z0+z1)/2), (x1-x0, 0.25, z1-z0), SAND, 0)
    box((0.8, 5.4, 1.5), (3, 0.1, 3), TAUPE, 0)
    TZ = 0.74
    box((0, 0.45, TZ-0.03), (3.0, 1.15, 0.06), ASH, 0.028); box((-0.8, 0.45, 0.35), (0.3, 0.8, 0.7), ASH, 0.05); box((0.9, 0.45, 0.35), (0.3, 0.8, 0.7), ASH, 0.05)
    sx, sy = -0.12, 0.33
    human('t', -0.50, 1.32, -80, OLIVE, FACE, HAIR, sit=0.46, h=0.97, lean=0.12, look=-68, hands=((sx-0.20, sy+0.06, TZ+0.03), (sx+0.16, sy+0.13, TZ+0.03)), hairlen=0.12)
    box((-0.5, 1.42, 0.23), (0.48, 0.48, 0.46), PALE, 0.09)
    box((sx, sy, TZ+0.006), (0.36, 0.26, 0.01), SLATE, 0.003, 14); slab_marks(sx, sy, TZ+0.0115, 0.31, 0.215, 14, 9)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.085, depth=0.10, location=(-0.95, 0.40, TZ+0.05), vertices=48)
    o = bpy.context.object; o.data.materials.append(CERAMIC); bv = o.modifiers.new('b', 'BEVEL'); bv.width = 0.025; bv.segments = 6
    heap(1.16, -0.55, [
        ([(0.05, -0.05, 0.72), (-0.10, -0.45, 0.92), (-0.55, -0.50, 0.80), ('w', (0.30, -0.45, 0.96)), ('w', (0.12, -0.02, 0.86)), ('w', (0.10, 0.26, TZ+0.075))], 0.165, 0.066),
        ([(-0.05, 0.2, 0.74), (0.12, 0.62, 0.98), ('w', (1.52, 0.75, 0.98)), ('w', (1.50, 1.50, 0.96)), ('w', (1.22, 2.10, 1.02)), ('w', (0.98, 2.45, 1.22))], 0.155, 0.075),
        ([(0.25, 0.1, 0.70), (0.66, 0.0, 0.80), (0.78, -0.42, 0.56), (0.46, -0.80, 0.42), (0.0, -0.86, 0.33), (-0.34, -0.72, 0.26)], 0.165, 0.09),
        ([(-0.15, 0.1, 0.70), (-0.55, 0.12, 0.84), (-0.80, -0.14, 0.52), (-0.72, -0.44, 0.20), (-0.45, -0.62, 0.02)], 0.155, 0.09)],
        s=0.86, lift=0.12, eyes={0: (-0.5, 0.5, 0.6), 1: (-0.4, 0.4, 0.7), 2: (0, -0.5, 0.8), 3: (-0.6, -0.3, 0.6)})
    light((-0.5, 0.6, 3.1), (0, 0.6, 0), (2.4, 2.4), 95, (1, 0.99, 0.96)); light((-1.9, -1.5, 2.2), (0.4, 0.4, 0.8), (0.8, 0.8), 35)
    light((0.8, 4.8, 2.4), (0.8, 4.8, 0), (0.8, 0.6), 10); ambient(0.16)
    camera((-0.75, -2.75, 1.60), (0.22, 1.0, 0.80), 30)


def c03():
    # the mess from its door: one long bent table, eleven people, a dish going from hand to hand
    TZ, Rr = 0.74, 6.0; cx, cy = -Rr + 0.1, 0.0
    def at(s, off=0.0):
        a = s/Rr - 0.12
        return cx + (Rr + off)*math.cos(a), 2.2 + (Rr + off)*math.sin(a), a
    top = [(-0.46, 0.70), (-0.42, 0.67), (0.42, 0.67), (0.46, 0.70), (0.46, 0.73), (0.42, 0.75), (-0.42, 0.75), (-0.46, 0.73)]
    st = [at(0.1*k) for k in range(0, 50)]
    sweep(top, [(x, y, 0, a + math.pi/2) for x, y, a in st], ASH, True)
    leg = [(-0.12, 0), (0.12, 0), (0.12, 0.69), (-0.12, 0.69)]
    sweep(leg, [(x, y, 0, a + math.pi/2) for x, y, a in st[8:42]], PALE, True)
    shells = [OLIVE, CREAM, GRAPH, RUST, OLIVE, BLUE, CREAM, TEAL, GRAPH, OLIVE, RUST]
    skins = [FACE, FACE2, FACE, FACE2, FACE, FACE, FACE2, FACE, FACE2, FACE, FACE]; hairs = [HAIR, HAIR, HAIR2, HAIR, HAIR, HAIR2, HAIR, HAIR, HAIR, HAIR2, HAIR]
    seats = [(s, +1) for s in (0.55, 1.38, 2.48, 3.15, 4.25)] + [(s, -1) for s in (0.95, 1.62, 2.80, 3.42, 4.42)]
    turn = [-35, 35, 30, -35, 15, -30, 28, -32, 30, -20]
    dish = at(1.0, 0.30)
    for i, (s, side) in enumerate(seats):
        x, y, a = at(s, side*0.72); yaw = math.degrees(a) + (180 if side > 0 else 0)
        lx, ly, _ = at(s - 0.16, side*0.26); rx, ry, _ = at(s + 0.16, side*0.26)
        hands = [(lx, ly, TZ+0.07), (rx, ry, TZ+0.05)]
        if side < 0: hands = hands
        else: hands = hands[::-1]
        if i == 0: hands[0] = (dish[0], dish[1]-0.14, TZ+0.17)      # passes the dish toward the next
        if i == 1: hands[1] = (dish[0], dish[1]+0.16, TZ+0.17)
        human(f'q{chr(97+i)}', x, y, yaw, shells[i], skins[i], hairs[i], sit=0.45, h=(0.94, 1.06, 0.9, 1.0, 0.95, 1.05, 0.9, 1.02, 0.92, 1.0)[i], lean=(0.16, 0.04, 0.2, 0.0, 0.1, 0.22, 0.02, 0.12, 0.0, 0.18)[i], look=yaw + turn[i]*(1 if side < 0 else -1), hands=hands, hairlen=0.12 if i % 3 == 0 else 0)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.19, depth=0.45, location=(x, y, 0.225), vertices=40); bpy.context.object.data.materials.append(PALE)
        px, py, _ = at(s, side*0.20)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.115, depth=0.025, location=(px, py, TZ+0.022), vertices=40); bpy.context.object.data.materials.append(PALE)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=(px-0.02, py, TZ+0.035)); o = bpy.context.object; o.scale = (1.1, 0.9, 0.5); o.data.materials.append(FOOD if i % 2 == 0 else GREEN)
        ux, uy, _ = at(s + 0.27, side*0.30)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.035, depth=0.09, location=(ux, uy, TZ+0.05), vertices=32); bpy.context.object.data.materials.append(CERAMIC if i % 2 else CREAM)
    ex, ey, ea = at(5.35, 0.22)
    human('qk', ex, ey, math.degrees(ea) - 90, shells[10], skins[10], hairs[10], sit=0.45, h=1.0, lean=0.1, look=math.degrees(ea)-110, hands=((ex-0.2, ey-0.5, TZ+0.06), (ex+0.12, ey-0.5, TZ+0.06)))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.17, depth=0.05, location=(dish[0], dish[1], TZ+0.15), vertices=40); bpy.context.object.data.materials.append(CERAMIC)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13, location=(dish[0], dish[1], TZ+0.17)); o = bpy.context.object; o.scale = (1, 1, 0.45); o.data.materials.append(FOOD)
    bpy.ops.mesh.primitive_plane_add(size=24, location=(0, 5, 0)); bpy.context.object.data.materials.append(PALE)
    # the long far wall with one low wide port, and a planted trough under it
    box((-3.6, 5, 1.4), (0.2, 14, 2.8), CREAM, 0); box((2.6, 5, 1.4), (0.2, 14, 2.8), CREAM, 0); box((0, 9.2, 1.4), (12, 0.2, 2.8), CREAM, 0); box((0, 5, 2.75), (12, 14, 0.1), CREAM, 0)
    box((-0.6, 9.06, 1.55), (3.6, 0.06, 0.9), DARK, 0.2)
    box((-3.2, 5.6, 0.45), (0.5, 4.5, 0.9), CREAM, 0.08)
    for k in range(60):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(0.07, 0.14), location=(-3.2 + random.uniform(-.15, .15), 3.5 + 4.2*k/60, 0.98 + random.uniform(0, .14)), segments=12, ring_count=8)
        bpy.context.object.data.materials.append(GREEN)
    # the doorway we stand in: a dark round-cornered frame, close
    out = rrect(9, 6, 0.1, -1.6); inn = rrect(1.56, 2.0, 0.36, 0.02)
    vs = [(p[0]-0.52, 0.0, p[1]) for p in out] + [(p[0]-0.52, 0.0, p[1]) for p in inn] + [(p[0]-0.52, 0.30, p[1]) for p in inn]; n = len(out)
    fs = [(k, (k+1) % n, n+(k+1) % n, n+k) for k in range(n)] + [(n+k, n+(k+1) % n, 2*n+(k+1) % n, 2*n+k) for k in range(n)]
    me = bpy.data.meshes.new('f'); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new('f', me); scn.collection.objects.link(o); me.materials.append(TAUPE)
    light((-0.6, 4.4, 2.6), (-0.6, 4.4, 0), (3.2, 5), 190, (1, 0.93, 0.82)); ambient(0.10)
    camera((-0.92, -0.98, 1.74), (-0.22, 4.2, 0.70), 27)


def c04():
    # the liaison archive of s03e01c01, from low on the floor side: Merovai settled, Tamura listening above
    WY = 1.6; DZ = 0.72
    prof = [(0, 0)] + [(0.0, 1.5)] + [(-1.2*(1-math.cos(math.radians(a))), 1.5 + 0.9*math.sin(math.radians(a))) for a in range(10, 91, 10)] + [(-4, 2.4)]
    sweep(prof, [(-4, WY, 0, 0), (0, WY, 0, 0), (3, WY, 0, 0)], TAUPE)
    box((2.1, 0, 1.3), (0.3, 5, 2.8), TAUPE, 0.1)
    bpy.ops.mesh.primitive_plane_add(size=14); bpy.context.object.data.materials.append(TAUPE)
    dsk = [(0, 0.35), (-0.30, 0.60), (-0.72, 0.655), (-0.76, 0.69), (-0.72, DZ), (0, DZ)]
    sweep(dsk, [(-1.35, WY, 0, 0), (2.1, WY, 0, 0)], TAUPE, True)
    port(-0.02, WY, 1.42, 0.25)
    sx, sy = 0.06, 1.12
    human('t', 0.92, 0.98, 200, OLIVE, FACE, HAIR, sit=0.46, h=0.97, lean=0.06, look=212, hands=((0.42, 1.12, DZ+0.03), (0.86, 0.83, 1.31)), hairlen=0.12)
    box((0.95, 0.95, 0.23), (0.46, 0.46, 0.46), TAUPE, 0.09)
    box((sx, sy, DZ+0.006), (0.36, 0.26, 0.01), SLATE, 0.003, -12); slab_marks(sx, sy, DZ+0.0115, 0.31, 0.215, -12, 9)
    heap(-0.92, 0.05, [
        ([(0.10, 0.05, 0.72), (0.42, -0.05, 0.90), (0.66, 0.30, 0.90), ('w', (-0.14, 0.86, 0.92)), ('w', (-0.02, 1.12, DZ+0.08))], 0.155, 0.066),
        ([(0.25, 0.1, 0.70), (0.70, -0.15, 0.62), (0.72, -0.52, 0.40), (0.36, -0.84, 0.32), (-0.12, -0.88, 0.24), (-0.46, -0.72, 0.18)], 0.165, 0.09),
        ([(-0.12, 0.2, 0.72), (-0.46, -0.05, 0.94), (-0.34, -0.44, 0.84), (0.06, -0.54, 0.74), (0.36, -0.36, 0.76)], 0.155, 0.085),
        ([(-0.25, 0.2, 0.66), (-0.80, 0.1, 0.58), (-1.02, -0.36, 0.28), (-0.84, -0.84, 0.14)], 0.155, 0.09)],
        s=0.9, eyes={0: (0.7, -0.1, 0.6), 1: (0.3, -0.5, 0.6), 2: (0.3, -0.4, 0.8), 3: (-0.2, -0.6, 0.6)})
    light((1.4, -1.9, 2.0), (0.2, 0.8, 0.8), (0.8, 0.8), 42, (1, 0.93, 0.88)); light((-2.6, 0.5, 2.0), (-0.6, 0.6, 0.5), (0.5, 1.5), 16, (0.95, 0.95, 1)); ambient(0.10)
    camera((0.25, -3.5, 1.08), (-0.08, 1.0, 0.74), 34)


{'merovai': merovai, 'c01': c01, 'c02': c02, 'c03': c03, 'c04': c04}[SCENE]()
scn.render.engine = 'CYCLES'; scn.cycles.samples = SAMPLES; scn.cycles.use_denoising = True; scn.cycles.device = 'CPU'
scn.render.resolution_x, scn.render.resolution_y = 1600, 900
scn.render.resolution_percentage = 100 if SAMPLES > 40 else 50
scn.view_settings.look = 'AgX - Medium High Contrast'
scn.render.filepath = OUT; scn.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(write_still=True)
