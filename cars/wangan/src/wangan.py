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
        c.engrave('glass', 'z', lean_z([(46.6, s * 6.5, 15.8), (45.4, s * 13.6, 16.6), (39.6, s * 16.0, 19.9), (41.8, s * 10.5, 18.6)][::s], 35), 35)
    c.engrave('glass', 'x', [[(-8.0, 7.4), (8.0, 7.4), (6.6, 10.4), (-6.6, 10.4)]], 1)                      # main intake
    c.engrave('glass', 'x', [rect(10.2, 14.4, 7.8, 10.2), rect(-14.4, -10.2, 7.8, 10.2)], 1)                # side intakes
    c.engrave('lamp', 'x', [circle(sy * y, 15.4, 2.5, 20) for sy in (1, -1) for y in (8.4, 14.0)], -1)      # four round tail lamps
    c.engrave('glass', 'x', [rect(-5.2, 5.2, 13.6, 17.2)], -1)                                              # dark panel between them
    c.engrave('glass', 'x', [rect(-5.6, 5.6, 9.6, 11.4)], -1)                                               # number plate recess
    c.engrave('glass', 'x', [[(-13.4, 24.6), (13.4, 24.6), (12.0, 27.6), (-12.0, 27.6)]], -1)               # the opening under the wing, from behind
    c.engrave('glass', 'z', lean_z([(-40.2, 12.6, 25.1), (-42.2, 12.6, 30.1), (-42.2, -12.6, 30.1), (-40.2, -12.6, 25.1)], 40), 40, d=1.6)  # and from the front
    # details: shut lines, bonnet vents, a duct ahead of the rear wheel, twin lenses in each lamp, and the parts from the shell
    c.seam('y', [(12.8, 22.8), (13.0, 10.2), (-8.4, 10.2), (-8.4, 23.8)])
    c.seam('z', [(19.2, 0), (19.2, 15.4), (34.6, 14.0), (39.4, 9.7), (41.8, 5.8), (41.8, 0)])
    c.engrave('glass', 'y', [[(-10.6, 12.0), (-10.6, 18.6), (-13.2, 18.6), (-13.2, 14.4)]])
    for s in (1, -1):
        c.engrave('glass', 'z', lean_z([(26.2, s * 9.2, 21.8), (26.2, s * 12.2, 21.8), (23.6, s * 12.2, 22.2), (23.6, s * 9.2, 22.2)][::s], 6), 6)
        for x, y, z in ((44.4, 10.0, 16.9), (42.2, 13.4, 18.4)):
            c.engrave('accent', 'z', lean_z([(x + 1.3 * math.cos(t), s * y + 1.5 * math.sin(t), z - 0.9 * math.cos(t)) for t in np.linspace(0, 2 * math.pi, 12, endpoint=False)], 35), 35)
    for part, colour in (('mirrors', 'paint'), ('handles', 'paint'), ('splitter', 'top'), ('skirts', 'top'), ('diffuser', 'top'), ('tips', 'trim')):
        c.detail(sh[part], colour)
    c.engrave('glass', 'x', [circle(12.4, 7.84, 1.8, 14)], -1, over=sh['tips'])                                    # exhaust bore
    c.arch_roof, c.arch_skin = ('basket', 'pointed'), True   # round arches; a low cavity under the bonnet, a tall one under the haunch
    c.lip_in = 1.2
    c.mount = (-8.0, 31.2)
    c.build('spoke')
    c.body = drop_slivers(c.body)
    return c
