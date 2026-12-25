#!/usr/bin/env python3
"""Add-on parts that push into the flush roof socket every car carries.

    python3 shared/addons/addons.py        # writes build/addons/*.stl and shared/addons/exports/

Rules for an add-on: one peg from garage.mount_peg(), a flat top so it prints upside down with no supports, and no
edge thinner than 1.4 mm as printed. Like the cars, add-ons are drawn at master size and built at garage.SCALE. At that size
every one of them fits the small-parts cylinder, so they are for children of three and over (docs/design-rules.md).
Coordinates: peg centred on the origin, z=0 is the car roof, +x is the front of the car.
"""
import json, math, os, shutil, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'shared'))
from garage import CS, M, SCALE, box, m3, mount_peg, poly, save  # noqa: E402


LEAN = 0.84          # a recess in the flat top narrows this much per mm of depth, so its walls stand 50 degrees and print over nothing
SIDE_LEAN = 1.25     # and one in a side face this much, for the same reason
EDGE, EDGE_H = 0.8, 1.0     # every top edge is broken: 0.8 in, 1.0 down


def slab(pts_lo, pts_hi, z0, z1):
    return M.hull_points([(x, y, z0) for x, y in pts_lo] + [(x, y, z1) for x, y in pts_hi])


def r4(a, b, x=0.0, y=0.0):
    return [(x + a, y + b), (x + a, y - b), (x - a, y - b), (x - a, y + b)]


def oct4(a, b, c):     # rectangle 2a x 2b with corners cut by c
    return [(a, b - c), (a - c, b), (-a + c, b), (-a, b - c), (-a, -b + c), (-a + c, -b), (a - c, -b), (a, -b + c)]


def ring(r, n, x=0.0, y=0.0, turn=0.0):
    return [(x + r * math.cos(turn + i * 2 * math.pi / n), y + r * math.sin(turn + i * 2 * math.pi / n)) for i in range(n)]


def outline(cs):
    return [tuple(p) for p in cs.to_polygons()[0]]


def cap(pts, z0, z1):
    """A convex outline standing up to the flat top at z1, its top edge broken."""
    return slab(pts, pts, z0, z1 - EDGE_H) + slab(pts, outline(poly(pts).offset(-EDGE, m3.JoinType.Miter)), z1 - EDGE_H, z1)


def dent(pts, z, d=1.2):
    """A recess in the flat top at z, `d` deep or as deep as its leaning walls allow before they meet."""
    top = poly(pts)
    while top.offset(-d * LEAN, m3.JoinType.Miter).area() < 0.05:
        d *= 0.9
    return slab(outline(top.offset(0.4 * LEAN, m3.JoinType.Miter)), outline(top.offset(-d * LEAN, m3.JoinType.Miter)), z + 0.4, z - d)


def side_dent(pts, x, d=1.0):
    """A recess (y, z) in the front face at x (or in the rear face, for a negative x)."""
    cs, s = poly(pts), 1 if x > 0 else -1
    while cs.offset(-d * SIDE_LEAN, m3.JoinType.Miter).area() < 0.05:
        d *= 0.9
    at = lambda c, px: [(px, y, z) for y, z in outline(c)]
    return M.hull_points(at(cs.offset(0.3 * SIDE_LEAN, m3.JoinType.Miter), x + 0.3 * s) + at(cs.offset(-d * SIDE_LEAN, m3.JoinType.Miter), x - d * s))


def rect(y0, y1, z0, z1):
    return [(y0, z0), (y1, z0), (y1, z1), (y0, z1)]


def join(parts):
    return M.batch_boolean(list(parts), m3.OpType.Add)


# Each add-on returns (solid, lit): lit is the set of recesses that take the second colour, or None.
def cargo():        # roof box: a tub that widens to a flat lid
    box_ = slab(oct4(22, 14, 5), oct4(25, 17, 6), 0, 4.2) + cap(oct4(25, 17, 6), 4.2, 10.5)
    return box_, join([dent(rect(-17, 17, y - 1.3, y + 1.3), 10.5) for y in (-8.5, 0, 8.5)] + [side_dent(rect(y - 2, y + 2, 5.6, 8.8), 25) for y in (-5.5, 5.5)])


