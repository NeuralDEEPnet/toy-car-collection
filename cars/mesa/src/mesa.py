"""Mesa: shape definition. Fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('mesa', 98, 44, 5.4, [(29, 10), (-29, 10)])
    side = [(-49, 5.4), (49, 5.4), (49, 16), (47.5, 23.5), (44, 27.6), (12, 29), (-10, 31), (-49, 31)]
    top = [(-49, 20), (-46, 22), (43, 22), (47, 20), (49, 16.5)]
    front = [(22, 5.4), (22, 27.4), (20.8, 28.6), (15, 31)]
    c.base = three_view(side, top, front, 30, 60)
    c.top = three_view([(12, 28), (6, 41), (-9, 41), (-11, 30)], [(-12, 18.8), (13, 18.8)], [(18.8, 27), (16, 41)], 30, 60)
    c.cuts.append(box(-46, -13.5, -18.5, 18.5, 26.6, 60))                                    # open load bed
    c.engrave('glass', 'y', [[(8.4, 31.8), (5, 39.2), (-7.6, 39.2), (-7.6, 31.8)]])
    c.engrave('glass', 'x', [symq((15.5, 31.2), (13.8, 39.4))], 1)
    c.engrave('glass', 'x', [symq((15, 32.4), (13.8, 39.4))], -1)
    c.engrave('accent', 'x', [rect(10.5, 15, 17.8, 21.4), rect(-15, -10.5, 17.8, 21.4)], 1)  # headlights
    c.engrave('glass', 'x', [rect(-8.5, 8.5, 17.8, 21.4)], 1)                                # grille
    c.engrave('accent', 'x', [rect(12.5, 17, 20, 25), rect(-17, -12.5, 20, 25)], -1)         # tail lamps
    c.engrave('accent', 'y', [rect(-13, 13, 13.2, 15)])                                      # sill line
    c.mount = (-1.5, 41)
    c.arch = 'suv'
    c.bumper = 6.5
    return c.build('spoke')
