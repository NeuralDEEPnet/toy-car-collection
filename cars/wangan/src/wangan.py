"""Wangan GT: a nineties grand tourer. Details on the 3DJ body shell; fit values come from shared/garage.py.
The shell (wangan-shell.3dj.js, built in 3DJ CAD) is the long rounded nose, the bubble cabin and the hoop wing.
This file adds the glass, the swept lamps, the round tail lamps and the wheels."""
from garage import *  # noqa: F401,F403

ZB = 5.4


def build():
    c = Car('wangan', 100, 44, ZB, [(28.5, 9), (-28, 10)])
    sh = shell('wangan')
    c.base = sh['base'] + sh['cabin'] + sh['wing']
    c.fine = True
    c.engrave('glass', 'y', [[(11.6, 24.6), (0.4, 28.8), (-7.4, 29.2), (-7.4, 24.9)],
                             [(-9.4, 25.4), (-9.4, 29.2), (-16.0, 28.8), (-23.0, 27.0), (-19.0, 25.4)]])
    c.engrave('glass', 'z', lean_z([(13.4, 14.2, 24.3), (5.4, 12.0, 27.7), (5.4, -12.0, 27.7), (13.4, -14.2, 24.3)], 40), 40, d=0.56)        # windscreen
    c.engrave('glass', 'z', lean_z([(-17.0, 11.2, 30.6), (-34.5, 11.8, 26.8), (-34.5, -11.8, 26.8), (-17.0, -11.2, 30.6)], -14), -14, d=0.56)  # hatch glass
    for s in (1, -1):                                                                                      # big swept lamps on the nose
        c.raised('glass', 'z', [[(46.4, s * 7.2), (45.4, s * 13.6), (39.8, s * 15.8), (41.6, s * 10.2)][::s]], 35, h=1.4)
        c.raised('accent', 'z', [[(43.7 + 1.4 * math.cos(t), s * 11.3 + 1.7 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 8, endpoint=False)]], 35, h=2.2)
    c.engrave('glass', 'x', [[(-14.0, 7.4), (14.0, 7.4), (12.2, 11.4), (-12.2, 11.4)]], 1, d=1.2)              # one wide intake
    c.raised('lamp', 'x', [circle(sy * y, 15.6, 2.0, 16) for sy in (1, -1) for y in (8.6, 14.2)], -1)      # four round tail lamps
    c.engrave('glass', 'x', [rect(-5.2, 5.2, 13.6, 17.2)], -1)                                              # dark panel between them
    c.engrave('glass', 'x', [[(-13.4, 24.6), (13.4, 24.6), (12.0, 27.6), (-12.0, 27.6)]], -1)               # the opening under the wing, from behind
    c.engrave('glass', 'z', lean_z([(-40.2, 12.6, 25.1), (-42.2, 12.6, 30.1), (-42.2, -12.6, 30.1), (-40.2, -12.6, 25.1)], 40), 40, d=1.6)  # and from the front
    # details: the parts from the shell
    for part, colour in (('mirrors', 'paint'), ('handles', 'paint'), ('splitter', 'top'), ('skirts', 'top'), ('diffuser', 'top'), ('tips', 'trim')):
        c.detail(sh[part], colour)
    c.engrave('glass', 'x', [circle(12.4, 7.84, 1.8, 14)], -1, over=sh['tips'])                                    # exhaust bore
    c.arch_roof, c.arch_skin = ('basket', 'pointed'), True   # round arches; a low cavity under the bonnet, a tall one under the haunch
    c.lip_in = 1.2
    c.mount = (-8.0, 31.2)
    c.build('spoke')
    c.body = drop_slivers(c.body)
    return c
