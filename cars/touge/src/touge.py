"""Touge: eighties hatch coupe as Bauhaus boxes. Shape definition only; fit values come from shared/garage.py.
A chamfered box body cut back at 45 degrees in plan, a second box for the glasshouse with a raked screen and
a flat hatch, square pop-up lamp lids, a two-tone lower band and a full-width tail-lamp panel."""
from garage import *  # noqa: F401,F403

ZB = 5.4
HW = 22.0


def build():
    c = Car('touge', 98, 44, ZB, [(28.5, 10), (-27, 10)])
    slab = cprism([(-49, ZB), (49, ZB), (49, 21.6), (47.4, 23.0), (-49, 24.6)], 'y', -HW, HW, 1.8)
    plan = cprism([(49, 18.0), (45.0, HW), (-46.0, HW), (-49, 19.0), (-49, -19.0), (-46.0, -HW), (45.0, -HW), (49, -18.0)], 'z', ZB - 4, 60, 0.01)
    house = (cprism([(14.0, 22.0), (14.0, 23.6), (1.0, 34.0), (-22.0, 34.4), (-38.0, 26.0), (-38.0, 22.0)], 'y', -19.6, 19.6, 1.2)
             ^ cprism([(-19.6, 22.0), (19.6, 22.0), (16.4, 34.6), (-16.4, 34.6)], 'x', -50, 50, 0.01))
    c.base = (slab ^ plan) + house
    c.fine = True
    c.engrave('glass', 'y', [[(10.6, 24.6), (1.6, 32.0), (-8.4, 32.2), (-8.4, 24.8)],
                             [(-10.2, 24.9), (-10.2, 32.3), (-21.0, 32.6), (-31.0, 27.4), (-31.0, 25.4)]])
    c.engrave('glass', 'x', [symq((16.8, 24.6), (14.4, 32.6))], 1)                     # windscreen
    c.engrave('glass', 'z', box(-35.0, -24.0, -13.0, 13.0, 26.0, 36.0))                 # hatch glass
    for s in (1, -1):
        c.engrave('glass', 'z', box(37.0, 44.0, *sorted((s * 10.0, s * 17.0)), 15, 30))   # square pop-up lamp lids
    c.engrave('accent', 'y', [rect(-44.0, 44.0, 7.0, 11.0)])                             # two-tone lower band
    c.engrave('accent', 'x', [rect(-17.0, 17.0, 7.8, 10.6)], 0)                          # dark bumpers, both ends
    c.engrave('accent', 'x', [rect(-17.0, 17.0, 19.8, 22.6)], -1)                        # tail-lamp panel
    c.engrave('accent', 'x', [rect(-14.0, 14.0, 13.4, 15.2)], 1)                         # grille slot
    c.arch_roof = 'basket'
    c.mount = (-10.0, 34.4)
    c.build('mesh')
    c.body = drop_slivers(c.body)
    return c
