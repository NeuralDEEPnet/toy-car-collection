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
    # details: door shut lines, vents beside the scoop, and the parts from the shell
    c.seam('y', [(12.4, 27.2), (12.4, 16.8), (-2.0, 16.8), (-11.6, 27.2)])
    for s_ in (1, -1):
        for x in (32.0, 25.6):
            c.engrave('glass', 'z', lean_z([(x, s_ * 10.6, 26.8), (x - 2.8, s_ * 16.6, 27.0), (x - 6.0, s_ * 16.6, 27.2), (x - 3.2, s_ * 10.6, 27.0)][::s_], 3), 3)
    for part, colour in (('mirrors', 'paint'), ('handles', 'trim'), ('pipes', 'trim'), ('thrusters', 'trim'), ('splitter', 'trim')):
        c.detail(s[part], colour)
    c.engrave('accent', 'x', [rect(sy * 21.4 - 1.5, sy * 21.4 + 1.5, 30.8, 33.0) for sy in (1, -1)], 1, over=s['mirrors'])   # camera lenses
    c.engrave('accent', 'x', [circle(sy * 7.4, 8.0, 1.9, 6) for sy in (1, -1)], -1, over=s['thrusters'])
    c.mount = (-8.5, 37.6)
    c.arch = 'suv'
    return c.build('turbo')
