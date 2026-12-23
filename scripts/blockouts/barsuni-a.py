"""Blender blockout of the Barsuni body, Plan A (ruled 23 December 2026);
story-bible/design-2026-12-23-barsuni.md, section 3.3.

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`, not
touched by CI. Needs Blender (5.2).

    blender -b -P scripts/blockouts/barsuni-a.py -- <stand|lip|work> <out.png>

x is fore, y is to the side, z is up; metres. Four stands in a diamond (fore,
hind, one each side), a fore-and-aft ridge highest in the middle, two working
limbs rooted high on the fore slopes. Crest 1.0 m, or 1.4 m at a hollow.
"""
import bpy, math, sys, bmesh
from mathutils import Vector as V, noise
argv = sys.argv[sys.argv.index('--') + 1:]
mode, out = argv[0], argv[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
UP = 0.40 if mode == 'lip' else 0.0


def mat(name, a, b=None, rough=0.9, scale=5):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; p = nt.nodes['Principled BSDF']; p.inputs['Roughness'].default_value = rough
    if b is None:
        p.inputs['Base Color'].default_value = (*a, 1); return m
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 8
    r = nt.nodes.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].position = .42; r.color_ramp.elements[1].position = .62
    r.color_ramp.elements[0].color = (*a, 1); r.color_ramp.elements[1].color = (*b, 1)
    c = nt.nodes.new('ShaderNodeTexCoord')
    nt.links.new(c.outputs['Object'], n.inputs['Vector']); nt.links.new(n.outputs['Fac'], r.inputs['Fac'])
    nt.links.new(r.outputs['Color'], p.inputs['Base Color'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .35; bp.inputs['Distance'].default_value = .02
    nt.links.new(n.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], p.inputs['Normal'])
    return m


hide = mat('hide', (0.085, 0.022, 0.027), (0.44, 0.42, 0.50), scale=14)
_nt = hide.node_tree; _n = [q for q in _nt.nodes if q.type == 'TEX_NOISE'][0]; _r = [q for q in _nt.nodes if q.type == 'VALTORGB'][0]
_g = _nt.nodes.new('ShaderNodeNewGeometry'); _x = _nt.nodes.new('ShaderNodeSeparateXYZ'); _m = _nt.nodes.new('ShaderNodeMath'); _m.operation = 'MULTIPLY_ADD'
_nt.links.new(_g.outputs['Normal'], _x.inputs[0]); _nt.links.new(_x.outputs['Z'], _m.inputs[0]); _m.inputs[1].default_value = .30
_nt.links.new(_n.outputs['Fac'], _m.inputs[2]); _nt.links.new(_m.outputs[0], _r.inputs['Fac'])
_r.color_ramp.elements[0].position = .58; _r.color_ramp.elements[1].position = .84
plate = mat('plate', (0.50, 0.46, 0.38)); dark = mat('dark', (.008, .008, .008), rough=.35)
clay = mat('clay', (0.45, 0.17, 0.07)); mud = mat('mud', (0.10, 0.08, 0.06), (0.42, 0.40, 0.37), rough=.7, scale=1.3)
stone = mat('stone', (0.22, 0.21, 0.19), (0.32, 0.30, 0.27), scale=6)


def obj(name, vs, fs, m):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs], [], fs); me.update()
    o = bpy.data.objects.new(name, me); scn.collection.objects.link(o); me.materials.append(m)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    return o


def loft(rings, name, m):
    n = len(rings[0]); vs = [p for r in rings for p in r]; fs = []
    for i in range(len(rings) - 1):
        for a in range(n):
            b = (a + 1) % n; fs.append((i*n+a, i*n+b, (i+1)*n+b, (i+1)*n+a))
    fs.append(tuple(range(n))); fs.append(tuple((len(rings)-1)*n + a for a in range(n)))
    return obj(name, vs, fs, m)


def curve(keys, n=10):
    k = [keys[0]] + keys + [keys[-1]]; res = []
    for i in range(1, len(k) - 2):
        for j in range(n):
            t = j / n; q = []
            for c in range(4):
                a, b, d, e = k[i-1][c], k[i][c], k[i+1][c], k[i+2][c]
                q.append(.5*((2*b)+(d-a)*t+(2*a-5*b+4*d-e)*t*t+(3*b-a-3*d+e)*t**3))
            res.append(q)
    res.append(list(keys[-1])); return res


