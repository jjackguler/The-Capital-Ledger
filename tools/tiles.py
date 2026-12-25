# The wire's tile set: one object per desk, seen from above, one ground colour each.
# python3 tiles.py <name|all> <quality 0..1>
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import bmesh
R = math.radians
PX = 760
RED, BLUSH, INK, CREAM, GREEN, DEEP, ICE, YELLOW = '#E2391B', '#FFD9CE', '#17100E', '#FFF1DC', '#1F8A63', '#0F3A52', '#BFDDEC', '#FFB21F'


def stage(ground, S, q, look=(0, 0, 0), tilt=16, rough=.85, sun_e=3.1, fill=.55):
    s = reset(int(PX * q), int(PX * q), int(32 + 80 * q), view='Standard', look='None')
    bpy.ops.mesh.primitive_plane_add(size=80); add(bpy.context.object, mat('ground', ground, rough))
    world('#ffe9dc', fill); sun((R(50), 0, R(-128)), sun_e, .012, '#fff1de')
    d = S * 200 / 36; t = R(tilt)
    cam((look[0], look[1] - d * math.sin(t), look[2] + d * math.cos(t)), look, lens=200)
    bpy.context.scene.camera.data.clip_end = 500
    return s


def tor(R0, r0, loc, m, rot=(0, 0, 0), seg=64, mseg=16):
    bpy.ops.mesh.primitive_torus_add(major_radius=R0, minor_radius=r0, location=loc, rotation=rot, major_segments=seg, minor_segments=mseg)
    o = bpy.context.object; bpy.ops.object.shade_smooth(); return add(o, m)


def cone(r1, r2, h, loc, m, v=64, cap=True, rot=(0, 0, 0), flat=False):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r1, radius2=r2, depth=h, location=loc, rotation=rot, end_fill_type='NGON' if cap else 'NOTHING')
    o = bpy.context.object
    if not flat: bpy.ops.object.shade_smooth_by_angle(angle=.6)
    return add(o, m)


def rod(a, b, rr, m, v=16):
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cylinder_add(radius=rr, depth=d.length, location=(a + b) / 2, vertices=v); o = bpy.context.object
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); bpy.ops.object.shade_smooth_by_angle(angle=.6); return add(o, m)


def settle(o, loc=(0, 0), rot=(0, 0, 0)):
    """Rotate a joined object, then drop it so its lowest point rests on the ground."""
    o.rotation_euler = rot; o.location = (loc[0], loc[1], 0); bpy.context.view_layer.update()
    o.location.z -= min((o.matrix_world @ v.co).z for v in o.data.vertices); return o


def roads(q):
    stage(YELLOW, 1.14, q, look=(.19, -.17, 0))
    red = mat('red', RED, .42); white = mat('white', '#F7F3EA', .3); black = mat('black', '#1A1A1A', .6)
    H, r0, r1 = .70, .155, .03
    rad = lambda z: r0 + (r1 - r0) * z / H
    box(.40, .40, .04, (0, 0, .02), black, .05, seg=5)
    cone(r0, r1, H, (0, 0, .04 + H / 2), red)
    for a, b in ((.20, .33), (.43, .52)):
        cone(rad(a) + .003, rad(b) + .003, b - a, (0, 0, .04 + (a + b) / 2), white, cap=False)
    cyl(r1, .012, (0, 0, .04 + H), red)


def weather(q):
    stage(ICE, 1.86, q, look=(.15, -.29, 0), rough=.6)
    red = mat('red', RED, .5); dark = mat('dark', '#1B1B1B', .4, .3); wood = mat('wood', '#3B2416', .4); steel = mat('steel', '#B8BCC0', .3, 1); seam = mat('seam', '#A92812', .5)
    P = []
    me = bpy.data.meshes.new('canopy'); bm = bmesh.new(); N = 8; rim = []; apex = bm.verts.new((0, 0, 0))
    # eight gores, each sagging a little between the ribs
    K = 6
    for i in range(N):
        a0 = i * 2 * math.pi / N; a1 = (i + 1) * 2 * math.pi / N; prev = None
        for k in range(K + 1):
            a = a0 + (a1 - a0) * k / K; sag = 1 - .055 * math.sin(math.pi * k / K)
            v = bm.verts.new((.58 * sag * math.cos(a), .58 * sag * math.sin(a), -.20 - .02 * math.sin(math.pi * k / K)))
            if prev: bm.faces.new((apex, prev, v))
            prev = v
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0005); bm.normal_update(); bm.to_mesh(me); bm.free()
    c = bpy.data.objects.new('canopy', me); bpy.context.collection.objects.link(c); bpy.context.view_layer.objects.active = c
    c.modifiers.new('s', 'SOLIDIFY').thickness = .006; add(c, red); P.append(c)
    for i in range(N):
        a = i * 2 * math.pi / N; P.append(rod((0, 0, -.004), (.58 * math.cos(a), .58 * math.sin(a), -.204), .0045, seam, 8))
        P.append(sph(.011, (.585 * math.cos(a), .585 * math.sin(a), -.205), dark))
    P.append(rod((0, 0, .07), (0, 0, -.74), .008, steel)); P.append(cone(.012, .004, .07, (0, 0, .045), dark, 16))
    P.append(rod((0, 0, -.72), (0, 0, -.86), .016, wood))
    P.append(tor(.045, .016, (.045, 0, -.86), wood, (R(90), 0, 0), 32, 12))
    o = join(P, 'umbrella'); settle(o, (0, 0), (R(52), 0, R(152)))


