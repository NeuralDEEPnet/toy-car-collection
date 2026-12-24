"""Comet: a cyberpunk muscle fastback. Details on the 3DJ body shell; fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('comet', 98, 44, 5.4, [(29, 10), (-29, 10)])
    s = shell('comet')                                   # body, cabin, louvres, scoop, tail lip and cladding: comet-shell.3dj.js, built in 3DJ
    c.base, c.top, c.clad = s['base'], s['top'] + s['louvres'], s['cladding']
    c.adds += [s['scoop'], s['lip']]
    c.clad_trim = True                                   # armoured lower body: cladding and arch flares in the dark trim colour
    c.engrave('glass', 'y', [[(4.0, 30.4), (-1.6, 36.0), (-11.5, 36.0), (-11.5, 30.4)], [(-13.5, 30.4), (-13.5, 36.0), (-18.4, 36.0), (-29.0, 32.0), (-30.6, 30.4)]])   # slit side glass
    c.engrave('glass', 'x', [symq((15.6, 29.6), (13.6, 36.4))], 1)                           # windscreen
    c.engrave('accent', 'x', [rect(-17.2, 17.2, 15.4, 18.4)], 1)                             # light bar across the nose
    c.engrave('glass', 'x', [symq((11.0, 10.8), (12.4, 13.6))], 1)                           # intake under it
    c.engrave('glass', 'x', [symq((3.6, 27.9), (3.2, 29.2))], 1)                             # ram scoop mouth
    c.engrave('lamp', 'x', [rect(-17.4, 17.4, 20.8, 23.8)], -1)                              # light bar across the tail
    c.engrave('glass', 'x', [symq((10.0, 12.6), (11.4, 17.0))], -1)                          # dark tail panel
    c.engrave('accent', 'y', [rect(-14.6, 14.6, 12.8, 14.4)])                                # circuit line between the wheels
    c.engrave('glass', 'y', [[(-5.0, 17.6), (-15.0, 17.6), (-15.0, 23.4)]])                  # side intake ahead of the rear wheel
    c.mount = (-8.5, 37.6)
    c.arch = 'suv'
    return c.build('turbo')
