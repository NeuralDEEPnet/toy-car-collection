"""Origami: neo-retro wedge coupe in flat planes. Shape definition only; fit values come from shared/garage.py.
Three views make the body: a wedge side with a long falling bonnet, a plan cut back at the corners, and a
cross-section whose upper side leans in so a crisp shoulder crease runs nose to tail. A light bar crosses the
flat nose over a splitter lip, the glasshouse is a separate chamfered block, and a second bar closes the tail."""
from garage import *  # noqa: F401,F403

ZB = 5.4
HW = 23.0


def build():
    c = Car('origami', 100, 46, ZB, [(30, 9), (-27, 11)])
    # the bonnet line over the front axle is as low as the snap-in bearing under it allows at printed size
    side = [(48.6, ZB), (48.6, 15.8), (40.0, 20.6), (30.0, 21.8), (16.0, 21.8), (-38.0, 22.8), (-50.0, 22.2), (-50.0, ZB)]
    plan = [(48.6, 18.6), (45.0, HW), (-46.5, HW), (-50.0, 19.6), (-50.0, -19.6), (-46.5, -HW), (45.0, -HW), (48.6, -18.6)]
    section = sym_section([(21.4, ZB), (HW, ZB + 1.6), (HW, 15.6), (20.8, 23.4)])
    lower = body3(side, plan, section, 1.4)
    house = (cprism([(19.0, 20.0), (19.0, 21.0), (3.0, 27.2), (-13.0, 27.4), (-40.0, 22.4), (-40.0, 20.0)], 'y', -30, 30, 1.2)
             ^ cprism(sym_section([(19.4, 20.0), (13.6, 27.6)]), 'x', -60, 60, 1.0))
    lip = cprism([(42.0, ZB), (50.0, ZB), (50.0, 7.4), (42.0, 8.6)], 'y', -20.4, 20.4, 0.6)   # splitter under the nose
    c.base = lower + house
    c.adds.append(lip)
    c.fine = True
    c.engrave('glass', 'y', [[(16.4, 22.2), (3.4, 26.0), (-9.6, 26.1), (-9.6, 22.4)], [(-11.4, 22.4), (-11.4, 26.0), (-31.0, 22.6)]])
    c.engrave('glass', 'z', box(4.0, 18.0, -12.6, 12.6, 21.8, 28.0))                     # windscreen
    c.engrave('glass', 'z', box(-36.0, -15.0, -11.6, 11.6, 23.0, 28.0))                   # fastback glass
    c.engrave('accent', 'x', [rect(-17.6, 17.6, 11.6, 14.0)], 1)                          # front light bar
    c.engrave('accent', 'x', [rect(-18.0, 18.0, 18.0, 19.6)], -1)                         # tail light bar
    c.engrave('glass', 'x', [rect(-14.0, 14.0, 9.2, 10.8)], -1)                           # rear diffuser slot
    for i in range(5):                                                                  # bonnet vents
        c.engrave('glass', 'z', box(33.0 + i * 2.2, 34.0 + i * 2.2, -6.0, 6.0, 17, 23), d=0.6)
    c.arch_roof = 'basket'
    c.mount = (-3.0, 27.4)
    c.build('dish')
    c.body = drop_slivers(c.body)
    return c
