"""Origami: a seventies wedge supercar. Details on the 3DJ body shell; fit values come from shared/garage.py.
The shell (origami-shell.3dj.js, built in 3DJ CAD) is the wedge, the forward cabin and the long engine deck.
This file adds the glass, the flank ducts, the deck louvres, the lamps and the wheels."""
from garage import *  # noqa: F401,F403

ZB = 5.4


def build():
    c = Car('origami', 100, 44, ZB, [(24, 9), (-32, 10)])
    sh = shell('origami')
    c.base = sh['base'] + sh['cabin']
    c.fine = True
    c.engrave('glass', 'y', [[(16.6, 23.8), (4.6, 28.0), (-8.8, 28.0), (-12.2, 24.9)]])                    # side glass
    c.engrave('glass', 'y', [[(1.0, 14.6), (-15.0, 12.6), (-15.0, 19.4)]])                                 # the duct cut into the flank
    c.engrave('glass', 'z', ext_z([(18.6, 13.9), (5.4, 10.0), (5.4, -10.0), (18.6, -13.9)], 21, 40))       # windscreen
    for i in range(4):                                                                                    # engine-deck louvres
        c.engrave('glass', 'z', box(-24.0 - i * 4.0, -22.2 - i * 4.0, -8.6, 8.6, 20, 40), d=0.6)
    c.engrave('lamp', 'x', [rect(9.2, 16.8, 8.6, 10.5), rect(-16.8, -9.2, 8.6, 10.5)], 1)                  # lamp strips in the nose
    c.engrave('lamp', 'x', [[(8.0, 14.6), (17.8, 14.6), (16.8, 18.6), (9.2, 18.6)], [(-8.0, 14.6), (-17.8, 14.6), (-16.8, 18.6), (-9.2, 18.6)]], -1)
    c.engrave('glass', 'x', [rect(-6.2, 6.2, 14.6, 18.6)], -1)                                             # dark tail panel between the lamps
    c.engrave('glass', 'x', [rect(-12.0, 12.0, 10.8, 12.4)], -1)
    # details: the door that swings up, the pop-up lamp lids, and the parts from the shell
    c.seam('y', [(14.8, 21.8), (8.6, 10.2), (-9.8, 10.2), (-9.8, 11.4)])
    c.seam('y', [(-9.8, 20.4), (-9.8, 23.6)])
    c.seam('z', [(43.4, 7.6), (38.0, 7.6), (38.0, 15.8), (43.4, 15.8), (43.4, 7.6)])
    for part, colour in (('intakes', 'paint'), ('mirrors', 'paint'), ('chin', 'top'), ('skirts', 'top'), ('tips', 'trim')):
        c.detail(sh[part], colour)
    c.engrave('glass', 'x', [rect(13.4, 17.4, 25.2, 28.0), rect(-17.4, -13.4, 25.2, 28.0)], 1, over=sh['intakes'])     # intake mouths
    c.engrave('glass', 'x', [circle(sy * y, 7.05, 1.2, 12) for sy in (1, -1) for y in (8.2, 12.2)], -1, over=sh['tips'])   # exhaust bores
    c.arch, c.arch_roof = 'suv', ('basket', 'pointed')   # squared arches; a low cavity under the nose, a tall one under the haunch
    c.lip_in = 1.2
    c.mount = (-4.0, 29.4)
    c.build('dish')
    c.body = drop_slivers(c.body)
    return c
