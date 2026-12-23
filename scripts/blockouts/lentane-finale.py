"""Blockouts for the two finale chapter pictures of Season 21 (S21E07C01 and
C02): where everything stands, at true size, so that an image edit only has to
supply rock, cloth, air and light. story-bible/images.md, section 147.

LOCAL AUTHORING TOOL - not part of the build, not run by `npm test`.

    blender -b -P scripts/blockouts/lentane-finale.py -- c01 out.png
    blender -b -P scripts/blockouts/lentane-finale.py -- c02 out.png        (the javelin whole)
    blender -b -P scripts/blockouts/lentane-finale.py -- c02-near out.png   (from beside its cradle)
    blender -b -P scripts/blockouts/lentane-finale.py -- c02-near-plate out.png   (the same, with nobody and no horn)
    blender -b -P scripts/blockouts/lentane-finale.py -- c02-camp out.png   (the camp's ground, Nakagawa walking)
    blender -b -P scripts/blockouts/lentane-finale.py -- c02-camp-wide out.png   (the same, farther back, standing)
    blender -b -P scripts/blockouts/lentane-finale.py -- c02-ground out.png [1|2]   (the ground alone, with Nakagawa and no line)

Metres. +Y is toward the stand. Figures from contact-design.md, section 6, and
sheet J of starship-design.md:
  c01  the forward post at the seventeenth fast pole: the line at x = 0, poles
       3 m apart, 3.3 m above the rock, 0.14 m thick, cord at 2 m; the mark
       6 m off the line; the stand's break 1,680 m on. The camera is placed so
       that the poles nearest the post fall outside the right edge.
  c02  the cradle: the javelin 30 m long and 3.4 m across, on its tail; forty
       paces (30 m) out to whoever stands; the stand's break 5,630 m on.
  c02-camp  the ground where the camp stood, thirty metres off the last pole
       (at 0, 0); 1,201 poles to the stand's edge, 3,600 m. Two of the people
       of the stand are on the last pole and the one behind it, fore ends
       toward the camp (the chapter): a body near a metre long, carried level
       at the height of the hold, one turn round the pole.
"""
import bpy, math, random, sys
from mathutils import Vector

which, out = sys.argv[sys.argv.index('--') + 1:][:2]
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
random.seed(7)


def mat(name, rgb, rough=.9):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    return m


ROCK, STEM = mat('rock', (.46, .44, .43)), mat('stem', (.085, .07, .062))
POLE, CORD = mat('pole', (.2, .16, .13)), mat('cord', (.33, .28, .23))
GREEN, OLIVE = mat('green', (.17, .2, .165)), mat('olive', (.075, .085, .045))
SKIN, HAIR, GREY = mat('skin', (.45, .29, .21)), mat('hair', (.02, .016, .014)), mat('greyhair', (.45, .44, .43))
KIT, SHEET, HULL = mat('kit', (.27, .27, .28)), mat('sheet', (.5, .5, .48)), mat('hull', (.42, .43, .44), .6)
DARK = mat('dark', (.05, .05, .055))


def put(m):
    bpy.context.object.data.materials.append(m); return bpy.context.object


def tube(a, b, r, m, r2=None):
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=r, radius2=r if r2 is None else r2, depth=d.length, location=(a + b) / 2)
    o = put(m); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); return o


def ball(c, s, m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, location=c); o = put(m); o.scale = s
    bpy.ops.object.shade_smooth(); return o


def box(c, s, m, yaw=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c, rotation=(0, 0, yaw)); o = put(m); o.scale = s; return o


