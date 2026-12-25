"""Pod: a cyberpunk shuttle. Details on the 3DJ body shell; fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('pod', 94, 46, 5.4, [(28, 10), (-28, 10)])
    s = shell('pod')                                     # capsule, door module and cladding: pod-shell.3dj.js, built in 3DJ
    c.base, c.top, c.trim, c.clad = s['base'], s['top'], s['bumper'], s['cladding']
    c.clad_trim = True                                   # skirt and arch flares in the dark trim colour
    c.engrave('glass', 'y', [rect(11.0, 36.0, 31.2, 39.6), rect(-7.2, -2.2, 31.2, 39.6), rect(2.2, 7.2, 31.2, 39.6), rect(-36.0, -11.0, 31.2, 39.6)])   # glass band
    ring = lambda r0, r1, n=12: [[(r * math.cos(a), 26.6 + r * math.sin(a)) for r, a in ((r0, a0), (r1, a0), (r1, a0 + 2 * math.pi / n), (r0, a0 + 2 * math.pi / n))]
                                 for a0 in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    c.engrave('accent', 'x', ring(8.4, 10.8), 1)                                             # a ring of light on each end: one colour
    c.engrave('lamp', 'x', ring(8.4, 10.8), -1)                                              # leads, the other follows
    c.engrave('glass', 'x', [circle(0, 26.6, 7.2, 20)], 1)                                     # round end windows
    c.engrave('glass', 'x', [circle(0, 26.6, 7.2, 20)], -1)
    c.engrave('accent', 'y', [rect(-36.0, -11.0, 26.6, 28.2), rect(11.0, 36.0, 26.6, 28.2)])  # waist line
    # details: the split line of the sliding doors, cooling louvres beside them, and the parts from the shell
    c.seam('y', [(0, 42.0), (0, 13.2)])
    c.engrave('glass', 'y', [rect(sx * 14.6 - 3.2, sx * 14.6 + 3.2, z, z + 1.8) for sx in (1, -1) for z in (17.6, 20.8, 24.0)])
    for part, colour in (('sensors', 'trim'), ('steps', 'trim')):
        c.detail(s[part], colour)
    lenses = [rect(sy * 11.6 - 1.9, sy * 11.6 + 1.9, 42.6, 45.8) for sy in (1, -1)]
    c.engrave('accent', 'x', lenses, 1, over=s['sensors'])
    c.engrave('lamp', 'x', lenses, -1, over=s['sensors'])
    c.mount = (0, 44.6)
    return c.build('dish')
