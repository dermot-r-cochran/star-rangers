"""Blender blockout of the Chthonari body A (the sole), second form, for the
repainted artist's impressions of 13 December 2026 (images.md, Chthonari body
A, applied).

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`, not
touched by CI. Needs Blender (5.2).

    blender -b -P scripts/blockouts/chthonari-b.py -- <out.png> <scene>

scene: kettsa | tikket | kattik | tekka | tsikk

WHY A SECOND FORM. The first (chthonari-a.py) built each limb from ten-faced
cones with a ball at every joint. The impressions painted from it kept that
geometry, and five of seven read as cast metal: riveted pipes on a lid
(the image-critic review of 13 December 2026, at Dermot's ask). Here each limb is one continuous curve
with a smooth radius that swells at the root and tapers to the pad, so there
is no pipe and no knob to copy. And every plate had the same three-quarter
view and the same raised limb, so they read as one picture: each character
now has its own scene, pose and camera, taken from its own page.

The body is unchanged: one flat disc, slightly oval, with no head, no
sections and no seam, lying on its lower carapace; six limbs leave the rim
like spokes and lie low, gripping; the working pair lifts.
"""
import bpy, math, sys
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:]
out, scene = argv[0], argv[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene


def mat(name, rgb, rough=0.8):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    return m


body = mat('body', (0.30, 0.30, 0.30))
deck = mat('deck', (0.55, 0.55, 0.55))
prop = mat('prop', (0.42, 0.42, 0.42))


def box(loc, scale, m=deck, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object
    o.scale = scale; o.rotation_euler = rot; o.data.materials.append(m); return o


def limb(pts, r0):
    """One continuous limb: a curve with a bevel, its radius swelling at the
    root and tapering to a flattened pad, so no segment or joint is a solid
    of its own."""
    cu = bpy.data.curves.new('limb', 'CURVE'); cu.dimensions = '3D'
    cu.bevel_depth = r0; cu.bevel_resolution = 6; cu.use_fill_caps = True
    sp = cu.splines.new('NURBS'); sp.points.add(len(pts) - 1)
    radii = [1.35, 1.0, 0.85, 0.75, 0.9][:len(pts)]
    for p, (q, rr) in zip(sp.points, zip(pts, radii)):
        p.co = (*q, 1); p.radius = rr
    sp.use_endpoint_u = True; sp.order_u = 3
    o = bpy.data.objects.new('limb', cu); bpy.context.collection.objects.link(o)
    o.data.materials.append(body)
    # the pad: a flattened lens at the tip, no wider than the limb's root
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=pts[-1])
    s = bpy.context.object; s.scale = (r0 * 1.5, r0 * 1.5, r0 * 0.6); s.data.materials.append(body)
    for f in s.data.polygons: f.use_smooth = True


R = 0.25
TOP = 0.0          # height of the surface the disc lies on


def disc(z=0.0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, location=(0, 0, z + 0.036))
    o = bpy.context.object; o.scale = (R, R * 0.92, 0.055); o.data.materials.append(body)
    for f in o.data.polygons: f.use_smooth = True


def spoke(i):
    t = math.radians(-90 + 30 + 60 * i)
    return Vector((math.cos(t), math.sin(t), 0))


reach = [1.00, 0.92, 1.06, 0.97, 1.04, 0.95]


def flat(i, z):
    u = spoke(i); k = reach[i]
    return [u * (R * 0.85) + Vector((0, 0, z + 0.035)), u * (R + 0.06 * k) + Vector((0, 0, z + 0.07)),
            u * (R + 0.13 * k) + Vector((0, 0, z + 0.055)), u * (R + 0.19 * k) + Vector((0, 0, z + 0.03)),
            u * (R + 0.235 * k) + Vector((0, 0, z + 0.012))]


def lifted(i, z, rise, fwd=0.20):
    """Held low and nearly straight, rising steadily from the rim to a pad
    poised above the surface: never arched, no high knee (the record's rule;
    an arch read as fingers or a handle)."""
    u = spoke(i)
    return [u * (R * 0.85) + Vector((0, 0, z + 0.035)), u * (R + fwd * 0.25) + Vector((0, 0, z + 0.05 + rise * 0.25)),
            u * (R + fwd * 0.5) + Vector((0, 0, z + 0.05 + rise * 0.55)), u * (R + fwd * 0.78) + Vector((0, 0, z + 0.05 + rise * 0.8)),
            u * (R + fwd) + Vector((0, 0, z + 0.05 + rise))]


lift, cam, lens, aim, light = {}, None, 40, Vector((0, -0.08, 0.05)), (-2.2, -1.2, 2.2)
bpy.ops.mesh.primitive_plane_add(size=40); bpy.context.object.data.materials.append(deck)

if scene == 'kettsa':
    # Senior Officer at the foot of a long sealed housing; seen low, from in front
    box((0.0, -0.78, 0.22), (1.6, 0.22, 0.22), prop)
    lift = {0: lifted(0, 0, 0.03, 0.25), 5: lifted(5, 0, 0.045, 0.23)}
    cam, lens = (0.95, 0.80, 0.55), 35; aim = Vector((-0.10, -0.32, 0.05))
elif scene == 'tikket':
    # the youngest, smaller; two limbs laid up the face of a mount; seen from behind
    box((0.0, -0.55, 0.012), (0.42, 0.42, 0.012))
    box((0.0, -0.66, 0.6), (0.12, 0.12, 0.6), prop)
    up = lambda i: (lambda u: [u * (R * 0.85) + Vector((0, 0, 0.06)), u * (R + 0.05) + Vector((0, 0, 0.12)),
                               Vector((u.x * 0.18, -0.52, 0.20)), Vector((u.x * 0.16, -0.535, 0.32)), Vector((u.x * 0.15, -0.535, 0.40))])(spoke(i))
    lift = {0: up(0), 5: up(5)}
    bpy.context.view_layer.update()
    cam, lens = (-0.70, 1.35, 1.05), 35; aim = Vector((0, -0.35, 0.18)); light = (1.8, 1.4, 2.4)
elif scene == 'kattik':
    # the log-keeper writing on a slate slab; seen from high, nearly a plan
    box((0.0, -0.52, 0.012), (0.30, 0.17, 0.012), prop, (0, 0, 0.06))
    lift = {0: lifted(0, 0, 0.0, 0.27), 5: lifted(5, 0, 0.012, 0.25)}
    cam, lens = (0.95, -1.15, 0.95), 40; aim = Vector((0, -0.25, 0))
elif scene == 'tekka':
    # the runner, mid-stride along a broad member; seen low along the member
    box((-1.5, 0, -0.04), (3.0, 0.55, 0.04)); bpy.data.objects['Plane'].location.z = -0.6
    lift = {0: lifted(0, 0, 0.05, 0.26), 5: lifted(5, 0, 0.03, 0.24)}
    cam, lens = (1.15, -1.05, 0.80), 36; aim = Vector((-0.3, 0, 0.05)); light = (-1.0, -2.2, 2.0)
elif scene == 'tsikk':
    # alone in a wide expanse, the front pair raised high to the whole structure
    for x, y in ((1.6, 1.8), (-1.9, 2.4), (-0.4, 3.4), (2.6, 3.6)):
        box((x, y, 1.5), (0.14, 0.14, 1.5), prop)
    lift = {0: lifted(0, 0, 0.11, 0.20), 5: lifted(5, 0, 0.08, 0.19)}
    cam, lens = (3.2, 0.2, 1.5), 50; aim = Vector((0, -0.1, 0.05))
else:
    raise SystemExit('unknown scene ' + scene)

disc()
for i in range(6):
    limb(lift.get(i, flat(i, 0)), 0.026 if scene != 'tikket' else 0.024)

L = bpy.data.objects.new('L', bpy.data.lights.new('L', 'AREA')); bpy.context.collection.objects.link(L)
L.location = light; L.data.size = 0.6; L.data.energy = 300
L.rotation_euler = (aim - L.location).to_track_quat('-Z', 'Y').to_euler()
w = bpy.data.worlds.new('w'); scn.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.35
c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); bpy.context.collection.objects.link(c)
c.location = cam; scn.camera = c; c.data.lens = lens
c.rotation_euler = (aim - c.location).to_track_quat('-Z', 'Y').to_euler()
scn.render.engine = 'CYCLES'; scn.cycles.samples = 32; scn.cycles.use_denoising = True; scn.cycles.device = 'CPU'
scn.render.resolution_x, scn.render.resolution_y = 1600, 900
scn.render.filepath = out; scn.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(write_still=True)
