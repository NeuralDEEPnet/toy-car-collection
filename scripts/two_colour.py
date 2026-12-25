#!/usr/bin/env python3
"""Find the best height for a one-swap two-colour print of each body: writes build/swap.json for the showcase.

    python3 scripts/two_colour.py        # after scripts/build.py, before scripts/build_app.py

A single-nozzle printer can print a body in two filaments with one filament change at a layer height: everything below
it takes one colour, everything above it the other. For each car this looks at the skin you can see, compares it with
the car's own two-tone paint (the 'paint' and 'top' pieces of build/view), and keeps the layer that agrees best,
with the dark colour below or above. A car drawn in one paint gets a dark lower third instead. `match` is the share of that visible skin that lands in the drawn colour.
"""
import json, os
import numpy as np, trimesh
from scipy.spatial import cKDTree

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, 'build')
LAYER = 0.2
build, out = json.load(open(os.path.join(B, 'build.json'))), {}
for k, v in build.items():
    m = trimesh.load(os.path.join(B, 'stl', f'{k}_body.stl'), force='mesh')
    pts, f = trimesh.sample.sample_surface(m, 24000, seed=1)
    n = m.face_normals[f]
    seen = n[:, 2] > -0.3
    seen[seen] = ~m.ray.intersects_any(pts[seen] + n[seen] * 0.05, n[seen])       # a wheel arch or a socket faces itself
    pts = pts[seen]
    names = [s for s in ('paint', 'top', 'trim', 'glass', 'accent', 'lamp', 'line') if os.path.exists(os.path.join(B, 'view', f'{k}_{s}.stl'))]
    near = []
    for s in names:
        q = trimesh.sample.sample_surface(trimesh.load(os.path.join(B, 'view', f'{k}_{s}.stl'), force='mesh'), 60000, seed=2)[0] - [0, 0, v['zb']]
        near.append(cKDTree(q).query(pts)[0])
    label = np.array(names)[np.argmin(near, axis=0)]
    dark = (label == 'top') | (label == 'trim')
    z, dark = pts[np.isin(label, ('paint', 'top', 'trim'))][:, 2], dark[np.isin(label, ('paint', 'top', 'trim'))]
    best = (0, 0, True)
    for h in np.arange(1.0, m.extents[2] - 1.0, LAYER):
        for below in (True, False):
            best = max(best, (float(np.mean(dark == ((z < h) == below))), round(float(h), 1), below))
    drawn = float(dark.mean()) >= 0.1               # a car drawn in one paint has no split to match: offer a dark lower third
    if not drawn:
        best = (0, round(round(0.3 * m.extents[2] / LAYER) * LAYER, 1), True)
    out[k] = dict(z=best[1], dark_below=best[2], match=round(best[0], 3) if drawn else None, dark_share=round(float(dark.mean()), 3), h=round(float(m.extents[2]), 2))
    print(k, out[k])
json.dump(out, open(os.path.join(B, 'swap.json'), 'w'), indent=1)
