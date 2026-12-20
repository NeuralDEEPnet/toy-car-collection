#!/usr/bin/env python3
"""Build every car: print-orientation STLs, viewer pieces and assembly clearance checks.

    pip install manifold3d trimesh numpy   # (bpy==5.3.1 only for the optional subd bodies in shared/subd.py)
    python3 scripts/build.py            # writes build/ and refreshes cars/<name>/exports/

Meshes land in build/stl (print parts) and build/view (coloured pieces for the showcase). Start from an empty build/
folder when a car loses a piece, so no stale mesh is packed into the showcase. Body shells that come from 3DJ CAD are
read from cars/<name>/src/shell/ (see scripts/shell_3dj.py).
"""
import importlib.util, json, os, shutil, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'shared'))
from garage import *  # noqa: E402,F401,F403
from garage import PLATE_T, save, wheelset, WHEEL_STYLES  # noqa: E402

OUT = os.path.join(ROOT, 'build')
CARS = sorted(d for d in os.listdir(os.path.join(ROOT, 'cars')) if not d.startswith('_') and os.path.isdir(os.path.join(ROOT, 'cars', d, 'src')))


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, 'cars', name, 'src', name + '.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    os.makedirs(f'{OUT}/stl', exist_ok=True)
    os.makedirs(f'{OUT}/view', exist_ok=True)
    report = {}
    for name in CARS:
        c = load(name).build()
        n, zb = c.name, c.zb
        r = dict(L=c.L, W=c.W, zb=zb, mount=c.mount, axles=[], parts={}, files={})
        # print-orientation STLs
        save(c.body.translate([0, 0, -zb]), f'{OUT}/stl/{n}_body.stl')
        save(c.plate.translate([0, 0, -(zb - PLATE_T)]), f'{OUT}/stl/{n}_baseplate.stl')
        uniq = {}
        for ws in c.sets:
            key = ws['R']
            if key not in uniq:
                tag = 'wheelset' if len({a[1] for a in c.axles}) == 1 else f"wheelset_r{int(ws['R'])}"
                uniq[key] = tag
                save(ws['mesh'].translate([0, 0, ws['len'] / 2]), f'{OUT}/stl/{n}_{tag}.stl')
            r['axles'].append(dict(x=ws['x'], R=ws['R'], len=round(ws['len'], 2), file=f'{n}_{uniq[key]}.stl'))
        # everything for one car arranged on one bed, 6 mm apart
        layout = [(f'{n}_body.stl', 0, 0), (f'{n}_baseplate.stl', 0, c.W + 6)]
        plate_all = c.body.translate([0, 0, -zb]) + c.plate.translate([0, c.W + 6, -(zb - PLATE_T)])
        for i, ws in enumerate(c.sets):
            dx, dy = -c.L / 2 + ws['R'] + i * (2 * ws['R'] + 16), -c.W / 2 - 6 - ws['R']
            plate_all += ws['mesh'].translate([dx, dy, ws['len'] / 2])
            layout.append((r['axles'][i]['file'], dx, dy))
        r['layout'] = layout
        save(plate_all, f'{OUT}/stl/{n}_printplate.stl')
        # viewer pieces (assembled coordinates)
        vb = c.body
        paint = vb ^ c.base
        for a in c.adds:
            paint += vb ^ a
        top = vb - c.base
        for a in c.adds:
            top -= a
        if c.trim is not None:                       # bumpers get their own colour in the showcase
            save(vb ^ c.trim, f'{OUT}/view/{n}_trim.stl')
            paint -= c.trim
            top -= c.trim
        save(paint, f'{OUT}/view/{n}_paint.stl')
        save(top, f'{OUT}/view/{n}_top.stl')
        for g, man in c.inl.items():
            save(man, f'{OUT}/view/{n}_{g}.stl')
        # every wheel face for the showcase wheel picker (same profile and fit, different face pocket)
        os.makedirs(f'{OUT}/wheels', exist_ok=True)
        r['wheel_style'] = c.wheel_style
        r['wheel_files'] = {}
        for st in WHEEL_STYLES:
            files = []
            for ws in c.sets:
                tag = 'wheelset' if len({a[1] for a in c.axles}) == 1 else f"wheelset_r{int(ws['R'])}"
                f = f'{n}_{tag}_{st}.stl'
                if f not in files:
                    save(wheelset(ws['R'], c.W, st)[0].translate([0, 0, ws['len'] / 2]), f'{OUT}/wheels/{f}')
                files.append(f)
            r['wheel_files'][st] = files
        # assembly checks
        fixed = c.body + c.plate
        gaps, clash = [], 0.0
        for ws in c.sets:
            placed = ws['mesh'].rotate([90, 0, 0]).translate([ws['x'], 0, ws['R']])
            clash += (placed ^ fixed).volume()
            gaps.append(round(placed.min_gap(fixed, 3.0), 3))
        bb = (c.body + c.plate).bounding_box()
        r.update(clash_mm3=round(clash, 4), min_gap_mm=gaps, plate_body_clash=round((c.plate ^ c.body).volume(), 3),
                 bbox=[round(bb[3] - bb[0], 1), round(2 * max(a['len'] for a in r['axles']) / 2, 1), round(bb[5], 1)],
                 vol_cm3=dict(body=round(c.body.volume() / 1000, 2), plate=round(c.plate.volume() / 1000, 2),
                              wheelsets=round(sum(w['mesh'].volume() for w in c.sets) / 1000, 2)),
                 genus=dict(body=c.body.genus(), plate=c.plate.genus()),
                 pieces=dict(body=len(c.body.decompose()), plate=len(c.plate.decompose())))
        report[n] = r
    json.dump(report, open(f'{OUT}/build.json', 'w'), indent=1)
    print(json.dumps(report, indent=1))

    for name in CARS:
        dst = os.path.join(ROOT, 'cars', name, 'exports')
        os.makedirs(dst, exist_ok=True)
        for f in os.listdir(f'{OUT}/stl'):
            if f.startswith(name + '_'):
                shutil.copy(f'{OUT}/stl/{f}', os.path.join(dst, f.replace('_', '-')))


if __name__ == '__main__':
    main()
