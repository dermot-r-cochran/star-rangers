"""Blender blockout of High Captain Hevoran (Cerebraun), for images.md § 138.

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`, not
touched by CI. Needs Blender (5.2 used, 22 December 2026).

    blender -b -P scripts/blockouts/hevoran.py -- <out.png> [samples]

WHY: round 1 from words alone drew a face, a head with a trunk, a sleeping
elephant and a pair of hands. Adapted from `vaurel-2.py`, the blockout whose
frame passed. Changed: the body sags and is displaced, so it is no clean disc
(Essaran's blockout came back as upholstery); it is settled, not raised; a low
table carries a sheet, a stylus and the olive housing with one plain tab.
"""
import bpy, math, sys, random
from mathutils import Vector

out = sys.argv[sys.argv.index('--') + 1]
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
random.seed(11)
args = sys.argv[sys.argv.index('--') + 1:]
SAMPLES = int(args[1]) if len(args) > 1 else 128

def mat(name, rgb, rough=0.85):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    return m, b

def grain(m, bsdf, fine, coarse, strength):
    """bump from a fine noise (grain) and a coarse stretched voronoi (creases)"""
    nt = m.node_tree; n = nt.nodes; l = nt.links
    tc = n.new('ShaderNodeTexCoord')
    nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = fine; nz.inputs['Detail'].default_value = 8
    vo = n.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = coarse
    mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.0, 1.0, 3.0)
    l.new(tc.outputs['Object'], nz.inputs['Vector']); l.new(tc.outputs['Object'], mp.inputs['Vector'])
    l.new(mp.outputs['Vector'], vo.inputs['Vector'])
    mx = n.new('ShaderNodeMath'); mx.operation = 'MULTIPLY_ADD'
    l.new(vo.outputs['Distance'], mx.inputs[0]); mx.inputs[1].default_value = 0.6
    l.new(nz.outputs['Fac'], mx.inputs[2])
    bump = n.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = strength; bump.inputs['Distance'].default_value = 0.02
    l.new(mx.outputs['Value'], bump.inputs['Height']); l.new(bump.outputs['Normal'], bsdf.inputs['Normal'])

skin, sb = mat('skin', (0.07, 0.10, 0.155), 0.95)      # deep dusty blue, matte
grain(skin, sb, 120.0, 7.0, 0.7)
eye, _ = mat('eye', (0.02, 0.02, 0.02), 0.45)
stone, stb = mat('stone', (0.62, 0.59, 0.54), 0.95)
grain(stone, stb, 60.0, 2.0, 0.08)
slabm, slb = mat('composite', (0.60, 0.57, 0.52), 0.8)
grain(slabm, slb, 90.0, 4.0, 0.05)
cap, _ = mat('sheet', (0.02, 0.02, 0.022), 0.8)
olive, _ = mat('olive', (0.045, 0.065, 0.02), 0.75)
tab, _ = mat('tab', (0.55, 0.54, 0.5), 0.5)
dark, _ = mat('dark', (0.0, 0.0, 0.0), 1.0)

# --- body as one metaball (a hydrostat has no joints)
mb = bpy.data.metaballs.new('vaurel'); mb.resolution = 0.035; mb.render_resolution = 0.016 if SAMPLES > 40 else 0.03; mb.threshold = 0.6
body = bpy.data.objects.new('vaurel', mb); scn.collection.objects.link(body); body.data.materials.append(skin)

def ball(p, r, squash=None):
    e = mb.elements.new(); e.co = Vector(p); e.radius = r
    if squash:
        e.type = 'ELLIPSOID'; e.size_x, e.size_y, e.size_z = squash
    return e

BODY_Z = 0.5
ball((0, 0, BODY_Z), 1.5, (1.2, 1.25, 0.6))       # wide and low, and settled
ball((0.3, -0.25, BODY_Z + 0.16), 1.05, (0.95, 0.85, 0.5))   # uneven: the mass is heaped, never a dome
ball((-0.45, 0.35, BODY_Z + 0.1), 1.05, (0.85, 0.85, 0.52))
ball((-0.2, -0.6, BODY_Z - 0.08), 1.0, (0.95, 0.75, 0.45))    # a sag over the near side

