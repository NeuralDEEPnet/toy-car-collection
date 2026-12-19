"""Dart: shape definition. Fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('dart', 96, 44, 5.4, [(28, 10), (-28, 10)])
    side = [(-48, 5.4), (48, 5.4), (48, 14), (45, 22), (40, 26.6), (14, 27.8), (-36, 28.4), (-48, 27), (-48, 12)]
    top = [(-48, 19), (-45, 22), (42, 22), (46, 20), (48, 16)]
    front = [(22, 5.4), (22, 26.6), (20.8, 27.6), (15, 28.4)]
    c.base = three_view(side, top, front, 30, 60)
    c.top = three_view([(10, 27), (0, 36.4), (-16, 36.4), (-41, 26.5)], [(-41, 16), (-16, 18.4), (11, 18.4)], [(18.4, 26), (15, 36.4)], 30, 60)
    c.engrave('glass', 'y', [[(3.6, 29.4), (-1.4, 34.6), (-15, 34.6), (-26, 29.4)]])
    c.engrave('glass', 'x', [symq((15.5, 29.4), (14, 35))], 1)
    c.engrave('glass', 'x', [symq((13.5, 30.2), (13, 35))], -1)
    c.engrave('accent', 'x', [rect(-14, 14, 15.4, 17.4)], 1)                                 # nose light strip
    c.engrave('accent', 'x', [rect(-16, 16, 20, 22.2)], -1)                                  # tail light strip
    c.engrave('accent', 'y', [rect(-13, 13, 12.6, 14.4)])                                    # side stripe
    for y in (-14.5, 9.5):                                                                   # pop-up lamp covers
        c.engrave('glass', 'z', box(31, 36, y, y + 5, 10, 60), d=0.5)
    c.mount = (-8, 36.4)
    c.bumper = 5
    return c.build('spoke')