def safety(q):
    stage(BLUSH, .92, q, look=(.07, -.05, 0))
    white = mat('white', '#F8F5EE', .38); red = mat('red', RED, .45); grey = mat('grey', '#B9B6AF', .35, .6); dark = mat('dark', '#2A2725', .5)
    P = [box(.40, .30, .145, (0, 0, .0725), white, .035, seg=6), box(.404, .304, .006, (0, 0, .098), grey, .001),
         box(.17, .052, .008, (0, 0, .147), red, .003), box(.052, .17, .0086, (0, 0, .1473), red, .003),
         box(.13, .028, .03, (0, -.158, .10), dark, .01, seg=4)]
    for x in (-.12, .12): P.append(box(.04, .014, .05, (x, -.153, .10), grey, .004))
    o = join(P, 'kit'); settle(o, (0, 0), (0, 0, R(-17)))


def cityhall(q):
    stage(CREAM, .66, q, look=(.05, -.035, 0))
    wood = mat('wood', '#4A2A17', .3, grain=60); brass = mat('brass', RED, .35); dark = mat('dark', '#2E1A0F', .3)
    P = [cyl(.043, .14, (0, 0, .043), wood, (0, R(90), 0), 48)]
    for x in (-.048, .048): P.append(cyl(.0445, .014, (x, 0, .043), brass, (0, R(90), 0), 48))
    P.append(cone(.016, .011, .27, (0, -.155, .043), wood, 32, rot=(R(90), 0, 0))); P.append(sph(.018, (0, -.292, .043), wood))
    o = join(P, 'gavel'); settle(o, (-.03, .01), (0, 0, R(-38)))
    cyl(.075, .028, (.15, .11, .014), dark, v=64); tor(.062, .006, (.15, .11, .028), wood)


def waste(q):
    stage(GREEN, 1.0, q, look=(.09, -.06, 0))
    black = mat('black', '#1C1C1C', .55); paper = mat('paper', '#EFE9DA', .8); news = mat('news', '#CFC9BB', .8); card = mat('card', '#B58A5A', .8); red = mat('red', RED, .5)
    sx, sy, sz, t = .52, .40, .30, .018; P = []
    P += [box(sx, t, sz, (0, -sy / 2, sz / 2), black, .006), box(sx, t, sz, (0, sy / 2, sz / 2), black, .006), box(t, sy, sz, (-sx / 2, 0, sz / 2), black, .006), box(t, sy, sz, (sx / 2, 0, sz / 2), black, .006), box(sx, sy, t, (0, 0, t / 2), black, .004)]
    P += [box(sx + .03, .03, .022, (0, -sy / 2, sz), black, .008), box(sx + .03, .03, .022, (0, sy / 2, sz), black, .008), box(.03, sy + .03, .022, (-sx / 2, 0, sz), black, .008), box(.03, sy + .03, .022, (sx / 2, 0, sz), black, .008)]
    random.seed(3)
    for i in range(9):
        P.append(box(.30, .22, .012, (-.08 + random.uniform(-.02, .02), random.uniform(-.05, .05), .10 + i * .014), paper if i % 3 else news, .004, (0, 0, random.uniform(-.25, .25))))
    P.append(box(.012, .30, .24, (.20, 0, .15), card, .003, (0, R(9), 0))); P.append(box(.012, .28, .20, (.17, .01, .13), card, .003, (0, R(14), 0)))
    P.append(box(.05, .16, .23, (.105, -.06, .14), red, .006, (0, R(-6), R(8))))
    for k, y in enumerate((-.13, .13)): P.append(cyl(.03, .26, (-.02 + k * .05, y, .245), news, (0, R(90), R(12 - k * 30)), 24))
    o = join(P, 'box'); settle(o, (0, 0), (0, 0, R(14)))