def smooth(c, n=7):
    """Catmull-Rom through the points: a boneless limb curves and never has an elbow"""
    c = [c[0]*2 - c[1]] + c + [c[-1]*2 - c[-2]]; o = []
    for i in range(1, len(c)-2):
        a, b, d, e = c[i-1], c[i], c[i+1], c[i+2]
        for k in range(n):
            t = k/n
            o.append(0.5*((2*b) + (d-a)*t + (2*a - 5*b + 4*d - e)*t*t + (3*b - a - 3*d + e)*t**3))
    return o + [c[-2]]

def coil(cx, cy, z0, z1, r0, r1, a0, turns, n=14):
    """points winding inward: a shape no arm can make"""
    return [(cx + (r0+(r1-r0)*k/n)*math.cos(math.radians(a0) + turns*2*math.pi*k/n),
             cy + (r0+(r1-r0)*k/n)*math.sin(math.radians(a0) + turns*2*math.pi*k/n),
             z0 + (z1-z0)*k/n) for k in range(n+1)]

def limb(points, r0, r1, step=0.075, wobble=0.035):
    """chain of balls along a polyline, girth tapering unevenly, blunt tip"""
    pts = smooth([Vector(p) for p in points])
    total = sum((pts[i+1]-pts[i]).length for i in range(len(pts)-1)); d = 0.0
    ph = random.uniform(0, 6.28)
    for i in range(len(pts)-1):
        a, b = pts[i], pts[i+1]; seg = (b-a).length; n = max(1, int(seg/step))
        for k in range(n):
            t = k/n; s = (d + seg*t)/total
            p = a.lerp(b, t) + Vector((0, 0, wobble*math.sin(ph + s*9)))
            r = (r0 + (r1-r0)*s) * (1 + 0.08*math.sin(ph*2 + s*13))
            ball(p, r)
        d += seg
    ball(pts[-1], r1 * 1.02)
    return pts

# four ventral limbs, short and broad, splayed, pads on the floor; unequal
vent = []
for ang, g in ((20, 1.0), (115, 0.92), (205, 1.08), (285, 1.0)):
    a = math.radians(ang); dx, dy = math.cos(a), math.sin(a)
    pts = [(0.5*dx, 0.5*dy, BODY_Z-0.12), (0.92*dx, 0.92*dy, 0.27), (1.15*dx - 0.12*dy, 1.15*dy + 0.12*dx, 0.17), (1.1*dx - 0.3*dy, 1.1*dy + 0.3*dx, 0.15)]
    vent.append(limb(pts, 0.34*g, 0.23*g))          # folded under and turned along the body, not standing

def box_round(loc, dims, m, bevel, rz=0.0):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object; o.scale = tuple(d/2 for d in dims); bpy.ops.object.transform_apply(scale=True)
    o.rotation_euler = (0, 0, rz); o.data.materials.append(m)
    bv = o.modifiers.new('bevel', 'BEVEL'); bv.width = bevel; bv.segments = 8
    for p in o.data.polygons: p.use_smooth = True
    return o

# the table: one broad low slab on a recessed foot
TZ = 0.52
box_round((2.5, 0.05, TZ - 0.07), (1.95, 2.7, 0.14), slabm, 0.05)
box_round((2.6, 0.05, (TZ - 0.14)/2), (1.2, 1.7, TZ - 0.14), slabm, 0.05)
# the sheet and the stylus
box_round((2.12, 0.18, TZ + 0.008), (0.52, 0.72, 0.012), cap, 0.004, math.radians(-8))
bpy.ops.mesh.primitive_cylinder_add(radius=0.013, depth=0.27, location=(2.62, 0.05, TZ + 0.014), rotation=(math.radians(90), 0, math.radians(12)))
bpy.context.object.data.materials.append(tab)
# the housing, its seating face turned to the camera, one plain tab proud of it
HX, HY, YAW = 2.95, -0.8, math.radians(38)
box_round((HX, HY, TZ + 0.13), (0.52, 0.27, 0.26), olive, 0.05, YAW)
nx, ny = math.sin(YAW), -math.cos(YAW)
box_round((HX + nx*0.139 - 0.1*math.cos(YAW), HY + ny*0.139 - 0.1*math.sin(YAW), TZ + 0.15), (0.075, 0.014, 0.05), tab, 0.004, YAW)

