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


def arch_basket(rc):             # low wheel arch for low bonnets: arc to 45 deg, 45 deg shoulders, ~0.83 rc flat bridge at rc
    n = 6
    k = rc / math.cos(math.pi / 4 / (2 * n))
    arc = [(rc, 0)] + [(k * math.cos(a), k * math.sin(a)) for a in np.linspace(math.pi / 4 / (2 * n), math.pi / 4 - math.pi / 4 / (2 * n), n)]
    xa, za = rc * math.cos(math.pi / 4), rc * math.sin(math.pi / 4)
    right = [(rc, -60)] + arc + [(xa, za), (xa - (rc - za), rc)]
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


LIP_W, LIP_H = 2.6, 1.2          # fender flare: width round the arch, height proud of the body side
SKIN = 1.6                       # depth of body side that carries the visible arch opening


def opening(rc, style):
    """Visible wheel-arch opening in the body side, around (0,0). The printable pointed cavity hides behind it."""
    if style == 'suv':           # squared-off arch with angled corners
        return [(rc, -60), (rc, 0.25 * rc), (0.6 * rc, 1.06 * rc), (-0.6 * rc, 1.06 * rc), (-rc, 0.25 * rc), (-rc, -60)]
    n = 24                       # true half circle, circumscribed so the chords keep the clearance
    k = rc / math.cos(math.pi / (2 * n))
    return [(rc, -60), (rc, 0)] + [(k * math.cos(a), k * math.sin(a)) for a in np.linspace(math.pi / (2 * n), math.pi - math.pi / (2 * n), n)] + [(-rc, 0), (-rc, -60)]




# ---------------- extra wheel faces (wheel picker) ----------------
# All stay inside 0.72 R, so the showcase paints them as hub, and every pocket wall leans ~50 deg (no bridges face-down).
WHEEL_STYLES = {'spoke': 'Five-spoke', 'hex': 'Hex dish', 'mesh': 'Cross mesh', 'turbo': 'Turbofan', 'dish': 'Deep dish', 'petal': 'Petal'}
FACE_STYLES = ('mesh', 'turbo', 'dish', 'petal')
POCKET_LEAN = 0.84            # inset per mm of depth (tan 40 deg): walls lean ~50 deg from horizontal


def taper(pts, d):
    """convex pocket: outline at the face (z<=0), shrunk by d*POCKET_LEAN at depth d"""
    p = np.asarray(pts, float)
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
    if style in FACE_STYLES:                          # pocketed faces: every pocket tapers ~50 deg, so it prints face-down
        groove = face_pockets(style, R)
        ws -= groove.translate([0, 0, -yo])
        ws -= groove.mirror([0, 0, 1]).translate([0, 0, yo])
        return ws, dict(yo=yo, yi=yi, run=run)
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


def wheel_cavity(R, W, xa, za, info, roof='pointed'):
    rc = R + ARCH_GAP
    y0 = info['yi'] - SIDE_GAP
    rs = AXLE_R + 1.6
    y1 = y0 - (rc - rs) * CONE
    out = None
    for s in (1, -1):
        a, b = (y0, W) if s > 0 else (-W, -y0)
        big = ext_y(shift(arch(rc, roof), xa, za), a, b)
        e = 0.02
        slab_big = ext_y(shift(arch(rc, roof), xa, za), *((y0 - e, y0) if s > 0 else (-y0, -y0 + e)))
        slab_small = ext_y(shift(arch(rs, roof), xa, za), *((y1 - e, y1) if s > 0 else (-y1, -y1 + e)))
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
    es, gs = (0.6, 1.2) if fine else (2.0, 2.4)
    outer = poly(pts)
    for _ in range(40):
        inner = outer.offset(-1.25 * (d + 0.4), m3.JoinType.Miter)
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


POCKET_CHUNK = 6.0       # mm, longest stretch of a fine recess built as one hull


def _pocket_hull(solid, axis, sg, outer, inner, d, es, gs):
    P = []
    for ring, off in ((outer.to_polygons()[0], 0.4 * sg), (inner.to_polygons()[0], -d * sg)):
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


class Car:
    def __init__(s, name, L, W, zb, axles):
        s.name, s.L, s.W, s.zb, s.axles = name, L, W, zb, axles   # axles: [(x, R)]
        s.base = s.top = None
        s.glass, s.accent = [], []
        s.adds = []
        s.arch = 'round'             # 'round' or 'suv'
        s.arch_roof = 'pointed'      # 'pointed' (tall cavity roof) or 'basket' (low bonnets: arc, 45 deg shoulders, short bridge)
        s.mount = None               # (x, roof z) of the add-on socket
        s.trim = None                # bumpers, from the 3DJ shell: joined to the body, coloured like the hubs in the showcase
        s.clad = None                # lower cladding band, from the 3DJ shell: rockers, chin and rear valance in one piece
        s.clad_trim = False          # True: the cladding and the arch flares take the bumper colour, like an off-roader's
        s.cuts = []                  # solids removed from the body before details (a pickup bed, a vent)
        s.fine = False               # dense recess sampling for smooth lofted bodies
        s.lip_in = 0.0               # extra inward depth of the arch lips, so they stay attached where the plan tapers

    def engrave(s, group, axis, shapes, sign=0, d=0.7):
        getattr(s, group).append((axis, shapes, sign, d))

    def build(s, wheel_style):
        s.wheel_style = wheel_style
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
        for xa, R in s.axles:
            rc = R + ARCH_GAP
            hole = poly(shift(arch_basket(rc) if s.arch_roof == 'basket' else opening(rc, s.arch), xa, R))
            ring = hole.offset(LIP_W, m3.JoinType.Round if s.arch == 'round' else m3.JoinType.Miter, 2.0, 32) - hole
            fill = poly(shift(arch(rc, s.arch_roof), xa, R)) - hole   # closes the cavity down to the visible opening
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
                    cut += cut.translate([0, 1.0 if y1 > 0 else -1.0, 0])
                skin_cut = cut if skin_cut is None else skin_cut + cut
                f = ex(fill) ^ reach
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
            else:
                s.adds.append(s.clad)
        # wheels
        sets, cav, ymin = [], None, 99
        for xa, R in s.axles:
            ws, info = wheelset(R, W, wheel_style)
            c, y1 = wheel_cavity(R, W, xa, R, info, s.arch_roof)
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
                    pieces = [pocket(solid, axis, sg, pts, d, s.fine) for pts in shapes for sg in ((1, -1) if sign == 0 else (sign,))]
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
