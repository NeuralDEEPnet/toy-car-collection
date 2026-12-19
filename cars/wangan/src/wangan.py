"""Wangan GT: an Art Deco streamliner. Shape definition only; fit values come from shared/garage.py.
A narrow chamfered fuselage between four pontoon wings (cylinders with tapered ends) over the wheels,
a teardrop cabin cut from one circle, a vertical-bar grille and three speed lines on each rear wing."""
from garage import *  # noqa: F401,F403

ZB = 5.4
PY, PZ, PR = 12.4, 11.8, 9.6      # pontoon axis (y, z) and radius


def build():
    c = Car('wangan', 100, 44, ZB, [(30, 10), (-28, 10)])
    body = cprism([(-50, ZB), (50, ZB), (50, 14.0), (45.0, 19.0), (-47.0, 21.6), (-50, 18.6)], 'y', -16.0, 16.0, 2.0)
    for s in (1, -1):
        front = M.batch_hull([ccyl('x', PR, 10.0, 40.0, s * PY, PZ, 0.6, 72), ccyl('x', PR * 0.55, 48.0, 50.0, s * PY * 0.92, PZ - 1.6, 0.6, 72)])
        rear = M.batch_hull([ccyl('x', PR, -40.0, -14.0, s * PY, PZ, 0.6, 72), ccyl('x', PR * 0.6, -50.0, -48.0, s * PY * 0.95, PZ - 1.0, 0.6, 72)])
        body += (front + rear) ^ box(-60, 60, -22, 22, ZB, 60)
    cabin = ccyl('y', 17.0, -12.8, 12.8, -12.0, 17.6, 1.4, 96) ^ box(-60, 60, -30, 30, 18.0, 60)
    tail = cprism([(-28.0, 18.0), (-28.0, 32.0), (-46.0, 22.0), (-46.0, 18.0)], 'y', -9.0, 9.0, 1.2)   # the teardrop tapers into a fin
    c.base = body + cabin + tail
    c.fine = True
    c.engrave('glass', 'y', [arc_window(-12.0, 17.6, 14.2, 22.6, -24.0, 1.6)])
    c.engrave('glass', 'x', [symq((10.4, 22.4), (8.6, 30.2))], 1)                      # windscreen
    for i in range(5):                                                                 # vertical-bar grille
        yy = -7.2 + i * 3.6
        c.engrave('accent', 'x', [rect(yy - 0.9, yy + 0.9, 8.4, 16.4)], 1)
    for s in (1, -1):
        c.engrave('glass', 'x', [circle(s * PY * 0.92, PZ - 1.6, 3.0, 32)], 1)           # lamps in the pontoon noses
        c.engrave('accent', 'x', [circle(s * PY * 0.95, PZ - 1.0, 2.6, 32)], -1)          # round tail lamps
    for k in range(3):                                                                 # speed lines on the rear wings
        z = 12.6 + k * 2.8
        c.engrave('accent', 'y', [rect(-38.0 + k * 3.0, -18.0, z, z + 1.5)])
    c.arch_roof = 'basket'
    c.mount = (-12.0, 34.6)
    c.build('turbo')
    c.body = drop_slivers(c.body)
    return c
