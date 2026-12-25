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
    c.raised('accent', 'x', [rect(-16.6, 16.6, 18.2, 20.4)], 1)                             # light bar across the nose
    c.engrave('glass', 'x', [symq((14.8, 22.2), (13.8, 25.6))], 1)                           # dark visor above it
    c.raised('lamp', 'x', [rect(14.0, 17.2, 19.4, 26.0), rect(-17.2, -14.0, 19.4, 26.0)], -1)   # tail lamps
    c.raised('accent', 'y', [rect(-12.6, 12.6, 13.8, 15.2), rect(-43.6, -14.0, 26.0, 27.4)], h=0.8)   # light strips along the sill and the bed
    # details: a lit strip on the tailgate, and the parts from the shell
    c.raised('accent', 'x', [rect(-10.4, 10.4, 21.8, 23.8)], -1)
    for part, colour in (('mirrors', 'trim'), ('handles', 'trim'), ('dome', 'trim'), ('bull', 'trim'), ('toolbox', 'trim'), ('spare', 'trim'), ('rails', 'trim'), ('hook', 'paint'), ('steps', 'trim')):
        c.detail(s[part], colour)
    c.engrave('accent', 'x', [rect(sy * 21.6 - 1.5, sy * 21.6 + 1.5, 32.3, 34.5) for sy in (1, -1)], 1, over=s['mirrors'])      # camera lenses
    c.engrave('accent', 'x', [rect(-4.4, 4.4, 28.9, 30.7)], 1, over=s['dome'])                                                  # glow in the dome's intake
    c.raised('accent', 'x', [circle(sy * 10.7, 19.6, 0.9, 8) for sy in (1, -1)], 1, h=0.8, over=s['bull'])                           # lamps on the bull bar
    c.engrave('accent', 'z', ext_z(circle(-35, 0, 3.2, 6), 0, 60), over=s['spare'])                                             # hub of the spare wheel
    c.mount = (-1.5, 41)
    c.arch = 'suv'
    return c.build('hex')
