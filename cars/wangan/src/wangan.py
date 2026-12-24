"""Wangan GT: a neo-retro grand tourer in flat planes. Shape definition only; fit values come from shared/garage.py.
Three views make the lower body (a long low bonnet over smaller front wheels, a flat nose, a shoulder crease
nose to tail), a low fastback glasshouse sits on top, and a charcoal lower band wraps it: a front lip, sills,
a rear diffuser and squared flares. Warm light bars cross the nose and the tail."""
from garage import *  # noqa: F401,F403

ZB = 5.4
HW = 22.6
ROOF = 28.8


def build():
    c = Car('wangan', 100, 44, ZB, [(30, 9), (-28, 10)])
    # the bonnet line over the front axle is as low as the snap-in bearing under it allows at printed size
    side = [(50.0, ZB), (50.0, 13.4), (46.0, 16.8), (40.0, 20.9), (19.0, 21.0), (-36.0, 23.4), (-50.0, 22.4), (-50.0, ZB)]
    plan = [(50.0, 18.4), (46.0, HW), (-46.6, HW), (-50.0, 19.4), (-50.0, -19.4), (-46.6, -HW), (46.0, -HW), (50.0, -18.4)]
    section = sym_section([(21.4, ZB), (HW, ZB + 1.6), (HW, 14.6), (20.4, 23.8)])
    lower = body3(side, plan, section, 1.4)
    house = (cprism([(16.0, 20.0), (16.0, 21.0), (2.0, ROOF), (-12.0, ROOF), (-40.0, 22.8), (-40.0, 20.0)], 'y', -30, 30, 1.2)
             ^ cprism(sym_section([(19.6, 20.0), (14.4, ROOF + 0.2)]), 'x', -60, 60, 1.0))
    c.base = lower + house
    # charcoal lower band (the 'top' colour): front lip, sills between the arches, rear diffuser, and the flares
    dark = [cprism([(44.0, ZB), (50.8, ZB), (50.8, 8.8), (46.0, 9.6)], 'y', -20.4, 20.4, 0.6),
            cprism([(-44.0, ZB), (-50.8, ZB), (-50.8, 9.4), (-46.0, 10.2)], 'y', -20.4, 20.4, 0.6)]
    for s in (1, -1):
        dark.append(cprism([(s * 19.6, ZB), (s * 23.4, ZB), (s * 23.4, 8.4), (s * 21.6, 9.8)], 'x', -13.4, 16.4, 0.6))
    c.top = dark[0]
    for d in dark[1:]:
        c.top += d
    c.fine = True
    c.engrave('glass', 'y', [[(13.0, 21.6), (1.6, 27.0), (-9.6, 27.1), (-9.6, 21.8)], [(-11.4, 21.8), (-11.4, 27.1), (-31.0, 22.8)]])
    c.engrave('glass', 'z', box(3.6, 15.0, -13.0, 13.0, 20.6, 29.0))                     # windscreen
    c.engrave('glass', 'z', box(-36.0, -14.0, -11.6, 11.6, 22.0, 29.5))                   # fastback glass
    c.engrave('accent', 'x', [rect(-18.0, 18.0, 10.4, 12.8)], 1)                          # front light bar
    c.engrave('accent', 'x', [rect(-18.4, 18.4, 17.0, 19.4)], -1)                         # tail light bar
    c.engrave('glass', 'x', [rect(-15.0, 15.0, 11.6, 15.2)], -1)                          # dark tail panel
    for i in range(3):                                                                  # three slim bonnet vents
        c.engrave('glass', 'z', box(30.0 + i * 2.6, 31.2 + i * 2.6, -8.0, 8.0, 15, 23), d=0.6)
    c.arch = 'suv'
    c.arch_roof = 'basket'
    c.mount = (-5.0, ROOF)
    c.build('spoke')
    c.adds.pop()                       # the arch lips the build added: show them in the charcoal 'top' colour too
    c.body = drop_slivers(c.body)
    return c
