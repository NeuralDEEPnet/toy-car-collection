"""Boxer 73: rear-engined coupe, drawn Bauhaus style from a slab, a circle and two discs.
Shape definition only; fit values come from shared/garage.py.
A chamfered slab carries the chassis, one big circle makes the whole roof from windscreen to tail,
and two round lamp pods stand on the front wings like the eyes of the car."""
from garage import *  # noqa: F401,F403

ZB = 5.4
HW = 22.0                         # half width of the slab
RX, RZ, RR = -9.0, 12.0, 24.0     # the roof circle: centre and radius in side view


def build():
    c = Car('boxer', 100, 44, ZB, [(30, 10), (-25, 11)])
    slab = cprism([(-50, ZB), (50, ZB), (50, 16.4), (46.4, 20.0), (-46.6, 22.6), (-50, 19.6)], 'y', -HW, HW, 1.8)
    plan = cprism([(50, 17.5), (45.5, 22.2), (-46.5, 22.2), (-50, 18.7), (-50, -18.7), (-46.5, -22.2), (45.5, -22.2), (50, -17.5)], 'z', ZB - 4, 60, 0.01)
    roof = ccyl('y', RR, -15.6, 15.6, RX, RZ, 1.6, 96) ^ box(-60, 60, -30, 30, 19.0, 60)
    c.base = (slab ^ plan) + roof
    for s in (1, -1):                                            # frog-eye lamp pods on the front wings
        c.adds.append(ccyl('x', 3.8, 40.0, 48.4, s * 14.6, 21.0, 1.0, 64))
    c.fine = True                   # curved roof: recesses sample the skin densely
    for x0, x1 in ((-25.6, -10.4), (-8.4, 7.6)):                   # two side windows under the roof circle
        c.engrave('glass', 'y', [arc_window(RX, RZ, RR - 3.2, 23.6, x0, x1)])
    c.engrave('glass', 'x', [symq((12.6, 23.2), (11.0, 31.6))], 1)                       # windscreen
    c.engrave('glass', 'x', [symq((9.6, 25.0), (8.6, 30.6))], -1)                        # rear glass on the circle
    c.engrave('glass', 'x', [circle(14.6, 21.0, 2.7, 32), circle(-14.6, 21.0, 2.7, 32)], 1)   # the lamp lenses
    c.engrave('accent', 'z', box(20.0, 48.0, -1.6, 1.6, 18, 26), d=0.6)                 # one centre stripe
    for i in range(5):                                                                 # engine-lid slats
        c.engrave('accent', 'z', box(-43.0 + i * 1.8, -42.0 + i * 1.8, -7.0, 7.0, 20, 30), d=0.6)
    c.engrave('accent', 'y', [rect(-14.0, 18.0, 9.2, 11.0)])                            # door line
    c.engrave('accent', 'x', [rect(-17.0, 17.0, 15.2, 17.4)], -1)                       # tail lamp band
    c.arch_roof = 'basket'
    c.mount = (RX, RZ + RR)
    c.build('petal')
    c.body = drop_slivers(c.body)
    return c
