"""Stomper: a monster pickup on the big wheelset. Details on the 3DJ body shell; fit values come from shared/garage.py."""
from garage import *  # noqa: F401,F403


def build():
    c = Car('stomper', 108, 46, 11.8, [(28.2, 16.7), (-28.6, 16.7)])
    c.big, c.steer = MONSTER, STEER
    s = shell('stomper')
    c.base = s['base'] + s['cab']
    c.engrave('glass', 'y', [[(19.0, 47.6), (11.0, 57.0), (2.0, 57.0), (2.0, 47.6)], [(-1.0, 47.6), (-1.0, 57.0), (-8.0, 57.0), (-10.0, 47.6)]])
    c.engrave('glass', 'z', lean_z([(22.4, 16.0, 46.4), (14.0, 14.0, 58.6), (14.0, -14.0, 58.6), (22.4, -16.0, 46.4)], 34), 34)
    c.engrave('glass', 'x', [rect(-11.0, 11.0, 24.0, 35.0)], 1, d=1.2)                                     # grille
    c.raised('accent', 'x', [rect(13.0, 19.0, 32.0, 38.0), rect(-19.0, -13.0, 32.0, 38.0)], 1, h=1.2)
    c.raised('lamp', 'x', [rect(14.0, 19.0, 30.0, 40.0), rect(-19.0, -14.0, 30.0, 40.0)], -1, h=1.2)
    for part, colour in (('rails', 'trim'), ('rollbar', 'trim'), ('stacks', 'trim'), ('bull', 'trim'), ('hitch', 'trim'), ('mirrors', 'trim')):
        c.detail(s[part], colour)
    c.raised('accent', 'x', [circle(y, 52.0, 1.6, 10) for y in (-17.4, 0.0, 17.4)], 1, h=1.2, over=s['rollbar'])   # roof lamps
    # coil-over shocks in relief between the arches
    c.raised('accent', 'y', [[(-6.0, z), (6.0, z + 3.0), (6.0, z + 6.0), (-6.0, z + 3.0)] for z in (17.0, 25.0, 33.0)], h=1.2)
    c.mount = (2.0, 60.0)
    c.build('hex')
    c.body = drop_slivers(c.body)
    return c
