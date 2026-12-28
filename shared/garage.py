#!/usr/bin/env python3
"""Shared wheel, axle and body engine for the toy car collection.

Single source of truth for every fit value. Cars import this module and only describe their own shape.
All clearances are CAD starting values until a row in shared/README.md says a print proved them.

Architecture: a car is three prints. One BODY and two one-piece WHEELSETS (a 7 mm axle with a wheel fused on
each end). Each wheelset pushes into the body from below: the axle passes a spring clip that is part of the body
and clicks into its bearing. No baseplate, no screw, no glue.

Spin and grip: flat side stops at the outer ends of the saddles, a V groove that takes the wheelset's print seam, and
arrow grooves in the tyres.

Size: cars are drawn at master size, about 100 mm long, and built at SCALE, about 74 mm: the size of common
die-cast cars. Only the styling shrinks. Every fit value in this file is a real printed millimetre.

x = length (front +x), y = width, z = up, millimetres.
"""
import json, math, os, sys
import numpy as np
import manifold3d as m3
import trimesh

M, CS = m3.Manifold, m3.CrossSection

# ---- family scale ----
SCALE = 0.72          # printed size over master size. Car files, 3DJ shells and add-ons are drawn at master size


def wheel_radius(R):
    """Printed radius of a wheel drawn with radius R at master size: whole millimetres of diameter."""
    return round(2 * R * SCALE) / 2


# ---- fit constants (FDM, 0.4 mm nozzle), in printed millimetres ----
AXLE_R = 3.5          # 7 mm printed axle
BEARING_GAP = 0.35    # radial clearance axle <-> bearing
ARCH_GAP = 0.8        # radial clearance tyre <-> arch
SIDE_GAP = 0.9        # axial clearance wheel <-> body
CONE = 1.15           # wheel back-cone run per mm of radius (steeper than 45 deg, prints unsupported)
TREAD = 4.6           # width of a tyre
STICK = 1.4           # each wheel face stands this far outside the body side
FILLET_R, FILLET_L = 0.6, 1.2     # the cone blends into the axle over this radius and length, so the joint has no notch

# ---- die-cast track fit ----
# Every normal car runs in the common orange die-cast track. Racing leagues give 32.5 to 33 mm as the widest car that track
# takes (docs/track-fit.md). A car drawn wider, or longer, is narrowed or shortened to these limits when it is built.
TRACK_W = 32.0        # widest point of a finished car: mirrors, flares and wheel faces
TRACK_L = 80.0        # longest car; a car with `long = True` keeps its length and is for straights and wide curves

LOOP_R = 95.0         # tightest loop, as the radius of its running surface, that a car clears with only its wheels touching
LOOP_RAKE = 48.0      # degrees from the bed: how the chin and the tail lean up to clear it, steep enough to print without supports

# ---- spin: where a wheelset touches its bearing ----
END_STOP = 1.0        # each saddle runs this far into the wheel well, so the axle is held closer to its wheels
END_PLAY = 0.35       # side play of a seated wheelset, each way (untested)
STOP_R = 4.45         # outer radius of the flat thrust face that stops the wheelset sideways against the saddle
STOP_L, STOP_H = 0.6, 0.25    # the axle swells into that face over this length and height: a long, gentle root
SEAM_D = 0.45         # depth of the V groove along the axle and wheel backs, where the slicer can hide its seam

# ---- tyre tread: arrow grooves ----
TREAD_D = 0.55        # depth of a groove
TREAD_W = 1.5         # width of a groove where it opens on the tyre
TREAD_FLANK = 40.0    # lean of the groove walls, so no edge round a groove is sharp
TREAD_PITCH = 3.4     # distance from one groove to the next round the tyre
TREAD_SWEEP = 35.0    # degrees each arm leans from the axle's direction. Under 45, so it prints standing with no supports

# ---- big wheels: the monster truck wheelset ----
# Same axle, bearing, clip, thrust stop and every clearance as the family wheelset. A wheel twice the size needs a longer
# back cone to print standing up, so the wheels stand further out to leave the spring clip enough axle between them.
MONSTER = dict(track=56.0,        # overall width over the two wheel faces
               tyre=8.0,          # width of a tyre
               tread_d=1.0, tread_w=2.4, tread_pitch=6.0)      # deeper, wider arrows, further apart
# Giant wheels: tyres a third as long as the truck, as on a real monster truck. Drawn with radius GIANT_R at master size.
GIANT = dict(track=70.0, tyre=11.5, tread_d=1.7, tread_w=3.6, tread_pitch=8.6)
GIANT_R = 15.0 / SCALE            # 30 mm wheels in print

# ---- lean to steer: press one side of a giant truck and both axles turn into the curve ----
# At rest the body stands on a flat seat in the middle of each axle, so it is level and rolls straight. Pressed on one
# side it tips over the end of that seat; the rising end of the axle runs up a ramp in its saddle, and the ramps of the
# front and rear axles face each other, so the wheels on the pressed side move closer together and the truck turns that way.
STEER = dict(roll=9.0,            # degrees the body leans at full lock
             yaw=11.0,            # degrees each axle turns at full lock
             seat=2.5,            # half length of the flat seat: longer is steadier at rest, shorter steers more easily
             saddle=4.0,          # length of the saddles: they carry the ramps, and the turning wheels need air beside them
             roof=6.4,            # height of the wheel wells above the tyres: just over a tyre at full lock
             arch=5.2,            # radial clearance tyre <-> visible arch
             crown=1.4)           # thickness of the clip's crown beside the seat. Over the seat it is thicker (see steer_bearing)
STEER_GAP = 0.28                  # radial clearance of a steering axle: tighter than BEARING_GAP, so the wheels stay straight at rest
STEER_STEPS = 9                   # positions, from full lock to full lock, the space is swept through

# ---- snap-in bearing: a spring clip between two fixed saddles, all part of the body ----
SNAP = 0.4            # the clip's throat is this much narrower than the axle on each side (untested)
RING_TOP = 1.8        # the clip's flat crown. It is the spring, and it bends along the print layers
RING_SIDE = 4.0       # clip wall at its sides and legs, which stay stiff: bending there would pull the layers apart
CLIP_VAULT = 80.0     # inside the clip the bore's shoulders are this steep, which makes the flat crown longer
CLIP_LIFT = 0.2       # the clip's roof stands this far above the saddles' roofs, so the saddles carry the car, not the spring
SADDLE_L = 2.2        # length of the fixed saddle at each end of the axle, beside the wheel (END_STOP of it stands in the wheel well)
SLIT = 0.8            # gap that frees the clip from each saddle
WEB_W = 1.6           # the rib that carries the clip and ties the two saddles together
RIB_FILLET = 0.5      # radius where the rib meets the crown
RELIEF = 0.8          # air kept round the clip so it can open
BED_RELIEF = 0.3      # 45 degree opening of each slit on the bed, against a squashed first layer

# ---- printing ----
VAULT = 50.0          # the bearing roof and the roof over each clip are at least this steep (degrees from the bed), so they print without supports
MARK_D = 0.4          # depth of the maker's mark in the underside: two layers, so its small ceilings bridge
POCKET_ROOF = 1.2     # body left above the air round a clip: six layers, a little more than the top skin a slicer puts on the rest of the body


def poly(pts):
    p = np.array(pts, dtype=float)
    a = 0.5 * np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])
    return CS([p if a > 0 else p[::-1]])


def ext_y(pts, y0, y1):          # side-view polygon (x,z)
    return poly(pts).extrude(y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])


def ext_x(pts, x0, x1):          # front-view polygon (y,z)
    return poly(pts).extrude(x1 - x0).transform(np.array([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]], float))


def ext_z(pts, z0, z1):          # top-view polygon (x,y)
    return poly(pts).extrude(z1 - z0).translate([0, 0, z0])


def sym_top(xw):                 # [(x, halfwidth)] -> closed top-view polygon
    return [(x, w) for x, w in xw] + [(x, -w) for x, w in reversed(xw)]


def sym_front(yz):               # [(halfwidth, z)] bottom->top -> closed front-view polygon
    return [(y, z) for y, z in yz] + [(-y, z) for y, z in reversed(yz)]


def three_view(side, top, front, W, L):
    return ext_y(side, -W, W) ^ ext_z(sym_top(top), -5, 200) ^ ext_x(sym_front(front), -L, L)


def box(x0, x1, y0, y1, z0, z1):
    return M.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


BASKET_SHOULDER = 47.0           # degrees from the bed: clear of the 45 degree limit instead of exactly on it


def arch_basket(rc):             # low wheel arch for low bonnets: arc, 47 deg tangent shoulders, ~0.87 rc flat bridge at rc
    n = 6
    t0 = math.radians(90 - BASKET_SHOULDER)           # the shoulder leaves the arc on a tangent here
    k = rc / math.cos(t0 / (2 * n))
    arc = [(rc, 0)] + [(k * math.cos(a), k * math.sin(a)) for a in np.linspace(t0 / (2 * n), t0 - t0 / (2 * n), n)]
    xa, za = rc * math.cos(t0), rc * math.sin(t0)
    right = [(rc, -60)] + arc + [(xa, za), (xa - (rc - za) / math.tan(math.radians(BASKET_SHOULDER)), rc)]
    return right + [(-x, z) for x, z in reversed(right)]


def arch(rc, roof='pointed'):    # wheel arch outline around (0,0): true arc, 42 deg tangent shoulders, short flat roof
    if roof == 'basket':
        return arch_basket(rc)
    th, f = math.radians(42), 0.16 * rc
    top = (rc - f * math.cos(th)) / math.sin(th)
    n = 7
    k = rc / math.cos(th / (2 * n))          # circumscribed, so the chords never eat into the clearance
    arc = [(rc, 0)] + [(k * math.cos(a), k * math.sin(a)) for a in np.linspace(th / (2 * n), th - th / (2 * n), n)]
    right = [(rc, -60)] + arc + [(f, top)]
    return right + [(-x, z) for x, z in reversed(right)]


# roof mount for add-on parts: one flush socket in every roof, one peg under every add-on
POST_L, POST_W, POST_H = 8.0, 5.0, 2.6      # post footprint and height
SOCKET_GAP = 0.2                             # clearance per side, post <-> socket (untested)
SOCKET_RIB = 0.3                             # crush ribs stand this far into the socket, so the fit is a light press
SOCKET_DEPTH = 3.0


