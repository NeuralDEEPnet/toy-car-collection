#!/usr/bin/env python3
"""Shared wheel, axle and body engine for the toy car collection.

Single source of truth for every fit value. Cars import this module and only describe their own shape.
All clearances are CAD starting values until a row in shared/README.md says a print proved them.

Architecture (same as a die-cast toy): BODY + BASEPLATE trap two one-piece WHEELSETS
(axle + two wheels) in V-roof bearing channels. Nothing small can come loose once the
baseplate is pinned and screwed/glued.

x = length (front +x), y = width, z = up, millimetres.
"""
import json, math, os, sys
import numpy as np
import manifold3d as m3
import trimesh

M, CS = m3.Manifold, m3.CrossSection

# ---- fit constants (FDM, 0.4 mm nozzle) ----
AXLE_R = 3.0          # 6 mm printed axle
BEARING_GAP = 0.35    # radial clearance axle <-> channel
ARCH_GAP = 1.1        # radial clearance tyre <-> arch
SIDE_GAP = 1.2        # axial clearance wheel <-> body
PLATE_T = 2.4
PEG_D, PEG_HOLE_D, PEG_H = 4.0, 4.15, 4.5
CONE = 1.15           # wheel back-cone run per mm of radius (steeper than 45 deg, prints unsupported)
TREAD = 8.0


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


def arch(rc):                    # wheel arch outline around (0,0): true arc, 42 deg tangent shoulders, short flat roof
    th, f = math.radians(42), 0.16 * rc
    top = (rc - f * math.cos(th)) / math.sin(th)
    n = 7
    k = rc / math.cos(th / (2 * n))          # circumscribed, so the chords never eat into the clearance
    arc = [(rc, 0)] + [(k * math.cos(a), k * math.sin(a)) for a in np.linspace(th / (2 * n), th - th / (2 * n), n)]
    right = [(rc, -60)] + arc + [(f, top)]
    return right + [(-x, z) for x, z in reversed(right)]


# roof mount for add-on parts: one flush socket in every roof, one peg under every add-on
POST_L, POST_W, POST_H = 12.0, 7.0, 3.5     # post footprint and height
SOCKET_GAP = 0.2                             # clearance per side, post <-> socket (untested)
SOCKET_RIB = 0.3                             # crush ribs stand this far into the socket, so the fit is a light press
SOCKET_DEPTH = 3.9


def mount_peg():
    """Peg under an add-on: hangs below z=0, chamfered tip, overlaps 1 mm into the part above."""
    a, b, t = POST_L / 2, POST_W / 2, 0.8
    return M.hull_points([(sx * a, sy * b, 1) for sx in (1, -1) for sy in (1, -1)] +
                         [(sx * a, sy * b, -POST_H + t) for sx in (1, -1) for sy in (1, -1)] +
                         [(sx * (a - t), sy * (b - t), -POST_H) for sx in (1, -1) for sy in (1, -1)])


def mount_socket(x, z):
    """Flush pocket in a car roof at (x, roof z): an open-topped recess with four crush ribs, nothing to bridge."""
    a, b, h = POST_L / 2 + SOCKET_GAP, POST_W / 2 + SOCKET_GAP, SOCKET_DEPTH
    cav = box(-a, a, -b, b, -h, 0.5)
    for sx in (-3.2, 3.2):
        for sy in (1, -1):
            cav -= box(sx - 0.5, sx + 0.5, sy * b - (SOCKET_RIB if sy > 0 else 0), sy * b + (SOCKET_RIB if sy < 0 else 0), -h - 1, 1)
    return cav.translate([x, 0, z])


BUMPER_OUT, BUMPER_WRAP = 1.7, 4.5   # bumper stands this proud and wraps this far round each end


LIP_W, LIP_H = 2.6, 1.2          # fender flare: width round the arch, height proud of the body side
SKIN = 1.6                       # depth of body side that carries the visible arch opening


