"""Vektor: details on the 3DJ body shell. Fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('vektor', 100, 46, 5.4, [(30, 9), (-30, 11)])
    sh = shell('vektor')                                 # lower body, canopy and cladding: vektor-shell.3dj.js, built in 3DJ
    c.base, c.top, c.clad = sh['base'], sh['top'], sh['cladding']
    # rear fins, 45-degree-safe
    for s in (1, -1):
        c.adds.append(M.hull_points([(-50, s * 19, 26), (-50, s * 16, 26), (-38.5, s * 19, 26), (-38.5, s * 16, 26), (-50, s * 19, 34.5), (-50, s * 16, 34.5), (-44, s * 19, 34.5), (-44, s * 16, 34.5)]))
    c.engrave('glass', 'x', [symq((9.5, 27), (11.5, 34.5))], 1)                              # canopy front
    c.engrave('glass', 'y', [[(3, 31.0), (0.5, 34.4), (-20, 34.4), (-30, 32.6)]])
    c.engrave('accent', 'x', [rect(-12.5, 12.5, 11.4, 13.4)], 1)                            # light blade, above the chin cladding
    c.engrave('accent', 'x', [rect(-18, 18, 22, 24)], -1)
    c.engrave('accent', 'z', ext_z([(42, 0), (26, 1.1), (12, 1.1), (12, -1.1), (26, -1.1)], 10, 60), d=0.6)  # hood spear
    c.engrave('accent', 'y', [rect(-13, 13, 13.8, 15.8)])                                      # side circuit line
    c.mount = (-10, 36.2)
    return c.build('hex')