def mount_peg():
    """Peg under an add-on: hangs below z=0, chamfered tip, overlaps 1 mm into the part above."""
    a, b, t = POST_L / 2, POST_W / 2, 0.6
    return M.hull_points([(sx * a, sy * b, 1) for sx in (1, -1) for sy in (1, -1)] +
                         [(sx * a, sy * b, -POST_H + t) for sx in (1, -1) for sy in (1, -1)] +
                         [(sx * (a - t), sy * (b - t), -POST_H) for sx in (1, -1) for sy in (1, -1)])


def mount_socket(x, z):
    """Flush pocket in a car roof at (x, roof z): an open-topped recess with four crush ribs, nothing to bridge."""
    a, b, h = POST_L / 2 + SOCKET_GAP, POST_W / 2 + SOCKET_GAP, SOCKET_DEPTH
    cav = box(-a, a, -b, b, -h, 0.5)
    for sx in (-0.27 * POST_L, 0.27 * POST_L):
        for sy in (1, -1):
            cav -= box(sx - 0.5, sx + 0.5, sy * b - (SOCKET_RIB if sy > 0 else 0), sy * b + (SOCKET_RIB if sy < 0 else 0), -h - 1, 1)
    return cav.translate([x, 0, z])


LIP_W, LIP_H = 2.6 * SCALE, 1.2 * SCALE     # fender flare (styling): width round the arch, height proud of the body side
SKIN = 1.6                       # depth of body side that carries the visible arch opening
ARCH_FACE = 1.0                  # the opening is cut in this much skin (plus the flare): the cavity behind keeps its own printable roof


def opening(rc, style):
    """Visible wheel-arch opening in the body side, around (0,0). The printable pointed cavity hides behind it."""
    if style == 'suv':           # squared-off arch with angled corners
        return [(rc, -60), (rc, 0.25 * rc), (0.6 * rc, 1.06 * rc), (-0.6 * rc, 1.06 * rc), (-rc, 0.25 * rc), (-rc, -60)]
    n = 24                       # true half circle, circumscribed so the chords keep the clearance
    k = rc / math.cos(math.pi / (2 * n))
    return [(rc, -60), (rc, 0)] + [(k * math.cos(a), k * math.sin(a)) for a in np.linspace(math.pi / (2 * n), math.pi - math.pi / (2 * n), n)] + [(-rc, 0), (-rc, -60)]




# ---------------- extra wheel faces (wheel picker) ----------------
# All stay inside 0.72 R, so the showcase paints them as hub, and every pocket wall leans ~50 deg (no bridges face-down).
WHEEL_STYLES = {'spoke': 'Five-spoke', 'hex': 'Hex dish', 'mesh': 'Cross mesh', 'turbo': 'Turbofan', 'dish': 'Deep dish', 'petal': 'Petal',
                'six': 'Six-spoke', 'eight': 'Eight-spoke'}
FACE_STYLES = ('mesh', 'turbo', 'dish', 'petal', 'six', 'eight')
POCKET_LEAN = 0.84            # inset per mm of depth (tan 40 deg): walls lean ~50 deg from horizontal


def taper(pts, d):
    """convex pocket: outline at the face (z<=0), shrunk by d*POCKET_LEAN at depth d (d is drawn at master size)"""
    p = np.asarray(pts, float)
    d *= SCALE
    top = poly(p)
    while True:
        inner = top.offset(-d * POCKET_LEAN, m3.JoinType.Miter)
        if not inner.is_empty() and inner.area() > 0.05:
            break
        d *= 0.8
    a = top.extrude(0.6).translate([0, 0, -0.6])
    b = inner.extrude(0.01).translate([0, 0, d])
    return M.batch_hull([a, b])


def _sector(r1, r2, a0, a1, n=3):
    return [(r2 * math.cos(a), r2 * math.sin(a)) for a in np.linspace(a0, a1, n)] + \
           [(r1 * math.cos(a), r1 * math.sin(a)) for a in np.linspace(a1, a0, max(2, n - 1))]


def face_pockets(style, R):
    cuts = []
    if style == 'mesh':                               # cross-spoke mesh: two staggered rings of triangles
        for i in range(10):
            c = i * 2 * math.pi / 10
            a, b = 0.27 * R, 0.46 * R
            cuts.append(taper([(a * math.cos(c - 0.22), a * math.sin(c - 0.22)), (b * math.cos(c), b * math.sin(c)), (a * math.cos(c + 0.22), a * math.sin(c + 0.22))], 1.2))
            c2 = c + math.pi / 10
            a2, b2 = 0.70 * R, 0.49 * R
            cuts.append(taper([(a2 * math.cos(c2 - 0.17), a2 * math.sin(c2 - 0.17)), (a2 * math.cos(c2 + 0.17), a2 * math.sin(c2 + 0.17)), (b2 * math.cos(c2), b2 * math.sin(c2))], 1.2))
    elif style == 'turbo':                            # turbofan: nine swept blades, each split into convex quads
        for i in range(9):
            c = i * 2 * math.pi / 9
            ring = []
            for t in np.linspace(0, 1, 4):
                r, a, w = (0.30 + 0.40 * t) * R, c + 0.6 * t, 0.10 + 0.07 * t
                ring.append(((r * math.cos(a - w), r * math.sin(a - w)), (r * math.cos(a + w), r * math.sin(a + w))))
            for (p0, p1), (q0, q1) in zip(ring[:-1], ring[1:]):
                cuts.append(taper([p0, q0, q1, p1], 1.4))
    elif style == 'dish':                             # deep dish: four lug holes and a lip groove
        for i in range(4):
            c = i * math.pi / 2 + math.pi / 4
            cuts.append(taper([(0.36 * R * math.cos(c) + 0.11 * R * math.cos(t), 0.36 * R * math.sin(c) + 0.11 * R * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 12, endpoint=False)], 1.2))
        for i in range(16):
            a0 = i * 2 * math.pi / 16
            cuts.append(taper(_sector(0.58 * R, 0.70 * R, a0 + 0.03, a0 + 2 * math.pi / 16 - 0.03, 3), 0.8))
    elif style == 'petal':                            # five teardrop windows
        for i in range(5):
            c = i * 2 * math.pi / 5
            pts = [(0.26 * R * math.cos(c), 0.26 * R * math.sin(c))]
            for a in np.linspace(-1.9, 1.9, 9):
                px, py = 0.50 * R + 0.16 * R * math.cos(a), 0.16 * R * math.sin(a)
                pts.append((px * math.cos(c) - py * math.sin(c), px * math.sin(c) + py * math.cos(c)))
            cuts.append(taper(pts, 1.8))
    elif style in ('six', 'eight'):                   # period tuner wheels: straight, even-width spokes and a plain rim lip
        n, half = (6, 0.085 * R) if style == 'six' else (8, 0.066 * R)     # half the printed width of a spoke
        r0, r1, step = 0.34 * R, 0.70 * R, 2 * math.pi / n
        for i in range(n):
            a0, a1 = i * step, (i + 1) * step
            edge = lambda r, a, side: a + side * math.asin(half / r)     # an angle that keeps the spoke's sides parallel
            pts = [(r0 * math.cos(edge(r0, a0, 1)), r0 * math.sin(edge(r0, a0, 1)))] + \
                  [(r1 * math.cos(a), r1 * math.sin(a)) for a in np.linspace(edge(r1, a0, 1), edge(r1, a1, -1), 4)] + \
                  [(r0 * math.cos(edge(r0, a1, -1)), r0 * math.sin(edge(r0, a1, -1)))]
            cuts.append(taper(pts, 1.1))
    return M.batch_boolean(cuts, m3.OpType.Add)


# ---------------- smooth lofted bodies (shape helper; no fit values here) ----------------
def section(hw, tuck, zsh, sc, gb, gt, rf, ztop, zb, lean=0.9, zmid=0.42):
    """One cross-section (y, z), symmetric: 45 deg rocker tuck-under, body side with its crease at zmid,
    upper side leaning in, shoulder chamfer, greenhouse base gb, glass top gt, roof edge rf, crown ztop."""
    lean = max(0.05, min(lean, hw - sc - gb[0] - 0.3))
    zm = zb + tuck + zmid * (zsh - sc - zb - tuck)
    R = [(hw - tuck, zb), (hw, zb + tuck), (hw, zm), (hw - lean, zsh - sc), (hw - lean - sc, zsh), tuple(gb), tuple(gt), tuple(rf)]
    return R + [(0.0, ztop)] + [(-y, z) for y, z in reversed(R)]


# corner radii (mm) for a 17-point section, bottom -> crown on one side: the sill corner on the bed stays sharp
# so the 45 deg tuck still meets the bed cleanly; the rest round off like a die-cast body.
SECTION_RADII = (0.0, 0.8, 2.2, 1.2, 1.0, 0.7, 2.2, 3.0, 4.0)
ROUND_PTS = 4                    # points per rounded corner
LOFT_STEP = 1.25                 # mm between interpolated stations


