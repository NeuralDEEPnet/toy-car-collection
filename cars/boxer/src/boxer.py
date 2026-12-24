"""Boxer 73: rear-engined coupe in flat planes and one circle. Shape definition only; fit values come from
shared/garage.py. Three views make the lower body (a sloping bonnet, corners cut back in plan, a cross-section
with a crisp shoulder crease), one circle makes the whole roof from screen to tail, two round lamp pods stand
on the front wings, and a light bar spans the engine lid."""
from garage import *  # noqa: F401,F403

ZB = 5.4
HW = 22.0
RX, RZ, RR = -9.0, 12.0, 24.0     # the roof circle: centre and radius in side view


def build():
    c = Car('boxer', 100, 44, ZB, [(30, 10), (-25, 11)])
    side = [(49.0, ZB), (49.0, 16.6), (44.0, 21.6), (30.0, 22.6), (-40.0, 23.4), (-50.0, 23.0), (-50.0, ZB)]
    plan = [(49.0, 17.6), (44.6, HW), (-46.0, HW), (-50.0, 18.6), (-50.0, -18.6), (-46.0, -HW), (44.6, -HW), (49.0, -17.6)]
    section = sym_section([(20.4, ZB), (HW, ZB + 1.6), (HW, 15.6), (20.0, 23.8)])
    lower = body3(side, plan, section, 1.4)
    roof = (ccyl('y', RR, -30, 30, RX, RZ, 0.01, 120) ^ cprism(sym_section([(18.6, 18.0), (13.2, 36.4)]), 'x', -60, 60, 1.2)
            ^ box(-60, 60, -30, 30, 20.0, 60))
    c.base = lower + roof
    for s in (1, -1):                                            # raised front wings that grow into the round lamps
        pod = ccyl('x', 3.8, 38.0, 48.4, s * 14.4, 22.6, 1.0, 64)
        tail = ccyl('x', 3.2, 14.0, 16.0, s * 15.2, 21.0, 0.6, 64)
        c.adds.append(M.batch_hull([pod, tail, pod.translate([-1.6, 0, -6.0])]))
    c.adds.append(cprism([(-44.5, 22.6), (-50.6, 22.6), (-50.6, 25.4), (-45.5, 25.8)], 'y', -17.6, 17.6, 0.6))   # ducktail
    # charcoal bumpers and sills (the 'top' colour)
    dark = [cprism([(44.4, ZB), (50.2, ZB), (50.2, 11.0), (46.4, 12.0)], 'y', -18.6, 18.6, 0.6),
            cprism([(-44.0, ZB), (-51.0, ZB), (-51.0, 12.0), (-46.0, 13.0)], 'y', -18.6, 18.6, 0.6)]
    for s in (1, -1):
        dark.append(cprism([(s * 18.4, ZB), (s * 22.6, ZB), (s * 22.6, 8.4), (s * 20.8, 9.8)], 'x', -9.4, 15.4, 0.6))
    c.top = dark[0]
    for d in dark[1:]:
        c.top += d
    c.fine = True
    for x0, x1 in ((-25.6, -10.4), (-8.4, 7.6)):                   # two side windows under the roof circle
        c.engrave('glass', 'y', [arc_window(RX, RZ, RR - 3.4, 24.0, x0, x1)])
    c.engrave('glass', 'z', box(4.0, 13.4, -10.6, 10.6, 24.0, 36.0))                    # windscreen
    c.engrave('glass', 'z', box(-31.0, -24.0, -9.0, 9.0, 23.0, 36.0))                   # rear glass on the circle
    c.engrave('glass', 'x', [circle(14.4, 22.6, 2.7, 32), circle(-14.4, 22.6, 2.7, 32)], 1)   # the lamp lenses
    c.engrave('accent', 'x', [rect(-17.0, 17.0, 17.4, 19.8)], -1)                       # tail light bar
    c.engrave('glass', 'x', [rect(-12.0, 12.0, 12.8, 14.4)], 1)                         # front air slot
    for i in range(4):                                                                 # engine-lid slats: slot and rib each print 1 mm wide
        c.engrave('glass', 'z', box(-44.0 + i * 2.8, -42.6 + i * 2.8, -7.0, 7.0, 20, 30), d=0.6)
    c.arch_roof = 'basket'
    c.lip_in = 1.2                 # the flank leans in under the crease: keep the rear arch lips joined to it
    c.mount = (RX, RZ + RR)
    c.build('petal')
    c.body = drop_slivers(c.body)
    return c
