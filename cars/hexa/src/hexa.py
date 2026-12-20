"""Hexa: details on the 3DJ body shell. Fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('hexa', 96, 48, 8.4, [(28, 13), (-28, 13)])
    s = shell('hexa')                                    # lower body, cabin, cladding and bumpers: hexa-shell.3dj.js, built in 3DJ
    c.base, c.top, c.trim, c.clad = s['base'], s['top'], s['bumper'], s['cladding']
    c.clad_trim = True                                   # rover: cladding and flares in the bumper colour
    c.adds.append(M.hull_points([(-2, -11, 45.5), (-2, 11, 45.5), (-20, -11, 45.5), (-20, 11, 45.5), (-4, -9, 48.2), (-4, 9, 48.2), (-18, -9, 48.2), (-18, 9, 48.2)]))  # roof pod
    c.engrave('glass', 'y', [[(9.5, 36.5), (3.6, 44.2), (-9, 44.2), (-9, 36.5)], [(-11.5, 36.5), (-11.5, 44.2), (-23, 44.2), (-28.6, 36.5)]])
    c.engrave('glass', 'x', [symq((15.5, 36.6), (14, 44.4))], 1)
    c.engrave('glass', 'x', [symq((15.5, 37), (14, 44))], -1)
    c.engrave('accent', 'x', [rect(y, y + 3.4, 25.4, 28.2) for y in (-14.2, -8.6, 5.2, 10.8)], 1)    # quad lamps
    c.engrave('accent', 'x', [rect(-17, 17, 26.2, 28.2)], -1)
    c.engrave('accent', 'y', [[(-9, 27.6), (9, 27.6), (7.4, 29.8), (-7.4, 29.8)]])
    c.mount = (-11, 48.2)
    c.arch = 'suv'
    return c.build('hex')