def _round_ring(P, radii, k=ROUND_PTS):
    """replace every corner with a quadratic Bezier that starts and ends r mm along its two edges (at most halfway);
    a radius of 0 keeps the corner. Every ring of the same length gets the same point count."""
    P = np.asarray(P, float)
    n, out = len(P), []
    for i in range(n):
        p, r = P[i], radii[i]
        a, b = P[i - 1], P[(i + 1) % n]
        if r <= 0:                                   # sharp: same point count, laid along the two straight edges
            p0, p2 = p + (a - p) * 0.2, p + (b - p) * 0.2
            out += [p0 + (p - p0) * t for t in np.linspace(0, 1, k // 2 + 1)[:-1]] + [p] + \
                   [p + (p2 - p) * t for t in np.linspace(0, 1, k - k // 2)[1:]]
            continue
        la, lb = np.linalg.norm(a - p), np.linalg.norm(b - p)
        ta, tb = min(r / la, 0.45), min(r / lb, 0.45)
        p0, p2 = p + (a - p) * ta, p + (b - p) * tb
        for t in np.linspace(0, 1, k):
            out.append((1 - t) ** 2 * p0 + 2 * (1 - t) * t * p + t ** 2 * p2)
    return np.array(out)


def _pchip_slopes(x, y):
    """Fritsch-Carlson monotone slopes: smooth, but never overshoots a station (no bulges, no dips)"""
    h = np.diff(x)
    d = np.diff(y, axis=0) / h[:, None]
    m = np.zeros_like(y)
    m[0], m[-1] = d[0], d[-1]
    for k in range(1, len(x) - 1):
        w1, w2 = 2 * h[k] + h[k - 1], h[k] + 2 * h[k - 1]
        a, b = d[k - 1], d[k]
        same = (a * b) > 0
        m[k] = np.where(same, (w1 + w2) / np.where(same, w1 / np.where(a == 0, 1, a) + w2 / np.where(b == 0, 1, b), 1), 0.0)
    return m


def loft(stations, ky=1.0, soft=1.0, step=LOFT_STEP, plan=None):
    if os.environ.get('GARAGE_BODY') == 'subd':      # A/B switch: the same stations through the Blender subd body
        xs_ = sorted(x for x, _ in stations)
        return subd_loft(stations, ky, plan, crease=SUBD_CREASE, waist=(xs_[0] * 0.3, xs_[-1] * 0.3, 0.9))
    """stations: [(x, [(y,z)...])], all with the same point count, walked counter-clockwise seen from +x.
    The body is smooth: each section's corners are rounded (SECTION_RADII x soft), and the stations are joined by
    monotone cubic curves sampled every `step` mm, so it reads as one clean surface instead of flat facets.
    The two end bays stay straight so a raised valance keeps its 45-degree chamfer. Flat end caps. ky scales the width.
    plan=(x_front, d_front, x_rear, d_rear) tapers the plan view: ahead of x_front the body narrows smoothly by up to
    d_front mm at the nose, and behind x_rear by up to d_rear mm at the tail (corners pulled in, wheels at the corners)."""
    st = [(x, [tuple(p) for p in P]) for x, P in sorted(stations, key=lambda t: t[0])]
    # an end whose underside is raised (a valance) gets a 45-degree chamfer, never a shallow ramp that prints in air
    for end, nb, sgn in ((0, 1, 1), (len(st) - 1, len(st) - 2, -1)):
        xe, Pe = st[end]
        xn, Pn = st[nb]
        d = min(z for _, z in Pe) - min(z for _, z in Pn)
        if d > 0.05 and abs(xe - xn) > d + 0.2:
            t = 1 - d / abs(xe - xn)
            zn = min(z for _, z in Pn)
            P = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for a, b in zip(Pn, Pe)]
            P = [(y, zn) if abs(a[1] - zn) < 1e-6 else (y, z) for (y, z), a in zip(P, Pn)]
            st.insert(max(end, nb) if sgn < 0 else 1, (xe + sgn * d, P))
    n0 = len(st[0][1])
    half = SECTION_RADII if n0 == 2 * len(SECTION_RADII) - 1 else (0.0,) + (1.0,) * ((n0 - 1) // 2)
    radii = [r * soft for r in half] + [r * soft for r in reversed(half[:-1])]
    xs = np.array([x for x, _ in st])
    Y = np.array([_round_ring(P, radii).ravel() for _, P in st])          # stations x (n*2)
    M_ = _pchip_slopes(xs, Y)
    rows = []
    for k in range(len(xs) - 1):
        x0, x1 = xs[k], xs[k + 1]
        cnt = max(1, int(math.ceil((x1 - x0) / step)))
        straight = k == 0 or k == len(xs) - 2
        for j in range(cnt):
            t = j / cnt
            if straight:
                v = Y[k] * (1 - t) + Y[k + 1] * t
            else:
                h = x1 - x0
                h00, h10, h01, h11 = 2 * t ** 3 - 3 * t ** 2 + 1, t ** 3 - 2 * t ** 2 + t, -2 * t ** 3 + 3 * t ** 2, t ** 3 - t ** 2
                v = h00 * Y[k] + h10 * h * M_[k] + h01 * Y[k + 1] + h11 * h * M_[k + 1]
            rows.append((x0 + (x1 - x0) * t, v.reshape(-1, 2)))
    rows.append((xs[-1], Y[-1].reshape(-1, 2)))
    n = len(rows[0][1])
    x_lo, x_hi = xs[0], xs[-1]
    hw = max(abs(y) for _, P in rows for y, _ in P) * ky

    def pinch(x):                                     # plan-view width factor, smoothstep from the axle to the end
        if not plan:
            return 1.0
        xf, df, xr, dr = plan
        if x > xf:
            t = (x - xf) / (x_hi - xf)
            return 1 - df / hw * t * t * (3 - 2 * t)
        if x < xr:
            t = (xr - x) / (xr - x_lo)
            return 1 - dr / hw * t * t * (3 - 2 * t)
        return 1.0
    V, F = [], []
    for x, P in rows:
        k = ky * pinch(x)
        V += [(x, y * k, z) for y, z in P]
    K = len(rows)
    for k in range(K - 1):
        a, b = k * n, (k + 1) * n
        for i in range(n):
            j = (i + 1) % n
            F += [(a + i, b + j, b + i), (a + i, a + j, b + j)]
    for cap, flip in ((0, True), (K - 1, False)):
        P = np.array([(y * ky * pinch(rows[cap][0]), z) for y, z in rows[cap][1]])
        area = 0.5 * np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1])
        idx = np.arange(n) if area > 0 else np.arange(n)[::-1]
        tris = m3.triangulate([P[idx]])
        for t in tris:
            f = tuple(cap * n + idx[t])
            F.append((f[0], f[2], f[1]) if not flip else f)
    mesh = trimesh.Trimesh(np.array(V, float), np.array(F), process=True)
    trimesh.repair.fix_normals(mesh)
    return M(m3.Mesh(vert_properties=np.asarray(mesh.vertices, np.float32), tri_verts=np.asarray(mesh.faces, np.uint32)))


def station(hw, zsh, gb, gt, rf, ztop, zb, tuck=1.6, sc=1.4, **kw):
    return section(hw, tuck, zsh, sc, gb, gt, rf, ztop, zb, **kw)


def deck_station(hw, zsh, zc, zb, tuck=1.6, sc=1.4, edge=None, crown=0.8):
    """a station with no cabin: bonnet or deck lid, gently crowned; zc is the centre height"""
    e = edge if edge is not None else hw - sc - 2.2
    return section(hw, tuck, zsh, sc, (e, zc - crown * 0.9), (e * 0.62, zc - crown * 0.45), (e * 0.3, zc - crown * 0.1), zc, zb)


def cbox(x0, x1, y0, y1, z0, z1, c=0.8):
    """box with every edge chamfered by c (kid-safe edges)"""
    return M.batch_hull([box(x0 + c, x1 - c, y0, y1, z0 + c, z1 - c), box(x0, x1, y0 + c, y1 - c, z0 + c, z1 - c), box(x0 + c, x1 - c, y0 + c, y1 - c, z0, z1)])


def shift(pts, dx, dz):
    return [(x + dx, z + dz) for x, z in pts]


# ---------------- wheelset ----------------
def tread_count(R, pitch=TREAD_PITCH):
    return max(8, round(2 * math.pi * R / pitch))


def tread_grooves(R, side, yi, yo, big=None):
    """Arrow grooves round one tyre (side -1 or 1): each runs from both edges to a point in the middle of the tread.
    The floor is one round surface below the tread, so each end of a groove fades out on the tyre's slopes and
    leaves no thin fin. Both wheels of a wheelset get the same arrows, so they point the same way when the car rolls."""
    k = big or dict(tyre=TREAD, tread_d=TREAD_D, tread_w=TREAD_W, tread_pitch=TREAD_PITCH)
    tyre, depth, width = k['tyre'], k['tread_d'], k['tread_w']
    lean = math.tan(math.radians(TREAD_SWEEP)) / R                       # radians of turn per mm along the axle
    n = tread_count(R, k['tread_pitch'])
    mid = yo - tyre / 2
    stops = (yi - depth * CONE - 0.4, mid, yo + 0.3)
    cuts = []
    for i in range(n):
        base = 2 * math.pi * (i + 0.5) / n

        def ring(y):
            c, pts = base + abs(y - mid) * lean, []
            for r in (R - depth, R + 0.6):
                a = (width / 2 + (r - R) * math.tan(math.radians(TREAD_FLANK))) / R
                pts += [(r * math.cos(c + t), r * math.sin(c + t), side * y) for t in (-a, a)]
            return pts

        for y0, y1 in zip(stops[:-1], stops[1:]):
            steps = [y0 + (y1 - y0) * k / 6 for k in range(7)]          # short pieces keep the walls true to the twist
            cuts += [M.hull_points(ring(u) + ring(v)) for u, v in zip(steps[:-1], steps[1:])]
    return M.batch_boolean(cuts, m3.OpType.Add)


def seam_groove(prof):
    """A narrow V along the wheelset at angle 0, following its profile: every layer gets one inside corner there, and a
    slicer set to "aligned" seams starts each loop in it, so the seam's bump never rubs the bearing."""
    pts = [(r, z) for r, z in prof]
    out = None
    for (r0, z0), (r1, z1) in zip(pts[:-1], pts[1:]):
        if abs(z1 - z0) < 1e-6:
            continue
        sect = lambda r, z: [(r - SEAM_D, 0.0, z), (r + 0.6, SEAM_D + 0.6, z), (r + 0.6, -SEAM_D - 0.6, z)]
        part = M.hull_points(sect(r0, z0) + sect(r1, z1))
        out = part if out is None else out + part
    return out


def wheelset(R, W, style, tread=True, seam=True, big=None):
    """One print: a 7 mm axle with a wheel fused on each end. The wheel backs are cones, so it prints standing on one
    wheel with no supports.

    Three things make it spin. A flat ring on each side (STOP_R) stops it sideways against the end of the saddle, so it
    never wedges there on a slope. A V groove along the axle and wheel backs gives the print seam a home below the
    bearing surface. Arrow grooves round the tyres give grip and take the seam off the rolling surface.
    R and W are printed sizes: the wheel radius and the width of the body. `big` is MONSTER for a monster truck."""
    yo = big['track'] / 2 if big else W / 2 + STICK
    yi = yo - (big['tyre'] if big else TREAD)
    run = (R - AXLE_R - FILLET_R) * CONE
    ye = yi - run - FILLET_L + END_STOP             # the saddle of the bearing ends here, on the body's side
    yf = ye + END_PLAY                              # the thrust face of the wheelset
    yk = yi - (R - STOP_R) * CONE                   # where the wheel's back cone leaves the thrust ring
    arc = [(AXLE_R + STOP_H * (1 - math.cos(t)), yf - STOP_L + STOP_L * math.sin(t)) for t in np.linspace(0, math.pi / 2, 8)]
    half = arc + [(STOP_R, yf), (STOP_R, yk), (R, yi)]                  # from the axle out to the back of the tyre
    sh = 0.22 * R
    prof = [(0, -yo), (0.78 * R, -yo), (R, -yo + sh)] + [(r, -y) for r, y in reversed(half)] + half + [(R, yo - sh), (0.78 * R, yo), (0, yo)]
    ws = poly(prof).revolve(96)                     # axis = z
    info = dict(yo=yo, yi=yi, run=run, ye=ye)
    if seam:
        groove = seam_groove([(r, -y) for r, y in reversed(half)] + half)
        ws -= groove
    if tread:
        for side in (-1, 1):
            ws -= tread_grooves(R, side, yi, yo, big)
    k = R / 10.0
    r0, r1 = 2.8 * k, 7.2 * k
    dep = 0.6 * (r1 - r0)
    if style in FACE_STYLES:                          # pocketed faces: every pocket tapers ~50 deg, so it prints face-down
        groove = face_pockets(style, R)
        ws -= groove.translate([0, 0, -yo])
        ws -= groove.mirror([0, 0, 1]).translate([0, 0, yo])
        return ws, info
    tri = poly([(r0, 0), (r1, 0), ((r0 + r1) / 2, dep)])
    if style == 'spoke':                              # retro 5-spoke, V-groove so it prints face-down
        groove = tri.revolve(40)
        bars = [box(0, 9 * k, -1.2 * k, 1.2 * k, -1, dep + 1).rotate([0, 0, i * 72]) for i in range(5)]
    else:                                             # cyber hex dish
        groove = tri.revolve(6)
        bars = [box(-9 * k, 9 * k, -0.9 * k, 0.9 * k, -1, dep + 1).rotate([0, 0, i * 60 + 30]) for i in range(3)]
    for b in bars:
        groove -= b
    ws -= groove.translate([0, 0, -yo])
    ws -= groove.mirror([0, 0, 1]).translate([0, 0, yo])
    return ws, info                                   # z-axis, centred


def wheel_cavity(R, W, xa, za, info, roof='pointed'):
    """The two wheel wells of one axle: the arch round each tyre and a cone that clears the wheel's back, ending where
    the plain axle starts. Open to the bed, so the wheelset goes in from below."""
    rc = R + ARCH_GAP
    y0 = info['yi'] - SIDE_GAP
    y1 = info['ye']
    rs = rc - (y0 - y1) / CONE
    out = None
    for s in (1, -1):
        far = max(W, y0 + 1.0)                        # big wheels stand wholly outside a narrow body
        a, b = (y0, far) if s > 0 else (-far, -y0)
        big = ext_y(shift(arch(rc, roof), xa, za), a, b)
        e = 0.02
        slab_big = ext_y(shift(arch(rc, roof), xa, za), *((y0 - e, y0) if s > 0 else (-y0, -y0 + e)))
        slab_small = ext_y(shift(arch(rs, roof), xa, za), *((y1 - e, y1) if s > 0 else (-y1, -y1 + e)))
        cone = M.batch_hull([slab_big, slab_small])
        part = big + cone
        out = part if out is None else out + part
    return out


def loop_rake(solid, axles, zb, gap=0.3, edge=1.8):
    """What to cut from under the nose and the tail so a car runs through a loop of LOOP_R: a loop's surface climbs towards
    both ends of the car, so the underside turns up from the point where it would touch. Where a low
    nose would end in a knife edge, the tip is cut back until it is `edge` thick."""
    xf, xr = max(x for x, _ in axles), min(x for x, _ in axles)
    mid, half, z = (xf + xr) / 2, (xf - xr) / 2, zb - gap
    u = math.sqrt(half * half + 2 * z * math.sqrt(LOOP_R ** 2 - half * half) - z * z)
    rise = 40.0 * math.tan(math.radians(LOOP_RAKE))
    lean = math.tan(math.radians(LOOP_RAKE))
    out = None
    for sg in (1, -1):
        tip = u + 40.0
        for d in np.arange(0.4, 40.0, 0.2):
            try:
                high = top_at(solid, mid + sg * (u + d), 0.0)
            except ValueError:                        # past the end of the car
                break
            if high - zb - d * lean < edge:
                tip = u + d
                break
        side = [(u, zb), (tip, zb + (tip - u) * lean), (tip, 200), (u + 60, 200), (u + 60, zb - 1), (u, zb - 1)]
        cut = ext_y([(mid + sg * a, b) for a, b in side], -100, 100)
        out = cut if out is None else out + cut
    return out


# ---------------- snap-in bearing ----------------
def bore(throat=None, rim=None, gap=BEARING_GAP, vault=None, lift=0.0):
    """The axle's bearing in side view (x, z) round (0, 0): a flat roof the axle rides on, shoulders at `vault`
    degrees (VAULT unless given), the bore circle, and an opening to the bed. With `throat` (a half width) the
    opening is narrower than the axle; `rim` is how far the bed is below the axle, where the throat gets a lead-in.
    `lift` raises the roof above the circle. `gap` is only for test coupons."""
    rb = AXLE_R + gap
    a = math.radians(90 - (VAULT if vault is None else vault))           # the shoulder leaves the circle on a tangent here
    xt, zt = rb * math.cos(a), rb * math.sin(a)
    xf = xt - (rb + lift - zt) * math.tan(a)          # half width of the flat roof
    h = rb if throat is None else throat
    lo = -math.acos(h / rb)
    n = 14
    d = (a - lo) / n
    k = rb / math.cos(d / 2)                          # circumscribed, so the chords never eat into the clearance
    right = [(xf, rb + lift), (xt, zt)] + [(k * math.cos(t), k * math.sin(t)) for t in np.linspace(a - d / 2, lo + d / 2, n)]
    right.append((h, rb * math.sin(lo)))
    if throat is not None and rim is not None:
        lead = max(0.0, min(0.8, rim + rb * math.sin(lo) - 0.1))          # a funnel for the axle, steeper than 45 degrees
        right += [(h, -rim + lead), (h + 0.7 * lead, -rim)]
        right.append((h + 0.7 * lead, -60))
    else:
        right.append((h, -60))
    return right + [(-x, z) for x, z in reversed(right)]


def clip_bore(snap=SNAP, rim=None):
    """The bore inside the spring clip: a wider, slightly higher flat roof than the saddles', and the throat."""
    return bore(AXLE_R - snap, rim, vault=CLIP_VAULT, lift=CLIP_LIFT)


def _clip():
    """The clip's outside: crown height, half width of its flat top, and the radius that rounds it down to the legs."""
    rb = AXLE_R + BEARING_GAP
    crown = rb + CLIP_LIFT + RING_TOP
    xo = clip_bore()[0][0]                            # the flat top is as wide as the flat roof under it
    return crown, xo, rb + RING_SIDE - xo


def clip_outline(top=0.0):
    """Outside of the spring clip in side view round (0, 0): a flat crown RING_TOP thick over the bore's flat roof,
    rounded down into legs RING_SIDE thick that stand on the bed. Returns the outline and the height of its crown."""
    crown, xo, rc = _clip()
    crown += top                                      # a steering clip stands a little higher (see steer_bearing)
    right = [(xo + rc, -60)] + [(xo + rc * math.cos(t), crown - rc + rc * math.sin(t)) for t in np.linspace(0, math.pi / 2, 16)]
    return right + [(-x, z) for x, z in reversed(right)], crown


def _pocket_roof():
    """The roof over a clip: where the VAULT slope leaves the rounded corner of the air round the clip, and the slope."""
    crown, xo, rc = _clip()
    a = math.radians(VAULT)
    return xo + (rc + RELIEF) * math.sin(a), crown - rc + (rc + RELIEF) * math.cos(a), math.tan(a)


def clip_pocket(caps=None):
    """The air round one spring clip in side view round (0, 0): the clip's outline grown by RELIEF, under a roof that
    climbs at VAULT degrees from both sides, so it prints without supports. `caps` (from pocket_ceiling) lowers the
    roof where the body above is low. Each side of the rib then gets one flat cap, a short bridge from the rib to the
    wall; only where a single cap would cut into the clip's own clearance does the roof follow the body in steps.
    Returns the outline of the air, how high it reaches, and the clearance the caps cut off (it has to be none)."""
    outline, crown = clip_outline()
    xt, zt, k = _pocket_roof()
    fat = poly(outline).offset(RELIEF, m3.JoinType.Round, 2.0, 24)
    air = fat + poly([(-xt, zt), (xt, zt), (0.0, zt + xt * k)])
    if caps is None:
        return air, air.bounds()[3], 0.0
    edges, tops = caps
    rect = lambda x0, x1, z0, z1: CS.square([x1 - x0, z1 - z0]).translate([x0, z0])
    under = None
    for side in (-1, 1):
        idx = [i for i in range(len(tops)) if (edges[i] + edges[i + 1]) * side > 0]
        x0, x1 = min(edges[idx[0]], edges[idx[-1] + 1]), max(edges[idx[0]], edges[idx[-1] + 1])
        need = [tops[i] for i in idx if (air ^ rect(edges[i], edges[i + 1], tops[i], tops[i] + 200)).area() > 1e-3]
        part = rect(x0 - 0.001, x1 + 0.001, -100, min(need) if need else 300)
        if need and (fat ^ rect(x0, x1, min(need), 300)).area() > 0.01:      # one flat cap would touch the clip's clearance
            part = None
            near = min(idx, key=lambda i: abs(edges[i] + edges[i + 1]))       # the strip the rib stands in leaves no slot beside the rib
            for i in idx:
                r = rect(edges[i] - 0.001, edges[i + 1] + 0.001, -100, min(tops[i], tops[near + side]) if i == near else tops[i])
                part = r if part is None else part + r
        under = part if under is None else under + part
    return air ^ under, (air ^ under).bounds()[3], (fat - under).area()


def pocket_ceiling(body, xa, za, y0, y1, step=0.25):
    """How high the roof over a clip may go: POCKET_ROOF of body stays above it everywhere. Looks at the body in
    strips across the car, so a bonnet that falls away towards the nose only lowers the part of the roof under it.
    Returns the strip edges and, for each strip, the height above the axle that the air may reach."""
    half = AXLE_R + BEARING_GAP + RING_SIDE + RELIEF + 0.05
    edges = np.linspace(-half, half, 21)
    strips = [CS.square([b - a, y1 - y0]).translate([xa + a, y0]) for a, b in zip(edges[:-1], edges[1:])]
    solid_to = [za] * len(strips)                      # each strip is solid body up to here
    live = list(range(len(strips)))
    z = za + step
    while live and z < za + 60:
        sl = body.slice(z)
        live = [i for i in live if (strips[i] - sl).area() < 0.02]
        for i in live:
            solid_to[i] = z
        z += step
    return edges, [h - za - POCKET_ROOF for h in solid_to]


def bearing(body, xa, za, zb, ye, snap=SNAP):
    """Snap-in bearing for one wheelset: (space to cut from the body, length of the clip).

    Along the axle, between the two wheel wells: a fixed saddle beside each wheel, and between them a spring clip
    whose throat is 2 x SNAP narrower than the axle (`snap` is only for test coupons). Slits free the clip from the
    saddles and a pocket of air frees it from the body, so it hangs only from the rib across its crown. The crown
    bends along the print layers; the thick sides and legs barely bend at all."""
    outline, crown = clip_outline()
    rim = za - zb
    yc = ye - SADDLE_L - SLIT                         # half length of the clip
    if yc < 3.0:
        raise ValueError(f'no room for a spring clip on the axle at x={xa}: {2 * yc:.1f} mm between the saddles')
    pocket, top, lost = clip_pocket(pocket_ceiling(body, xa, za, -yc - SLIT, yc + SLIT))
    if lost > 0.01:
        raise ValueError(f'the body is too low over the axle at x={xa}: {POCKET_ROOF} mm of roof over the clip would take '
                         f'{lost:.2f} mm2 out of the air the clip needs to open')
    ring = poly(outline)
    w, f = WEB_W / 2, RIB_FILLET
    arc = [(w + f - f * math.cos(t), crown + f - f * math.sin(t)) for t in np.linspace(0, math.pi / 2, 6)]
    half = [(w, 80.0)] + arc + [(w + f, crown - 0.4), (0.0, crown - 0.4), (0.0, 80.0)]
    rib2d = poly(half) + poly([(-x, z) for x, z in reversed(half)])
    rib = _ext(rib2d.translate([xa, za]), 'y', -300, 300)
    plain = box(xa - w, xa + w, -300, 300, za + crown - 0.4, 300)          # the rib without its fillets, where it crosses a slit
    air = _ext((pocket - ring).translate([xa, za]), 'y', -yc, yc) - rib
    cut = air + ext_y(shift(clip_bore(snap, rim), xa, za), -yc - 0.01, yc + 0.01)
    open_bore = shift(bore(), xa, za)
    for sg in (1, -1):
        y0, y1 = (yc, ye + 1) if sg > 0 else (-ye - 1, -yc)
        cut += ext_y(open_bore, y0, y1)               # the saddle, and on into the wheel well
        s0, s1 = (yc, yc + SLIT) if sg > 0 else (-yc - SLIT, -yc)
        cut += _ext(pocket.translate([xa, za]), 'y', s0, s1) - plain     # the slit: only the rib crosses it
        # a squashed first layer would bridge the slit and lock the clip, so the slit opens wider at the bed
        xw = AXLE_R + BEARING_GAP + RING_SIDE
        cut += M.hull_points([(x, y, z) for x in (xa - xw, xa + xw)
                              for y, z in ((s0 - BED_RELIEF, zb - 0.01), (s1 + BED_RELIEF, zb - 0.01), (s0, zb + BED_RELIEF), (s1, zb + BED_RELIEF))])
    return cut, 2 * yc, top


def steer_pose(man, t, sign, k=STEER):
    """A solid drawn round the axle's centre (axle along y), moved to where the wheelset stands relative to the body when
    the body leans by the fraction t of full lock; t > 0 is the left side pressed down. `sign` is 1 for a front axle and
    -1 for a rear one. The body tips over the end of its seat, so the axle keeps its height there."""
    y = math.copysign(k['seat'], t)
    return man.translate([0, -y, 0]).rotate([k['roll'] * t, 0, 0]).translate([0, y, 0]).rotate([0, 0, sign * k['yaw'] * t])


def steer_sweep(man, sign, k=STEER):
    """Everything a solid passes through from full lock to full lock."""
    return M.batch_boolean([steer_pose(man, t, sign, k) for t in np.linspace(-1, 1, STEER_STEPS)], m3.OpType.Add)


def tyre_sweep(R, big, sign, k=STEER):
    """The room both tyres of a steering axle pass through, round the axle's centre, with a little air."""
    y = big['track'] / 2 - big['tyre'] - 2.0
    tyre = M.cylinder(big['tyre'] + 3.0, R + 0.5, R + 0.5, 96).rotate([-90, 0, 0]).translate([0, y, 0])
    return steer_sweep(tyre + tyre.mirror([0, 1, 0]), sign, k)


def steer_bearing(body, xa, za, zb, ye, k=STEER, snap=SNAP):
    """The snap-in bearing of an axle that steers (see STEER): the same saddles, clip, slits and pocket as bearing(), with
    a bore swept through every position of the axle. Returns the space to cut, the clip's length, and its pocket's height.

    The roof of the bore is flat over the seat and climbs from there to both ends, so the axle can only rise at one end
    by turning. The clip's throat is as tight as everywhere else, but sits as far down as the axle's lower end comes."""
    sign = 1 if xa > 0 else -1
    yc = ye - k['saddle'] - SLIT
    rise = math.radians(k['roll']) * (yc - k['seat'])                 # the roof at the clip's ends is this much higher than its seat
    top = rise + k['crown'] - RING_TOP - CLIP_LIFT
    outline, crown = clip_outline(top)
    fat = poly(outline).offset(RELIEF, m3.JoinType.Round, 2.0, 24)
    xt, zt, r = _pocket_roof()
    pocket = fat + poly([(-xt, zt + top), (xt, zt + top), (0.0, zt + top + xt * r)])
    roof = zt + top + xt * r
    solid_to = min(pocket_ceiling(body, xa, za, -yc - SLIT, yc + SLIT)[1])
    if solid_to < roof:
        raise ValueError(f'the body is too low over the steering axle at x={xa}: {solid_to:.1f} mm for a pocket of {roof:.1f} mm')
    ring = poly(outline)
    w, f = WEB_W / 2, RIB_FILLET
    arc = [(w + f - f * math.cos(t), crown + f - f * math.sin(t)) for t in np.linspace(0, math.pi / 2, 6)]
    side = [(w, 80.0)] + arc + [(w + f, crown - 0.4), (0.0, crown - 0.4), (0.0, 80.0)]
    rib = _ext((poly(side) + poly([(-x, z) for x, z in reversed(side)])).translate([xa, za]), 'y', -300, 300)
    plain = box(xa - w, xa + w, -300, 300, za + crown - 0.4, 300)
    at = lambda man: man.translate([xa, 0, za])
    rb = AXLE_R + STEER_GAP
    circle = CS.circle(rb / math.cos(math.pi / 48), 48)
    ringed = poly([p for p in bore(gap=STEER_GAP) if p[1] > -rb * 0.2]) + circle      # flat roof above, closed below
    swept_ring = steer_sweep(_ext(ringed, 'y', -30, 30), sign, k)
    # the saddles' bore has a round roof: under a flat one the axle could rise without turning
    round_open = circle + CS.square([2 * rb, 60]).translate([-rb, -60])
    swept_open = steer_sweep(_ext(round_open, 'y', -30, 30), sign, k)
    slab = lambda a, c: box(-60, 60, a, c, -60, 60)
    h, rim = AXLE_R - snap, za - zb
    lead = 0.45
    throat = ext_y([(h, 0.0), (h, -rim + lead), (h + 0.8 * lead, -rim), (h + 0.8 * lead, -60), (-h - 0.8 * lead, -60), (-h - 0.8 * lead, -rim), (-h, -rim + lead), (-h, 0.0)], -yc - 0.01, yc + 0.01)
    air = _ext((pocket - ring).translate([xa, za]), 'y', -yc, yc) - rib
    cut = air + at(swept_ring ^ slab(-yc - 0.01, yc + 0.01)) + at(throat)
    for sg in (1, -1):
        y0, y1 = (yc, ye + 1) if sg > 0 else (-ye - 1, -yc)
        cut += at(swept_open ^ slab(y0, y1))
        s0, s1 = (yc, yc + SLIT) if sg > 0 else (-yc - SLIT, -yc)
        cut += _ext(pocket.translate([xa, za]), 'y', s0, s1) - plain
        xw = AXLE_R + BEARING_GAP + RING_SIDE
        cut += M.hull_points([(x, y, z) for x in (xa - xw, xa + xw)
                              for y, z in ((s0 - BED_RELIEF, zb - 0.01), (s1 + BED_RELIEF, zb - 0.01), (s0, zb + BED_RELIEF), (s1, zb + BED_RELIEF))])
    return cut, 2 * yc, roof


def clip_estimate(length, E=3100.0, mu=0.3, snap=SNAP, crown=RING_TOP):
    """Beam-theory figures for one spring clip of the given length: a calculation, not a measurement.

    Half of the clip is a curved beam from the rib to the throat, loaded sideways at the throat by the axle going
    through. Its wall is measured between the real inside and outside outlines. Returns its stiffness, the highest
    bending strain while the axle passes, the part of the bending stress that pulls print layers apart, and the force
    that pulls a seated axle straight out. E is the flexural modulus in MPa: data sheets for printed test bars give
    about 3100 for PLA and 1700 for PETG."""
    rb = AXLE_R + BEARING_GAP
    h = AXLE_R - snap
    dt = math.sqrt(rb * rb - h * h)                   # the throat is this far below the axle centre
    inner = np.array(clip_bore(snap)[:17])            # right half: roof corner, shoulder, circle, throat
    inner = np.vstack([[WEB_W / 2 + RIB_FILLET / 2, inner[0][1]], inner])      # the rib and its fillet hold the crown
    skin, high = clip_outline(crown - RING_TOP)
    outer = np.array([(0.0, high)] + skin[:17][::-1])
    seg = np.diff(inner, axis=0)
    cum = np.concatenate([[0], np.cumsum(np.hypot(seg[:, 0], seg[:, 1]))])
    u = np.linspace(0, cum[-1], 1500)
    P = np.column_stack([np.interp(u, cum, inner[:, 0]), np.interp(u, cum, inner[:, 1])])
    T = np.gradient(P, axis=0)
    T /= np.hypot(T[:, 0], T[:, 1])[:, None]
    N = np.column_stack([-T[:, 1], T[:, 0]])          # outward, away from the bore
    A, B = outer[:-1], outer[1:] - outer[:-1]
    den = N[:, None, 0] * B[None, :, 1] - N[:, None, 1] * B[None, :, 0]
    den = np.where(np.abs(den) < 1e-12, 1e-12, den)
    dx, dz = A[None, :, 0] - P[:, None, 0], A[None, :, 1] - P[:, None, 1]
    tt = (dx * B[None, :, 1] - dz * B[None, :, 0]) / den
    vv = (dx * N[:, None, 1] - dz * N[:, None, 0]) / den
    t = np.where((tt > 0) & (vv >= -1e-9) & (vv <= 1 + 1e-9), tt, 1e9).min(axis=1)       # wall thickness along the normal
    C = P + N * t[:, None] / 2
    ds = np.hypot(np.gradient(C[:, 0]), np.gradient(C[:, 1]))
    arm = C[:, 1] + dt
    k = 1 / np.sum(arm ** 2 / (E * length * t ** 3 / 12) * ds)
    sig = 6 * k * snap * arm / (length * t ** 2)
    tz = np.abs(np.gradient(C[:, 1]) / ds)
    th = np.radians(np.linspace(math.degrees(math.asin(h / AXLE_R)) + 0.1, 89.9, 400))
    grip = ((AXLE_R * np.sin(th) - h) / np.tan(th - math.atan(mu))).max()
    return dict(stiffness_n_per_mm=round(float(k), 1), peak_stress_mpa=round(float(sig.max()), 1), peak_strain_pct=round(float(sig.max() / E * 100), 2),
                across_layers_mpa=round(float((sig * tz ** 2).max()), 1), pull_out_n=round(float(2 * k * grip), 1))


def steer_clip_estimate(length, E=3100.0, k=STEER):
    """clip_estimate() for a steering clip, whose crown is thickest over the seat and thins towards both ends: slices of
    the clip that open together, so their forces add up and the thickest slice has the highest strain."""
    yc, r = length / 2, math.radians(k['roll'])
    edge = np.linspace(0, yc, 13)
    mid = (edge[1:] + edge[:-1]) / 2
    thick = [k['crown'] + BEARING_GAP - STEER_GAP + r * (yc - max(y, k['seat'])) for y in mid]
    parts = [clip_estimate(2 * (b - a), E, crown=t) for a, b, t in zip(edge[:-1], edge[1:], thick)]
    out = {key: max(p[key] for p in parts) for key in ('peak_stress_mpa', 'peak_strain_pct', 'across_layers_mpa')}
    return dict(stiffness_n_per_mm=round(sum(p['stiffness_n_per_mm'] for p in parts), 1), **out, pull_out_n=round(sum(p['pull_out_n'] for p in parts), 1))


# ---------------- engraving / inlays ----------------
def band(solid, axis, d):
    v = [0, 0, 0]
    if axis == 'z':
        v[2] = -d
        return solid - solid.translate(v)
    i = 'xy'.index(axis)
    v[i] = d
    a = solid.translate(v)
    v[i] = -d
    return solid - (a ^ solid.translate(v))


def lean_z(corners, lean):
    """Plan outline for glass on a sloping surface (a screen, a fastback): a prism through the given corner points
    (x, y, z) on the body, leaning `lean` degrees from the vertical towards the nose (negative: towards the tail).
    Pass it to engrave(group, 'z', lean_z(...), lean): the recess is then cut square to the slope, so its lower
    edge is a full wall and not a wedge that is too thin to print. Keep the lean under 40 degrees."""
    t = math.tan(math.radians(lean))
    return ext_z([(x - z * t, y) for x, y, z in corners], -40, 120).transform(np.array([[1, 0, t, 0], [0, 1, 0, 0], [0, 0, 1, 0]], float))


def surface(solid, axis, sg, u, v):
    e = 0.01
    nd = box(u - e, u + e, -300, 300, v - e, v + e) if axis == 'y' else box(-300, 300, u - e, u + e, v - e, v + e)
    hit = nd ^ solid
    if hit.is_empty():                # a corner just over a rounded edge: take the skin a little lower (<= 2 mm)
        for dv in np.arange(0.25, 2.01, 0.25):
            hit = (nd.translate([0, 0, -dv])) ^ solid
            if not hit.is_empty():
                break
    if hit.is_empty():
        raise ValueError(f'engraving vertex off the body: {axis}{sg:+d} {u},{v}')
    bb = hit.bounding_box()
    i = 'xy'.index(axis)
    return bb[3 + i] if sg > 0 else bb[i]


def pocket(solid, axis, sg, pts, d, fine=False):
    """Chamfered recess: walls lean ~51 deg so no face overhangs and no lip is thinner than the skin.
    fine: sample the skin densely, so the recess edge follows a curved (lofted) body cleanly."""
    es, gs = (0.6 * SCALE, 1.2 * SCALE) if fine else (2.0 * SCALE, 2.4 * SCALE)
    outer = poly(pts)
    for _ in range(40):
        inner = outer.offset(-1.25 * (d + POCKET_PROUD), m3.JoinType.Miter)
        if not inner.is_empty():
            break
        d *= 0.7
    else:
        raise ValueError(f'recess too narrow for a chamfered pocket (needs > 1 mm): {pts}')
    lo_u, hi_u = np.asarray(outer.to_polygons()[0])[:, 0].min(), np.asarray(outer.to_polygons()[0])[:, 0].max()
    if fine and hi_u - lo_u > POCKET_CHUNK * 1.5:
        # a long recess on a body that curves in plan (waist, taper): one convex hull would bridge the hollow and
        # leave the recess zero-deep in the middle, so build it in short overlapping chunks that each follow the skin
        cuts = np.linspace(lo_u, hi_u, int(math.ceil((hi_u - lo_u) / POCKET_CHUNK)) + 1)
        parts = []
        for a0, a1 in zip(cuts[:-1], cuts[1:]):
            strip = CS.square([a1 - a0 + 1.0, 1000]).translate([a0 - 0.5, -500])
            o, i = outer ^ strip, inner ^ strip
            if o.is_empty() or i.is_empty():
                continue
            parts.append(_pocket_hull(solid, axis, sg, o, i, d, es, gs))
        return M.batch_boolean(parts, m3.OpType.Add) ^ solid
    return _pocket_hull(solid, axis, sg, outer, inner, d, es, gs) ^ solid


POCKET_CHUNK = 6.0 * SCALE       # mm, longest stretch of a fine recess built as one hull
POCKET_PROUD = 0.4 * SCALE       # a recess is cut from this far outside the skin, so its rim is clean


def _pocket_hull(solid, axis, sg, outer, inner, d, es, gs):
    P = []
    for ring, off in ((outer.to_polygons()[0], POCKET_PROUD * sg), (inner.to_polygons()[0], -d * sg)):
        ring = np.asarray(ring, float)
        pts2 = []
        for p, q in zip(ring, np.roll(ring, -1, axis=0)):          # dense edge samples so the hull follows creases
            n = max(1, int(np.linalg.norm(q - p) / es))
            pts2 += [p + (q - p) * t / n for t in range(n)]
        lo, hi = ring.min(0), ring.max(0)
        e1 = np.roll(ring, -1, axis=0) - ring
        for gx in np.arange(lo[0] + gs / 2, hi[0], gs):             # interior grid (convex test)
            for gy in np.arange(lo[1] + gs / 2, hi[1], gs):
                c = e1[:, 0] * (gy - ring[:, 1]) - e1[:, 1] * (gx - ring[:, 0])
                if (c > 0.05).all() or (c < -0.05).all():
                    pts2.append(np.array([gx, gy]))
        for u, v in pts2:
            w = surface(solid, axis, sg, u, v) + off
            P.append((u, w, v) if axis == 'y' else (w, u, v))
    return M.hull_points(P)


def rect(a0, a1, b0, b1):
    return [(a0, b0), (a1, b0), (a1, b1), (a0, b1)]


def symq(lo, hi):                # [(half, z_lo)], [(half, z_hi)] -> symmetric quad in front view
    return [(-lo[0], lo[1]), (lo[0], lo[1]), (hi[0], hi[1]), (-hi[0], hi[1])]


# ---------------- body shells from 3DJ CAD ----------------
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def shell(name):
    """A car's body shell as modelled in 3DJ CAD (B-Rep): {part: solid} read from cars/<name>/src/shell/*.stl,
    the per-part export of cars/<name>/src/<name>-shell.3dj.js (see scripts/shell_3dj.py). Parts named bumper-*
    are joined into one 'bumper'. The shell is styling only; every fit value is cut in by Car.build()."""
    d = os.path.join(ROOT, 'cars', name, 'src', 'shell')
    parts = {}
    for f in sorted(os.listdir(d)):
        if not f.endswith('.stl'):
            continue
        t = trimesh.load(os.path.join(d, f), force='mesh')
        t.vertices = np.round(t.vertices, 5)         # STL stores 32-bit floats: snap back onto the drawn numbers
        t.merge_vertices()
        man = M(m3.Mesh64(vert_properties=np.asarray(t.vertices, np.float64), tri_verts=np.asarray(t.faces, np.uint64)))
        if man.status() != m3.Error.NoError or man.volume() <= 0:
            raise ValueError(f'{name}: shell part {f} is not a closed solid ({man.status()})')
        key = f[:-4].split('-')[0] if f.startswith('bumper') else f[:-4]
        parts[key] = parts[key] + man if key in parts else man
    return parts


def makers_mark(x, zb):
    """The mark in shared/mark.json (scripts/make_mark.py), sunk MARK_D into an underside at height zb and centred on x.
    It runs across the car, mirrored in plan so that it reads the right way round when the car is turned over."""
    rings = json.load(open(os.path.join(ROOT, 'shared', 'mark.json')))['rings']
    cs = CS([[(v, u) for u, v in reversed(r)] for r in rings])
    return cs.extrude(MARK_D + 1.0).translate([x, 0, zb - 1.0])


INLAYS = ('glass', 'accent', 'lamp')       # the recessed inlay groups of a car, each with its own colour in the showcase


class Car:
    """One car, described at master size (see SCALE). build() takes it to printed size first, so after build() every
    attribute (L, W, zb, axles, mount, the solids) is in printed millimetres."""

    def __init__(s, name, L, W, zb, axles):
        s.name, s.L, s.W, s.zb, s.axles = name, L, W, zb, axles   # axles: [(x, R)]
        s.printed = False
        s.base = s.top = s.dark = None
        s.glass, s.accent, s.lamp = [], [], []   # recessed inlays: windows, the car's accent colour, and lamps in a second colour
        s.adds = []
        s.arch = 'round'             # 'round' or 'suv'
        s.arch_roof = 'pointed'      # 'pointed' (tall cavity roof) or 'basket' (low bonnets: arc, 47 deg shoulders, short bridge);
                                     # one name for the car, or one per axle such as ('basket', 'pointed') for a low nose and a tall tail
        s.arch_skin = False          # True with a 'basket' roof: the body side still shows the opening of s.arch, and the basket hides behind the skin
        s.mount = None               # (x, roof z) of the add-on socket
        s.big = None                 # MONSTER for the big wheelset, else the family wheelset
        s.long = False               # True for a car longer than TRACK_L on purpose
        s.steer = None               # STEER for a truck that steers when it is pressed on one side
        s.trim = None                # bumpers, from the 3DJ shell: joined to the body, coloured like the hubs in the showcase
        s.clad = None                # lower cladding band, from the 3DJ shell: rockers, chin and rear valance in one piece
        s.clad_trim = False          # True: the cladding and the arch flares take the bumper colour, like an off-roader's
        s.clad_top = False           # True: the cladding takes the 'top' colour, like the dark lower half of a two-tone body
        s.cuts = []                  # solids removed from the body before details (a pickup bed, a vent)
        s.fine = False               # dense recess sampling for smooth lofted bodies
        s.details = []               # small solids set on the finished skin: [(solid, colour)], colour 'paint', 'top' or 'trim' (see detail)
        s.blocks = []                # raised blocks: lamps, light bars, slats (see raised)
        s.lip_in = 0.0               # extra inward depth of the arch lips, so they stay attached where the plan tapers
        s.cabin = None               # a see-through version: shared/cabin.py Cabin, in printed millimetres
        s.inside = None              # its interior, set by build()

    def engrave(s, group, axis, shapes, sign=0, d=0.7, over=None):
        """A recessed inlay in one of the INLAYS colours. `over` names one detail solid to cut it into, such as the lens of
        a camera pod or the bore of an exhaust; without it the recess is cut into the skin, under any details."""
        getattr(s, group).append((axis, shapes, sign, d, over))

    def detail(s, man, colour='paint'):
        """A small solid from the shell (a mirror, a lip, a handle, a pod) that sits on the finished skin: it is joined on
        after the windows and lamps are cut, so it covers them instead of bending them."""
        s.details.append((man, colour))

    def raised(s, colour, axis, shapes, sign=0, h=1.0, over=None):
        """A block standing `h` proud of the skin: a lamp, a light bar, a slat. This is how a small feature survives a
        0.4 mm nozzle and 0.2 mm layers, where a shallow cut closes up or gets lost between the layer steps. Each shape is
        the convex outline of the block's front face, drawn like an engraving: (x, z) for axis 'y', (y, z) for 'x' with sign
        1 or -1, and plan points (x, y) for 'z', where sign is the lean of the slope in degrees (see lean_z). The sides slope
        out to the skin and an underside slopes 51 degrees, so nothing needs supports. `colour` is an INLAYS group, 'paint',
        'top' or 'trim'. `over` names one detail solid to stand it on."""
        s.blocks.append((colour, axis, shapes, sign, h, over))

    def to_print_size(s):
        """Master drawing to printed size, once: the styling solids, positions and engravings shrink by SCALE, and each
        wheel gets its printed radius. Fit values are not touched: they are cut in at their real size by build()."""
        if s.printed:
            return
        k = kx = ky = SCALE
        if not s.big:                                                    # narrow it until its widest solid or its wheel faces fit the track
            solids = [m for m in [s.base, s.top, s.trim, s.clad, *s.adds, *[d for d, _ in s.details]] if m is not None]
            boxes = [m.bounding_box() for m in solids]
            half = max(max(abs(b[1]), abs(b[4])) for b in boxes)
            ky = min(k, TRACK_W / 2 / half, (TRACK_W - 2 * max(STICK, LIP_H)) / s.W)
            if not s.long:
                kx = min(k, TRACK_L / (max(b[3] for b in boxes) - min(b[0] for b in boxes)))
        s.k = (kx, ky, k)
        flat = {'x': (ky, k), 'y': (kx, k), 'z': (kx, ky)}               # scale of a point list drawn in the view along each axis
        sc = lambda man: None if man is None else man.scale([kx, ky, k])
        s.base, s.top, s.trim, s.clad = sc(s.base), sc(s.top), sc(s.trim), sc(s.clad)
        s.adds, s.cuts = [sc(a) for a in s.adds], [sc(a) for a in s.cuts]
        s.L, s.W, s.zb, s.lip_in = s.L * kx, s.W * ky, s.zb * k, s.lip_in * k
        s.axles = [(x * kx, wheel_radius(R)) for x, R in s.axles]
        if s.mount:
            s.mount = (s.mount[0] * kx, s.mount[1] * k)
        for g in INLAYS:                                                 # side and end views are point lists; plan shapes are solids
            setattr(s, g, [(axis, sc(shapes) if axis == 'z' else [[(u * flat[axis][0], v * flat[axis][1]) for u, v in pts] for pts in shapes], sign, d * k, over)
                           for axis, shapes, sign, d, over in getattr(s, g)])
        printed = {id(man): sc(man) for man, _ in s.details}
        for g in INLAYS:
            setattr(s, g, [(*e[:4], None if e[4] is None else printed[id(e[4])]) for e in getattr(s, g)])
        s.details = [(printed[id(man)], colour) for man, colour in s.details]
        s.blocks = [(colour, axis, [[(u * flat[axis][0], v * flat[axis][1]) for u, v in pts] for pts in shapes], sign, h * k, None if over is None else printed[id(over)])
                    for colour, axis, shapes, sign, h, over in s.blocks]
        s.printed = True

    def build(s, wheel_style):
        s.wheel_style = wheel_style
        s.to_print_size()
        solid = s.base + s.top if s.top is not None else s.base
        for a in s.adds:
            solid += a
        for cut in s.cuts:
            solid -= cut
        W, zb = s.W, s.zb
        if s.trim is not None:
            solid += s.trim
        # fender lips: a low rim round each arch that follows the body silhouette
        reach = solid + solid.translate([0, LIP_H, 0]) + solid.translate([0, -LIP_H, 0])
        lips, skin_cut, skin_fill = None, None, None
        foot = solid.slice(zb + 0.02)                # where the body meets the bed: a tucked rocker stands inboard of W/2
        roofs = [s.arch_roof] * len(s.axles) if isinstance(s.arch_roof, str) else list(s.arch_roof)
        for (xa, R), roof in zip(s.axles, roofs):
            rc = R + (s.steer['arch'] if s.steer else ARCH_GAP)
            hole = poly(shift(arch_basket(rc) if roof == 'basket' and not s.arch_skin else opening(rc, s.arch), xa, R))
            ring = hole.offset(LIP_W, m3.JoinType.Round if s.arch == 'round' else m3.JoinType.Miter, 2.0, 32) - hole
            fill = poly(shift(arch(rc, roof), xa, R)) - hole          # closes the cavity down to the visible opening
            # a flare has to stay rooted in the body all the way down a tucked rocker, or it leaves a slot and a knife edge on the bed
            root = 0.0
            for x in np.linspace(xa - rc - LIP_W, xa + rc + LIP_W, 13):
                strip = foot ^ CS.square([0.1, W]).translate([x - 0.05, 0])
                if not strip.is_empty():
                    root = max(root, W / 2 - SKIN - s.lip_in - strip.bounds()[3])
            root = min(root + 0.3, 4.0) if root > 0.05 else 0.0
            for y0, y1 in ((W / 2 - SKIN - s.lip_in, W / 2 + LIP_H), (-W / 2 - LIP_H, -W / 2 + SKIN + s.lip_in)):
                ex = lambda cs: cs.extrude(y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])
                deep = lambda cs: cs.extrude(y1 - y0 + root).rotate([90, 0, 0]).translate([0, y1 + (root if y1 < 0 else 0), 0])
                lip = deep(ring) ^ reach ^ box(-300, 300, -300, 300, zb, 300)
                lips = lip if lips is None else lips + lip
                cut = ex(hole)
                if s.clad is not None:                # the cladding stands a little prouder than the flares: open the arch through it too
                    cut += cut.translate([0, SCALE if y1 > 0 else -SCALE, 0])
                skin_cut = cut if skin_cut is None else skin_cut + cut
                f = ex(fill) ^ reach
                if s.arch_skin or roof != 'basket':   # the top of the opening is an overhang as deep as its skin: keep only the face of it
                    t = LIP_H + ARCH_FACE
                    f -= reach.translate([0, -t if y1 > 0 else t, 0])
                if s.steer:                           # leave the turning tyres their room
                    f -= tyre_sweep(R, s.big, 1 if xa > 0 else -1, s.steer).translate([xa, 0, R])
                skin_fill = f if skin_fill is None else skin_fill + f
        if s.trim is not None:                       # a flare stops at a bumper instead of climbing over or under it
            for bar in s.trim.decompose():
                bb = bar.bounding_box()
                lips -= box(bb[0], bb[3], -300, 300, -300, bb[5])
        solid += lips
        s.adds.append(lips)
        if s.clad is not None:                       # after the flares, so they grow out of the cladding instead of riding on it
            solid += s.clad
            if s.clad_trim:
                s.trim = s.clad + lips if s.trim is None else s.trim + s.clad + lips
            elif not s.clad_top:
                s.adds.append(s.clad)
        # wheels
        sets, cav = [], None
        for (xa, R), roof in zip(s.axles, roofs):
            ws, info = wheelset(R, W, wheel_style, big=s.big)
            c = wheel_cavity(R, W, xa, R, info, roof)
            if s.steer:
                c = steer_sweep(c.translate([-xa, 0, -R]), 1 if xa > 0 else -1, s.steer).translate([xa, 0, R])
                c ^= box(-300, 300, -300, 300, -300, 2 * R + s.steer['roof'])
            cav = c if cav is None else cav + c
            sets.append(dict(mesh=ws, x=xa, R=R, len=2 * info['yo'], ye=info['ye']))
        if not s.big and not s.long:
            cav += loop_rake(solid, s.axles, zb)
        # inlays and raised blocks first (on the uncut skin), then the details on top of them, then the functional cuts
        inl = {}
        body = solid

        def inlay(on_details):
            for g in INLAYS:
                tot = None
                for axis, shapes, sign, d, over in getattr(s, g):
                    if (over is not None) != on_details:
                        continue
                    skin = solid if over is None else over
                    if axis == 'z':
                        if sign:                      # cut along a line that leans `sign` degrees from the vertical (see lean_z)
                            t = math.radians(sign)
                            pieces = [(skin - skin.translate([-d * math.sin(t), 0, -d * math.cos(t)])) ^ shapes]
                        else:
                            pieces = [band(skin, 'z', d) ^ shapes]
                        if s.mount and over is None:  # keep roof graphics clear of the add-on post
                            mx = s.mount[0]
                            pieces = [p - box(mx - POST_L / 2 - 1.2, mx + POST_L / 2 + 1.2, -POST_W / 2 - 1.2, POST_W / 2 + 1.2, -300, 300) for p in pieces]
                    else:
                        pieces = [pocket(skin, axis, sg, pts, d, s.fine and over is None) for pts in shapes for sg in ((1, -1) if sign == 0 else (sign,))]
                    for piece in pieces:
                        tot = piece if tot is None else tot + piece
                if tot is not None:
                    yield g, tot - cav

        def set_in(g, tot):                          # a later recess wins where two overlap: a lamp inside a dark panel keeps its own colour
            for other in inl:
                inl[other] -= tot
            if g is not None:
                inl[g] = inl[g] + tot if g in inl else tot
        cuts = list(inlay(False))
        for g, tot in cuts:
            body -= tot
            set_in(g, tot)
        s.lit = None                                 # every raised block in an inlay colour

        def show(colour, man):                       # which colour piece of the showcase a joined-on solid belongs to
            if colour in INLAYS:
                inl[colour] = inl[colour] + man if colour in inl else man
                s.lit = man if s.lit is None else s.lit + man
            elif colour == 'paint':
                s.adds.append(man)
            elif colour == 'trim':
                s.trim = man if s.trim is None else s.trim + man
            else:                                     # shows in the 'top' colour
                s.dark = man if s.dark is None else s.dark + man

        def stand(on_details):
            nonlocal body
            for colour, axis, shapes, sign, h, over in s.blocks:
                if (over is not None) != on_details:
                    continue
                for pts in shapes:
                    for sg in (1, -1) if sign == 0 and axis == 'y' else (sign,):
                        man = block(solid if over is None else over, axis, sg, pts, h, s.fine and over is None) - cav - skin_cut
                        body += man
                        set_in(None, man)
                        show(colour, man)
        stand(False)
        for man, colour in s.details:
            body += man
            for g in inl:
                inl[g] -= man
            if s.lit is not None:
                s.lit -= man
            show(colour, man)
        for g, tot in list(inlay(True)):
            body -= tot
            set_in(g, tot)
        stand(True)
        body = body - cav - skin_cut + (skin_fill ^ solid)
        if s.cabin:
            body = s.cabin.apply(s, body, inl)
        if s.mount:
            body -= mount_socket(*s.mount)
        # snap-in bearings: the bore, the slits and the air round each clip. The body stays solid everywhere else:
        # the slicer hollows it (see docs/print-settings.md), which costs less filament than a modelled inner wall.
        for (xa, R), ws in zip(s.axles, sets):
            cut, ws['clip'], ws['pocket'] = steer_bearing(body, xa, R, zb, ws['ye'], s.steer) if s.steer else bearing(body, xa, R, zb, ws['ye'])
            body -= cut
        s.mark_x = sum(x for x, _ in s.axles) / len(s.axles)
        body -= makers_mark(s.mark_x, zb)
        body = drop_slivers(body)
        s.body, s.sets, s.inl, s.solid = body, sets, inl, solid
        return s


def top_at(solid, x, y):
    """Height of a solid's skin at (x, y), seen from above."""
    hit = box(x - 0.01, x + 0.01, y - 0.01, y + 0.01, -300, 300) ^ solid
    if hit.is_empty():
        raise ValueError(f'raised block off the body: x {x:.1f}, y {y:.1f}')
    return hit.bounding_box()[5]


BLOCK_SIDE, BLOCK_UNDER = 0.4, 1.25     # how far a raised block spreads per mm of height on its way down to the skin: sides, underside


def block(solid, axis, sg, face, h, fine=False):
    """The solid of a raised block (see Car.raised), at printed size: hulls between the skin and the front face."""
    face = np.asarray(poly(face).to_polygons()[0], float)
    n = len(face)
    e = np.roll(face, -1, axis=0) - face                                  # edges, counter-clockwise: outward normal (dy, -dx)
    nrm = np.column_stack([e[:, 1], -e[:, 0]]) / np.linalg.norm(e, axis=1)[:, None]
    grow = np.full(n, BLOCK_SIDE * h) if axis == 'z' else h * (BLOCK_SIDE + (BLOCK_UNDER - BLOCK_SIDE) * np.clip(-nrm[:, 1], 0, 1))
    foot = []
    for i in range(n):                                                    # corners stay mitred: the point count stays the same
        a, b = nrm[i - 1], nrm[i]
        foot.append(face[i] + np.linalg.solve(np.array([a, b]), np.array([grow[i - 1], grow[i]])) if abs(a[0] * b[1] - a[1] * b[0]) > 1e-3 else face[i] + b * grow[i])
    foot = np.array(foot)
    sink = 1.2 * SCALE                                                    # deeper than any recess it may stand in
    if axis == 'z':
        t = math.radians(sg)
        up = np.array([math.sin(t), 0, math.cos(t)])
        at = lambda ring, off: [np.array([x, y, top_at(solid, x, y)]) + up * off for x, y in _dense(ring, 1.2 * SCALE)]
    else:
        put = lambda u, v, w: (u, w, v) if axis == 'y' else (w, u, v)
        at = lambda ring, off: [put(u, v, surface(solid, axis, sg, u, v) + off * sg) for u, v in _dense(ring, 1.2 * SCALE)]
    lo, hi = face[:, 0].min(), face[:, 0].max()
    k = int(math.ceil((hi - lo) / POCKET_CHUNK)) if fine and axis != 'z' else 1       # on a body that curves in plan, short hulls follow the skin
    cuts, parts = np.linspace(lo, hi, k + 1), []
    for i in range(k):
        strip = CS.square([1000, 1000]).translate([cuts[i] - 0.3 if i else -500, -500]) ^ CS.square([1000, 1000]).translate([(cuts[i + 1] + 0.3 if i < k - 1 else 500) - 1000, -500])
        f, o = ((poly(r) ^ strip).to_polygons()[0] for r in (face, foot))
        parts.append(M.hull_points([tuple(p) for p in at(o, -sink) + at(o, 0.0) + at(f, h)]))
    return M.batch_boolean(parts, m3.OpType.Add)


def _dense(ring, step):
    ring = np.asarray(ring, float)
    return [p + (q - p) * t / m for p, q in zip(ring, np.roll(ring, -1, axis=0)) for m in [max(1, int(np.linalg.norm(q - p) / step))] for t in range(m)]


def drop_slivers(man, min_mm3=1.0):
    """remove zero-volume boolean debris (separate shells under min_mm3), keep everything else"""
    parts = man.decompose()
    if len(parts) < 2:
        return man
    return M.batch_boolean([p for p in parts if p.volume() >= min_mm3], m3.OpType.Add)


def tm(man):
    """A solid as a triangle mesh. Where four faces meet in one point (a bumper's underside crossing the cladding at a
    body corner) a union can leave two vertices a rounding error apart with empty triangles between them; in a 32-bit
    STL they collapse into an edge shared by four triangles. Weld those vertices and drop the empty triangles here.
    A mesh with none of them comes through untouched."""
    me = man.to_mesh()
    v, f = np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts)
    _, first, inv = np.unique(v.astype(np.float32), axis=0, return_index=True, return_inverse=True)
    g = first[inv.reshape(-1)][f]                    # each corner as the first vertex that shares its 32-bit position
    empty = (g[:, 0] == g[:, 1]) | (g[:, 1] == g[:, 2]) | (g[:, 2] == g[:, 0])
    if empty.any():
        f = g[~empty]
    return trimesh.Trimesh(v, f, process=False)


