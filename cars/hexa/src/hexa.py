"""Hexa: a cyberpunk rover. Details on the 3DJ body shell; fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('hexa', 96, 48, 8.4, [(28, 13), (-28, 13)])
    s = shell('hexa')                                    # body, cabin, roof pod, door armour, cladding and bumpers: hexa-shell.3dj.js, built in 3DJ
    c.base, c.top, c.trim, c.clad = s['base'], s['top'] + s['pod'] + s['plates'], s['bumper'], s['cladding']
    c.clad_trim = True                                   # rover: cladding and flares in the bumper colour
    c.engrave('glass', 'y', [[(9.5, 36.5), (3.6, 44.2), (-9, 44.2), (-9, 36.5)], [(-11.5, 36.5), (-11.5, 44.2), (-23, 44.2), (-28.6, 36.5)]])
    c.engrave('glass', 'x', [symq((15.5, 36.6), (14, 44.4))], 1)
    c.engrave('glass', 'x', [symq((15.5, 37), (14, 44))], -1)
    c.engrave('accent', 'x', [rect(-16.6, 16.6, 25.6, 28.2)], 1)                             # light bar across the nose
    c.engrave('accent', 'x', [symq((8.0, 46.4), (7.4, 47.8))], 1)                            # and one on the roof pod
    c.engrave('lamp', 'x', [rect(-17, 17, 26.2, 28.4)], -1)
    c.engrave('accent', 'y', [rect(-3.6, 3.6, 25.2, 26.8)])                                  # a dash on each armour plate
    c.mount = (-11, 48.6)
    c.arch = 'suv'
    return c.build('hex')
