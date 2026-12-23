"""Blender blockout for S22E01, Stops: Late Salt at the ledge, on the body (ruled 23 December 2026);
story-bible/design-2026-12-23-barsuni.md, section 3.3.

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`, not
touched by CI. Needs Blender (5.2).

    blender -b -P scripts/blockouts/barsuni-ledge.py -- <wide|close> <out.png>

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
UP = 0.40 if False else 0.0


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


# at rest on the hind and side stands, the fore foot lifted a little
stand((-.46, 0, .66+UP), (-.68, 0, .40+UP*.6), (-.78, 0, 0))
for sy in (1, -1):
    stand((-.03, .22*sy, .62+UP), (-.04, .48*sy, .42+UP*.6), (-.05, .62*sy, 0))
stand((.46, 0, .66), (.66, 0, .42), (.74, 0, .10), (0, math.radians(-10), 0))


def working(keys, d):
    """keys end at the wrist; d is the direction the fork points."""
    parts.append(tube([(*k[:3], k[3]*1.12) for k in keys], flat=.45)); w = V(keys[-1][:3]); d = V(d).normalized()
    s = d.cross(V((0, 0, 1))); s = s.normalized() if s.length > .1 else V((0, 1, 0))
    for q in (1, -1):
        a = w - d*.03; b = w + d*.06 + s*.052*q; c = w + d*.13 + s*.085*q
        parts.append(tube([(*a, .040), (*b, .038), (*c, .032)]))


# both working limbs held out low into the rain, one smooth curve and no elbow
working([(.27, .06, .82, .075), (.46, .34, .86, .062), (.70, .50, .84, .052), (.94, .52, .85, .044), (1.08, .47, .89, .038)], (.75, -.1, .35))
working([(.27, -.06, .82, .075), (.44, -.38, .82, .062), (.66, -.60, .77, .052), (.90, -.66, .77, .044), (1.05, -.62, .81, .038)], (.8, .1, .3))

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

# quilted bands laced round the body, the fore slopes left clear at the eyes
cloth = mat('cloth', (0.17, 0.21, 0.16), (0.27, 0.31, 0.24), scale=9)
def band(a, b):
    rr = []
    for k in range(7):
        x = a + (b-a)*k/6; q = abs(x)/.66; e = max(.02, 1-q**2.3); puff = .018 + .020*math.sin(math.pi*k/6)
        w = .40*e**.75 + .02 + puff; cr = .60 + .40*e**.62 + puff; be = .56 - .10*e - puff; row = []
        for m in range(48):
            t = 2*math.pi*m/48; cz = math.cos(t)
            row.append(V((x, w*math.sin(t)*(1-.90*max(0, cz)**.65) + .018*math.sin(t), be + (cr-be)*(.5+.5*cz))))
        rr.append(row)
    return loft(rr, 'band', cloth)
bands = [band(-.62+.15*k, -.62+.15*k+.142) for k in range(6)]
rig = bpy.data.objects.new('rig', None); scn.collection.objects.link(rig)
for o in list(scn.objects):
    if o is not rig: o.parent = rig
rig.rotation_euler = (0, 0, math.radians(14))

# the ledge and the basin wall, which bends away beyond it
def grid(f, nu, nv, name, m):
    vs = [f(i/nu, j/nv) for i in range(nu+1) for j in range(nv+1)]; fs = []
    for i in range(nu):
        for j in range(nv):
            a = i*(nv+1)+j; fs.append((a, a+1, a+nv+2, a+nv+1))
    return obj(name, vs, fs, m)
rock = mat('rock', (0.13, 0.12, 0.105), (0.30, 0.28, 0.24), scale=.35)
LINE = [(-16, 7.5), (0, 7.2), (3.5, 8.5), (5.5, 14), (7, 26), (12, 32), (26, 33.5), (60, 36)]
def wallpt(d):
    """a point d along the wall's foot, and its outward normal"""
    for a, b in zip(LINE, LINE[1:]):
        L = math.hypot(b[0]-a[0], b[1]-a[1])
        if d <= L or b == LINE[-1]:
            t = d/L; ux, uy = (b[0]-a[0])/L, (b[1]-a[1])/L
            return a[0]+t*(b[0]-a[0]), a[1]+t*(b[1]-a[1]), uy, -ux
        d -= L