def person(x, y, yaw, cloth, hair, h=1.7, tail=False, hold=None, reach=None, stride=0):
    """yaw: degrees clockwise from +Y (toward the stand). hold: right hand to the face."""
    k, t = h / 1.7, math.radians(-yaw)
    def P(a, b, c): return (x + k * (a * math.cos(t) - b * math.sin(t)), y + k * (a * math.sin(t) + b * math.cos(t)), k * c)
    for s in (-1, 1):
        tube(P(.1 * s, stride * s, .05), P(.09 * s, 0, .86), .065 * k, cloth, .085 * k)
        ball(P(.1 * s, .05 + stride * s, .04), (.05, .13, .045), DARK).rotation_euler = (0, 0, t)
        elbow, hand = P(.27 * s, .02, 1.1), P(.25 * s, .07, .84)
        if s == 1 and hold: elbow, hand = P(.33, .12, 1.18), P(.17, .24, 1.42)
        if s == 1 and reach: elbow, hand = P(.3, .16, 1.1), reach
        tube(P(.2 * s, 0, 1.38), elbow, .055 * k, cloth, .048 * k); tube(elbow, hand, .048 * k, cloth, .034 * k)
        ball(hand, (.04, .04, .055), SKIN)
        if s == 1 and hold: ball(P(.14, .3, 1.45), (.07, .05, .06), KIT)
    o = ball(P(0, 0, 1.15), (.2, .13, .34), cloth); o.rotation_euler = (0, 0, t)
    ball(P(0, .01, 1.57), (.085, .1, .12), SKIN).rotation_euler = (0, 0, t)
    ball(P(0, -.02, 1.6), (.093, .1, .11), hair).rotation_euler = (0, 0, t)
    if tail: ball(P(0, -.13, 1.5), (.04, .045, .06), hair)
    box(P(0, -.15, 1.24), (.22, .035, .28), KIT, t)


def ground():
    bpy.ops.mesh.primitive_plane_add(size=40000); put(ROCK)
    for _ in range(40):     # worn slabs' cracks, for the eye's sense of distance only
        x, y = random.uniform(-60, 60), random.uniform(-10, 120) - (60 if which != 'c01' else 14)
        a = random.uniform(-.5, .5)
        for _ in range(6):
            L = random.uniform(1, 4); x2, y2 = x + L * math.cos(a), y + L * math.sin(a)
            tube((x, y, 0), (x2, y2, 0), .025, DARK); x, y, a = x2, y2, a + random.uniform(-.7, .7)


def stand(d, h=50):
    box((0, d + 60, h / 2), (30000, 120, h), STEM)


def camera(loc, half, yaw, shift):
    c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); S.collection.objects.link(o); S.camera = o
    o.location = loc; o.rotation_euler = (math.radians(90), 0, math.radians(-yaw))
    c.sensor_width = 36; c.lens = 18 / math.tan(math.radians(half)); c.shift_y = shift; c.clip_end = 60000


def sky(rgb, strength, sun=None):
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (*rgb, 1); w.node_tree.nodes['Background'].inputs[1].default_value = strength
    if sun:
        l = bpy.data.lights.new('s', 'SUN'); l.energy = sun[0]; l.angle = .03
        o = bpy.data.objects.new('s', l); S.collection.objects.link(o); o.rotation_euler = [math.radians(v) for v in sun[1]]


ground()
if which == 'c01':
    stand(1680)
    for i in range(-1, 200):
        y = 3 * i
        fine = y < 150
        tube((0, y, 0), (random.uniform(-.03, .03), y, 3.3), .07, POLE, .06)
        tube((0, y, 2), (0, y + 3, 2), .012, CORD)
        if fine:
            for a in (90, 210, 330):
                f = (2 * math.cos(math.radians(a + 90 * (i % 2))), y + 2 * math.sin(math.radians(a + 90 * (i % 2))), .06)
                tube((0, y, 2.9), f, .008, CORD); box(f, (.32, .24, .1), ROCK, a)
    box((-6.1, .1, .006), (1.1, 1.1, .012), SHEET, .1)                      # the sheet the mark is on
    person(-6, 0, 42, GREEN, HAIR, 1.66, hold=True)                         # Maalouf
    person(-8.1, 1.3, 38, OLIVE, GREY, 1.78)                                # Strozzi
    person(-7.35, -1.7, 38, GREEN, HAIR, 1.62, tail=True)                   # Vantry
    person(-10.1, -.4, 35, GREEN, HAIR, 1.7)                                # Nakagawa
    # the post: a low screen, open toward the line, four seats, bottles
    box((-13.2, 2.2, .62), (.04, 2.6, 1.15), SHEET, 0); box((-12.5, 3.5, .62), (1.4, .04, 1.15), SHEET, 0)
    for x, y in ((-12.1, .6), (-11.7, 1.6), (-12.3, 2.4), (-11.5, 2.7)):
        box((x, y, .42), (.38, .34, .03), KIT, .6)
        for a in (-.14, .14): tube((x + a, y - .12, 0), (x + a, y + .12, .42), .012, KIT); tube((x + a, y + .12, 0), (x + a, y - .12, .42), .012, KIT)
    for i in range(6): tube((-12.75 + .13 * i, 3.2, 0), (-12.75 + .13 * i, 3.2, .3), .05, KIT)
    camera((-8.5, -14, 1.62), 22, -3, .06)
    sky((.36, .43, .55), .55)
