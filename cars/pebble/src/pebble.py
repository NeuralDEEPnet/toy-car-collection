"""Pebble: details on the 3DJ body shell. Fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('pebble', 92, 44, 5.4, [(27, 10), (-27, 10)])
    s = shell('pebble')                                  # one body split at the waist, cladding and bumpers: pebble-shell.3dj.js, built in 3DJ
    c.base, c.top, c.trim, c.clad = s['base'], s['top'], s['bumper'], s['cladding']
    c.engrave('glass', 'y', [[(x1, 32), (x1 - (3.2 if x1 > 30 else 0), 42), (x0, 42), (x0, 32)] for x0, x1 in ((16, 31), (-2, 13), (-20, -5), (-38, -23))])
    c.engrave('glass', 'x', [[(1.2, 32), (16.6, 32), (15.2, 42.5), (1.2, 42.5)], [(-1.2, 32), (-1.2, 42.5), (-15.2, 42.5), (-16.6, 32)]], 1)  # split windscreen
    c.engrave('glass', 'x', [symq((15, 33), (14, 42))], -1)
    c.engrave('accent', 'x', [[(y + 2.8 * math.cos(a), 21 + 2.8 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 9)[:-1]] for y in (-10.5, 10.5)], 1)
    c.engrave('accent', 'x', [[(0, 17), (6, 27), (-6, 27)]], 1)   # nose V panel
    c.engrave('accent', 'x', [rect(12, 16, 18, 23), rect(-16, -12, 18, 23)], -1)
    c.mount = (-4, 47.5)
    return c.build('spoke')
