"""Touge: a neo-retro boxy hatch in flat planes. Shape definition only; fit values come from shared/garage.py.
Three views make the lower body (a flat bonnet, a near-upright nose and tail, a shoulder crease that runs the
full length), a boxy glasshouse sits on top, and dark chunky parts frame it: squared flares, bumpers, sills and
a roof spoiler. A cyan light bar crosses the tail and two square lamps sit either side of the grille."""
from garage import *  # noqa: F401,F403

ZB = 5.4
HW = 22.0
ROOF = 40.4


def build():
    c = Car('touge', 98, 44, ZB, [(29.0, 10), (-28.0, 10)])
    side = [(48.6, ZB), (48.6, 24.6), (46.0, 27.2), (16.0, 28.4), (-46.0, 28.4), (-49.0, 27.0), (-49.0, ZB)]
    plan = [(49.0, 18.6), (46.6, HW), (-47.0, HW), (-49.0, 19.6), (-49.0, -19.6), (-47.0, -HW), (46.6, -HW), (49.0, -18.6)]
    section = sym_section([(20.6, ZB), (HW, ZB + 1.6), (HW, 21.0), (20.4, 29.0)])
    lower = body3(side, plan, section, 1.4)
    house = (cprism([(17.0, 27.0), (17.0, 28.4), (7.0, ROOF), (-38.0, ROOF), (-44.6, 29.4), (-44.6, 27.0)], 'y', -30, 30, 1.2)
             ^ cprism(sym_section([(20.2, 27.0), (16.6, ROOF + 0.2)]), 'x', -60, 60, 1.0))
    c.base = lower + house
    # dark chunky parts (the 'top' colour): bumpers, sills between the arches, a roof spoiler, and the flares
    dark = [cprism([(44.0, ZB), (50.4, ZB), (50.4, 11.4), (46.0, 12.8)], 'y', -20.6, 20.6, 0.8),
            cprism([(-44.0, ZB), (-50.8, ZB), (-50.8, 11.4), (-46.0, 12.8)], 'y', -20.6, 20.6, 0.8)]
    for s in (1, -1):
        sill = [(s * 19.0, ZB), (s * 22.9, ZB), (s * 22.9, 8.8), (s * 21.0, 10.6)]
        dark.append(cprism(sill, 'x', -13.6, 14.4, 0.6))
    dark.append(cprism([(-30.0, 39.6), (-30.0, 41.8), (-45.0, 41.4), (-45.0, 40.6), (-40.4, 36.0)], 'y', -17.6, 17.6, 0.6))
    for s in (1, -1):                                                # roof rails, flat on the roof so nothing bridges
        dark.append(cprism([(s * 14.0, ROOF - 0.4), (s * 16.0, ROOF - 0.4), (s * 16.0, ROOF + 1.2), (s * 14.4, ROOF + 1.4)], 'x', -28.0, 4.0, 0.4))
    c.top = dark[0]
    for d in dark[1:]:
        c.top += d
    c.fine = True
    c.engrave('glass', 'y', [[(13.6, 30.0), (6.6, 38.4), (-8.0, 38.4), (-8.0, 30.0)],
                             [(-10.0, 30.0), (-10.0, 38.4), (-35.4, 38.4), (-40.0, 31.0), (-40.0, 30.0)]])
    c.engrave('glass', 'z', box(8.4, 15.6, -14.4, 14.4, 29.0, 39.6))                     # windscreen
    c.engrave('glass', 'x', [rect(-13.6, 13.6, 31.0, 37.6)], -1)                          # hatch glass
    c.engrave('accent', 'y', [rect(-41.0, -14.0, 24.4, 26.4)])                            # cyan bar on the rear doors
    c.engrave('accent', 'x', [rect(-19.0, 19.0, 22.0, 24.6)], -1)                         # tail light bar
    c.engrave('accent', 'x', [rect(12.4, 18.2, 19.0, 23.6), rect(-18.2, -12.4, 19.0, 23.6)], 1)   # square lamps
    c.engrave('glass', 'x', [rect(-10.0, 10.0, 19.0, 23.6)], 1)                           # grille
    for i in range(4):                                                                  # bonnet louvres
        c.engrave('glass', 'z', box(34.0 + i * 2.4, 35.2 + i * 2.4, -7.0, 7.0, 24, 30), d=0.6)
    c.arch = 'suv'
    c.mount = (-14.0, ROOF)
    c.build('mesh')
    c.adds.pop()                       # the arch lips the build added: show them in the dark 'top' colour too
    c.body = drop_slivers(c.body)
    return c
