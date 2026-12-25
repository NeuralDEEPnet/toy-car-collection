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
    # details: door shut lines, a lit strip on the tailgate, and the parts from the shell
    c.seam('y', [(11.6, 28.0), (11.6, 17.0), (-8.6, 17.0), (-8.6, 28.0)])
    c.engrave('accent', 'x', [rect(-7.6, 7.6, 21.6, 23.2)], -1)
    for part, colour in (('mirrors', 'trim'), ('handles', 'trim'), ('dome', 'trim'), ('bull', 'trim'), ('toolbox', 'trim'), ('spare', 'trim'), ('rails', 'trim'), ('hook', 'paint'), ('steps', 'trim')):
        c.detail(s[part], colour)
    c.engrave('accent', 'x', [rect(sy * 21.6 - 1.5, sy * 21.6 + 1.5, 32.3, 34.5) for sy in (1, -1)], 1, over=s['mirrors'])      # camera lenses
    c.engrave('accent', 'x', [rect(-4.4, 4.4, 28.9, 30.7)], 1, over=s['dome'])                                                  # glow in the dome's intake
    c.engrave('accent', 'x', [circle(sy * 10.7, 19.6, 1.1, 12) for sy in (1, -1)], 1, over=s['bull'])                           # lamps on the bull bar
    c.engrave('accent', 'x', [rect(sy * 7.4 - 1.6, sy * 7.4 + 1.6, 28.6, 31.4) for sy in (1, -1)], -1, over=s['toolbox'])       # toolbox latches
    c.engrave('accent', 'z', ext_z(circle(-35, 0, 3.2, 6), 0, 60), over=s['spare'])                                             # hub of the spare wheel
    c.mount = (-1.5, 41)
    c.arch = 'suv'
    return c.build('hex')
