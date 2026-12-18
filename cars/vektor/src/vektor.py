"""Vektor: shape definition. Fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('vektor', 100, 46, 5.4, [(30, 9), (-30, 11)])
    side = [(-50, 5.4), (50, 5.4), (50, 13.5), (43, 21), (28, 25.6), (7, 30), (-30, 31.5), (-50, 30), (-50, 16)]
    top = [(-50, 20.5), (-44, 23), (42, 23), (47, 19.5), (50, 14)]
    front = [(23, 5.4), (23, 28.8), (21.5, 30.5), (14, 31.5)]
    c.base = three_view(side, top, front, 30, 60)
    cs = [(22, 25.5), (2, 36.2), (-22, 36.2), (-46, 29.5)]
    c.top = three_view(cs, [(-47, 12), (-22, 15.5), (3, 15.5), (23, 11)], [(17, 24), (12.5, 36.2)], 30, 60)
    # rear fins, 45-degree-safe
    for s in (1, -1):
        c.adds.append(M.hull_points([(-50, s * 19, 26), (-50, s * 16, 26), (-38.5, s * 19, 26), (-38.5, s * 16, 26), (-50, s * 19, 34.5), (-50, s * 16, 34.5), (-44, s * 19, 34.5), (-44, s * 16, 34.5)]))
    c.engrave('glass', 'x', [symq((9.5, 27), (11.5, 34.5))], 1)                              # canopy front
    c.engrave('glass', 'y', [[(3, 31.0), (0.5, 34.4), (-20, 34.4), (-30, 32.6)]])
    c.engrave('accent', 'x', [rect(-12.5, 12.5, 9.6, 11.6)], 1)                              # light blade
    c.engrave('accent', 'x', [rect(-18, 18, 22, 24)], -1)
    c.engrave('accent', 'z', ext_z([(42, 0), (26, 1.1), (12, 1.1), (12, -1.1), (26, -1.1)], 10, 60), d=0.6)  # hood spear
    c.engrave('accent', 'y', [rect(-13, 13, 13.8, 15.8)])                                      # side circuit line
    c.mount = (-10, 36.2)
    return c.build('hex')