dorsal = []
# two limbs over the table's edge from opposite flanks, each bending round its side of the sheet
ball((0.35, 0.65, BODY_Z + 0.16), 0.6, (0.6, 0.55, 0.45))
dorsal.append(limb([(0.2, 0.5, BODY_Z+0.1), (0.75, 1.0, 0.98), (1.45, 1.22, 0.8), (2.1, 1.1, TZ+0.14), (2.52, 0.72, TZ+0.12), (2.55, 0.3, TZ+0.12), (2.4, 0.1, TZ+0.12)], 0.27, 0.12))
ball((0.35, -0.65, BODY_Z + 0.16), 0.6, (0.6, 0.55, 0.45))
dorsal.append(limb([(0.2, -0.5, BODY_Z+0.1), (0.7, -0.95, 0.98), (1.3, -1.02, 0.84), (1.75, -0.8, TZ+0.16), (1.95, -0.45, TZ+0.13), (1.82, -0.15, TZ+0.12), (1.66, 0.05, TZ+0.12)], 0.27, 0.12))
# third wound in a loose coil on the upper side, sunk into it
ball((-0.35, 0.1, BODY_Z + 0.3), 0.7, (0.7, 0.7, 0.45))
dorsal.append(limb(coil(-0.2, -0.05, 0.86, 1.0, 0.62, 0.3, 100, 0.85), 0.27, 0.15))
# fourth down the near flank and wrapped along the foot of the body (wound on the floor it was an octopus)
ball((-0.7, -0.35, BODY_Z + 0.08), 0.65, (0.6, 0.6, 0.45))
dorsal.append(limb([(-0.7, -0.2, BODY_Z+0.15), (-1.15, -0.55, 0.66), (-1.05, -1.05, 0.34), (-0.6, -1.32, 0.2), (0.0, -1.42, 0.17), (0.5, -1.3, 0.17), (0.75, -1.12, 0.22)], 0.3, 0.15))

# sag and folds in the geometry: a smooth blockout comes back as upholstery
bpy.context.view_layer.objects.active = body; body.select_set(True)
bpy.ops.object.convert(target='MESH'); body = bpy.context.object
for p in body.data.polygons: p.use_smooth = True
for nm, sc, st, kind in (('lumps', 0.75, 0.09, 'CLOUDS'), ('folds', 0.3, 0.03, 'WOOD')):
    t = bpy.data.textures.new(nm, kind); t.noise_scale = sc
    if kind == 'WOOD':
        t.wood_type = 'BANDNOISE'; t.turbulence = 5.0
    d = body.modifiers.new(nm, 'DISPLACE'); d.texture = t; d.strength = st; d.mid_level = 0.5; d.texture_coords = 'GLOBAL'

# eyes set into the skin along the limbs: a few per limb, unevenly spaced, never
# paired. Placed by casting onto the finished body, so none floats off the skin.
from mathutils.bvhtree import BVHTree
dg = bpy.context.evaluated_depsgraph_get()
bm_mesh = body.evaluated_get(dg).to_mesh()
tree = BVHTree.FromPolygons([v.co.copy() for v in bm_mesh.vertices], [tuple(f.vertices) for f in bm_mesh.polygons])