def opening(rc, style):
    """Visible wheel-arch opening in the body side, around (0,0). The printable pointed cavity hides behind it."""
    if style == 'suv':           # squared-off arch with angled corners
        return [(rc, -60), (rc, 0.25 * rc), (0.6 * rc, 1.06 * rc), (-0.6 * rc, 1.06 * rc), (-rc, 0.25 * rc), (-rc, -60)]
    n = 24                       # true half circle, circumscribed so the chords keep the clearance
    k = rc / math.cos(math.pi / (2 * n))
    return [(rc, -60), (rc, 0)] + [(k * math.cos(a), k * math.sin(a)) for a in np.linspace(math.pi / (2 * n), math.pi - math.pi / (2 * n), n)] + [(-rc, 0), (-rc, -60)]



def shift(pts, dx, dz):
    return [(x + dx, z + dz) for x, z in pts]


# ---------------- wheelset ----------------
def wheelset(R, W, style):
    yo = W / 2 + 2.0
    yi = yo - TREAD
    run = (R - AXLE_R) * CONE
    sh = 0.22 * R
    prof = [(0, -yo), (0.78 * R, -yo), (R, -yo + sh), (R, -yi), (AXLE_R, -yi + run),
            (AXLE_R, yi - run), (R, yi), (R, yo - sh), (0.78 * R, yo), (0, yo)]
    ws = poly(prof).revolve(64)                       # axis = z
    k = R / 10.0
    r0, r1 = 2.8 * k, 7.2 * k
    dep = 0.6 * (r1 - r0)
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
    return ws, dict(yo=yo, yi=yi, run=run)          # z-axis, centred


def wheel_cavity(R, W, xa, za, info):
    rc = R + ARCH_GAP
    y0 = info['yi'] - SIDE_GAP
    rs = AXLE_R + 1.6
    y1 = y0 - (rc - rs) * CONE
    out = None
    for s in (1, -1):
        a, b = (y0, W) if s > 0 else (-W, -y0)
        big = ext_y(shift(arch(rc), xa, za), a, b)
        e = 0.02
        slab_big = ext_y(shift(arch(rc), xa, za), *((y0 - e, y0) if s > 0 else (-y0, -y0 + e)))
        slab_small = ext_y(shift(arch(rs), xa, za), *((y1 - e, y1) if s > 0 else (-y1, -y1 + e)))
        cone = M.batch_hull([slab_big, slab_small])
        part = big + cone
        out = part if out is None else out + part
    chan = ext_y(shift(arch(AXLE_R + BEARING_GAP), xa, za), -W, W)
    return out + chan, y1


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


def surface(solid, axis, sg, u, v):
    e = 0.01
    nd = box(u - e, u + e, -300, 300, v - e, v + e) if axis == 'y' else box(-300, 300, u - e, u + e, v - e, v + e)
    hit = nd ^ solid
    if hit.is_empty():
        raise ValueError(f'engraving vertex off the body: {axis}{sg:+d} {u},{v}')
    bb = hit.bounding_box()
    i = 'xy'.index(axis)
    return bb[3 + i] if sg > 0 else bb[i]


def pocket(solid, axis, sg, pts, d):
    """Chamfered recess: walls lean ~51 deg so no face overhangs and no lip is thinner than the skin."""
    outer = poly(pts)
    while True:
        inner = outer.offset(-1.25 * (d + 0.4), m3.JoinType.Miter)
        if not inner.is_empty():
            break
        d *= 0.7
    P = []
    for ring, off in ((outer.to_polygons()[0], 0.4 * sg), (inner.to_polygons()[0], -d * sg)):
        ring = np.asarray(ring, float)
        pts2 = []
        for p, q in zip(ring, np.roll(ring, -1, axis=0)):          # dense edge samples so the hull follows creases
            n = max(1, int(np.linalg.norm(q - p) / 2.0))
            pts2 += [p + (q - p) * t / n for t in range(n)]
        lo, hi = ring.min(0), ring.max(0)
        e1 = np.roll(ring, -1, axis=0) - ring
        for gx in np.arange(lo[0] + 1.2, hi[0], 2.4):               # interior grid (convex test)
            for gy in np.arange(lo[1] + 1.2, hi[1], 2.4):
                c = e1[:, 0] * (gy - ring[:, 1]) - e1[:, 1] * (gx - ring[:, 0])
                if (c > 0.05).all() or (c < -0.05).all():
                    pts2.append(np.array([gx, gy]))
        for u, v in pts2:
            w = surface(solid, axis, sg, u, v) + off
            P.append((u, w, v) if axis == 'y' else (w, u, v))
    return M.hull_points(P) ^ solid


