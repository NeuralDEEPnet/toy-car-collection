"""Subdivision-surface car bodies, built with Blender (bpy) as a Python module.

The stations that `garage.loft()` takes become the control cage of a Catmull-Clark surface. The cage is then
fitted so the limit surface passes through the station points again, so the car keeps the size and shape its
stations give it, but the body reads as one continuous, curvature-smooth surface (die-cast, not lofted strips).

Design controls (shape only; no fit values live here):
  crease  {ring index: weight 0..1}  sharpens a character line along the body, e.g. the shoulder.
  waist   (x0, x1, d)                 pulls the sides in by up to d mm between x0 and x1 (a coke-bottle plan),
                                      so the body swells over the wheels without getting wider than W.
  plan    (x_front, d_front, x_rear, d_rear)  as in loft(): the nose and tail narrow in plan view.
  round   0..1                         how far the end faces roll into the sides (0 = sharp, 1 = soft).

Needs `pip install bpy==5.3.1` (Blender 5.3 as a module, Python 3.13).
"""
import math

import numpy as np

LEVELS = 3          # Catmull-Clark levels for the print mesh
FIT_ITERS = 8       # cage fitting passes (each pulls the limit surface onto the station points)
FIT_GAIN = 0.85


def _bpy():
    try:
        import bpy  # noqa: F401
    except ImportError as e:  # pragma: no cover
        raise SystemExit('subd bodies need Blender as a Python module: pip install bpy==5.3.1') from e
    return bpy


def _valance(st):
    """same rule as loft(): a raised end underside gets a 45-degree chamfer station"""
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
    return st


