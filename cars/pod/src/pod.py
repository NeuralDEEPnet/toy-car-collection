"""Pod: a cyberpunk shuttle. Details on the 3DJ body shell; fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('pod', 94, 46, 5.4, [(28, 10), (-28, 10)])
    s = shell('pod')                                     # capsule, door module and cladding: pod-shell.3dj.js, built in 3DJ
    c.base, c.top, c.clad = s['base'], s['top'], s['cladding']
    c.clad_trim = True                                   # skirt and arch flares in the dark trim colour
    c.engrave('glass', 'y', [rect(11.0, 36.0, 31.2, 39.6), rect(-7.0, 7.0, 31.2, 39.6), rect(-36.0, -11.0, 31.2, 39.6)])   # glass band
    ring = lambda r0, r1, n=12: [[(r * math.cos(a), 24 + r * math.sin(a)) for r, a in ((r0, a0), (r1, a0), (r1, a0 + 2 * math.pi / n), (r0, a0 + 2 * math.pi / n))]
                                 for a0 in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    c.engrave('accent', 'x', ring(8.4, 10.8), 1)                                             # a ring of light on each end: one colour
    c.engrave('lamp', 'x', ring(8.4, 10.8), -1)                                              # leads, the other follows
    c.engrave('glass', 'x', [circle(0, 24, 7.2, 20)], 1)                                     # round end windows
    c.engrave('glass', 'x', [circle(0, 24, 7.2, 20)], -1)
    c.engrave('accent', 'y', [rect(-36.0, -11.0, 26.6, 28.2), rect(11.0, 36.0, 26.6, 28.2)])  # waist line
    c.mount = (0, 44.6)
    return c.build('dish')
