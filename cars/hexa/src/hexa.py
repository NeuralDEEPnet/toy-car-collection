"""Hexa: shape definition. Fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('hexa', 96, 48, 8.4, [(28, 13), (-28, 13)])
    side = [(-47, 8.4), (47, 8.4), (48, 22), (44.5, 32.5), (30, 35.2), (13, 36), (-40, 36), (-48, 32.5), (-48, 18)]
    top = [(-48, 20), (-44.5, 24), (43.5, 24), (46, 21.5), (48, 16)]
    front = [(24, 8.4), (24, 33.6), (21.6, 36)]
    c.base = three_view(side, top, front, 30, 60)
    cs = [(14, 34), (5, 46), (-24, 46), (-33, 34)]
    c.top = three_view(cs, [(-34, 19), (-24, 20.5), (6, 20.5), (15, 18)], [(20.5, 33), (16, 46)], 30, 60)
    c.adds.append(M.hull_points([(-2, -11, 45.5), (-2, 11, 45.5), (-20, -11, 45.5), (-20, 11, 45.5), (-4, -9, 48.2), (-4, 9, 48.2), (-18, -9, 48.2), (-18, 9, 48.2)]))  # roof pod
    c.engrave('glass', 'y', [[(9.5, 36.5), (3.6, 44.2), (-9, 44.2), (-9, 36.5)], [(-11.5, 36.5), (-11.5, 44.2), (-23, 44.2), (-28.6, 36.5)]])
    c.engrave('glass', 'x', [symq((15.5, 36.6), (14, 44.4))], 1)
    c.engrave('glass', 'x', [symq((15.5, 37), (14, 44))], -1)
    c.engrave('accent', 'x', [rect(y, y + 3.4, 25.4, 28.2) for y in (-14.2, -8.6, 5.2, 10.8)], 1)    # quad lamps
    c.engrave('accent', 'x', [rect(-17, 17, 26.2, 28.2)], -1)
    c.engrave('accent', 'z', box(-15.5, -6.5, -6, 6, 40, 60), d=0.6)                         # roof panel
    c.engrave('accent', 'y', [[(-9, 27.6), (9, 27.6), (7.4, 29.8), (-7.4, 29.8)]])
    return c.build('hex')
