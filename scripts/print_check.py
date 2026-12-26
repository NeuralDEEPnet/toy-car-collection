#!/usr/bin/env python3
"""Digital print check for one or more cars: writes one 3DJ Design Evidence Pack v1 JSON per part.

    python3 scripts/print_check.py EVIDENCE_DIR boxer origami ...
    python3 scripts/collect_evidence.py EVIDENCE_DIR
    python3 scripts/print_check.py --addons          # the clip-on parts: files shared/addons/print-check/ and addons.json

Measures the print-orientation STLs in build/stl/: closed mesh, area-weighted wall thickness (ray sampled),
overhang area past 45 deg, bed fit, and a slice-by-slice check that no layer starts in mid-air.
Needs trimesh, numpy, scipy, shapely, rtree.
"""
import datetime, hashlib, json, os, sys
import numpy as np, trimesh
from shapely.geometry import MultiPolygon
from shapely.ops import unary_union

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GEN = 'toy-car-collection scripts/print_check.py 1.1 (python, trimesh)'
BED = (220, 220, 250)


def in_mark(pts, mark):
    """Points on the maker's mark: 0.4 mm deep letters in the underside, with the solid body right behind them. They are
    left out of the wall and overhang figures, which are about the car: the ribs between letters are not walls, and the
    letter ceilings are bridges under 1 mm wide."""
    if not mark:
        return np.zeros(len(pts), bool)
    (x0, x1), (y0, y1) = mark['x'], mark['y']
    return (pts[:, 2] < mark['depth'] + 0.03) & (pts[:, 2] > 0.01) & (pts[:, 0] > x0 - 0.05) & (pts[:, 0] < x1 + 0.05) & (pts[:, 1] > y0 - 0.05) & (pts[:, 1] < y1 + 0.05)


def walls(m, n=40000, mark=None):
    A = m.area_faces
    rng = np.random.default_rng(0)
    idx = rng.choice(len(m.faces), size=n, replace=True, p=A / A.sum())
    T = m.triangles[idx]
    r1, r2 = np.sqrt(rng.random(n))[:, None], rng.random(n)[:, None]
    pts = (1 - r1) * T[:, 0] + r1 * (1 - r2) * T[:, 1] + r1 * r2 * T[:, 2]
    nrm = m.face_normals[idx]
    o = pts - nrm * 1e-3
    d = np.full(n, 25.0)
    for i in range(0, n, 4000):          # in batches: without them a finely detailed part can run out of memory
        loc, ray, _ = m.ray.intersects_location(o[i:i + 4000], -nrm[i:i + 4000], multiple_hits=False)
        d[i + ray] = np.minimum(np.linalg.norm(loc - o[i + ray], axis=1), 25.0)
    return d[~in_mark(pts, mark)]


def layers(m, lh=0.2, nz=0.4):
    lo, hi = m.bounds
    fails, prev = 0, None
    for z in np.arange(lo[2] + lh / 2, hi[2], lh):
        s = m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
        if s is None:
            prev = None
            continue
        P = []
        for p in s.to_2D(to_2D=np.eye(4))[0].polygons_full:
            p = p if p.is_valid else p.buffer(0)
            P += list(p.geoms) if isinstance(p, MultiPolygon) else [p]
        P = [p for p in P if p.area > 1e-4]
        cur = unary_union(P)
        if prev is not None:
            for p in P:
                if p.area >= 2 and p.intersection(prev.buffer(nz)).area < 0.05 * p.area:
                    fails += 1
            held = prev.buffer(0.25)
            near = cur.intersection(held).buffer(0.05)
            for g in getattr(cur.difference(held), 'geoms', [cur.difference(held)]):
                if g.is_empty or g.area < 3:
                    continue
                if g.boundary.intersection(near).length / g.boundary.length < 0.25:
                    fails += 1
        prev = cur
    return fails