def tube(keys, name='limb', m=None, seg=20, flat=1.0):
    pts = curve(keys); rings = []; ref = V((0.13, 1, 0.07)).normalized()
    for i, q in enumerate(pts):
        p = V(q[:3]); t = (V(pts[min(i+1, len(pts)-1)][:3]) - V(pts[max(i-1, 0)][:3])).normalized()
        s = (ref - t*ref.dot(t)).normalized(); u = t.cross(s); ref = s
        rings.append([p + (s*math.cos(2*math.pi*a/seg)*(1/flat)**.5 + u*math.sin(2*math.pi*a/seg)*flat**.5)*q[3] for a in range(seg)])
    return loft(rings, name, m or hide)


def ball(c, r, m, name='ball', sc=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=r, location=c)
    o = bpy.context.object; o.scale = sc; o.data.materials.append(m); o.name = name
    for p in o.data.polygons: p.use_smooth = True
    return o


# the body: ridge and lozenge
rings = []
N = 26
for i in range(N + 1):
    s = -1 + 2*i/N; x = .66*s
    e = max(0.02, 1 - abs(s)**2.3)
    w = .40*e**.75 + .02; crest = .60 + .40*e**.62 + UP; belly = .56 - .10*e + UP
    H = crest - belly; r = []
    for a in range(40):
        t = 2*math.pi*a/40; cz = math.cos(t)
        z = belly + H*(.5 + .5*cz); y = w*math.sin(t)*(1 - .90*max(0, cz)**.65)   # narrowed toward the crest
        r.append(V((x, y, z)))
    rings.append(r)
parts = [loft(rings, 'body', hide)]
soles = []


def stand(root, knee, foot, tilt=None):
    f = V(foot)
    parts.append(tube([(*root, .17), (*knee, .115), (f.x, f.y, f.z+.24, .085), (f.x, f.y, f.z+.13, .105), (f.x, f.y, f.z+.045, .142)]))
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=.15, depth=.055, location=(f.x, f.y, f.z+.028))
    o = bpy.context.object; o.data.materials.append(plate)
    b = o.modifiers.new('b', 'BEVEL'); b.width = .018; b.segments = 3
    if tilt: o.rotation_euler = tilt
    soles.append(o)


stand((-.46, 0, .66+UP), (-.68, 0, .40+UP*.6), (-.78, 0, 0))
for sy in (1, -1):
    stand((-.03, .22*sy, .62+UP), (-.04, .48*sy, .42+UP*.6), (-.05, .62*sy, 0))
if mode == 'stand': stand((.46, 0, .66), (.68, 0, .40), (.80, 0, 0))
if mode == 'work': stand((.46, 0, .66), (.68, 0, .46), (.82, 0, .10))
if mode == 'lip':
    parts.append(tube([(.44, 0, 1.05, .15), (.76, 0, .82, .105), (1.03, 0, .36, .085), (1.14, 0, .04, .09), (1.20, 0, -.07, .115), (1.27, 0, -.12, .14)]))
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=.15, depth=.055, location=(1.305, 0, -.12), rotation=(0, math.radians(75), 0))
    o = bpy.context.object; o.data.materials.append(plate); soles.append(o)


def working(keys, d):
    """keys end at the wrist; d is the direction the fork points."""
    parts.append(tube([(*k[:3], k[3]*1.12) for k in keys], flat=.45)); w = V(keys[-1][:3]); d = V(d).normalized()
    s = d.cross(V((0, 0, 1))); s = s.normalized() if s.length > .1 else V((0, 1, 0))
    for q in (1, -1):
        a = w - d*.03; b = w + d*.06 + s*.038*q; c = w + d*.13 + s*.042*q
        parts.append(tube([(*a, .040), (*b, .038), (*c, .032)]))


fold = lambda sy: ([(.27, .06*sy, .82+UP, .075), (.36, .26*sy, .78+UP, .058), (.35, .41*sy, .66+UP, .050),
                    (.22, .47*sy, .60+UP, .045), (.10, .41*sy, .70+UP, .040), (.03, .32*sy, .81+UP, .036)], (-.25, -.45*sy, .75))
if mode == 'work':
    working([(.27, .06, .82, .075), (.44, .36, .92, .058), (.74, .50, .88, .048), (.96, .44, .70, .040), (1.00, .36, .58, .036)], (.1, -.4, -.9))
    working([(.27, -.06, .82, .075), (.50, -.36, .86, .058), (.86, -.46, .70, .048), (1.12, -.32, .40, .040), (1.17, -.20, .27, .036)], (.05, .5, -.85))
else:
    for sy in (1, -1): working(*fold(sy))

