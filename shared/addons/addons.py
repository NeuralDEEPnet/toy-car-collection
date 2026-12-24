#!/usr/bin/env python3
"""Add-on parts that push into the flush roof socket every car carries.

    python3 shared/addons/addons.py        # writes build/addons/*.stl and shared/addons/exports/

Rules for an add-on: one peg from garage.mount_peg(), a flat top so it prints upside down with no supports, and no
edge thinner than 1.4 mm as printed. Like the cars, add-ons are drawn at master size and built at garage.SCALE. At that size
every one of them fits the small-parts cylinder, so they are for children of three and over (docs/design-rules.md).
Coordinates: peg centred on the origin, z=0 is the car roof, +x is the front of the car.
"""
import json, os, shutil, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'shared'))
from garage import *  # noqa: E402,F401,F403
from garage import CS, M, SCALE, box, mount_peg, save  # noqa: E402


def slab(pts_lo, pts_hi, z0, z1):
    return M.hull_points([(x, y, z0) for x, y in pts_lo] + [(x, y, z1) for x, y in pts_hi])


def r4(a, b):
    return [(a, b), (a, -b), (-a, -b), (-a, b)]


def oct4(a, b, c):     # rectangle 2a x 2b with corners cut by c
    return [(a, b - c), (a - c, b), (-a + c, b), (-a, b - c), (-a, -b + c), (-a + c, -b), (a - c, -b), (a, -b + c)]


def cargo():        # roof box: a tub that widens to a flat lid
    return slab(oct4(22, 14, 5), oct4(25, 17, 6), 0, 4.2) + slab(oct4(25, 17, 6), oct4(25, 17, 6), 4.2, 10.5)


def rack():         # slatted roof deck
    deck = slab(oct4(21, 15, 3), oct4(23, 17, 4), 0, 2.6) + slab(oct4(23, 17, 4), oct4(23, 17, 4), 2.6, 6)
    for x in (-18, -11.5, 8, 14.5):
        deck -= box(x, x + 3.5, -12.6, 12.6, -1, 12)          # slots right through, so nothing bridges when printed flat top down
    return deck


def lights():       # rally light bar, four lamps facing forward
    pod = slab(r4(13.5, 18.5), r4(17, 22), 0, 4.4) + slab(r4(17, 22), r4(17, 22), 4.4, 12.0)
    for y in (-15, -5, 5, 15):                                 # square lamp dishes under a brow and over a chin that print 1.4 mm thick
        pod -= M.cylinder(1.6, 2.9, 1.7, 4).rotate([0, 0, 45]).rotate([0, -90, 0]).translate([17.4, y, 8.2])
    return pod


def surf():         # surfboard
    def outline(d):
        cs = CS.batch_hull([CS.circle(10 - d, 24).translate([-25, 0]), CS.circle(8 - d, 20).translate([28, 0])])
        return [tuple(p) for p in cs.to_polygons()[0]]
    return slab(outline(1.2), outline(0), 0, 1.5) + slab(outline(0), outline(0), 1.5, 3.4)


ADDONS = [('cargo', cargo), ('rack', rack), ('lights', lights), ('surf', surf)]


def main():
    out = os.path.join(ROOT, 'build', 'addons')
    exp = os.path.join(ROOT, 'shared', 'addons', 'exports')
    os.makedirs(out, exist_ok=True)
    os.makedirs(exp, exist_ok=True)
    info = {}
    for name, fn in ADDONS:
        man = fn().scale([SCALE, SCALE, SCALE]) + mount_peg()
        bb = man.bounding_box()
        save(man, f'{out}/addon_{name}_view.stl')                       # as mounted, for the showcase
        save(man.mirror([0, 0, 1]).translate([0, 0, bb[5]]), f'{out}/addon_{name}.stl')   # as printed: flat top down, peg up
        shutil.copy(f'{out}/addon_{name}.stl', f'{exp}/addon-{name}.stl')
        info[name] = dict(size=[round(bb[3] - bb[0], 1), round(bb[4] - bb[1], 1), round(bb[5] - bb[2], 1)], pieces=len(man.decompose()),
                          vol_cm3=round(man.volume() / 1000, 2), prints='flat top down, peg up')
    json.dump(info, open(f'{out}/addons.json', 'w'), indent=1)
    print(json.dumps(info, indent=1))


if __name__ == '__main__':
    main()