def water(q):
    stage(DEEP, 1.12, q, look=(.07, -.05, 0), rough=.7)
    white = mat('white', '#F6F2E8', .45); red = mat('red', RED, .45); rope = mat('rope', '#E6DCC6', .8)
    o = tor(.30, .078, (0, 0, .078), white, seg=96, mseg=24); o.data.materials.append(red)
    for p in o.data.polygons:
        a = (math.degrees(math.atan2(p.center.y, p.center.x)) + 360 + 16) % 90
        if a < 32: p.material_index = 1
    o.rotation_euler = (0, 0, R(45 - 16 + 16))
    tor(.392, .008, (0, 0, .078), rope, seg=96, mseg=10)
    for k in range(4):
        a = R(45 + 90 * k); x, y = math.cos(a), math.sin(a)
        rod((x * .30, y * .30, .078), (x * .392, y * .392, .078), .007, rope, 10)


def community(q):
    stage(RED, 1.62, q, look=(.20, -.17, 0))
    white = mat('white', '#F8F4EA', .55); roof = mat('roof', '#EFE9DC', .7); pane = mat('pane', '#23303A', .2); door = mat('door', '#F8F4EA', .4); dark = mat('dark', '#1B1B1B', .5)
    P = [box(.72, .50, .36, (0, 0, .18), white, .004)]
    me = bpy.data.meshes.new('roof'); bm = bmesh.new(); X, Y, z0, z1 = .42, .31, .36, .66
    v = [bm.verts.new(c) for c in ((-X, -Y, z0), (X, -Y, z0), (X, Y, z0), (-X, Y, z0), (-X, 0, z1), (X, 0, z1))]
    for f in ((0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)): bm.faces.new([v[i] for i in f])
    bm.normal_update(); bm.to_mesh(me); bm.free(); r = bpy.data.objects.new('roof', me); bpy.context.collection.objects.link(r); add(r, roof); P.append(r)
    P += [box(.09, .09, .30, (.20, .14, .62), dark, .004)]
    P += [box(.11, .012, .20, (-.20, -.252, .10), dark, .003), box(.13, .012, .13, (.14, -.252, .20), pane, .002), box(.20, .10, .012, (-.20, -.31, .006), white, .003)]
    o = join(P, 'house'); settle(o, (0, 0), (0, 0, R(22)))


def arts(q):
    stage(INK, .98, q, look=(.07, -.05, 0), rough=.6)
    red = mat('red', RED, .28, .15); head = mat('head', '#F3EDE0', .65); chrome = mat('chrome', '#D5D8DB', .22, 1); wood = mat('wood', '#D9B88A', .45)
    h = .15
    cyl(.20, h, (0, 0, h / 2 + .012), red, v=96); cyl(.196, .006, (0, 0, h + .013), head, v=96)
    for z in (.014, h + .012): tor(.203, .009, (0, 0, z), chrome, seg=96, mseg=12)
    for k in range(8):
        a = k * math.pi / 4 + .2; x, y = math.cos(a) * .205, math.sin(a) * .205
        box(.022, .03, .06, (x, y, h / 2 + .012), chrome, .006, (0, 0, a)); rod((x, y, .02), (x, y, h + .006), .0035, chrome, 8)
    z = h + .026
    for s in (-1, 1):
        a = R(90 + s * 24); dx, dy = math.cos(a), math.sin(a); c = (s * .03, -.03)
        o = cone(.0085, .0055, .40, (c[0], c[1], z), wood, 16, rot=(R(90), 0, a - R(90)))
        sph(.0095, (c[0] + dx * .205, c[1] + dy * .205, z), wood, (1.5, 1, 1))


ALL = dict(roads=roads, weather=weather, safety=safety, cityhall=cityhall, waste=waste, water=water, community=community, arts=arts)
if __name__ == '__main__':
    which, q = sys.argv[1], float(sys.argv[2])
    for name in (ALL if which == 'all' else which.split(',')):
        ALL[name](q); os.makedirs('r', exist_ok=True); render(f'r/tile_{name}{"" if q >= 1 else "_t"}.png')
