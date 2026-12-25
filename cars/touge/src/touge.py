"""Touge: an eighties rear-drive hatch coupe. Details on the 3DJ body shell; fit values come from shared/garage.py.
The shell (touge-shell.3dj.js, built in 3DJ CAD) is a long flat bonnet, a low glasshouse with a fast hatch, pop-up
lamps standing on the nose and a dark lower half. This file adds the glass, the lamps and the wheels."""
from garage import *  # noqa: F401,F403

ZB = 5.4
ROOF = 34.2


def build():
    c = Car('touge', 101, 44, ZB, [(30.5, 9), (-27.5, 9)])
    sh = shell('touge')
    c.base = sh['base'] + sh['cabin']
    c.adds.append(sh['pods'])
    c.top = sh['bumper']                                 # bumpers and the lower half show in the dark 'top' colour
    c.clad, c.clad_top = sh['band'], True
    c.fine = True
    # side glass: the door window, a slim pillar, and a quarter window whose rear edge runs with the hatch
    c.engrave('glass', 'y', [[(14.4, 25.6), (6.0, 32.4), (-6.6, 32.4), (-6.6, 25.6)],
                             [(-9.0, 25.6), (-9.0, 32.4), (-19.8, 32.4), (-32.6, 27.2), (-34.0, 25.6)]])
    c.engrave('glass', 'z', lean_z([(17.4, 16.6, 24.2), (8.2, 14.2, 31.7), (8.2, -14.2, 31.7), (17.4, -16.6, 24.2)], 32), 32)         # windscreen
    c.engrave('glass', 'z', lean_z([(-21.6, 13.6, 32.7), (-39.6, 15.4, 25.6), (-39.6, -15.4, 25.6), (-21.6, -13.6, 32.7)], -20), -20)  # hatch glass
    # nose: a slim grille between amber corner lamps, lenses on the raised pods, fog lamps in the bumper
    c.engrave('glass', 'x', [rect(-12.2, 12.2, 15.4, 17.6)], 1)
    c.engrave('accent', 'x', [rect(13.4, 19.6, 15.4, 17.6), rect(-19.6, -13.4, 15.4, 17.6)], 1)
    c.engrave('glass', 'x', [rect(10.0, 18.4, 21.0, 24.2), rect(-18.4, -10.0, 21.0, 24.2)], 1)
    c.engrave('accent', 'x', [rect(8.6, 13.6, 8.6, 11.2), rect(-13.6, -8.6, 8.6, 11.2)], 1)
    # tail: wide red lamps with an amber strip, either side of a dark centre panel that carries the number plate
    c.engrave('lamp', 'x', [rect(7.6, 14.0, 16.8, 21.8), rect(-14.0, -7.6, 16.8, 21.8), rect(14.0, 18.8, 16.8, 19.2), rect(-18.8, -14.0, 16.8, 19.2)], -1)
    c.engrave('accent', 'x', [rect(14.0, 18.8, 19.2, 21.8), rect(-18.8, -14.0, 19.2, 21.8)], -1)
    c.engrave('glass', 'x', [rect(-6.2, 6.2, 16.8, 21.8)], -1)
    # details: shut lines round the doors and the bonnet, bonnet vents, side markers, and the parts from the shell
    c.seam('y', [(15.8, 24.6), (15.8, 10.4), (-8.4, 10.4), (-7.8, 18.0), (-7.8, 24.6)])
    c.seam('z', [(22.6, 0), (22.6, 16.4), (30.6, 15.6), (30.6, 7.0), (45.6, 7.0)])
    c.engrave('glass', 'z', ext_z(rect(25.4, 27.6, 3.4, 8.4), 10, 40) + ext_z(rect(25.4, 27.6, -8.4, -3.4), 10, 40))
    c.engrave('accent', 'y', [rect(41.4, 45.0, 16.4, 18.4)])
    for part, colour in (('mirrors', 'top'), ('handles', 'top'), ('spoiler', 'paint'), ('lip', 'top'), ('tips', 'trim'), ('plates', 'paint')):
        c.detail(sh[part], colour)
    c.engrave('glass', 'x', [circle(-10.4, 7.14, 1.2, 12), circle(-14.8, 7.14, 1.2, 12)], -1, over=sh['tips'])   # exhaust bores
    c.arch_roof = 'basket'
    c.mount = (-7.0, ROOF)
    c.build('spoke')
    c.body = drop_slivers(c.body)
    return c
