"""Pebble: a cyberpunk microbus. Details on the 3DJ body shell; fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('pebble', 92, 44, 5.4, [(27, 10), (-27, 10)])
    s = shell('pebble')                                  # body, roof pod, cladding and bumpers: pebble-shell.3dj.js, built in 3DJ
    c.base, c.top, c.trim, c.clad = s['base'], s['pod'], s['bumper'], s['cladding']
    c.clad_trim = True                                   # armoured lower body: cladding and arch flares in the dark trim colour
    c.engrave('glass', 'x', [symq((17.4, 31.6), (15.2, 43.4))], 1)                           # visor windscreen
    c.engrave('glass', 'y', [[(38.6, 34.0), (34.6, 42.4), (16.0, 42.4), (16.0, 34.0)], rect(-10.0, 14.0, 34.0, 42.4), rect(-37.0, -12.0, 34.0, 42.4)])   # one glass band
    c.engrave('glass', 'x', [symq((15.4, 34.0), (14.2, 42.4))], -1)
    c.engrave('accent', 'x', [rect(-17.6, 17.6, 21.4, 24.2)], 1)                             # light bar across the face
    c.engrave('glass', 'x', [symq((9.0, 16.6), (10.4, 19.2))], 1)                            # intake under it
    c.engrave('accent', 'x', [symq((7.4, 48.7), (6.8, 50.2))], 1)                            # scanner strip on the roof pod
    c.engrave('lamp', 'x', [rect(15.4, 18.2, 17.0, 31.0), rect(-18.2, -15.4, 17.0, 31.0)], -1)   # tall tail lamps
    c.engrave('accent', 'x', [rect(-11.0, 11.0, 28.6, 30.2)], -1)
    c.engrave('accent', 'y', [rect(-13.4, 13.4, 13.2, 14.8)])                                # sill line
    # details: the sliding door with its rail, a charge port with two lit bars, and the parts from the shell
    c.seam('y', [(12.4, 31.4), (12.4, 17.4), (-11.6, 17.4), (-11.6, 31.4)])
    c.engrave('glass', 'y', [rect(-37.0, -14.6, 28.0, 30.2), rect(-8.8, -0.8, 19.8, 25.4)])
    c.engrave('glass', 'x', [rect(-11.0, 11.0, z, z + 2.0) for z in (17.4, 21.0, 24.6)], -1)  # engine louvres
    c.engrave('accent', 'y', [rect(-7.4, -5.6, 21.2, 24.0), rect(-4.0, -2.2, 21.2, 24.0)])
    for part, colour in (('mirrors', 'trim'), ('handles', 'trim'), ('rails', 'top'), ('overriders', 'trim'), ('steps', 'trim')):
        c.detail(s[part], colour)
    c.engrave('accent', 'x', [rect(sy * 21.6 - 1.4, sy * 21.6 + 1.4, 30.4, 32.8) for sy in (1, -1)], 1, over=s['mirrors'])      # camera lenses
    c.engrave('accent', 'x', [circle(sy * 12.3, 15.4, 1.3, 12) for sy in (1, -1)], 1, over=s['overriders'])                     # fog lamps
    c.mount = (-14, 51.3)
    c.arch = 'suv'
    return c.build('turbo')
