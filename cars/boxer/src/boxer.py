"""Boxer 73: a seventies rear-engined coupe. Details on the 3DJ body shell; fit values come from shared/garage.py.
The shell (boxer-shell.3dj.js, built in 3DJ CAD) is the lower body with its raised front wings, the roof arc and
the ducktail. This file adds the glass, the round lamps, the side stripe and the wheels."""
from garage import *  # noqa: F401,F403

ZB = 5.4


def build():
    c = Car('boxer', 100, 44, ZB, [(30, 9), (-25, 10)])
    sh = shell('boxer')
    c.base = sh['base'] + sh['cabin'] + sh['ducktail'] + sh['lamps']
    c.fine = True
    # the teardrop side glass: door window and a quarter window that ends in a point
    c.engrave('glass', 'y', [[(15.4, 26.2), (9.0, 32.6), (2.0, 33.2), (-4.0, 33.0), (-4.0, 26.2)],
                             [(-6.2, 26.3), (-6.2, 32.9), (-14.0, 31.2), (-24.0, 28.4), (-28.4, 27.2)]])
    c.engrave('glass', 'z', lean_z([(19.6, 14.2, 25.8), (11.6, 12.2, 33.9), (11.6, -12.2, 33.9), (19.6, -14.2, 25.8)], 38), 38)       # windscreen
    c.engrave('glass', 'z', lean_z([(-11.0, 10.8, 35.2), (-27.0, 11.8, 30.3), (-27.0, -11.8, 30.3), (-11.0, -10.8, 35.2)], -17), -17)  # rear window
    for i in range(3):                                                                                     # engine-lid grille
        x = -31.0 - i * 2.8
        c.engrave('glass', 'z', lean_z([(x, 6.6, 28.6 - i), (x - 1.5, 6.6, 28.0 - i), (x - 1.5, -6.6, 28.0 - i), (x, -6.6, 28.6 - i)], -22), -22, d=0.6)
    LEAN = math.sin(math.radians(52))
    lens = lambda sy, r: [(sy * 14.9 + r * math.cos(t), 19.0 + r * math.sin(t) * LEAN) for t in np.linspace(0, 2 * math.pi, 28, endpoint=False)]
    c.engrave('glass', 'x', [lens(1, 3.5), lens(-1, 3.5)], 1)                                              # round lenses on the leaning lamp faces
    c.engrave('lamp', 'x', [rect(11.6, 17.6, 9.8, 12.0), rect(-17.6, -11.6, 9.8, 12.0)], 1)                  # indicators in the bumper
    c.engrave('glass', 'x', [rect(-9.4, 9.4, 9.8, 12.0)], 1)                                                 # bumper strip
    c.engrave('lamp', 'x', [rect(5.4, 16.6, 13.6, 16.8), rect(-16.6, -5.4, 13.6, 16.8)], -1)                 # tail lamps: one band across the tail
    c.engrave('glass', 'x', [rect(-4.2, 4.2, 13.6, 16.8)], -1)
    c.engrave('glass', 'x', [rect(-14.6, 14.6, 9.6, 11.2)], -1)                                              # rear bumper strip
    c.engrave('accent', 'y', [rect(-12.6, 18.0, 11.6, 14.8)])                                                # side stripe between the wheels
    # details: shut lines round the doors and the front lid, and the parts from the shell
    c.seam('y', [(13.2, 24.4), (13.4, 9.9), (-5.6, 9.9), (-5.2, 18.0), (-5.1, 25.2)])
    c.seam('z', [(23.4, 0), (23.4, 10.8), (42.2, 9.8), (44.4, 7.4), (44.4, 0)])
    for part, colour in (('mirrors', 'paint'), ('handles', 'top'), ('lip', 'paint'), ('blocks', 'top'), ('cap', 'top'), ('tips', 'top')):
        c.detail(sh[part], colour)
    c.engrave('glass', 'x', [circle(-12.6, 7.4, 1.4, 12)], -1, over=sh['tips'])                                    # exhaust bore
    c.arch_roof, c.arch_skin = ('basket', 'pointed'), True   # round arches; a low cavity under the bonnet, a tall one under the haunch
    c.lip_in = 1.4                 # the flank leans in above the waist and the body is narrower at the front: keep the arch lips joined to it
    c.mount = (-1.0, 36.7)
    c.build('petal')
    c.body = drop_slivers(c.body)
    return c
