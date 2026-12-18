"""Pod: shape definition. Fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('pod', 94, 46, 5.4, [(28, 10), (-28, 10)])
    side = [(-47, 5.4), (47, 5.4), (47, 18), (42, 31), (30, 41), (18, 44), (-30, 44), (-42, 40), (-47, 30)]
    top = [(-47, 18), (-43, 23), (41.5, 23), (45, 19.5), (47, 14)]
    front = [(23, 5.4), (23, 30), (19.5, 42), (15, 44)]
    full = three_view(side, top, front, 30, 60)
    cutz = 29
    c.base = full ^ box(-99, 99, -99, 99, 0, cutz)
    c.top = full ^ box(-99, 99, -99, 99, cutz, 99)
    c.engrave('glass', 'y', [[(26, 31.6), (17.4, 39.8), (-2, 39.8), (-2, 31.6)], [(-5, 31.6), (-5, 39.8), (-28, 39.8), (-35, 31.6)]])
    c.engrave('glass', 'x', [symq((16, 32.6), (13.5, 39.8))], 1)
    c.engrave('glass', 'x', [symq((15, 32.2), (14, 39.4))], -1)
    c.engrave('accent', 'x', [rect(-13, 13, 21.8, 23.6)], 1)                                 # light bar
    c.engrave('accent', 'x', [rect(-14, 14, 23.8, 25.6)], -1)
    c.engrave('accent', 'y', [rect(-13, 13, 25.6, 27.2)])                                    # waist line
    c.mount = (-6, 44)
    return c.build('hex')
