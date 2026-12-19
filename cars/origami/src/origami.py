"""Origami: seventies wedge supercar. Shape definition only; fit values come from shared/garage.py.
One line from a knife-edge nose to a low roof, the cab pushed forward, trapezoid side glass, intake ducts cut
into the flanks, twin air boxes behind the cabin and big rear tyres."""
from garage import *  # noqa: F401,F403

ZB = 5.4
KY = 0.983


def build():
    c = Car('origami', 100, 46, ZB, [(30, 9), (-27, 11)])
    st = [
        (50.0, deck_station(21.0, 11.8, 12.6, ZB + 1.8, tuck=1.8, sc=1.2, edge=17.0, crown=0.3)),
        (44.0, deck_station(23.6, 15.0, 15.0, ZB, sc=1.6, edge=18.6, crown=0.4)),
        (39.0, station(23.4, 20.6, (15.0, 19.8), (9.5, 17.8), (4.5, 17.2), 17.0, ZB, sc=4.2)),
        (30.0, station(23.6, 21.4, (15.0, 20.6), (9.5, 19.2), (4.5, 18.9), 18.8, ZB, sc=4.2)),
        (22.0, station(24.0, 22.2, (17.0, 22.4), (10.0, 22.2), (5.0, 22.1), 22.0, ZB, sc=3.0)),
        (16.0, station(24.2, 22.2, (19.4, 22.8), (12.5, 24.4), (6.0, 24.7), 24.8, ZB, sc=2.4)),
        (3.0, station(24.4, 22.0, (20.0, 22.6), (14.0, 29.0), (11.0, 30.4), 30.8, ZB, sc=2.2)),
        (-7.0, station(24.6, 23.0, (20.4, 23.6), (13.6, 29.0), (10.6, 30.3), 30.6, ZB, sc=2.0)),
        (-19.0, station(24.8, 27.2, (15.6, 27.8), (12.2, 26.4), (6.0, 26.2), 26.1, ZB, sc=2.4)),
        (-27.0, station(25.0, 27.6, (15.4, 28.2), (12.0, 26.0), (6.0, 25.8), 25.7, ZB, sc=2.4)),
        (-37.0, station(24.8, 26.4, (15.6, 26.6), (12.0, 25.0), (6.0, 24.8), 24.7, ZB, sc=2.4)),
        (-45.0, deck_station(24.4, 23.8, 23.4, ZB, sc=2.0, edge=19.0, crown=0.3)),
        (-50.0, deck_station(23.6, 21.6, 21.4, ZB + 2.0, tuck=2.2, sc=1.6, edge=19.0, crown=0.2)),
    ]
    c.base = subd_loft(st, KY, plan=(30.0, 3.5, -27.0, 1.0), waist=(-19.0, 22.0, 0.8), crease={1: 0.7, 3: 0.95, 4: 0.95, 5: 0.8, 7: 0.7}, round=0.25)   # taut folded paper: crisp creases   # taut folded-paper language: small radii, crisp folds
    c.fine = True                   # smooth body: recesses sample the skin densely
    c.lip_in = 4.0                  # arch lips reach in to the tapered nose and tail
    y = lambda v: v * KY
    c.engrave('glass', 'y', [[(14.5, 23.6), (3.5, 28.3), (-6.8, 28.4), (-6.8, 23.9)]])
    c.engrave('glass', 'x', [symq((y(15.4), 25.2), (y(11.0), 29.8))], 1)                  # windscreen
    c.engrave('glass', 'x', [symq((y(9.0), 26.8), (y(8.4), 29.8))], -1)                   # steep rear glass
    for s in (1, -1):
        c.engrave('glass', 'z', box(37.0, 44.0, *sorted((s * y(9.5), s * y(17.5))), 12, 20))   # pop-up lamp lids
    c.engrave('glass', 'x', [[(y(10.0), 13.6), (y(21.0), 13.6), (y(21.0), 18.0), (y(12.0), 18.0)],
                             [(-y(10.0), 13.6), (-y(12.0), 18.0), (-y(21.0), 18.0), (-y(21.0), 13.6)]], -1)   # trapezoid tail lamps
    c.engrave('accent', 'y', [[(-3.0, 19.8), (-18.0, 20.6), (-18.0, 15.4)]])               # flank intake ducts
    c.engrave('accent', 'x', [rect(y(19.4), y(21.6), 24.8, 27.2), rect(-y(21.6), -y(19.4), 24.8, 27.2)], 1)   # air-box mouths, outboard of the cabin
    for i in range(7):                                                                    # engine louvres
        c.engrave('accent', 'z', box(-40.0 + i * 2.2, -39.0 + i * 2.2, -y(10.0), y(10.0), 22, 27), d=0.6)
    c.engrave('accent', 'x', [rect(-y(20.0), y(20.0), 12.2, 14.2)], 1)                      # front air slot
    c.engrave('accent', 'x', [rect(-y(9.0), y(9.0), 13.6, 18.0)], -1)                       # rear grille
    c.arch_roof = 'basket'          # low bonnet over the wheels
    c.mount = (-2.0, 31.7)
    c.build('dish')
    c.body = drop_slivers(c.body)
    return c