def save(man, path):
    t = tm(man)
    t.export(path)
    return t


SUBD_CREASE = {1: 0.5, 3: 0.7, 4: 0.7}      # rocker tuck line and the shoulder chamfer stay crisp


def subd_loft(stations, ky=1.0, plan=None, waist=None, crease=None, round=0.5):
    """Blender subdivision-surface body (see shared/subd.py): the same stations, one curvature-smooth surface."""
    from subd import subd_loft as _sl
    man, err = _sl(stations, ky, plan, waist, crease, round)
    if err > 0.15:
        print(f'  subd fit: stations matched to {err:.2f} mm', file=sys.stderr)
    return man


# ---------------- Bauhaus / Art Deco kit: simple solids with flat faces and 45-degree chamfers ----------------
def _ext(cs, axis, a0, a1):
    if axis == 'y':
        return cs.extrude(a1 - a0).rotate([90, 0, 0]).translate([0, a1, 0])
    if axis == 'x':
        return cs.extrude(a1 - a0).transform(np.array([[0, 0, 1, a0], [1, 0, 0, 0], [0, 1, 0, 0]], float))
    return cs.extrude(a1 - a0).translate([0, 0, a0])


def cprism(pts, axis, a0, a1, c=1.2):
    """a convex polygon (side view (x,z) for 'y', front view (y,z) for 'x', plan (x,y) for 'z') extruded from a0 to a1,
    every edge chamfered c at 45 degrees: the basic Bauhaus solid"""
    p = poly(pts)
    q = p.offset(-c, m3.JoinType.Miter)
    return M.batch_hull([_ext(p, axis, a0 + c, a1 - c), _ext(q, axis, a0, a1)])


