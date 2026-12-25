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
    c.engrave('glass', 'y', [[(1.0, 14.6), (-15.0, 12.6), (-15.0, 19.4)]], d=1.1)                                 # the duct cut into the flank
    c.engrave('glass', 'z', ext_z([(18.6, 13.9), (5.4, 10.0), (5.4, -10.0), (18.6, -13.9)], 21, 40))       # windscreen
    c.raised('glass', 'z', [[(x, -8.4), (x, 8.4), (x - 1.8, 8.4), (x - 1.8, -8.4)] for x in (-22.0, -26.4, -30.8, -35.2)], -8, h=0.9)   # engine-deck louvres: slats
    c.raised('lamp', 'x', [rect(9.6, 16.0, 9.2, 10.6), rect(-16.0, -9.6, 9.2, 10.6)], 1, h=0.8)              # lamp strips on the nose
    c.raised('lamp', 'x', [[(8.6, 15.4), (17.0, 15.4), (16.2, 18.4), (9.6, 18.4)], [(-8.6, 15.4), (-17.0, 15.4), (-16.2, 18.4), (-9.6, 18.4)]], -1)
    c.engrave('glass', 'x', [rect(-6.2, 6.2, 14.6, 18.6)], -1)                                             # dark tail panel between the lamps
    # details: the pop-up lamp lids, and the parts from the shell
    c.raised('paint', 'z', [[(43.0, s * 8.0), (43.0, s * 15.2), (38.4, s * 15.6), (38.4, s * 8.0)][::s] for s in (1, -1)], 24, h=1.1)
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
