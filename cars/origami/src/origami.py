"""Origami: wedge supercar folded from flat planes, Bauhaus style: a triangle in side view.
Shape definition only; fit values come from shared/garage.py.
One plane runs from a knife-edge nose to the tail, the plan is cut back at 45 degrees at both ends,
and a faceted canopy sits on it like a folded paper roof, with two air boxes behind it."""
from garage import *  # noqa: F401,F403

ZB = 5.4
HW = 22.6


def top(x):                      # the wedge plane: 11.0 mm at the nose, rising to the tail
    return 11.0 + (50.0 - x) * 13.4 / 94.0


def build():
    c = Car('origami', 100, 46, ZB, [(30, 9), (-27, 11)])
    wedge = cprism([(-50, ZB), (50, ZB), (50, top(50)), (-44, top(-44)), (-50, top(-44) - 0.6)], 'y', -HW, HW, 1.6)
    plan = cprism([(50, 16.0), (43.4, HW), (-46.0, HW), (-50, 18.6), (-50, -18.6), (-46.0, -HW), (43.4, -HW), (50, -16.0)], 'z', ZB - 4, 60, 0.01)
    canopy = (cprism([(24, 12), (24, 15.2), (6, 26.6), (-10, 27.0), (-19, 21.2), (-19, 12)], 'y', -18.0, 18.0, 1.4)
              ^ cprism([(-18.0, 12), (18.0, 12), (12.6, 27.2), (-12.6, 27.2)], 'x', -30, 30, 0.01))
    c.base = (wedge ^ plan) + canopy
    for s in (1, -1):                                            # front wheel boxes: the wedge folds up over the small front tyres
        c.adds.append(cprism([(17.0, 10.0), (43.0, 10.0), (45.4, 15.4), (41.4, 21.4), (19.0, 21.4)], 'y', *sorted((s * 12.6, s * HW)), 1.2))
    c.adds.append(cprism([(17.0, 10.0), (43.0, 10.0), (45.4, 14.6), (41.4, 19.8), (19.0, 19.8)], 'y', -13.0, 13.0, 1.2))   # lower centre deck between them, over the axle
    for s in (1, -1):                                            # air boxes behind the canopy
        c.adds.append(cprism([(-30, 12), (-14, 12), (-14, 22.6), (-17, 25.4), (-30, 25.4)], 'y', *sorted((s * 13.8, s * 20.6)), 1.0))
    c.fine = True
    c.engrave('glass', 'y', [[(19.0, 18.8), (5.6, 25.4), (-7.2, 25.6), (-7.2, 19.6)], [(-9.0, 20.0), (-9.0, 25.4), (-15.4, 21.6)]])
    c.engrave('glass', 'z', box(6.6, 19.0, -11.6, 11.6, 20.6, 26.0))                    # windscreen on the canopy front slope
    c.engrave('glass', 'z', box(-17.4, -11.0, -9.0, 9.0, 22.0, 28.0))                    # rear glass on the canopy slope
    for s in (1, -1):
        c.engrave('glass', 'z', box(36.0, 42.0, *sorted((s * 14.0, s * 21.0)), 17, 24))   # pop-up lamp lids on the wheel boxes
    c.engrave('glass', 'x', [[(10.0, 17.0), (20.0, 17.0), (20.0, 20.6), (12.6, 20.6)],
                             [(-10.0, 17.0), (-12.6, 20.6), (-20.0, 20.6), (-20.0, 17.0)]], -1)   # trapezoid tail lamps
    c.engrave('accent', 'y', [[(-0.5, 16.6), (-12.0, 18.4), (-12.0, 12.6)]])              # triangle intake on each flank
    c.engrave('accent', 'x', [rect(15.4, 20.6, 22.0, 24.4), rect(-20.6, -15.4, 22.0, 24.4)], 1)   # air-box mouths
    for i in range(6):                                                                  # engine louvres
        c.engrave('accent', 'z', box(-43.0 + i * 2.2, -42.0 + i * 2.2, -9.0, 9.0, 18, 30), d=0.6)
    c.engrave('accent', 'x', [rect(-17.0, 17.0, 7.8, 9.6)], 1)                            # front air slot
    c.arch_roof = 'basket'
    c.mount = (-2.0, 27.0)
    c.build('dish')
    c.body = drop_slivers(c.body)
    return c