elif which == 'c02-ground':     # the plate that lentane-camp-line.py's line is set into: 3,240 px of focal length at 2,752 wide
    stand(3650); two = sys.argv[-1] == '2'
    if two: person(4.9, 18.4, -24, GREEN, HAIR, 1.7, stride=.2)
    else: person(3.3, 14.6, -34, GREEN, HAIR, 1.7, stride=.22)
    camera((0, 0, 1.62), 23.01, 0, .055)
    sky((.72, .78, .86), .8, (2.2, (24, 0, 60)))
elif which.startswith('c02-camp'):
    wide = which.endswith('wide')
    stand(3600)
    for i in [*range(250), *range(250, 1201, 5)]:       # past 750 m a pole is a few pixels high: one in five
        y = 3 * i
        tube((0, y, 0), (random.uniform(-.04, .04), y, 3.3), .07, POLE, .055)
        if y < 30: tube((0, y, 2), (0, y + 3, 2), .007, CORD)       # farther off a cord is well under a pixel
        if y < 9:
            for a in (90, 210, 330):
                a += 60 * (i % 2); f = (1.9 * math.cos(math.radians(a)), y + 1.9 * math.sin(math.radians(a)), .07)
                tube((0, y, 2.9), f, .008, CORD); box(f, (.34, .24, .13), ROCK, a)
    for y in (0, 3):        # the two on the last poles
        d = Vector((4, -29 - y, 0)).normalized(); c = Vector((0, y, 2.05)) + d * .62
        o = ball(c, (.21, .5, .23), STEM); o.rotation_euler = (0, 0, math.atan2(-d.x, d.y))
        bpy.ops.mesh.primitive_torus_add(location=(0, y, 2.0), major_radius=.13, minor_radius=.075); put(STEM)
        tube(c + Vector((0, 0, .1)), (.03, y, 2.75), .055, STEM)
    if wide: person(19.5, -23, -40, GREEN, HAIR, 1.7); camera((17, -44, 1.62), 25, -6, .1)
    else: person(7.6, -28.3, -30, GREEN, HAIR, 1.7, stride=.22); camera((6.5, -40, 1.62), 25, 1, .08)
    sky((.72, .78, .86), .8, (2.2, (24, 0, 60)))
