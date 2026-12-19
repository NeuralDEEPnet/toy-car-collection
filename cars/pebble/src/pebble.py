"""Pebble: shape definition. Fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('pebble', 92, 44, 5.4, [(27, 10), (-27, 10)])
    side = [(-46, 5.4), (46, 5.4), (46, 21), (44.5, 28), (37.5, 45), (32, 47.5), (-39, 47.5), (-44.5, 44), (-46, 30)]
    top = [(-46, 19.5), (-42, 22), (41.5, 22), (44.5, 19.5), (46, 15)]
    front = [(22, 5.4), (22, 29), (19, 44), (15, 47.5)]
    full = three_view(side, top, front, 30, 60)
    cutz = 29.5
    c.base = full ^ box(-99, 99, -99, 99, 0, cutz)
    c.top = full ^ box(-99, 99, -99, 99, cutz, 99)
    c.engrave('glass', 'y', [[(x1, 32), (x1 - (3.2 if x1 > 30 else 0), 42), (x0, 42), (x0, 32)] for x0, x1 in ((16, 31), (-2, 13), (-20, -5), (-38, -23))])
    c.engrave('glass', 'x', [[(1.2, 32), (16.6, 32), (15.2, 42.5), (1.2, 42.5)], [(-1.2, 32), (-1.2, 42.5), (-15.2, 42.5), (-16.6, 32)]], 1)  # split windscreen
    c.engrave('glass', 'x', [symq((15, 33), (14, 42))], -1)
    c.engrave('accent', 'x', [[(y + 2.8 * math.cos(a), 21 + 2.8 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 9)[:-1]] for y in (-10.5, 10.5)], 1)
    c.engrave('accent', 'x', [[(0, 17), (6, 27), (-6, 27)]], 1)   # nose V panel
    c.engrave('accent', 'x', [rect(12, 16, 18, 23), rect(-16, -12, 18, 23)], -1)
    c.mount = (-4, 47.5)
    c.bumper = 6
    return c.build('spoke')
