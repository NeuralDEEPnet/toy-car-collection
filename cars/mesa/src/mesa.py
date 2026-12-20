"""Mesa: details on the 3DJ body shell. Fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('mesa', 98, 44, 5.4, [(29, 10), (-29, 10)])
    s = shell('mesa')                                    # lower body, cab, cladding and bumpers: mesa-shell.3dj.js, built in 3DJ
    c.base, c.top, c.trim, c.clad = s['base'], s['top'], s['bumper'], s['cladding']
    c.engrave('glass', 'y', [[(8.4, 31.8), (5, 39.2), (-7.6, 39.2), (-7.6, 31.8)]])
    c.engrave('glass', 'x', [symq((15.5, 31.2), (13.8, 39.4))], 1)
    c.engrave('glass', 'x', [symq((15, 32.4), (13.8, 39.4))], -1)
    c.engrave('accent', 'x', [rect(10.5, 15, 17.8, 21.4), rect(-15, -10.5, 17.8, 21.4)], 1)  # headlights
    c.engrave('glass', 'x', [rect(-8.5, 8.5, 17.8, 21.4)], 1)                                # grille
    c.engrave('accent', 'x', [rect(12.5, 17, 20, 25), rect(-17, -12.5, 20, 25)], -1)         # tail lamps
    c.engrave('accent', 'y', [rect(-13, 13, 13.2, 15)])                                      # sill line
    c.mount = (-1.5, 41)
    c.arch = 'suv'
    return c.build('spoke')
