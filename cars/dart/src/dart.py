"""Dart: details on the 3DJ body shell. Fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('dart', 96, 44, 5.4, [(28, 10), (-28, 10)])
    s = shell('dart')                                    # lower body, canopy, cladding and bumpers: dart-shell.3dj.js, built in 3DJ
    c.base, c.top, c.trim, c.clad = s['base'], s['top'], s['bumper'], s['cladding']
    c.engrave('glass', 'y', [[(3.6, 29.4), (-1.4, 34.6), (-15, 34.6), (-26, 29.4)]])
    c.engrave('glass', 'x', [symq((15.5, 29.4), (14, 35))], 1)
    c.engrave('glass', 'x', [symq((13.5, 30.2), (13, 35))], -1)
    c.engrave('accent', 'x', [rect(-14, 14, 15.4, 17.4)], 1)                                 # nose light strip
    c.engrave('accent', 'x', [rect(-16, 16, 20, 22.2)], -1)                                  # tail light strip
    c.engrave('accent', 'y', [rect(-13, 13, 12.6, 14.4)])                                    # side stripe
    for y in (-14.5, 9.5):                                                                   # pop-up lamp covers
        c.engrave('glass', 'z', box(31, 36, y, y + 5, 10, 60), d=0.5)
    c.mount = (-8, 36.4)
    return c.build('spoke')
