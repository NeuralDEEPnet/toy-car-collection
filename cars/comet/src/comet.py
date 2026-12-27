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
    c.raised('accent', 'x', [rect(-16.8, 16.8, 16.2, 18.4)], 1)                             # light bar across the nose
    c.engrave('glass', 'x', [symq((11.0, 10.4), (12.6, 14.0))], 1, d=1.0)                           # intake under it
    c.engrave('glass', 'x', [symq((4.8, 27.1), (4.0, 29.4))], 1)                             # ram scoop mouth
    c.raised('lamp', 'x', [rect(-17.0, 17.0, 21.4, 23.6)], -1)                              # light bar across the tail
    c.engrave('glass', 'x', [symq((10.0, 12.6), (11.4, 17.0))], -1)                          # dark tail panel
    c.raised('accent', 'y', [rect(-13.6, 13.6, 13.4, 14.8)], h=0.8)                         # light strip between the wheels
    c.engrave('glass', 'y', [[(-3.6, 18.0), (-15.0, 18.0), (-15.0, 25.0)]], d=1.0)                  # side intake ahead of the rear wheel
    # details: the parts from the shell
    for part, colour in (('mirrors', 'paint'), ('handles', 'trim'), ('pipes', 'trim'), ('thrusters', 'trim'), ('splitter', 'trim')):
        c.detail(s[part], colour)
    c.engrave('accent', 'x', [rect(sy * 21.4 - 1.5, sy * 21.4 + 1.5, 30.8, 33.0) for sy in (1, -1)], 1, over=s['mirrors'])   # camera lenses
    c.engrave('accent', 'x', [circle(sy * 7.4, 8.0, 1.9, 6) for sy in (1, -1)], -1, over=s['thrusters'])
    c.mount = (-8.5, 37.6)
    c.arch = 'suv'
    return c.build('turbo')