def wall(u, v):
    x, y, nx, ny = wallpt(104*u); z = -12 + 62*v
    n = noise.noise(V((x*.2, y*.2, z*.13)))*1.8 + noise.noise(V((x*.8, y*.8, z*.5)))*.45 - .15*z
    return V((x + nx*n, y + ny*n, z))
grid(wall, 300, 170, 'wall', rock)
grid(lambda u, v: V((-12+17*u + .5*noise.noise(V((v*9, 1, 2)))*u, -8+18*v, .02*noise.noise(V((u*24, v*26, 0))))), 160, 160, 'ledge', stone)
far = lambda x: 32 + .12*(x-12)
def flight(x0, z0, x1, z1, n):
    """steps hewn in the far wall: a low rise, a deep tread"""
    for k in range(n):
        x = x0 + (x1-x0)*(k+.5)/n; z = z0 + (z1-z0)*(k+1)/n
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, far(x) + .15*z + .3, z-.45)); o = bpy.context.object
        o.scale = (abs(x1-x0)/n*1.4, 4.2, .9); o.data.materials.append(rock)
flight(9, 3.5, 29, 13.6, 46); flight(29, 13.7, 32.5, 14.0, 2); flight(31, 14.6, 13, 23, 40)
# the visitor, standing still at the turn
suit = mat('suit', (0.05, 0.07, 0.12)); fx, fz = 30.6, 14.0; fy = far(fx) + .15*fz - 1.2
for dz, rad, h in ((.42, .16, .84), (1.12, .23, .62)):
    bpy.ops.mesh.primitive_cylinder_add(radius=rad, depth=h, location=(fx, fy, fz+dz)); bpy.context.object.data.materials.append(suit)
ball((fx, fy, fz+1.62), .13, plate); bpy.ops.mesh.primitive_cube_add(size=1, location=(fx+.05, fy+.28, fz+1.25)); o = bpy.context.object
o.scale = (.36, .26, .72); o.data.materials.append(clay)
# the two frames, unlaced and covered
for px, py, a in ((-1.5, 1.9, 8), (-.6, 2.5, -12)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(px, py, .20)); o = bpy.context.object
    o.scale = (.62, .34, .38); o.rotation_euler = (0, 0, math.radians(a)); o.data.materials.append(cloth)
    q = o.modifiers.new('b', 'BEVEL'); q.width = .08; q.segments = 4

# camera and light: soft light from inside a cloud
cams = {'wide': ((-1.1, -4.9, 1.55), 61, 0.5, 26), 'close': ((-.15, -2.85, 1.35), 62, 0.5, 29)}
cl, az, el, lens = cams[mode]; cam = bpy.data.cameras.new('c'); cam.lens = lens; co = bpy.data.objects.new('c', cam); scn.collection.objects.link(co)
az, el = math.radians(az), math.radians(el)
co.location = cl; co.rotation_euler = V((math.cos(el)*math.cos(az), math.cos(el)*math.sin(az), math.sin(el))).to_track_quat('-Z', 'Y').to_euler(); scn.camera = co
su = bpy.data.lights.new('s', 'SUN'); su.energy = 1.4; su.angle = .6; so = bpy.data.objects.new('s', su); so.rotation_euler = (math.radians(38), 0, math.radians(-50)); scn.collection.objects.link(so)
w = bpy.data.worlds.new('w'); scn.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.62, .68, .74, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .9
scn.render.engine = 'CYCLES'; scn.cycles.samples = 16; scn.cycles.use_denoising = True; scn.cycles.device = 'CPU'
scn.render.resolution_x, scn.render.resolution_y = 1280, 720
scn.render.image_settings.file_format = 'PNG'; scn.render.filepath = out
print(f'BUILT mode={mode} islands={islands} crest={crest:.2f} soles={len(soles)}')
bpy.ops.render.render(write_still=True)