def ccyl(axis, r, a0, a1, u, v, c=1.0, n=72, r1=None):
    """cylinder (or cone to r1) along axis, centred on (u, v) in the other two axes, both ends chamfered c"""
    r1 = r if r1 is None else r1
    P = []
    for a, rr in ((a0, r - c), (a0 + c, r), (a1 - c, r1), (a1, r1 - c)):
        for t in np.linspace(0, 2 * math.pi, n, endpoint=False):
            p, q = u + rr * math.cos(t), v + rr * math.sin(t)
            P.append((a, p, q) if axis == 'x' else (p, a, q) if axis == 'y' else (p, q, a))
    return M.hull_points(P)


def circle(cx, cz, r, n=40):
    return [(cx + r * math.cos(t), cz + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def arc_window(cx, cz, r, z0, x0=-1e9, x1=1e9, n=40):
    """side-glass shape under a roof arc: the part of a circle (cx, cz, r) above z0, cut to x0..x1"""
    pts = [(cx + r * math.cos(t), cz + r * math.sin(t)) for t in np.linspace(0, math.pi, n * 2)]
    pts = [(x, z) for x, z in pts if z >= z0 and x0 <= x <= x1]
    xa, xb = pts[-1][0], pts[0][0]
    return pts + [(xa, z0), (xb, z0)]


def body3(side, plan, section, c=1.2, L=80.0, W=40.0, z0=-10.0, z1=80.0):
    """hard-surface body from three views, each a convex polygon extruded with chamfered edges:
    side (x,z) x plan (x,y) x cross-section (y,z). The section's upper side leaning in gives a crisp shoulder crease."""
    return cprism(side, 'y', -W, W, c) ^ cprism(plan, 'z', z0, z1, c) ^ cprism(section, 'x', -L, L, c)


def sym_section(half):
    """[(halfwidth, z)] from the bottom up -> closed symmetric cross-section"""
    return [(y, z) for y, z in half] + [(-y, z) for y, z in reversed(half)]
