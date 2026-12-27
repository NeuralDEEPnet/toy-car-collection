"""Apex: a time-attack hatch. Details on the 3DJ body shell; fit values come from shared/garage.py."""
from garage import *  # noqa: F401,F403


def build():
    c = Car('apex', 104, 48, 5.4, [(28, 9), (-26, 9)])
    s = shell('apex')
    c.base = s['base'] + s['cabin']
    c.adds.append(s['flares'])
    c.engrave('glass', 'y', [[(14.0, 27.4), (5.0, 35.2), (-7.0, 35.2), (-7.0, 27.4)], [(-10.0, 27.4), (-10.0, 35.2), (-23.0, 35.2), (-33.0, 29.0), (-33.0, 27.4)]])
    c.engrave('glass', 'z', lean_z([(18.0, 14.8, 25.8), (8.0, 12.2, 35.9), (8.0, -12.2, 35.9), (18.0, -14.8, 25.8)], 45), 40)
    c.engrave('glass', 'x', [rect(-11.0, 11.0, 9.6, 14.0)], 1, d=1.2)                                     # big intake
    c.raised('accent', 'x', [rect(12.6, 18.0, 15.0, 17.6), rect(-18.0, -12.6, 15.0, 17.6)], 1, h=1.2)    # lamps
    c.raised('lamp', 'x', [rect(8.0, 18.0, 17.0, 20.4), rect(-18.0, -8.0, 17.0, 20.4)], -1, h=1.2)
    c.raised('accent', 'z', [rect(27.0, 36.0, -6.0, 6.0)], h=1.6)                                          # bonnet scoop
    for part, colour in (('splitter', 'top'), ('canards', 'top'), ('skirts', 'top'), ('diffuser', 'trim'), ('wing', 'trim'), ('fences', 'top'), ('mirrors', 'top')):
        c.detail(s[part], colour)
    c.raised('top', 'z', [rect(22.0, 34.0, s * 8.4 if s > 0 else -12.6, 12.6 if s > 0 else -8.4) for s in (1, -1)], h=0.6)   # dark vent panels
    c.raised('trim', 'z', [rect(x, x + 1.6, s * 8.8 if s > 0 else -12.2, 12.2 if s > 0 else -8.8) for x in (23.5, 27.3, 31.1) for s in (1, -1)], h=1.2)   # their louvres
    c.raised('trim', 'z', [[(11.4, -9.8), (12.9, -10.2), (16.0, -0.8), (14.6, -0.4)], [(11.4, 1.2), (12.9, 0.8), (16.0, 10.2), (14.6, 10.6)]], 45, h=0.5)   # wipers
    c.raised('trim', 'x', [rect(y - 0.7, y + 0.7, 9.4, 14.2) for y in (-6.6, -2.2, 2.2, 6.6)], 1, h=0.1)     # intercooler bars across the intake
    c.raised('accent', 'x', [circle(sy * 15.0, 11.4, 2.0, 16) for sy in (1, -1)], 1, h=1.0)                  # round fog lamps
    c.arch_roof, c.arch_skin = 'basket', True
    c.mount = (-3.0, 38.0)
    c.build('six')
    c.body = drop_slivers(c.body)
    return c