def _smooth(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def cage(stations, ky=1.0, plan=None, waist=None, round=0.5, fair=2):
    """control cage: (verts, quads/ngons, bottom-vertex flags, ring count, ring size)"""
    st = _valance([(x, [tuple(p) for p in P]) for x, P in sorted(stations, key=lambda t: t[0])])
    xs = [x for x, _ in st]
    x_lo, x_hi = xs[0], xs[-1]
    n = len(st[0][1])
    hw = max(abs(y) for _, P in st for y, _ in P) * ky

    def width(x):
        k = 1.0
        if plan:
            xf, df, xr, dr = plan
            if x > xf:
                k -= df / hw * _smooth((x - xf) / (x_hi - xf))
            if x < xr:
                k -= dr / hw * _smooth((xr - x) / (xr - x_lo))
        if waist:
            a, b, d = waist
            if a < x < b:
                k -= d / hw * math.sin(math.pi * (x - a) / (b - a)) ** 2
        return ky * k

    rings = [[(x, y * width(x), z) for y, z in P] for x, P in st]
    # fair the widths (heights stay as drawn): small width steps between neighbours would ripple once the surface is fitted
    R_ = np.array(rings)
    for _ in range(fair):
        A = R_.copy()
        for k in range(2, len(R_) - 2):
            A[k, 1:n - 1, 1] = R_[k, 1:n - 1, 1] + 0.25 * ((R_[k - 1, 1:n - 1, 1] + R_[k + 1, 1:n - 1, 1]) / 2 - R_[k, 1:n - 1, 1])
        R_ = A
    rings = [[tuple(p) for p in r] for r in R_]
    # end faces: an inset ring on each end face, so the nose and tail roll into the sides instead of a pole
    ins = 0.62 + 0.3 * (1 - round)

    def inset(ring):
        R = np.array(ring)
        zb = R[:, 2].min()
        c = np.array([R[0, 0], 0.0, (R[:, 2].min() + R[:, 2].max()) / 2])
        out = []
        for i, p in enumerate(R):
            q = c + (p - c) * ins
            if i in (0, n - 1) or abs(p[2] - zb) < 1e-6:      # just above the bed edge, so the end face keeps area
                q[2] = p[2] + 0.35 * (R[1, 2] - p[2])
            q[0] = p[0]
            out.append(tuple(q))
        return out
    allr = [inset(rings[0])] + rings + [inset(rings[-1])]
    V = [p for r in allr for p in r]
    F = []
    K = len(allr)
    for k in range(K - 1):
        a, b = k * n, (k + 1) * n
        for i in range(n):
            j = (i + 1) % n
            F.append((a + i, a + j, b + j, b + i))
    # end caps as a ladder of quads across the symmetric ring (no n-gon pole that could fold onto the bed edge)
    h = (n - 1) // 2
    for base, flip in ((0, True), ((K - 1) * n, False)):
        cap = [(i, i + 1, n - 2 - i, n - 1 - i) for i in range(h - 1)] + [(h - 1, h, h + 1)]
        for f in cap:
            f = tuple(base + v for v in f)
            F.append(f[::-1] if flip else f)
    zb0 = min(p[2] for p in V)
    bottom = [n <= idx < (K - 1) * n and ((idx % n) in (0, n - 1) or abs(V[idx][2] - zb0) < 1e-6) for idx in range(len(V))]
    return np.array(V, float), F, bottom, K, n


def subd_mesh(stations, ky=1.0, plan=None, waist=None, crease=None, round=0.5, levels=LEVELS, fit=FIT_ITERS):
    """returns (vertices, triangles) of the fitted limit surface"""
    bpy = _bpy()
    T, F, bottom, K, n = cage(stations, ky, plan, waist, round)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    me = bpy.data.meshes.new('cage')
    me.from_pydata([tuple(p) for p in T], [], F)
    me.update()
    ob = bpy.data.objects.new('cage', me)
    bpy.context.collection.objects.link(ob)
    # creases: the flat underside stays flat and sharp; named character lines get their weight
    cw = {}
    for e in me.edges:
        a, b = e.vertices
        if bottom[a] and bottom[b]:
            cw[e.index] = 1.0
        elif crease and a // n != b // n and (a % n) == (b % n) and 0 < a // n < K - 1 and 0 < b // n < K - 1:
            w = crease.get(min(a % n, n - 1 - a % n), 0.0)
            if w:
                cw[e.index] = w
    attr = me.attributes.new('crease_edge', 'FLOAT', 'EDGE')
    for i, w in cw.items():
        attr.data[i].value = w
    mod = ob.modifiers.new('subd', 'SUBSURF')
    mod.levels = mod.render_levels = levels
    mod.use_limit_surface = True
    mod.use_creases = True
    mod.boundary_smooth = 'ALL'
    nv = len(T)

    def evaluate():
        dg = bpy.context.evaluated_depsgraph_get()
        ev = ob.evaluated_get(dg)
        m = ev.to_mesh()
        P = np.empty(len(m.vertices) * 3)
        m.vertices.foreach_get('co', P)
        m.calc_loop_triangles()
        tri = np.empty(len(m.loop_triangles) * 3, np.int64)
        m.loop_triangles.foreach_get('vertices', tri)
        ev.to_mesh_clear()
        return P.reshape(-1, 3), tri.reshape(-1, 3)
    C = T.copy()
    if fit:
        for _ in range(fit):
            L, _ = evaluate()
            err = T - L[:nv]
            err[:n] = err[-n:] = 0.0                    # the end-face rings stay as drawn, so the cap cannot fold
            C += FIT_GAIN * err
            me.vertices.foreach_set('co', C.ravel())
            me.update()
    P, tri = evaluate()
    return P, tri, float(np.abs(T - P[:nv])[n:-n].max())


def subd_loft(stations, ky=1.0, plan=None, waist=None, crease=None, round=0.5, levels=LEVELS):
    """Manifold body from stations, through a fitted Catmull-Clark surface. Drop-in for garage.loft()."""
    import manifold3d as m3
    import trimesh
    P, tri, err = subd_mesh(stations, ky, plan, waist, crease, round, levels)
    mesh = trimesh.Trimesh(P, tri, process=False)       # Blender's topology is already shared and closed
    if not mesh.is_watertight:
        raise ValueError('subd body is not closed')
    trimesh.repair.fix_normals(mesh)
    man = m3.Manifold(m3.Mesh(vert_properties=np.asarray(mesh.vertices, np.float32),
                              tri_verts=np.asarray(mesh.faces, np.uint32)))
    if man.status() != m3.Error.NoError or man.is_empty():
        raise ValueError(f'subd body is not a valid solid: {man.status()}')
    return man, err
