"""Vektor: a cyberpunk endurance racer. Details on the 3DJ body shell; fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('vektor', 100, 46, 5.4, [(30, 9), (-30, 11)])
    sh = shell('vektor')                                 # wedge, canopy, fins and cladding: vektor-shell.3dj.js, built in 3DJ
    c.base, c.top, c.clad = sh['base'], sh['top'], sh['cladding']
    c.adds.append(sh['fins'])
    c.clad_trim = True                                   # splitter, sills and arch flares in the dark trim colour
    nose = lambda x: 13.5 + (50 - x) * 7.5 / 7.0 if x > 43 else 21 + (43 - x) * 4.6 / 15.0   # height of the nose at x
    c.engrave('glass', 'x', [symq((9.5, 27), (11.5, 34.5))], 1)                              # canopy front
    c.engrave('glass', 'y', [[(3, 31.0), (0.5, 34.4), (-20, 34.4), (-30, 32.6)]])
    for s in (1, -1):                                                                        # a V of light across the nose
        c.raised('accent', 'z', [[(47.9, 0.0), (45.9, 0.0), (43.0, s * 7.4), (45.0, s * 7.4)][::-s], [(45.0, s * 7.4), (43.0, s * 7.4), (38.8, s * 18.0), (40.8, s * 18.0)][::-s]], 30, h=1.2)
    c.raised('lamp', 'x', [rect(-17.6, 17.6, 22.4, 24.2)], -1)                                    # light blade across the tail
    c.engrave('glass', 'x', [symq((12.0, 12.2), (13.4, 17.0))], -1)                          # diffuser panel
    c.raised('accent', 'y', [rect(-12.2, 12.2, 14.2, 15.6)], h=0.8)                         # light strip between the wheels
    # details: slats over the front wheels, and the parts from the shell
    c.raised('trim', 'z', [rect(x - 1.8, x, *sorted((s * 10.6, s * 18.0))) for s in (1, -1) for x in (35.8, 31.6, 27.4)], 17)
    for part, colour in (('mirrors', 'paint'), ('handles', 'trim'), ('splitter', 'trim'), ('pods', 'paint'), ('jet', 'trim'), ('spine', 'top')):
        c.detail(sh[part], colour)
    c.engrave('accent', 'x', [rect(sy * 22.0 - 1.5, sy * 22.0 + 1.5, 32.0, 34.0) for sy in (1, -1)], 1, over=sh['mirrors'])     # camera lenses
    c.engrave('glass', 'y', [[(-4.6, 19.0), (-11.8, 19.0), (-11.8, 24.6), (-8.4, 24.6)]], over=sh['pods'])                       # intakes in the shoulder pods
    c.engrave('accent', 'x', [circle(0, 9.4, 3.2, 6)], -1, over=sh['jet'])
    c.mount = (-10, 36.2)
    c.arch = 'suv'
    return c.build('hex')