def rect(a0, a1, b0, b1):
    return [(a0, b0), (a1, b0), (a1, b1), (a0, b1)]


def symq(lo, hi):                # [(half, z_lo)], [(half, z_hi)] -> symmetric quad in front view
    return [(-lo[0], lo[1]), (lo[0], lo[1]), (hi[0], hi[1]), (-hi[0], hi[1])]


class Car:
    def __init__(s, name, L, W, zb, axles):
        s.name, s.L, s.W, s.zb, s.axles = name, L, W, zb, axles   # axles: [(x, R)]
        s.base = s.top = None
        s.glass, s.accent = [], []
        s.adds = []
        s.arch = 'round'             # 'round' or 'suv'
        s.mount = None               # (x, roof z) of the add-on socket
        s.bumper = 0                 # bumper height above the body underside, 0 for none
        s.trim = None
        s.cuts = []                  # solids removed from the body before details (a pickup bed, a vent)

    def engrave(s, group, axis, shapes, sign=0, d=0.7):
        getattr(s, group).append((axis, shapes, sign, d))

    def build(s, wheel_style):
        solid = s.base + s.top if s.top is not None else s.base
        for a in s.adds:
            solid += a
        for cut in s.cuts:
            solid -= cut
        W, zb = s.W, s.zb
        if s.bumper:
            f0 = (solid ^ box(-300, 300, -300, 300, s.zb, s.zb + 0.5)).project()
            fb = f0.bounds()
            ends = CS.square([BUMPER_WRAP + 5, 400]).translate([fb[2] - BUMPER_WRAP, -200]) + CS.square([BUMPER_WRAP + 5, 400]).translate([fb[0] - 5, -200])
            s.trim = (f0.offset(BUMPER_OUT, m3.JoinType.Round, 2.0, 16) ^ ends).extrude(s.bumper).translate([0, 0, s.zb])
            solid += s.trim
        # fender lips: a low rim round each arch that follows the body silhouette
        reach = solid + solid.translate([0, LIP_H, 0]) + solid.translate([0, -LIP_H, 0])
        lips, skin_cut, skin_fill = None, None, None
        for xa, R in s.axles:
            rc = R + ARCH_GAP
            hole = poly(shift(opening(rc, s.arch), xa, R))
            ring = hole.offset(LIP_W, m3.JoinType.Round if s.arch == 'round' else m3.JoinType.Miter, 2.0, 32) - hole
            fill = poly(shift(arch(rc), xa, R)) - hole            # closes the pointed cavity down to the visible opening
            for y0, y1 in ((W / 2 - SKIN, W / 2 + LIP_H), (-W / 2 - LIP_H, -W / 2 + SKIN)):
                ex = lambda cs: cs.extrude(y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])
                lip = ex(ring) ^ reach ^ box(-300, 300, -300, 300, zb, 300)
                lips = lip if lips is None else lips + lip
                skin_cut = ex(hole) if skin_cut is None else skin_cut + ex(hole)
                f = ex(fill) ^ reach
                skin_fill = f if skin_fill is None else skin_fill + f
        solid += lips
        s.adds.append(lips)
        # wheels
        sets, cav, ymin = [], None, 99
        for xa, R in s.axles:
            ws, info = wheelset(R, W, wheel_style)
            c, y1 = wheel_cavity(R, W, xa, R, info)
            ymin = min(ymin, y1)
            cav = c if cav is None else cav + c
            sets.append(dict(mesh=ws, x=xa, R=R, len=2 * info['yo']))
        # inlays first (on the uncut skin), then the functional cuts
        inl = {}
        body = solid
        for g in ('glass', 'accent'):
            tot = None
            for axis, shapes, sign, d in getattr(s, g):
                if axis == 'z':
                    pieces = [band(solid, 'z', d) ^ shapes]
                    if s.mount:                       # keep roof graphics clear of the add-on post
                        mx = s.mount[0]
                        pieces = [p - box(mx - POST_L / 2 - 1.2, mx + POST_L / 2 + 1.2, -POST_W / 2 - 1.2, POST_W / 2 + 1.2, -300, 300) for p in pieces]
                else:
                    pieces = [pocket(solid, axis, sg, pts, d) for pts in shapes for sg in ((1, -1) if sign == 0 else (sign,))]
                for piece in pieces:
                    tot = piece if tot is None else tot + piece
            if tot is not None:
                tot = tot - cav
                body -= tot
                inl[g] = tot
        body = body - cav - skin_cut + (skin_fill ^ solid)
        if s.mount:
            body -= mount_socket(*s.mount)
        # baseplate
        foot = (solid ^ box(-200, 200, -200, 200, zb, zb + 0.5)).project().offset(-2.5, m3.JoinType.Miter)
        strip = ymin - 0.7
        mask = CS.square([400, 2 * (W / 2 - 3.0)], True)
        for xa, R in s.axles:
            rc = R + ARCH_GAP + 1.0
            fb = foot.bounds()
            x0 = fb[0] - 1 if xa - rc - fb[0] < 9 else xa - rc
            x1 = fb[2] + 1 if fb[2] - xa - rc < 9 else xa + rc
            mask -= CS.square([x1 - x0, 200]).translate([x0, strip])
            mask -= CS.square([x1 - x0, 200]).translate([x0, -strip - 200])
        plate = (foot ^ mask).extrude(PLATE_T).translate([0, 0, zb - PLATE_T])
        for xa, R in s.axles:                         # axle retainer ribs
            h = R - AXLE_R - BEARING_GAP - 0.05 - zb
            if h > 0.3:
                plate += box(xa - 2.9, xa + 2.9, -strip, strip, zb, zb + h)
        xs = sorted(a[0] for a in s.axles)
        Rm = max(a[1] for a in s.axles)
        px = [xs[0] + Rm + ARCH_GAP + 5.5, xs[1] - Rm - ARCH_GAP - 5.5]
        py = W / 2 - 8.5
        for x in px:
            for y in (py, -py):
                peg = CS.circle(PEG_D / 2, 24).extrude(PEG_H - 0.6).translate([x, y, zb])
                tip = M.cylinder(0.6, PEG_D / 2, PEG_D / 2 - 0.5, 24).translate([x, y, zb + PEG_H - 0.6])
                plate += peg + tip
                body -= M.cylinder(PEG_H + 0.4, PEG_HOLE_D / 2, PEG_HOLE_D / 2, 24).translate([x, y, zb - 0.01]) + M.cylinder(2.4, PEG_HOLE_D / 2, 0.05, 24).translate([x, y, zb + PEG_H + 0.38])
        # M3 self-tapping screw: 3.4 clearance + countersink in plate, 2.6 pilot in body
        plate -= M.cylinder(PLATE_T + 1, 1.7, 1.7, 24).translate([0, 0, zb - PLATE_T - 0.5])
        plate -= M.cylinder(1.6, 3.3, 1.7, 24).translate([0, 0, zb - PLATE_T - 0.01])
        body -= M.cylinder(9, 1.3, 1.3, 16).translate([0, 0, zb - 0.01]) + M.cylinder(1.5, 1.3, 0.05, 16).translate([0, 0, zb + 8.98])
        s.body, s.plate, s.sets, s.inl, s.solid = body, plate, sets, inl, solid
        return s


def tm(man):
    me = man.to_mesh()
    t = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)
    return t


def save(man, path):
    t = tm(man)
    t.export(path)
    return t