def rack():         # slatted roof deck
    deck = slab(oct4(21, 15, 3), oct4(23, 17, 4), 0, 2.6) + cap(oct4(23, 17, 4), 2.6, 6)
    for x in (-18, -11.5, 8, 14.5):
        deck -= box(x, x + 3.5, -12.6, 12.6, -1, 12)          # slots right through, so nothing bridges when printed flat top down
    return deck, None


def lights():       # rally light bar, four lamps facing forward
    pod = slab(oct4(12.5, 18.5, 2), oct4(15, 22, 3), 0, 4.4) + cap(oct4(15, 22, 3), 4.4, 12.0)
    for y in (-10.4, 0, 10.4):                                 # grooves over the top set the lamps apart
        pod -= dent(rect(-20, 20, y - 1.2, y + 1.2), 12.0, 1.6)
    lit = [side_dent(ring(3.7, 6, y, 7.6), 15, 1.8) for y in (-15.4, -5.2, 5.2, 15.4)]
    return pod, join(lit + [dent(rect(-9, 9, y - 1.3, y + 1.3), 12.0, 1.0) for y in (-15.4, -5.2, 5.2, 15.4)])


def surf():         # surfboard
    def plan(d):
        return outline(CS.batch_hull([CS.circle(10 - d, 24).translate([-25, 0]), CS.circle(8 - d, 20).translate([28, 0])]))
    return slab(plan(1.2), plan(0), 0, 1.5) + slab(plan(0), plan(0), 1.5, 3.4), dent([(-32, -1.3), (33, -1.0), (33, 1.0), (-32, 1.3)], 3.4, 0.9)


def drone():        # quadcopter: four guarded rotors round a flat hull, all flush on top
    zt, arm = 10.0, 15.0
    hull = slab(oct4(8, 5.6, 2), oct4(13, 7, 3), 0, 4.6) + cap(oct4(13, 7, 3), 4.6, zt)
    lit = [dent(ring(2.7, 6), zt, 1.0), side_dent(rect(-3, 3, 5.2, 8.4), 13)]
    for sx in (1, -1):
        for sy in (1, -1):
            cx, cy = sx * arm, sy * 13.4
            a = math.atan2(cy, cx)
            w = [(-2 * math.sin(a), 2 * math.cos(a)), (2 * math.sin(a), -2 * math.cos(a))]
            hull += cap([w[0], w[1], (cx + w[1][0], cy + w[1][1]), (cx + w[0][0], cy + w[0][1])], 5.2, zt)
            guard = slab(ring(7.2, 16, cx, cy), ring(8.4, 16, cx, cy), 4.6, 6.0) + cap(ring(8.4, 16, cx, cy), 6.0, zt)
            hole = poly(ring(5.8, 16, cx, cy)).extrude(30).translate([0, 0, -10])
            blades = join([cap(outline(poly(r4(7.0, 1.2)).rotate(math.degrees(a) + q).translate([cx, cy])), 6.0, zt) for q in (0, 90)] + [cap(ring(2.8, 8, cx, cy), 5.4, zt)])
            hull = hull - hole + (guard - hole) + blades
            lit.append(dent(ring(1.7, 8, cx, cy), zt, 1.0))
    return hull, join(lit)


def boosters():     # twin jet pods, side by side
    zt, pods, lit = 13.4, [], []
    def cut(r, zb, x, top=zt):
        m = (zb + zt) / 2
        return [(x, y, z) for y, z in ((-r / 2, zb), (r / 2, zb), (r, m), (r / 2, top), (-r / 2, top), (-r, m))]
    for s in (1, -1):
        body = M.hull_points(cut(7.4, 0.6, -15) + cut(7.4, 0.6, 15)) + M.hull_points(cut(7.4, 0.6, 15) + cut(6.2, 2.4, 16.4, zt - 1.8)) \
            + M.hull_points(cut(7.4, 0.6, -15) + cut(6.2, 2.4, -16.6, zt - 2.0)) + M.hull_points(cut(6.2, 2.4, -16.6, zt - 2.0) + cut(6.2, 2.4, -19.6, zt - 2.0))
        pods.append(body.translate([0, s * 6.9, 0]))
        lit += [side_dent(ring(3.4, 6, s * 6.9, 6.8), -19.6, 2.2), dent([(-11, s * 6.9 - 1.5), (9, s * 6.9 - 1.5), (11, s * 6.9), (9, s * 6.9 + 1.5), (-11, s * 6.9 + 1.5)], zt, 1.0)]
        lit += [side_dent(ring(3.8, 6, s * 6.9, 7.0), 16.4, 2.2)]
    return join(pods) + slab(r4(9, 6.4), r4(9, 6.4), 0, 6), join(lit)


