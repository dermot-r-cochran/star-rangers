"""The line of poles, and the two of the stand's people on its last two poles,
rendered at true size to be set into a plate of the empty camp ground on Lentane
(S21E07C02; 23 December 2026; story-bible/images.md, section 147). A generator
asked for the line drew it about seven times too near, so no generator draws it.

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`.

    blender -b -P scripts/blockouts/lentane-camp-line.py -- <out.png> [key=value ...]

It writes a picture with nothing behind the line (alpha), and the shadow on the
rock with it. scripts/lentane-camp-set.py puts it into the plate.

The body is Plan B, taken from ossiri-plate.py as it stands. Only the limbs are
posed again: both are on the pole, as the chapter has the one on the last pole
the next morning (*stood off level ... and both long limbs on the pole*).

Metres. The last pole is at (0, 0) and the line runs away along +Y: poles 3 m
apart, 3.3 m high and 0.10 m thick (*as thick as a forearm and half as tall
again as a person*), the cord at the height of the hold, about 2 m, three cords
to stones about 2 m out (contact-design.md, section 6). Keys:
  dist    from the camera to the last pole
  off     how far round from the line's own direction the camera stands (deg)
  face    the way the fore ends point, from the direction of the camera (deg)
  f, w, h, hor   focal length and picture size in px, and the horizon's row
  px      the column of the last pole
  sel, saz       the sun's height, and its bearing from the view (deg)
  hold    is set in the text: about 2.1 m, the height of the cord and the hold
          (contact-design.md, section 6)
  test=1  one body only, side on, large, for judging the pose
"""
import bpy, math, os, random, sys
from mathutils import Vector as V, Matrix

args = sys.argv[sys.argv.index('--') + 1:]; OUT = args[0]
Q = dict(dist=44.0, off=14.0, face=45.0, f=3240.0, w=2752, h=1536, hor=620.0, px=1100.0, eye=1.62, sel=62.0, saz=-120.0, samples=64, test=0, x0=0, x1=2752, y0=0, y1=1536, n=300)
for a in args[1:]:
    k, v = a.split('='); Q[k] = float(v)

src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ossiri-plate.py'), encoding='utf-8').read()
src = src[:src.index('# --- what is held')]
a, b = src.index("    # the near limb: out of the flank"), src.index("    print('MEASURE limbs near")
src = src[:a] + '''    # both limbs lie along the flanks and hold the pole close against the turn, so that
    # the long level body and the turn are what is seen (S21E03C01: *held to it by a
    # single turn of the long hind part, with the deep body standing off level*)
    pc = V((0, 0, HOLD - 0.25)); end = clasp(pc, Z, V((-0.80, -0.60, 0)), POLE_R, POLE_R, V((-1, 0, 0)))
    near = limb(V((x0 + 0.50, y0 - 0.085, HOLD - 0.050)), V((0.040, -0.035, -0.070)), end)
    pc = V((0, 0, HOLD + 0.17)); end = clasp(pc, Z, V((-0.70, 0.71, 0)), POLE_R, POLE_R, V((-1, 0, 0)))
    far = limb(V((x0 + 0.50, y0 + 0.120, HOLD - 0.030)), V((0.040, 0.060, 0.010)), end)
''' + src[b:]
sys.argv = ['x', '--', 'unused']; exec(compile(src, 'ossiri-plate.py', 'exec'))
ossiri = bpy.context.object; HOLD0 = HOLD; scn = bpy.context.scene


def mat(name, rgb, rough=.95):
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = (*rgb, 1); p.inputs['Roughness'].default_value = rough; p.inputs['Specular IOR Level'].default_value = .15; return m


hide, wood = mat('hide', (.04, .031, .027)), mat('wood', (.2, .182, .163)); cord, stone = mat("cord", (.3, .27, .22)), mat("stone", (.36, .345, .335))
ossiri.data.materials.clear(); ossiri.data.materials.append(hide); random.seed(11)
for p in ossiri.data.polygons: p.use_smooth = True


def rod(p, q, r, m, r2=None):
    p, q = V(p), V(q); d = q - p
    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=r, radius2=r if r2 is None else r2, depth=d.length, location=(p + q) / 2)
    o = bpy.context.object; o.data.materials.append(m); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    for f in o.data.polygons: f.use_smooth = len(f.vertices) == 4
    return o


if Q['test']:
    rod((0, 0, 0), (0, 0, 3.3), .052, wood, .047)
    cam_at = V((0, -Q['dist'], Q['eye'])); face = Q['face']; ossiri.location.z = 0
    ossiri.rotation_euler.z = math.radians(90 - face) if face != 90 else 0
