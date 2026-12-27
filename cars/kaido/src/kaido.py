"""Kaido: an extreme street-tuner coupe. Details on the 3DJ body shell; fit values come from shared/garage.py."""
from garage import *  # noqa: F401,F403


def build():
    c = Car('kaido', 108, 48, 5.4, [(29, 9), (-28, 9)])
    s = shell('kaido')
    c.base, c.top = s['base'] + s['cabin'], None
    c.adds.append(s['flares'])
    c.engrave('glass', 'y', [[(12.0, 26.6), (2.0, 33.4), (-6.0, 33.4), (-6.0, 26.6)], [(-9.0, 26.6), (-9.0, 33.4), (-15.0, 33.4), (-24.0, 27.6), (-24.0, 26.6)]])
    c.engrave('glass', 'z', lean_z([(16.0, 14.4, 25.2), (5.0, 12.0, 34.3), (5.0, -12.0, 34.3), (16.0, -14.4, 25.2)], 50), 40)
    c.raised('accent', 'x', [rect(8.0, 16.0, 13.4, 16.4), rect(-16.0, -8.0, 13.4, 16.4)], 1, h=1.2)      # slit head lamps
    c.engrave('glass', 'x', [rect(-12.0, 12.0, 8.6, 11.8)], 1, d=1.2)                                     # wide intake
    c.raised('lamp', 'x', [circle(sy * 17.0, 19.0, 2.4, 12) for sy in (1, -1)], -1, h=1.2)               # round tail lamps
    for part, colour in (('splitter', 'top'), ('skirts', 'top'), ('stacks', 'trim'), ('wing', 'top'), ('mirrors', 'top')):
        c.detail(s[part], colour)
    c.raised('accent', 'y', [[(-12.0, 15.4), (8.0, 15.4), (13.0, 19.0), (-7.0, 19.0)]], h=0.8)             # side flash
    c.arch_roof, c.arch_skin = 'basket', True
    c.mount = (-2.0, 36.0)
    c.build('mesh')
    c.body = drop_slivers(c.body)
    return c