def radar():        # a flat radar disc on a short mast
    zt = 10.0
    disc = slab(oct4(9, 5.6, 2), oct4(9, 5.6, 2), 0, 5) + slab(ring(10, 24), ring(17, 24), 3.4, 7.0) + cap(ring(17, 24), 7.0, zt)
    seg = [(a, a + math.pi / 6 - 0.16) for a in [i * math.pi / 6 for i in range(12)]]
    lit = [dent([(13.4 * math.cos(a), 13.4 * math.sin(a)), (13.4 * math.cos(b), 13.4 * math.sin(b)), (10.8 * math.cos(b), 10.8 * math.sin(b)), (10.8 * math.cos(a), 10.8 * math.sin(a))], zt) for a, b in seg]
    return disc, join(lit + [dent(ring(4, 6), zt, 1.0)])


def cooler():       # battery cooler with a big fan
    zt = 11.0
    unit = slab(oct4(13, 9.6, 3), oct4(16, 13, 4), 0, 3.0) + cap(oct4(16, 13, 4), 3.0, zt)
    lit = []
    for i in range(7):                                         # seven swept fan blades
        c = i * 2 * math.pi / 7
        p = [(r * math.cos(c + a), r * math.sin(c + a)) for r, a in ((3.6, -0.34), (6.6, -0.30), (9.8, -0.18), (9.8, 0.36), (6.6, 0.26), (3.6, 0.34))]
        lit.append(dent(outline(CS.batch_hull([poly(p)])), zt, 1.6))
    lit += [side_dent(rect(-8, 8, z, z + 2.0), x) for z in (4.0, 6.8) for x in (16, -16)]
    return unit, join(lit)


def beacon():       # rescue light bar: two ribbed lamps either side of a control box
    zt = 9.6
    bar = slab(oct4(6.6, 16, 2), oct4(8.4, 20, 2.4), 0, 2.8) + cap(oct4(8.4, 20, 2.4), 2.8, zt)
    for y in (-5.6, 5.6):
        bar -= dent(rect(-12, 12, y - 1.5, y + 1.5), zt, 1.8)
    lit = [dent(rect(x - 1.4, x + 1.4, *sorted((s * 8.4, s * 17.4))), zt) for s in (1, -1) for x in (-4.2, 0, 4.2)]
    lit += [side_dent(rect(*sorted((s * 8.0, s * 17.0)), 3.6, 7.4), x) for s in (1, -1) for x in (8.4, -8.4)]
    return bar, join(lit)


def wing():         # race wing on a swept post
    zt = 12.0
    post = slab(oct4(9, 6.6, 2), oct4(9, 6.6, 2), 0, 1.0) + M.hull_points([(x, y, 1.0) for x, y in oct4(9, 6.6, 2)] + [(x, y, 9.4) for x, y in r4(4.4, 3.2, -2.2)])
    blade = join([M.hull_points([(x, y, z) for x, z in ((8, 9.6), (8, 10.8), (7.2, zt), (-9.2, zt), (-10, 11.0), (-10, 8.8), (-2, 7.6), (3, 7.8)) for y in (-22, 22)])])
    ends = join(M.hull_points([(x, s * 21.6, z) for x, z in ((9, 8), (9, 11), (8.2, zt), (-11.2, zt), (-12, 11), (-12, 6.4), (-9.6, 4.6), (2, 4.6))]
                              + [(x, s * 23.8, z) for x, z in ((9, 8), (9, 11), (8.2, zt), (-11.2, zt), (-12, 11), (-12, 6.4), (-9.6, 4.6), (2, 4.6))]) for s in (1, -1))
    return post + blade + ends, join(dent(rect(x - 1.4, x + 1.4, -18, 18), zt) for x in (2.4, -5.0))


