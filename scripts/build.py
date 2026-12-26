#!/usr/bin/env python3
"""Build every car: print-orientation STLs, viewer pieces and assembly checks.

A car is three prints: one body and two wheelsets. The checks are the fit of each wheelset in its bearing (clearance,
no interference), the calculated forces of each snap clip, and whether a loose wheelset would fit the small-parts
cylinder that toy standards use for choking hazards.

    pip install manifold3d trimesh numpy   # (bpy==5.3.1 only for the optional subd bodies in shared/subd.py)
    python3 scripts/build.py            # writes build/ and refreshes cars/<name>/exports/

Meshes land in build/stl (print parts) and build/view (coloured pieces for the showcase). Start from an empty build/
folder when a car loses a piece, so no stale mesh is packed into the showcase. Body shells that come from 3DJ CAD are
read from cars/<name>/src/shell/ (see scripts/shell_3dj.py).
"""
import functools, importlib.util, json, os, shutil, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'shared'))
from garage import *  # noqa: E402,F401,F403
from garage import MARK_D, AXLE_R, SNAP, clip_estimate, save, wheelset, WHEEL_STYLES  # noqa: E402

OUT = os.path.join(ROOT, 'build')
CARS = sorted(d for d in os.listdir(os.path.join(ROOT, 'cars')) if not d.startswith('_') and os.path.isdir(os.path.join(ROOT, 'cars', d, 'src')))


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, 'cars', name, 'src', name + '.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# Small-parts cylinder (16 CFR 1501, EN 71-1): 31.7 mm across, its floor slanted from 25.4 mm deep to 57.1 mm deep.
SPC_R, SPC_D0, SPC_D1 = 31.7 / 2, 25.4, 57.1


@functools.lru_cache(maxsize=None)
def fits_small_parts_cylinder(R, length):
    """True if a wheelset (two wheels of radius R, `length` over both) can lie wholly inside the small-parts cylinder
    in some position. The wheelset is turned through every tilt and heading and slid across the cylinder on a grid."""
    ring = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    rim = np.array([(R * np.cos(a), R * np.sin(a), sg * (length / 2 - 0.22 * R)) for a in ring for sg in (1, -1)] +
                   [(0.78 * R * np.cos(a), 0.78 * R * np.sin(a), sg * length / 2) for a in ring for sg in (1, -1)])
    g = np.arange(-SPC_R, SPC_R + 0.01, 0.75)
    tx, ty = [a.ravel() for a in np.meshgrid(g, g)]
    for tilt in np.radians(np.arange(0, 90.1, 2.0)):
        ct, st = np.cos(tilt), np.sin(tilt)
        P = np.column_stack([rim[:, 0] * ct + rim[:, 2] * st, rim[:, 1], -rim[:, 0] * st + rim[:, 2] * ct])
        for head in np.radians(np.arange(0, 360, 15.0)):
            ch, sh = np.cos(head), np.sin(head)
            x, y, z = P[:, 0] * ch - P[:, 1] * sh, P[:, 0] * sh + P[:, 1] * ch, P[:, 2]
            X, Y = x[None, :] + tx[:, None], y[None, :] + ty[:, None]
            inside = (X * X + Y * Y <= SPC_R ** 2).all(axis=1)
            if not inside.any():
                continue
            depth = SPC_D0 + (SPC_D1 - SPC_D0) * (X[inside] + SPC_R) / (2 * SPC_R)
            if ((depth + z[None, :]).min(axis=1) >= z.max()).any():      # room between the floor and the rim of the cylinder
                return True
    return False


def wheelset_tag(c, ws):
    """Part name of a wheelset: plain when both of a car's wheelsets are the same, else with the wheel diameter."""
    return 'wheelset' if len({a[1] for a in c.axles}) == 1 else f"wheelset_{round(2 * ws['R'])}mm"


def view_pieces(c, n):
    """The coloured pieces of one built body for the showcase (assembled coordinates), written as view/<n>_*.stl."""
    vb = c.body
    if c.inside is not None:                     # the interior of an open cabin is its own piece
        save(vb ^ c.inside, f'{OUT}/view/{n}_inside.stl')
        vb -= c.inside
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
    if c.dark is not None:                       # details in the second colour, wherever they sit
        paint -= c.dark
        top += vb ^ c.dark
    if c.lit is not None:                        # raised lamps and light bars keep their own colours
        paint -= c.lit
        top -= c.lit
    save(paint, f'{OUT}/view/{n}_paint.stl')
    for g, man in [('top', top)] + list(c.inl.items()):    # a car without a second colour or a lamp has no such piece
        if man is not None and not man.is_empty():
            save(man, f'{OUT}/view/{n}_{g}.stl')


