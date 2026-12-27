"""Wangan GT: a nineties grand tourer. Details on the 3DJ body shell; fit values come from shared/garage.py.
The shell (wangan-shell.3dj.js, built in 3DJ CAD) is the smooth long body, the arched cabin and the hoop wing.
This file adds the glass, the lamp units with two round lamps each (teardrops in front, ellipses behind), the bumper openings
and the wheels."""
from garage import *  # noqa: F401,F403

ZB = 5.4


def oval(u, v, a, b, turn=0.0, n=24):
    """An ellipse outline with half axes a and b, its long axis turned `turn` degrees."""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return [(u + a * math.cos(t) * c - b * math.sin(t) * s, v + a * math.cos(t) * s + b * math.sin(t) * c)
            for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def capsule(a, ra, b, rb, n=20):
    """The convex outline round two circles: centre a with radius ra, centre b with radius rb."""
    ring = circle(*a, ra, n) + circle(*b, rb, n)
    return [tuple(p) for p in np.asarray(CS.hull_points(ring).to_polygons()[0])]


def build():
    c = Car('wangan', 100, 44, ZB, [(28.5, 9), (-28, 10)])
    sh = shell('wangan')
    c.base = sh['base'] + sh['cabin'] + sh['wing']
    c.fine = True
    on_skin = lambda pts: [(x, y, top_at(c.base, x, y)) for x, y in pts]
    c.engrave('glass', 'y', [[(11.6, 24.4), (0.4, 28.6), (-7.4, 29.2), (-7.4, 24.9)],
                             [(-9.4, 25.4), (-9.4, 29.2), (-16.0, 28.8), (-23.0, 27.2), (-19.0, 25.4)]])
    c.engrave('glass', 'z', lean_z(on_skin([(13.4, 13.8), (4.6, 11.6), (4.6, -11.6), (13.4, -13.8)]), 28), 28, d=0.56)          # windscreen
    c.engrave('glass', 'z', lean_z(on_skin([(-17.0, 10.8), (-34.5, 11.4), (-34.5, -11.4), (-17.0, -10.8)]), -14), -14, d=0.56)  # hatch glass
    for s in (1, -1):                        # front: a teardrop lamp unit swept back along each wing, two round lamps in it
        mid = (41.6, s * 12.7)               # built as two short blocks, so each one follows the round nose
        c.raised('glass', 'z', [capsule((45.0, s * 9.8), 3.4, mid, 2.9), capsule(mid, 2.9, (37.0, s * 16.0), 1.7)], 30, h=1.6)
        c.raised('accent', 'z', [circle(x, s * y, 2.0, 20) for x, y in ((45.0, 9.8), (41.0, 13.0))], 30, h=2.9)
    # the front bumper: one wide rounded mouth and a tall inlet towards each corner
    c.engrave('glass', 'x', [[(-10.6, 10.4), (-9.2, 8.6), (-6.2, 7.9), (6.2, 7.9), (9.2, 8.6), (10.6, 10.4), (8.4, 11.9), (-8.4, 11.9)]], 1, d=1.2)
    c.engrave('glass', 'x', [[(s * 12.4, 8.0), (s * 16.4, 8.6), (s * 17.2, 10.8), (s * 16.0, 12.8), (s * 13.4, 12.8), (s * 12.0, 10.4)][::s] for s in (1, -1)], 1, d=1.0)
    c.raised('trim', 'x', [rect(y - 0.7, y + 0.7, 8.0, 11.8) for y in (-5.4, -1.8, 1.8, 5.4)], 1, h=0.1)    # intercooler bars across the mouth
    for s in (1, -1):                        # back: one ellipse each side, two round lamps in it
        c.raised('glass', 'x', [oval(s * 10.9, 15.8, 6.9, 3.8)], -1, h=1.0)
        c.raised('lamp', 'x', [circle(s * y, 15.8, 2.1, 20) for y in (8.2, 13.7)], -1, h=1.9)
    c.engrave('glass', 'x', [[(-15.6, 24.6), (15.6, 24.6), (14.8, 27.2), (11.8, 28.8), (6.0, 29.4), (-6.0, 29.4), (-11.8, 28.8), (-14.8, 27.2)]], -1)  # under the wing, from behind
    c.engrave('glass', 'z', lean_z(on_skin([(-40.1, 13.4), (-42.0, 13.4), (-42.0, -13.4), (-40.1, -13.4)]), 40), 40, d=1.6)       # and from the front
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
