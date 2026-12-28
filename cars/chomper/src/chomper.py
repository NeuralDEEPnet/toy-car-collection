"""Chomper: a dinosaur monster truck on the big wheelset. Details on the 3DJ body shell; fit values come from shared/garage.py."""
from garage import *  # noqa: F401,F403


def build():
    c = Car('chomper', 112, 46, 11.8, [(28.2, 16.7), (-28.6, 16.7)])
    c.big, c.steer = MONSTER, STEER
    s = shell('chomper')
    c.base = s['base'] + s['hump']
    c.engrave('glass', 'y', [[(17.0, 50.0), (11.0, 55.6), (-2.0, 55.6), (-2.0, 50.0)], [(-5.0, 50.0), (-5.0, 55.6), (-16.0, 55.6), (-23.0, 50.0)]])
    c.engrave('glass', 'x', [rect(-15.0, 15.0, 24.0, 36.0)], 1, d=1.4)                                      # open mouth
    tooth = lambda y, z0, z1: [(y - 2.8, z0), (y + 2.8, z0), (y + 1.0, z1), (y - 1.0, z1)]
    c.raised('accent', 'x', [tooth(y, 37.6, 29.6)[::-1] for y in (-10.5, -3.5, 3.5, 10.5)], 1, h=1.6)       # upper teeth
    c.raised('accent', 'x', [tooth(y, 22.6, 29.4) for y in (-7.0, 0.0, 7.0)], 1, h=1.6)                     # lower teeth
    c.raised('lamp', 'x', [rect(10.0, 18.0, 30.0, 36.0), rect(-18.0, -10.0, 30.0, 36.0)], -1, h=1.2)
    for part, colour in (('jaw', 'paint'), ('eyes', 'paint'), ('plates', 'trim')):
        c.detail(s[part], colour)
    c.engrave('glass', 'x', [circle(sy * 10.6, 51.0, 2.4, 12) for sy in (1, -1)], 1, d=1.2, over=s['eyes'])   # pupils
    c.raised('accent', 'y', [[(x, 26.0), (x + 4.0, 26.0), (x + 8.0, 36.0), (x + 4.0, 36.0)] for x in (-11.0, -2.0)], h=1.0)   # claw stripes
    c.mount = (8.0, 58.0)
    c.build('petal')
    c.body = drop_slivers(c.body)
    return c
