"""Dart: a cyberpunk wedge. Details on the 3DJ body shell; fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('dart', 96, 44, 5.4, [(28, 9), (-28, 10)])
    s = shell('dart')                                    # wedge and canopy: dart-shell.3dj.js, built in 3DJ
    c.base, c.top = s['base'], s['top']
    nose = lambda x: 12.6 + (46.4 - x) * 7.0 / 9.0       # height of the nose slope at x
    deck = lambda x: 35.4 - (-16 - x) * 7.8 / 24.0       # height of the engine cover at x
    c.engrave('glass', 'z', lean_z([(12.4, 15.6, 25.5), (0.0, 13.2, 34.0), (0.0, -13.2, 34.0), (12.4, -15.6, 25.5)], 40), 40)   # canopy front
    c.engrave('glass', 'y', [[(8.6, 27.4), (-1.2, 34.0), (-15.6, 34.0), (-29.0, 29.4), (-29.0, 27.4)]])
    for x in (-21.0, -26.0, -31.0):                                                          # slats in the engine cover
        c.engrave('glass', 'z', lean_z([(x, 11.5, deck(x)), (x - 3.0, 11.5, deck(x - 3.0)), (x - 3.0, -11.5, deck(x - 3.0)), (x, -11.5, deck(x))], -18), -18)
    c.engrave('accent', 'z', lean_z([(44.8, 16.6, nose(44.8)), (42.6, 17.6, nose(42.6)), (42.6, -17.6, nose(42.6)), (44.8, -16.6, nose(44.8))], 35), 35)   # two light bars across the nose
    c.engrave('lamp', 'z', lean_z([(41.4, 18.2, nose(41.4)), (39.8, 18.8, nose(39.8)), (39.8, -18.8, nose(39.8)), (41.4, -18.2, nose(41.4))], 35), 35)
    c.engrave('accent', 'y', [rect(-5.0, 14.0, 12.2, 13.8), [(-5.0, 12.2), (-3.0, 12.2), (-10.4, 25.2), (-12.4, 25.2)], rect(-40.0, -11.0, 23.8, 25.2)])   # a Z along the flank
    c.engrave('lamp', 'x', [rect(sy * y - 1.8, sy * y + 1.8, 19.0, 22.6) for sy in (1, -1) for y in (7.4, 12.0, 16.6)], -1)   # lamp bank
    c.engrave('glass', 'x', [symq((11.0, 9.6), (12.4, 14.0))], -1)                           # diffuser panel
    c.arch, c.arch_roof = 'suv', ('basket', 'pointed')   # low cavity under the nose, a tall one under the tail where there is room
    c.mount = (-9, 35.4)
    return c.build('dish')
