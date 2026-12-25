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
    c.engrave('lamp', 'x', [rect(sy * 14.6 - 3.0, sy * 14.6 + 3.0, 22.6, 30.4) for sy in (1, -1)], -1)      # tail lamps either side of the spare wheel
    c.engrave('accent', 'y', [rect(-3.6, 3.6, 25.2, 26.8)])                                  # a dash on each armour plate
    # details: door shut lines round the armour, vents in the bonnet plate, and the parts from the shell
    c.seam('y', [(9.4, 34.4), (9.4, 17.8), (-9.4, 17.8), (-9.4, 34.4)])
    for part, colour in (('mirrors', 'trim'), ('bull', 'trim'), ('armour', 'paint'), ('rails', 'top'), ('snorkel', 'trim'), ('spare', 'trim'), ('steps', 'trim')):
        c.detail(s[part], colour)
    plate = lambda x: 38.0 - (x - 15.4) * 0.6 / 14.2                                         # height of the bonnet plate at x
    for sy in (1, -1):
        for x in (28.4, 23.6):
            c.engrave('glass', 'z', lean_z([(x, sy * 2.4, plate(x)), (x - 2.0, sy * 8.4, plate(x)), (x - 4.6, sy * 8.4, plate(x)), (x - 2.6, sy * 2.4, plate(x))][::sy], 3), 3, over=s['armour'])
    c.engrave('accent', 'x', [rect(sy * 23.2 - 1.6, sy * 23.2 + 1.6, 38.2, 40.6) for sy in (1, -1)], 1, over=s['mirrors'])      # camera lenses
    c.engrave('accent', 'x', [circle(sy * 10.5, 21.6, 1.2, 12) for sy in (1, -1)], 1, over=s['bull'])                           # lamps on the bull bar
    c.engrave('glass', 'x', [rect(-5.8, 5.8, 15.6, 18.6)], 1, over=s['bull'])                                                   # winch slot
    c.engrave('accent', 'x', [circle(0, 28.0, 3.6, 6)], -1, over=s['spare'])                                                    # hub of the spare wheel
    c.mount = (-11, 48.6)
    c.arch = 'suv'
    return c.build('hex')