def spare():        # spare wheel lying flat in a tray
    zt = 9.6
    tyre = slab(oct4(8.4, 5.6, 2), ring(9.6, 24), 0, 2.2) + slab(ring(10.6, 24), ring(12.4, 24), 1.8, 3.6) + cap(ring(12.4, 24), 3.6, zt)
    for i in range(8):                                         # tread blocks
        a = i * math.pi / 4 + math.pi / 8
        tyre -= poly([(11.6, 0.7), (11.6, -0.7), (13.4, -2.5), (13.4, 2.5)]).rotate(math.degrees(a)).extrude(30)
    groove = [dent([(r * math.cos(a), r * math.sin(a)) for r, a in ((9.4, c + 0.05), (9.4, c + 0.47), (7.6, c + 0.47), (7.6, c + 0.05))], zt) for c in [i * math.pi / 6 for i in range(12)]]
    lit = []
    for i in range(5):
        c = i * 2 * math.pi / 5
        lit.append(dent([(r * math.cos(c + a), r * math.sin(c + a)) for r, a in ((2.0, 0), (5.6, -0.42), (6.0, 0), (5.6, 0.42))], zt, 1.6))
    return tyre - join(groove), join(lit)


def kayak():        # two-seat kayak, hull down
    zt = 8.2
    plan = lambda l, b, t: [(l, t), (l * 0.62, b * 0.78), (l * 0.2, b), (-l * 0.2, b), (-l * 0.62, b * 0.78), (-l, t), (-l, -t), (-l * 0.62, -b * 0.78), (-l * 0.2, -b), (l * 0.2, -b), (l * 0.62, -b * 0.78), (l, -t)]
    hull = slab(plan(20, 5, 2.6), plan(31, 8.6, 1.7), 0, 5.0) + cap(plan(31, 8.6, 1.7), 5.0, zt)
    seats = [dent([(x + 6.6 * math.cos(t), 4.6 * math.sin(t)) for t in [i * math.pi / 8 for i in range(16)]], zt, 4.0) for x in (-9.4, 9.4)]
    bows = [dent([(s * 25.5, 0), (s * 20, 2.6), (s * 20, -2.6)][::s], zt, 1.0) for s in (1, -1)]
    return hull, join(seats + bows)


ADDONS = [('cargo', cargo), ('rack', rack), ('lights', lights), ('surf', surf), ('drone', drone), ('boosters', boosters),
          ('radar', radar), ('cooler', cooler), ('beacon', beacon), ('wing', wing), ('spare', spare), ('kayak', kayak)]


def main():
    out = os.path.join(ROOT, 'build', 'addons')
    exp = os.path.join(ROOT, 'shared', 'addons', 'exports')
    os.makedirs(out, exist_ok=True)
    os.makedirs(exp, exist_ok=True)
    info = {}
    for name, fn in ADDONS:
        man, lit = fn()
        if lit is not None:                                             # a recess prints as a recess; the showcase fills it with the second colour
            lit ^= man
            man -= lit
            save(lit.scale([SCALE, SCALE, SCALE]), f'{out}/addon_{name}_lit.stl')
        man = man.scale([SCALE, SCALE, SCALE]) + mount_peg()
        bb = man.bounding_box()
        save(man, f'{out}/addon_{name}_view.stl')                       # as mounted, for the showcase
        save(man.mirror([0, 0, 1]).translate([0, 0, bb[5]]), f'{out}/addon_{name}.stl')   # as printed: flat top down, peg up
        shutil.copy(f'{out}/addon_{name}.stl', f'{exp}/addon-{name}.stl')
        info[name] = dict(size=[round(bb[3] - bb[0], 1), round(bb[4] - bb[1], 1), round(bb[5] - bb[2], 1)], pieces=len(man.decompose()),
                          vol_cm3=round(man.volume() / 1000, 2), prints='flat top down, peg up')
    json.dump(info, open(f'{out}/addons.json', 'w'), indent=1)
    print(json.dumps(info, indent=1))


if __name__ == '__main__':
    main()
