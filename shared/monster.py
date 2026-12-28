"""Shared parts of the giant-wheel monster trucks: the lifted frame, coil-over shocks and small sculpting tools.

Everything here is drawn in PRINTED millimetres, because these bodies are designed round real print limits (47 degree
undersides, 3 mm horns). `Truck` hands the finished solids to garage.Car at master size, so the wheels, the axles, the
snap-in bearings and every clearance still come from shared/garage.py.

x runs forward, y to the left, z up from the floor. The wheels stand at x = +-WB on the giant wheelset (GIANT).
Anything that leans outward has to climb at least as fast as it goes out: `UP` is the smallest rise per mm of reach.
"""
import math
import numpy as np
from garage import ARCH_GAP, Car, GIANT, GIANT_R, M, SCALE, STEER, arch, box, cprism, ext_y, m3, opening, poly, shift, surface, tyre_sweep  # noqa: F401

WB = 27.0             # half the wheelbase
ZB = 11.0             # underside of the frame above the floor
ARCH_FACE = 1.5       # thickness of the skin that rounds off a wheel arch
UP = 1.1              # 47.7 degrees from the bed


def sym(man):
    """A solid and its mirror image on the other side of the truck."""
    return man + man.mirror([0, 1, 0])


def hull(*pts):
    return M.hull_points([tuple(map(float, p)) for p in pts])


def loft(stations):
    """Faceted body: [(x, [(half width, z), ...])]. Each neighbouring pair of convex, left-right symmetric sections is hulled."""
    ring = lambda x, yz: [(x, sg * y, z) for y, z in yz for sg in (1, -1)]
    parts = [M.hull_points(ring(*a) + ring(*b)) for a, b in zip(stations[:-1], stations[1:])]
    return M.batch_boolean(parts, m3.OpType.Add)