def see_through(mod, n):
    """The open-cabin version of a car: its body and clear roof as print parts, its viewer pieces, and the same checks."""
    c = mod.build(open_top=True)
    save(c.body.translate([0, 0, -c.zb]), f'{OUT}/stl/{n}_body_open.stl')
    top = c.roof_plate.bounding_box()[5]
    save(c.roof_plate.rotate([180, 0, 0]).translate([0, 0, top]), f'{OUT}/stl/{n}_roof_clear.stl')      # printed top down
    view_pieces(c, f'{n}_open')
    save(c.roof_plate, f'{OUT}/view/{n}_open_roof.stl')
    gaps, clash = [], 0.0
    for ws in c.sets:
        placed = ws['mesh'].rotate([90, 0, 0]).translate([ws['x'], 0, ws['R']])
        clash += (placed ^ c.body).volume()
        gaps.append(round(placed.min_gap(c.body, 3.0), 3))
    bb = c.roof_plate.bounding_box()
    mk = makers_mark(c.mark_x, 0).bounding_box()
    return dict(clash_mm3=round(clash, 4), min_gap_mm=gaps, mount=[round(v, 2) for v in c.mount],
                mark=dict(x=[round(mk[0], 2), round(mk[3], 2)], y=[round(mk[1], 2), round(mk[4], 2)], depth=MARK_D),
                roof_mm=[round(bb[3] - bb[0], 1), round(bb[4] - bb[1], 1), round(bb[5] - bb[2], 1)],
                roof_rib_overlap_mm3=round((c.roof_plate ^ c.body).volume(), 3), pieces=len(c.body.decompose()),
                roof_over_clip_mm=[round(ws['pocket'], 1) for ws in c.sets])


def main():
    os.makedirs(f'{OUT}/stl', exist_ok=True)
    os.makedirs(f'{OUT}/view', exist_ok=True)
    report = {}
    for name in CARS:
        c = load(name).build()
        n, zb = c.name, c.zb
        r = dict(L=round(c.L, 2), W=round(c.W, 2), zb=round(zb, 3), mount=[round(v, 2) for v in c.mount] if c.mount else None, axles=[], parts={}, files={})
        mk = makers_mark(c.mark_x, 0).bounding_box()              # where the engraved mark sits, for the print check
        r['mark'] = dict(x=[round(mk[0], 2), round(mk[3], 2)], y=[round(mk[1], 2), round(mk[4], 2)], depth=MARK_D)
        # print-orientation STLs: the body on its underside, each wheelset standing on one wheel
        save(c.body.translate([0, 0, -zb]), f'{OUT}/stl/{n}_body.stl')
        uniq = {}
        for ws in c.sets:
            key = ws['R']
            if key not in uniq:
                tag = wheelset_tag(c, ws)
                uniq[key] = tag
                save(ws['mesh'].translate([0, 0, ws['len'] / 2]), f'{OUT}/stl/{n}_{tag}.stl')
            r['axles'].append(dict(x=round(ws['x'], 2), R=ws['R'], len=round(ws['len'], 2), file=f'{n}_{uniq[key]}.stl'))
        # all three prints of one car arranged on one bed, 6 mm apart
        layout = [(f'{n}_body.stl', 0, 0)]
        plate_all = c.body.translate([0, 0, -zb])
        for i, ws in enumerate(c.sets):
            dx, dy = -c.L / 2 + ws['R'] + i * (2 * ws['R'] + 16), -c.W / 2 - 6 - ws['R']
            plate_all += ws['mesh'].translate([dx, dy, ws['len'] / 2])
            layout.append((r['axles'][i]['file'], round(dx, 2), round(dy, 2)))
        r['layout'] = layout
        save(plate_all, f'{OUT}/stl/{n}_printplate.stl')
        view_pieces(c, n)
        # every wheel face for the showcase wheel picker (same profile and fit, different face pocket)
        os.makedirs(f'{OUT}/wheels', exist_ok=True)
        r['wheel_style'] = c.wheel_style
        r['wheel_files'] = {}
        for st in WHEEL_STYLES:
            files = []
            for ws in c.sets:
                f = f'{n}_{wheelset_tag(c, ws)}_{st}.stl'
                if f not in files:
                    save(wheelset(ws['R'], c.W, st)[0].translate([0, 0, ws['len'] / 2]), f'{OUT}/wheels/{f}')
                files.append(f)
            r['wheel_files'][st] = files
        # assembly checks: each wheelset seated in its bearing
        gaps, clash, snaps = [], 0.0, []
        for ws in c.sets:
            placed = ws['mesh'].rotate([90, 0, 0]).translate([ws['x'], 0, ws['R']])
            clash += (placed ^ c.body).volume()
            gaps.append(round(placed.min_gap(c.body, 3.0), 3))
            snaps.append(dict(x=round(ws['x'], 2), clip_length_mm=round(ws['clip'], 1), throat_mm=round(2 * (AXLE_R - SNAP), 2), axle_mm=2 * AXLE_R,
                              roof_over_clip_mm=round(ws['pocket'], 1), pla=clip_estimate(ws['clip'], 3100.0), petg=clip_estimate(ws['clip'], 1700.0),
                              loose_wheelset_fits_small_parts_cylinder=bool(fits_small_parts_cylinder(ws['R'], ws['len']))))
        bb = c.body.bounding_box()
        r.update(clash_mm3=round(clash, 4), min_gap_mm=gaps, snap=snaps,
                 bbox=[round(bb[3] - bb[0], 1), round(max([bb[4] - bb[1]] + [a['len'] for a in r['axles']]), 1), round(bb[5], 1)],
                 vol_cm3=dict(body=round(c.body.volume() / 1000, 2), wheelsets=round(sum(w['mesh'].volume() for w in c.sets) / 1000, 2)),
                 genus=dict(body=c.body.genus()), pieces=dict(body=len(c.body.decompose())))
        mod = load(name)
        if hasattr(mod, 'see_through'):
            r['see_through'] = see_through(mod, n)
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