else:
    o = math.radians(Q['off']); cam_at = V((Q['dist'] * math.sin(o), -Q['dist'] * math.cos(o), Q['eye']))
    vs, fs = [], []                                     # far poles: one mesh, eight-sided
    for i in range(int(Q['n'])):
        y = 3.0 * i; lean = random.uniform(-.03, .03); top = 3.3 + random.uniform(-.13, .1)
        if i < 30: rod((0, y, -.05), (lean, y, top), .053, wood, .047)
        else:
            k = len(vs)
            for z, x in ((0, 0), (top, lean)):
                for s in range(8): vs.append((x + .05 * math.cos(s * math.pi / 4), y + .05 * math.sin(s * math.pi / 4), z))
            for s in range(8): fs.append((k + s, k + (s + 1) % 8, k + 8 + (s + 1) % 8, k + 8 + s))
        if i < 60: rod((0, y, 1.96), (0, y + 1.5, 1.935), .006, cord); rod((0, y + 1.5, 1.935), (0, y + 3, 1.96), .006, cord)
        if i < 14:
            for q in range(3):
                g = math.radians((205, 325, 85)[q]) + (random.uniform(-.25, .25) if i else 0); s = V((1.95 * math.cos(g), y + 1.95 * math.sin(g), .05))
                
                if i < 5: rod((0, y, 1.98), s + V((0, 0, .06)), .006, cord)       # farther off a stay is under a pixel
                bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, location=s); t = bpy.context.object; t.data.materials.append(stone); t.scale = (.21, .15, .09); t.rotation_euler = (0, .05, g + random.uniform(-.5, .5))
                for v in t.data.vertices: v.co *= 1 + random.uniform(-.2, .14)
    me = bpy.data.meshes.new('far'); me.from_pydata(vs, [], fs); far = bpy.data.objects.new('far', me); bpy.context.collection.objects.link(far); me.materials.append(wood)
    # the fore ends: the body lies along -X in the model
    to = cam_at.xy.angle_signed(V((0, 1))) if False else math.atan2(cam_at.y, cam_at.x) + math.radians(Q['face'])
    two = ossiri.copy(); two.data = ossiri.data; bpy.context.collection.objects.link(two)
    for body_, at, turn in ((ossiri, V((0, 0, 2.06 - HOLD0)), 0), (two, V((0, 3, 2.14 - HOLD0)), math.radians(-4 if Q['face'] > 0 else 4))):
        body_.location = at; body_.rotation_euler = (0, 0, to + turn - math.pi)
    bpy.ops.mesh.primitive_plane_add(size=3000, location=(0, 0, 0)); g = bpy.context.object; g.is_shadow_catcher = True; g.data.materials.append(mat('rock', (.55, .53, .52)))

cam = bpy.data.objects.new('c2', bpy.data.cameras.new('c2')); bpy.context.collection.objects.link(cam); scn.camera = cam
W, H = int(Q['w']), int(Q['h']); c = cam.data; c.sensor_fit = 'HORIZONTAL'; c.sensor_width = 36; c.lens = 36 * Q['f'] / W; c.clip_end = 20000
view = (V((0, 0, 0)) - V((cam_at.x, cam_at.y, 0))).normalized()
cam.location = cam_at; cam.rotation_euler = view.to_track_quat('-Z', 'Y').to_euler()     # level, straight at the last pole; the frame is moved by the shift, so verticals stay upright
c.shift_x = (W / 2 - Q['px']) / W; c.shift_y = (Q['hor'] - H / 2) / W
right = view.cross(V((0, 0, 1))); sel, saz = math.radians(Q['sel']), math.radians(Q['saz'])
sd = (view * math.cos(saz) + right * math.sin(saz)) * math.cos(sel) + V((0, 0, math.sin(sel)))      # toward the sun: 0 ahead, 90 right
L = bpy.data.objects.new('S', bpy.data.lights.new('S', 'SUN')); bpy.context.collection.objects.link(L); L.data.energy = 2.7; L.data.angle = .06; L.rotation_euler = (-sd).to_track_quat('-Z', 'Y').to_euler()
wd = bpy.data.worlds.new('w'); scn.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes['Background']; bg.inputs[0].default_value = (.84, .89, .96, 1); bg.inputs[1].default_value = .7
if Q['test'] == 0:      # what the pale rock throws back up
    bpy.ops.object.light_add(type='SUN', rotation=(math.pi, 0, 0)); u = bpy.context.object.data; u.energy = .7; u.angle = 3; u.use_shadow = False
scn.render.engine = 'CYCLES'; scn.cycles.device = 'CPU'; scn.cycles.samples = int(Q['samples']); scn.cycles.use_denoising = False; scn.render.film_transparent = True
scn.view_settings.view_transform = 'Standard'; r = scn.render; r.resolution_x, r.resolution_y, r.resolution_percentage = W, H, 100
r.use_border = True; r.use_crop_to_border = False; r.border_min_x, r.border_max_x = Q['x0'] / W, Q['x1'] / W; r.border_min_y, r.border_max_y = 1 - Q['y1'] / H, 1 - Q['y0'] / H
r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.image_settings.color_depth = '16'; r.filepath = OUT
bpy.ops.render.render(write_still=True)
