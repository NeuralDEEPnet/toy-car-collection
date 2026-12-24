"""Mesa: a cyberpunk pickup. Details on the 3DJ body shell; fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('mesa', 98, 44, 5.4, [(29, 10), (-29, 10)])
    s = shell('mesa')                                    # body, cab, sail panels, cladding and bumpers: mesa-shell.3dj.js, built in 3DJ
    c.base, c.top, c.clad = s['base'], s['top'], s['cladding']
    c.trim = s['bumper'] + s['sails']                    # bumpers and sail panels in the dark trim colour
    c.clad_trim = True                                   # and so are the cladding and the arch flares
    c.engrave('glass', 'y', [[(9.0, 32.0), (5.4, 39.2), (-6.6, 39.2), (-6.6, 32.0)]])
    c.engrave('glass', 'x', [symq((15.5, 31.4), (14.0, 39.4))], 1)
    c.engrave('glass', 'x', [symq((13.6, 32.6), (13.0, 39.4))], -1)
    c.engrave('accent', 'x', [rect(-17.0, 17.0, 17.4, 20.2)], 1)                             # light bar across the nose
    c.engrave('glass', 'x', [symq((14.6, 22.0), (13.8, 24.6))], 1)                           # dark visor above it
    c.engrave('lamp', 'x', [rect(13.4, 17.6, 18.4, 26.4), rect(-17.6, -13.4, 18.4, 26.4)], -1)   # tail lamps
    c.engrave('glass', 'x', [rect(-10.5, 10.5, 19.6, 25.2)], -1)                             # tailgate panel
    c.engrave('accent', 'y', [rect(-13.4, 13.4, 13.2, 14.8), rect(-44.5, -13.6, 25.8, 27.4)])   # sill line and a strip along the bed
    c.mount = (-1.5, 41)
    c.arch = 'suv'
    return c.build('hex')
