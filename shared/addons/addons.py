#!/usr/bin/env python3
"""Add-on parts that push onto the roof post every car carries.

    python3 shared/addons/addons.py        # writes build/addons/*.stl and shared/addons/exports/

Rules for an add-on: one socket from garage.mount_socket(), flat on the bed with no supports,
no edge thinner than 2 mm, and too big to be a small part (over 57 mm long, or over 32 mm in two directions).
Coordinates: socket centred on the origin, z=0 is the car roof, +x is the front of the car.
"""
import json, os, shutil, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'shared'))
from garage import *  # noqa: E402,F401,F403
from garage import CS, M, box, mount_socket, save  # noqa: E402


def slab(pts_lo, pts_hi, z0, z1):
    return M.hull_points([(x, y, z0) for x, y in pts_lo] + [(x, y, z1) for x, y in pts_hi])


def r4(a, b):
    return [(a, b), (a, -b), (-a, -b), (-a, b)]


def cargo():        # aero roof box: a tub and a tapered lid
    body = slab(r4(23, 15), r4(25, 17), 0, 2.4) + slab(r4(25, 17), r4(25, 17), 2.4, 6.4) + slab(r4(24, 16), [(19, 12), (19, -12), (-22, -12), (-22, 12)], 6.4, 11.5)
    return body - mount_socket(), False


def rack():         # slatted roof deck
    deck = slab(r4(22, 16), r4(23, 17), 0, 2) + slab(r4(23, 17), r4(23, 17), 2, 9.6)
    for i in range(5):
        x = -17.2 + i * 7.6
        deck -= box(x, x + 4.2, -13.4, 13.4, 8.0, 12)         # slots between slats, open to the sky
    return deck - mount_socket(), False


def lights():       # rally light pod, four lamps facing forward
    pod = slab(r4(17, 20), r4(17, 22), 0, 2.5) + M.hull_points([(-17, sy * 22, 2.5) for sy in (1, -1)] + [(17, sy * 22, 2.5) for sy in (1, -1)] +
                                                             [(-12, sy * 20, 7.5) for sy in (1, -1)] + [(15.5, sy * 21, 12.4) for sy in (1, -1)] + [(8, sy * 20, 13) for sy in (1, -1)])
    for y in (-15, -5, 5, 15):                                 # diamond lamp dishes: every face is steeper than 45 degrees
        pod -= M.cylinder(1.6, 4.2, 3.0, 4).rotate([0, 0, 45]).rotate([0, -90, 0]).translate([17.4, y, 7.4])
    return pod - mount_socket(), False


def surf():         # surfboard, prints upside down so the socket is an open pocket
    def outline(d):
        cs = CS.batch_hull([CS.circle(10 - d, 24).translate([-25, 0]), CS.circle(8 - d, 20).translate([28, 0])])
        return [tuple(p) for p in cs.to_polygons()[0]]
    board = slab(outline(1.2), outline(0), 5.0, 6.4) + slab(outline(0), outline(0), 6.4, 8.2)
    boss = slab(r4(9.6, 5.4), r4(10.6, 6.2), 0, 5.2)
    return board + boss - mount_socket(open_up=True), True


ADDONS = [('cargo', cargo), ('rack', rack), ('lights', lights), ('surf', surf)]


def main():
    out = os.path.join(ROOT, 'build', 'addons')
    exp = os.path.join(ROOT, 'shared', 'addons', 'exports')
    os.makedirs(out, exist_ok=True)
    os.makedirs(exp, exist_ok=True)
    info = {}
    for name, fn in ADDONS:
        man, flipped = fn()
        bb = man.bounding_box()
        save(man, f'{out}/addon_{name}_view.stl')                       # as mounted, for the showcase
        pr = man.mirror([0, 0, 1]).translate([0, 0, bb[5]]) if flipped else man
        save(pr, f'{out}/addon_{name}.stl')                             # as printed
        shutil.copy(f'{out}/addon_{name}.stl', f'{exp}/addon-{name}.stl')
        info[name] = dict(size=[round(bb[3] - bb[0], 1), round(bb[4] - bb[1], 1), round(bb[5] - bb[2], 1)], pieces=len(man.decompose()),
                          vol_cm3=round(man.volume() / 1000, 2), prints='upside down' if flipped else 'socket down')
    json.dump(info, open(f'{out}/addons.json', 'w'), indent=1)
    print(json.dumps(info, indent=1))


if __name__ == '__main__':
    main()
