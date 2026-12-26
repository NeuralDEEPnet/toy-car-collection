#!/usr/bin/env python3
"""Check every clip-on add-on on every car's roof: nothing may touch the body except the peg in its socket.

An add-on is drawn with its flat side on the roof and its peg below. Each one is lifted by a hair, set on the car's
roof socket, and intersected with every piece of the car above the roof line. Any overlap would hold the add-on off
the roof, so it is reported with its volume.

    python3 shared/addons/addons.py && python3 scripts/build.py
    python3 scripts/addon_fit.py            # all cars, or: python3 scripts/addon_fit.py boxer pod
"""
import glob, json, os, sys
import manifold3d as m3
import numpy as np
import trimesh

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'build')
LIFT = 0.05        # mm the add-on is raised, so that faces resting on each other do not count
LIMIT = 0.02       # mm3 of overlap that counts as touching


def solid(path):
    m = trimesh.load(path, force='mesh')
    m.merge_vertices()
    return m3.Manifold(m3.Mesh64(vert_properties=np.asarray(m.vertices, np.float64), tri_verts=np.asarray(m.faces, np.uint64)))


def main():
    with open(f'{OUT}/build.json') as f:
        report = json.load(f)
    cars = sys.argv[1:] or sorted(n for n in report if report[n].get('mount'))
    addons = {os.path.basename(f)[6:-9]: solid(f) for f in sorted(glob.glob(f'{OUT}/addons/addon_*_view.stl'))}
    if not addons:
        sys.exit('No add-ons in build/addons. Run shared/addons/addons.py first.')
    bad = 0
    roofs = [(car, report[car]['mount'], False) for car in cars]
    roofs += [(car, report[car]['see_through']['mount'], True) for car in cars if 'see_through' in report[car]]
    for car, (x, top), see in roofs:
        pieces = [solid(f) for f in sorted(glob.glob(f'{OUT}/view/{car}_*.stl')) if ('_open_' in os.path.basename(f)) == see]
        above = m3.Manifold.cube([600.0, 600.0, 300.0], True).translate([0, 0, top + LIFT + 150.0])
        touching = {}
        for name, a in addons.items():
            placed = a.translate([x, 0, top + LIFT]) ^ above
            v = sum((placed ^ p).volume() for p in pieces)
            if v > LIMIT:
                touching[name] = round(v, 2)
        bad += len(touching)
        print(f"{car + (' open' if see else ''):12s}", f'{len(addons) - len(touching)} of {len(addons)} add-ons sit flat', touching or '')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
