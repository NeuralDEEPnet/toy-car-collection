"""Dart: a cyberpunk wedge. Details on the 3DJ body shell; fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('dart', 96, 44, 5.4, [(28, 9), (-28, 10)])
    s = shell('dart')                                    # wedge and canopy: dart-shell.3dj.js, built in 3DJ
    c.base, c.top = s['base'], s['top']
    c.engrave('glass', 'z', lean_z([(12.4, 15.6, 25.5), (0.0, 13.2, 34.0), (0.0, -13.2, 34.0), (12.4, -15.6, 25.5)], 40), 40)   # canopy front
    c.engrave('glass', 'y', [[(8.6, 27.4), (-1.2, 34.0), (-15.6, 34.0), (-29.0, 29.4), (-29.0, 27.4)]])
    c.raised('glass', 'z', [[(x, -11.0), (x, 11.0), (x - 2.2, 11.0), (x - 2.2, -11.0)] for x in (-21.0, -26.0, -31.0)], -18)   # slats on the engine cover
    c.raised('accent', 'z', [[(44.8, -16.0), (44.8, 16.0), (43.2, 16.8), (43.2, -16.8)]], 38, h=1.2)   # two light bars across the nose
    c.raised('lamp', 'z', [[(41.2, -17.4), (41.2, 17.4), (39.8, 18.0), (39.8, -18.0)]], 38, h=1.2)
    c.raised('accent', 'y', [rect(-4.4, 13.2, 12.6, 14.0), [(-5.0, 12.6), (-2.9, 12.6), (-9.0, 24.2), (-11.1, 24.2)]], h=0.8)   # a kinked light strip: along the sill, then up behind the cabin
    c.raised('lamp', 'x', [rect(sy * y - 1.3, sy * y + 1.3, 19.8, 22.6) for sy in (1, -1) for y in (6.8, 11.8, 16.8)], -1)   # lamp bank
    # details: the parts from the shell
    for part, colour in (('mirrors', 'paint'), ('splitter', 'top'), ('skirts', 'top'), ('thrusters', 'top'), ('fin', 'paint')):
        c.detail(s[part], colour)
    c.engrave('accent', 'x', [rect(sy * 21.2 - 1.5, sy * 21.2 + 1.5, 27.6, 29.6) for sy in (1, -1)], 1, over=s['mirrors'])      # camera lenses
    c.engrave('accent', 'x', [rect(sy * 8.0 - 2.4, sy * 8.0 + 2.4, 7.8, 11.8) for sy in (1, -1)], -1, over=s['thrusters'])
    c.arch, c.arch_roof = 'suv', ('basket', 'pointed')   # low cavity under the nose, a tall one under the tail where there is room
    c.mount = (-9, 35.4)
    return c.build('dish')