# one continuous skin
bpy.ops.object.select_all(action='DESELECT')
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); body = parts[0]
r = body.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = .012; r.use_smooth_shade = True
sm = body.modifiers.new('s', 'SMOOTH'); sm.factor = .5; sm.iterations = 9
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get(); ev = body.evaluated_get(dg)
islands = None
me = ev.to_mesh(); bm = bmesh.new(); bm.from_mesh(me); seen = set(); islands = 0
for v in bm.verts:
    if v.index in seen: continue
    islands += 1; st = [v]; seen.add(v.index)
    while st:
        for e in st.pop().link_edges:
            for q in e.verts:
                if q.index not in seen: seen.add(q.index); st.append(q)
crest = max(v.co.z for v in bm.verts)
bm.free(); ev.to_mesh_clear()
for sy in (1, -1):                       # one eye low on each fore slope
    ok, loc, nor, _ = ev.ray_cast(V((.46, sy*2, .675+UP)), V((0, -sy, 0)))
    if ok:
        e = ball(loc - nor*.008, .021, dark, 'eye', (1.2, 1, .8))
ok, loc, nor, _ = ev.ray_cast(V((0, 0, 3)), V((0, 0, -1)))
ball(loc - V((0, 0, .004)), .02, dark, 'slit', (4.0, .35, .5))

# ground, with a hollow ahead when asked
G = 150; vs = []; fs = []
for i in range(G+1):
    for j in range(G+1):
        x = -6 + 14*i/G; y = -9 + 18*j/G; z = .03*noise.noise(V((x*1.3, y*1.3, 0)))
        near = min(1, max(0, (math.hypot(x, y) - .7)/1.0)); z *= near
        if mode == 'lip':
            d = math.hypot((x-2.3)/1.35, y/2.4); z -= .75*(1 - min(1, max(0, (d-.55)/.45))**2 if d < 1 else 0)
        vs.append((x, y, z))
for i in range(G):
    for j in range(G):
        a = i*(G+1)+j; fs.append((a, a+1, a+G+2, a+G+1))
obj('ground', vs, fs, mud)


def pot(c, r, h, tilt=None):
    prof = [(0, .55), (.2, .9), (.5, 1), (.8, .8), (1, .72)]
    ri = [[V((r*k*math.cos(2*math.pi*a/32), r*k*math.sin(2*math.pi*a/32), h*z)) for a in range(32)] for z, k in prof]
    ri += [[V((r*.62*math.cos(2*math.pi*a/32), r*.62*math.sin(2*math.pi*a/32), h*z)) for a in range(32)] for z in (1, .85)]
    o = loft(ri, 'pot', clay); o.location = c
    if tilt: o.rotation_euler = tilt
    return o


for k, (px, py) in enumerate([(-1.7, 1.75), (-1.25, 1.95), (-.75, 1.85)]): pot((px, py, 0), .19, .42)
for k in range(5):                      # low cut-stone steps, 0.18 m each, for scale
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-5.2-.35*k, 1.6, .08+.08*k)); o = bpy.context.object
    o.scale = (.36, 3.4, .16*(k+1)); o.data.materials.append(stone)
if mode == 'work':
    bpy.ops.mesh.primitive_cube_add(size=1, location=(1.02, 0, .05)); o = bpy.context.object; o.scale = (.78, .42, .10); o.data.materials.append(stone)
    q = o.modifiers.new('b', 'BEVEL'); q.width = .03; q.segments = 3
    ball((1.18, -.02, .10), .13, plate, 'liquid', (1, 1, .06)); pot((1.35, .55, 0), .12, .24)

# camera and light
cams = {'stand': ((3.3, -1.9, 1.15), (0.05, 0, .60)), 'lip': ((3.7, -3.3, 1.35), (.50, 0, .55)), 'work': ((3.7, -2.0, 1.30), (.35, 0, .52))}
cl, ct = cams[mode]; cam = bpy.data.cameras.new('c'); cam.lens = 42; co = bpy.data.objects.new('c', cam); scn.collection.objects.link(co)
co.location = cl; co.rotation_euler = (V(ct) - V(cl)).to_track_quat('-Z', 'Y').to_euler(); scn.camera = co
su = bpy.data.lights.new('s', 'SUN'); su.energy = 3.2; su.angle = .06; so = bpy.data.objects.new('s', su); so.rotation_euler = (math.radians(52), 0, math.radians(-20)); scn.collection.objects.link(so)
w = bpy.data.worlds.new('w'); scn.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.62, .68, .74, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .7
scn.render.engine = 'CYCLES'; scn.cycles.samples = 16; scn.cycles.use_denoising = True; scn.cycles.device = 'CPU'
scn.render.resolution_x, scn.render.resolution_y = 1280, 720
scn.render.image_settings.file_format = 'PNG'; scn.render.filepath = out
print(f'BUILT mode={mode} islands={islands} crest={crest:.2f} soles={len(soles)}')
bpy.ops.render.render(write_still=True)