def ball(p, r, n=8):
    """A low-poly ball: the joint used to sweep horns, tails and fingers. `r` may be (rx, ry, rz)."""
    rx, ry, rz = (r, r, r) if np.isscalar(r) else r
    pts = [(p[0], p[1], p[2] + sg * rz) for sg in (1, -1)]
    for t in (-0.55, 0.55):
        pts += [(p[0] + rx * math.cos(t) * math.cos(a), p[1] + ry * math.cos(t) * math.sin(a), p[2] + rz * math.sin(t))
                for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    return M.hull_points(pts)


def sweep(path, n=8):
    """A tapering limb through [(point, radius), ...]: horns, tails, exhausts."""
    balls = [ball(p, r, n) for p, r in path]
    return M.batch_boolean([M.batch_hull([a, b]) for a, b in zip(balls[:-1], balls[1:])], m3.OpType.Add)


def plate(pts, axis, a, half, bevel=0.8):
    """A convex plate with every outside edge broken, centred on `a` along `axis`: spine plates, visors, wing walls."""
    return cprism(pts, axis, a - half, a + half, bevel)


def rod(a, b, r0, r1=None, n=10):
    """A straight round bar from a to b with bevelled ends."""
    a, b = np.array(a, float), np.array(b, float)
    r1 = r0 if r1 is None else r1
    d = (b - a) / np.linalg.norm(b - a)
    u = np.cross(d, [1.0, 0, 0] if abs(d[0]) < 0.8 else [0, 1.0, 0])
    u /= np.linalg.norm(u)
    v = np.cross(d, u)
    ring = lambda c, r: [tuple(c + r * (u * math.cos(t) + v * math.sin(t))) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    e = 0.5
    return M.hull_points(ring(a, r0 - e) + ring(a + d * e, r0) + ring(b - d * e, r1) + ring(b, r1 - e))


def coil(a, b, r=2.5, core=1.7, turns=5):
    """A coil-over shock: a damper with chunky rings. Each ring is a double cone, so it prints leaning with no supports."""
    a, b = np.array(a, float), np.array(b, float)
    out = rod(a, b, core)
    d = b - a
    L = np.linalg.norm(d)
    half = 0.36 * L / turns / L
    for i in range(turns):
        t = 0.16 + 0.68 * (i + 0.5) / turns
        mid = a + d * t
        out += M.batch_hull([rod(a + d * (t - half), a + d * (t + half), core), rod(mid - d / L * 0.6, mid + d / L * 0.6, r)])
    return out


def frame(end=42.0, hw=12.0, top=17.0):
    """The ladder frame every giant truck stands and prints on. Its ends rise steeply and finish in a blunt lip: the air
    round each axle clip needs 2.5 mm of frame in front of it."""
    side = [(end - 3.6, ZB, 0.6), (end - 3.0, ZB + 0.6, 0.0), (end, 14.4, 0.0), (end, top - 0.8, 0.0), (end - 0.8, top, 0.6)]
    return M.hull_points([(sx * x, sy * (hw - in_), z) for x, z, in_ in side for sx in (1, -1) for sy in (1, -1)])


def shocks(z=29.0, x=8.4, y0=13.2, y1=20.8):
    """Four coil-overs beside the tyres, standing on the bed and leaning out to the body."""
    out = None
    for sx in (1, -1):
        c = sym(coil((sx * x, y0, ZB + 0.6), (sx * x, y1, z)) + rod((sx * x, y0 - 0.9, ZB - 1.5), (sx * x, y0 + 0.3, ZB + 1.6), 2.2))
        out = c if out is None else out + c
    return out ^ box(-200, 200, -200, 200, ZB, 200)


def keel(hw, a, b, top, tw, bevel=1.6, foot=12.0):
    """One body section over the frame: it leans out from the frame rail at 47 degrees to half width `hw`, stands
    upright from there to height b, and rounds off to a roof of half width `tw` at height `top`."""
    lo = 15.4 + (hw - foot) * UP
    return [(foot, 15.4), (hw, lo), (hw, max(lo, a)), (hw - bevel, b), (tw, top)]


def scales(skin, xs, zs, w=5.2, h=5.0, proud=1.0, skip=None):
    """Rows of pointed scales on both flanks of `skin`, every other row shifted half a scale. Each is a low pyramid
    whose underside leans out slowly, so it prints on an upright wall."""
    out = []
    for i, z in enumerate(zs):
        for x in np.arange(xs[0] + (w / 2 if i % 2 else 0), xs[1] + 0.01, w):
            if skip and skip(x, z):
                continue
            at = lambda u, v, d: (u, surface(skin, 'y', 1, u, v) + d, v)
            try:
                rim = [(x + w * 0.5, z + h * 0.18), (x + w * 0.18, z + h * 0.5), (x - w * 0.3, z + h * 0.42), (x - w * 0.56, z - h * 0.05), (x - w * 0.2, z - h * 0.42), (x + w * 0.36, z - h * 0.34)]
                out.append(M.hull_points([at(u, v, -1.0) for u, v in rim] + [at(u, v, 0.05) for u, v in rim] + [at(x - w * 0.22, z + h * 0.12, proud), at(x + w * 0.06, z + h * 0.16, proud)]))
            except ValueError:
                pass
    return sym(M.batch_boolean(out, m3.OpType.Add))


class Truck:
    """Collects coloured solids in print size. Where two overlap, the later one keeps its colour."""

    def __init__(s, name, length, wheel):
        s.name, s.length, s.wheel = name, length, wheel
        s.base, s.parts, s.windows, s.mount = None, [], [], None
        s.round_arches = False   # True for a body with upright fenders; on a sloping flank the skin would be thin

    def body(s, man):
        s.base = man if s.base is None else s.base + man

    def add(s, man, colour='paint'):
        s.parts = [(p - man, c) for p, c in s.parts] + [(man, colour)]

    def window(s, axis, shapes, sign=0, d=0.9, group='glass'):
        s.windows.append((group, axis, shapes, sign, d))

    def build(s):
        k = 1 / SCALE
        up = lambda man: man.scale([k, k, k])
        c = Car(s.name, s.length * k, GIANT['track'] * k, ZB * k, [(WB * k, GIANT_R), (-WB * k, GIANT_R)])
        c.big, c.steer = GIANT, STEER
        c.base = up(s.base)
        for group, axis, shapes, sign, d in s.windows:
            c.engrave(group, axis, [[(u * k, v * k) for u, v in pts] for pts in shapes], sign, d * k)
        for man, colour in s.parts:
            if not man.is_empty():
                c.detail(up(man), colour)
        if s.mount:
            c.mount = (s.mount[0] * k, s.mount[1] * k)
        c.build(s.wheel)
        # The wheel wells have a pointed roof so that they print. Close them down to a round arch in the outer skin, as on the cars.
        whole = s.base
        for man, _ in s.parts:
            whole += man
        for (x, R) in c.axles if s.round_arches else []:
            rc = R + (c.steer['arch'] if c.steer else ARCH_GAP)       # a wider arch where the wheels turn
            well = ext_y(shift(arch(rc), x, R), 14.0, 40.0) if not c.steer else box(x - rc, x + rc, 14, 40, R, R + 2 * rc)
            shade = well - ext_y(shift(opening(rc, 'round'), x, R), 13.0, 41.0)
            skin = whole - whole.translate([0, -ARCH_FACE, 0])
            if c.steer:                               # the swept well reaches higher, so the top of the fender gets its skin back too
                skin += whole - whole.translate([0, 0, -ARCH_FACE])
            face = sym(shade ^ skin ^ box(-200, 200, 18 if c.steer else 21, 40, R + 4, 200))
            if c.steer:                               # leave the tyres room to turn
                face -= tyre_sweep(R, c.big, 1 if x > 0 else -1, c.steer).translate([x, 0, R])
            for piece in face.decompose():
                if piece.volume() > 1.0:
                    c.body += piece
                    c.adds.append(piece)
        return c
