"""Comet: shape definition. Fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('comet', 98, 44, 5.4, [(29, 10), (-29, 10)])
    side = [(-49, 5.4), (49, 5.4), (49, 15), (47.5, 22), (44, 26.6), (10, 28), (-30, 28), (-46, 27.4), (-49, 22.5), (-48.4, 12)]
    top = [(-49, 18.5), (-45, 22), (43, 22), (47, 20), (49, 16.5)]
    front = [(22, 5.4), (22, 26.5), (20.6, 27.6), (15, 28.2)]
    c.base = three_view(side, top, front, 30, 60)
    cs = [(9, 27), (-2, 38.6), (-21, 38.6), (-45, 27.2)]
    c.top = three_view(cs, [(-46, 16.5), (-20, 18.6), (10, 18.6)], [(18.6, 26), (14.6, 38.6)], 30, 60)
    c.adds.append(M.hull_points([(18, -5, 27), (18, 5, 27), (34, -6, 27), (34, 6, 27), (20, -4.4, 29.5), (20, 4.4, 29.5), (33, -5, 28.6), (33, 5, 28.6)]))
    c.engrave('glass', 'y', [[(3.4, 28.6), (-3.2, 36.9), (-12, 36.9), (-12, 28.6)], [(-14, 28.8), (-14, 36.6), (-19, 36.6), (-33, 28.8)]])
    c.engrave('glass', 'x', [symq((15.4, 30.1), (13.4, 37))], 1)
    c.engrave('glass', 'x', [symq((13.5, 30.5), (12.6, 37))], -1)
    for y in (-2.9, 1.3):                                # twin racing stripes
        c.engrave('accent', 'z', box(-60, 16.5, y, y + 1.6, 20, 60) + box(35.5, 60, y, y + 1.6, 20, 60), d=0.6)
    c.engrave('accent', 'x', [rect(10.5, 15, 17.2, 20.8), rect(-15, -10.5, 17.2, 20.8)], 1)   # headlights
    c.engrave('glass', 'x', [rect(-8.5, 8.5, 17.2, 20.8)], 1)                                    # grille
    c.engrave('accent', 'x', [rect(-15.5, 15.5, 18.6, 20.8)], -1)                              # tail light bar
    c.mount = (-11.5, 38.6)
    c.bumper = 6
    return c.build('spoke')