else:
    stand(5630)
    # the javelin: one lofted, winged body, flat-bellied, on its tail; z up the body, +x its belly
    jx, jy, turn = -9.0, 0.0, math.radians(-28)
    sec = [(0, 1.5, 1.35), (2, 1.65, 1.5), (8, 1.7, 1.6), (16, 1.65, 1.55), (22, 1.58, 1.48), (26, 1.35, 1.25), (28.4, 1.0, .95), (29.5, .6, .6), (30, .05, .05)]
    vs, fs, N, base = [], [], 32, 1.4
    def J(x, y, z): return (jx + x * math.cos(turn) - y * math.sin(turn), jy + x * math.sin(turn) + y * math.cos(turn), z + base)
    for z, w, d in sec:
        for i in range(N):
            a = 2 * math.pi * i / N
            vs.append(J(min(d * math.cos(a), .62 * d), w * math.sin(a), z))
    for r in range(len(sec) - 1):
        for i in range(N): fs.append((r * N + i, r * N + (i + 1) % N, (r + 1) * N + (i + 1) % N, (r + 1) * N + i))
    fs.append(tuple(range(N)))
    me = bpy.data.meshes.new('j'); me.from_pydata(vs, [], fs); o = bpy.data.objects.new('j', me); S.collection.objects.link(o); me.materials.append(HULL)
    for p in me.polygons: p.use_smooth = True
    for s in (-1, 1):       # wings blended along most of the length, narrow at the shoulder, widest at the tail
        pts = [(21, 1.35), (12, 2.3), (3, 4.4), (.6, 4.6), (.6, 1.2)]
        v = [J(.75 + e, s * y, z) for e in (-.14, .14) for z, y in pts]; n = len(pts)
        f = [tuple(range(n)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
        me = bpy.data.meshes.new('w'); me.from_pydata(v, [], f); o = bpy.data.objects.new('w', me); S.collection.objects.link(o); me.materials.append(HULL)
    for y in (-.75, .75): tube(J(0, y, 0), J(0, y, -.7), .38, DARK, .55)
    # the cradle: a low frame hinged under the belly, its feet flat on the rock
    for s in (-1, 1):
        tube(J(1.15, 1.0 * s, -1.25), J(1.15, 1.0 * s, 10), .14, KIT); tube(J(1.2, 1.0 * s, 8.5), J(6.0, 2.2 * s, -1.25), .12, KIT)
        tube(J(-2.6, 2.4 * s, -1.25), J(6.0, 2.2 * s, -1.25), .13, KIT)
        for x in (-2.6, 6.0): 
            c = J(x, (2.4 if x < 0 else 2.2) * s, -1.32); tube(c, (c[0], c[1], 0), .5, KIT)
    for x in (-2.6, 1.15, 6.0): tube(J(x, -2.3, -1.25), J(x, 2.3, -1.25), .12, KIT)
    # the horn on its feet beside the cradle, its bell toward the end of the line; Vantry and Maalouf listen
    near = which.startswith('c02-near')
    hx, hy = (3.6, -11.0) if near else (6.0, -26.0)
    tube((hx, hy + .35, .95), (hx + .02, hy + 1.2, 1.0), .05, DARK, .24); box((hx, hy + .1, .92), (.26, .4, .3), KIT)
    for a, b in ((-.25, 0), (.25, 0), (0, .8)): tube((hx, hy + .3, .9), (hx + a, hy + .2 + b, 0), .02, KIT)
    tube((hx, hy, 1.0), (hx - .1, hy - .42, 1.1), .018, KIT)
    person(hx - .75, hy - .35, 6, GREEN, HAIR, 1.62, tail=True)             # Vantry
    person(hx + 1.15, hy - .1, -4, GREEN, HAIR, 1.66)                       # Maalouf
    person(-1.5 if near else 1.5, 30, 0, OLIVE, GREY, 1.78)                                   # Strozzi, forty paces out
    tube((13.6, -9, 1.35), (13.5, -8.2, 1.37), .09, KIT)                    # the long lens on its legs
    for a in (90, 210, 330): tube((13.55, -8.6, 1.3), (13.55 + .42 * math.cos(math.radians(a)), -8.6 + .42 * math.sin(math.radians(a)), 0), .018, KIT)
    camera(*(((.5, -25, 1.62), 30, 1, .13) if near else ((3.0, -70, 1.62), 27.9, 0, .19)))
    sky((.55, .7, .95), .75, (2.6, (33, 0, 118)))

bpy.context.view_layer.update()
if which == 'c02-near-plate':      # the figures and the horn stand to the right of the cradle, or far out in front
    for o in list(S.objects):
        if o.type == 'MESH' and len(o.data.materials) and o.data.materials[0].name != 'rock' and o.dimensions.x < 1000:
            c = sum((o.matrix_world @ Vector(v) for v in o.bound_box), Vector()) / 8
            if c.x > 1 and c.y < 5 and o.data.materials[0].name != 'hull' and (Vector((c.x, c.y)) - Vector((hx + .2, hy))).length < 3 or c.y > 25 and c.y < 40: bpy.data.objects.remove(o)
            elif (Vector((c.x, c.y)) - Vector((13.55, -8.6))).length < 2: bpy.data.objects.remove(o)
S.render.engine = 'CYCLES'; S.cycles.samples = 24; S.cycles.use_denoising = True; S.cycles.device = 'CPU'
S.view_settings.view_transform = 'Standard'
S.render.resolution_x, S.render.resolution_y = 2752, 1536; S.render.resolution_percentage = 60
S.render.filepath = out; bpy.ops.render.render(write_still=True)
