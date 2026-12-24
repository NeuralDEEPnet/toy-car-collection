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
    c.engrave('accent', 'y', [rect(-13.4, 13.4, 13.2, 14.8), rect(0.2, 1.8, 14.8, 24.0), rect(-13.4, 1.8, 24.0, 25.6)])   # panel lines round the sliding door
    c.mount = (-14, 51.3)
    c.arch = 'suv'
    return c.build('turbo')
