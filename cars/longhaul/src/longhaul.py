"""Long Haul: a long-nose big rig on three wheelsets. Details on the 3DJ body shell; fit values come from shared/garage.py."""
from garage import *  # noqa: F401,F403


def build():
    c = Car('longhaul', 168, 46, 5.4, [(61, 10), (-36, 10), (-63, 10)])
    c.long = True
    s = shell('longhaul')
    c.base = s['base'] + s['cab']
    c.top = s['freight']
    c.engrave('glass', 'y', [[(43.6, 36.0), (39.4, 47.6), (30.0, 49.0), (30.0, 36.0)], [(26.0, 40.0), (26.0, 49.0), (19.0, 49.0), (19.0, 40.0)]])
    c.engrave('glass', 'z', lean_z([(49.0, 17.0, 32.0), (43.4, 15.0, 46.6), (43.4, -15.0, 46.6), (49.0, -17.0, 32.0)], 20), 20)
    c.engrave('glass', 'x', [rect(-9.0, 9.0, 14.0, 25.0)], 1, d=1.2)                                       # tall grille
    c.raised('accent', 'x', [circle(sy * 15.0, 20.0, 2.6, 12) for sy in (1, -1)], 1, h=1.4)
    c.raised('lamp', 'x', [rect(13.0, 19.0, 14.0, 19.0), rect(-19.0, -13.0, 14.0, 19.0)], -1, h=1.2)
    c.raised('paint', 'y', [rect(x, x + 4.0, 30.0, 49.0) for x in (-76.0, -64.0, -52.0, -40.0, -28.0, -16.0, -4.0)], h=1.0)   # freight ribs
    c.raised('accent', 'x', [rect(sy * 8 - 1.2, sy * 8 + 1.2, 30.0, 50.0) for sy in (1, -1)], -1, h=1.0)     # door bars
    for part, colour in (('stacks', 'trim'), ('tanks', 'trim'), ('bumper', 'trim'), ('mirrors', 'top')):
        c.detail(s[part], colour)
    c.mount = (-36.0, 55.0)
    c.build('dish')
    c.body = drop_slivers(c.body)
    return c