def point_on(pts, t):
    total = sum((pts[i+1]-pts[i]).length for i in range(len(pts)-1)); want = t*total; d = 0
    for i in range(len(pts)-1):
        seg = (pts[i+1]-pts[i]).length
        if d + seg >= want:
            return pts[i].lerp(pts[i+1], (want-d)/seg), (pts[i+1]-pts[i]).normalized()
        d += seg
    return pts[-1], (pts[-1]-pts[-2]).normalized()

for pts, isv in [(p, True) for p in vent] + [(p, False) for p in dorsal]:
    n = 2 if isv else 5
    for k in range(n):
        p, ax = point_on(pts, 0.25 + 0.62*(k + random.uniform(0.2, 0.8))/n)
        side = Vector((random.uniform(-.5, .5), random.uniform(-.5, .5), 1.0))
        nout = (side - ax*side.dot(ax)).normalized()          # perpendicular to the limb
        hit, nrm, _, _ = tree.ray_cast(p + nout*0.6, -nout)
        if hit is None:
            continue
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.024, location=hit - nrm*0.012)
        bpy.context.object.data.materials.append(eye)

# the room: floor, side wall, and a back wall with a wide low dark doorway
bpy.ops.mesh.primitive_plane_add(size=16, location=(0, 0, 0)); bpy.context.object.data.materials.append(stone)
bpy.ops.mesh.primitive_plane_add(size=16, location=(-4.5, 0, 4), rotation=(0, math.radians(90), 0)); bpy.context.object.data.materials.append(stone)
WALL_Y, H = 3.6, 5.0
DOOR_X0, DOOR_X1, DOOR_H = -3.7, -0.9, 1.7
def box(x0, x1, z0, z1, y0, y1, m):
    bpy.ops.mesh.primitive_cube_add(location=((x0+x1)/2, (y0+y1)/2, (z0+z1)/2))
    o = bpy.context.object; o.scale = ((x1-x0)/2, (y1-y0)/2, (z1-z0)/2); o.data.materials.append(m)
    return o
box(-4.5, DOOR_X0, 0, H, WALL_Y, WALL_Y+0.3, stone)
box(DOOR_X1, 8, 0, H, WALL_Y, WALL_Y+0.3, stone)
box(DOOR_X0, DOOR_X1, DOOR_H, H, WALL_Y, WALL_Y+0.3, stone)
box(DOOR_X0-0.5, DOOR_X1+0.5, -0.01, DOOR_H+0.5, WALL_Y+0.31, WALL_Y+3.0, dark)   # the unlit space beyond
# rounded coving where wall meets floor
bpy.ops.mesh.primitive_cylinder_add(radius=0.25, depth=12.5, location=(3.3, WALL_Y-0.0, 0.0), rotation=(0, math.radians(90), 0))
bpy.context.object.data.materials.append(stone)

# one clear hard light, high on the camera's left; some fill, since the room is pale
bpy.ops.object.light_add(type='AREA', location=(-1.6, -4.2, 4.4)); L = bpy.context.object
L.data.shape = 'RECTANGLE'; L.data.size = 0.5; L.data.size_y = 0.5; L.data.energy = 420
L.data.color = (1.0, 0.96, 0.9)
L.rotation_euler = (Vector((0.9, 0, 0.4)) - L.location).to_track_quat('-Z', 'Y').to_euler()
w = bpy.data.worlds.new('w'); scn.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.22

# camera: standing eye height for a person, a little above the body, never overhead
bpy.ops.object.camera_add(location=(4.6, -4.9, 2.35)); cam = bpy.context.object; scn.camera = cam
d = Vector((1.0, -0.15, 0.66)) - cam.location; cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
cam.data.lens = 41

scn.render.engine = 'CYCLES'; scn.cycles.samples = SAMPLES; scn.cycles.use_denoising = True; scn.cycles.device = 'CPU'
scn.render.resolution_x, scn.render.resolution_y = 1600, 900
scn.render.resolution_percentage = 100 if SAMPLES > 40 else 50
scn.view_settings.look = 'AgX - Medium High Contrast'
scn.render.filepath = out; scn.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(write_still=True)