def check(path, mark=None):
    m = trimesh.load(path, force='mesh')
    raw = open(path, 'rb').read()
    edges = m.edges_sorted
    uniq, counts = np.unique(edges, axis=0, return_counts=True)
    open_e = int((counts == 1).sum())
    nonman = int((counts > 2).sum())
    wt = m.is_watertight and m.is_winding_consistent and m.body_count == 1
    d = walls(m, mark=mark)
    b08, b12 = float((d < 0.8).mean() * 100), float((d < 1.2).mean() * 100)
    n = m.face_normals
    zmin = m.bounds[0][2]
    on_bed = m.triangles_center[:, 2] < zmin + 0.05
    over = (n[:, 2] < -np.cos(np.radians(45))) & ~on_bed & ~in_mark(m.triangles_center, mark)
    ov = float(m.area_faces[over].sum() / m.area_faces.sum() * 100)
    ext = m.extents
    fits = ext[2] <= BED[2] and ext[0] <= BED[0] and ext[1] <= BED[1]
    lf = layers(m)
    gates = dict(
        watertight=dict(status='ok' if wt else 'fail', open_edges=open_e, nonmanifold_edges=nonman, shells=int(m.body_count),
                        rule='every edge shared by exactly 2 triangles, one shell'),
        wall=dict(status='ok' if b08 < 0.5 else 'review' if b08 < 5 else 'fail', min_mm=round(float(np.percentile(d, 1)), 2),
                  p5_mm=round(float(np.percentile(d, 5)), 2), area_below_0_8mm_pct=round(b08, 2), area_below_1_2mm_pct=round(b12, 2),
                  nozzle_safe_mm=0.8, recommended_mm=1.6, note='area-weighted ray samples; min_mm is the 1st percentile'),
        overhang=dict(status='ok' if ov < 5 and lf == 0 else 'review', area_pct=round(ov, 2), limit_deg=45, layers_starting_in_air=lf),
        bed=dict(status='ok' if fits else 'fail', envelope_mm=list(BED), dims_mm=[round(float(x), 1) for x in ext], fits_as_placed=bool(fits)))
    st = [g['status'] for g in gates.values()]
    verdict = 'fail' if 'fail' in st else 'review' if 'review' in st else 'pass'
    name = os.path.basename(path).replace('_', '-')
    note = 'Measured from the mesh file in print orientation. A digital pass does not replace slicing and a test print.'
    if mark:
        note += f" The {mark['depth']} mm deep maker's mark in the underside is left out of the wall and overhang figures."
    return dict(spec='3DJ Design Evidence Pack v1', generator=GEN, generatedAt=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
                provenance='asset-inspection',
                note=note,
                files=[dict(name=name, format='STL', bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest(), source='file', read_as=dict(units='mm', up='z'))],
                units='mm', orientation='Z-up, as placed in the file', scope='whole model', gates=gates,
                totals=dict(bbox_mm=[round(float(x), 1) for x in ext], volume_mm3=round(float(m.volume), 1), surface_mm2=round(float(m.area), 1),
                            mass_g=round(float(m.volume) / 1000 * 1.27, 1), mass_material='PETG', density_g_cm3=1.27),
                warnings=[f'{k}: {g["status"]}' for k, g in gates.items() if g['status'] != 'ok'], verdict=verdict)


def check_addons():
    """Check every add-on, file its evidence pack and put its measured size and results in the catalogue."""
    base = os.path.join(ROOT, 'shared', 'addons')
    cat = json.load(open(os.path.join(base, 'addons.json')))
    os.makedirs(os.path.join(base, 'print-check'), exist_ok=True)
    for a in cat['addons']:
        ev = check(os.path.join(ROOT, 'build', 'addons', f"addon_{a['id']}.stl"))
        with open(os.path.join(base, 'print-check', f"addon-{a['id']}.json"), 'w') as fh:
            json.dump(ev, fh, indent=1)
            fh.write('\n')
        g = ev['gates']
        a.update(size_mm=ev['totals']['bbox_mm'], print_check=ev['verdict'], wall_min_mm=g['wall']['min_mm'], overhang_pct=g['overhang']['area_pct'])
        print(a['id'], ev['verdict'], g['wall']['area_below_0_8mm_pct'], g['overhang']['area_pct'], g['overhang']['layers_starting_in_air'])
    with open(os.path.join(base, 'addons.json'), 'w') as fh:
        json.dump(cat, fh, indent=2)
        fh.write('\n')


if __name__ == '__main__':
    if sys.argv[1:] == ['--addons']:
        check_addons()
        sys.exit()
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    build = json.load(open(os.path.join(ROOT, 'build', 'build.json')))
    for car in sys.argv[2:]:
        cj = json.load(open(os.path.join(ROOT, 'cars', car, 'car.json')))
        for p in cj['parts'] + cj.get('see_through', {}).get('parts', []):
            f = os.path.basename(p['file']).replace('-', '_')
            ev = check(os.path.join(ROOT, 'build', 'stl', f), (build[car]['see_through'] if 'open' in f else build[car]).get('mark') if 'body' in f else None)
            json.dump(ev, open(os.path.join(out, f[:-4] + '.json'), 'w'), indent=1)
            print(f, ev['verdict'], ev['gates']['wall']['area_below_0_8mm_pct'], ev['gates']['overhang']['area_pct'], ev['gates']['overhang']['layers_starting_in_air'])
