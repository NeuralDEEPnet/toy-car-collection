"""Touge: eighties hatch coupe. Shape definition only; fit values come from shared/garage.py.
A flat bonnet with pop-up lamp lids, an upright glasshouse with thin pillars, an angled hatch,
a two-tone lower band with dark bumpers and a full-width tail-lamp panel."""
from garage import *  # noqa: F401,F403

ZB = 5.4
KY = 0.965


def build():
    c = Car('touge', 98, 44, ZB, [(28.5, 10), (-27, 10)])
    st = [
        (49.0, deck_station(21.4, 16.6, 17.4, ZB + 1.6, tuck=2.0, sc=1.6, edge=18.0, crown=0.3)),
        (46.0, deck_station(22.6, 19.6, 20.0, ZB, sc=1.4, edge=19.4, crown=0.4)),
        (38.0, deck_station(22.8, 22.4, 22.9, ZB, sc=1.4, edge=19.5, crown=0.4)),   # flat bonnet held over the front arches
        (28.5, deck_station(23.0, 22.8, 23.2, ZB, sc=1.4, edge=19.6, crown=0.4)),
        (12.0, station(23.0, 23.0, (20.6, 23.6), (12.0, 23.9), (5.0, 24.0), 24.0, ZB, sc=1.4)),
        (0.0, station(22.9, 23.0, (21.0, 24.0), (17.6, 32.6), (15.4, 33.8), 34.2, ZB, sc=1.2)),
        (-20.0, station(23.0, 23.4, (21.0, 24.4), (17.4, 32.8), (15.2, 34.0), 34.4, ZB, sc=1.2)),
        (-29.0, station(23.2, 24.6, (20.8, 25.4), (16.6, 30.0), (13.8, 31.0), 31.3, ZB, sc=1.4)),
        (-37.5, station(23.2, 25.0, (20.6, 25.8), (16.0, 27.2), (10.0, 27.6), 27.7, ZB, sc=1.4)),
        (-46.0, deck_station(23.0, 25.0, 26.6, ZB, sc=1.4, edge=19.8, crown=0.3)),
        (-49.0, deck_station(22.4, 24.2, 25.8, ZB + 1.6, tuck=2.0, sc=1.4, edge=19.4, crown=0.3)),
    ]
    c.base = subd_loft(st, KY, plan=(28.5, 1.5, -27.0, 1.0), waist=(-19.0, 20.5, 0.8), crease={1: 0.6, 3: 0.85, 4: 0.85}, round=0.4)   # eighties box: firmer shoulder
    c.fine = True                   # smooth body: recesses sample the skin densely
    c.lip_in = 4.0                  # arch lips reach in to the tapered nose and tail
    y = lambda v: v * KY
    c.engrave('glass', 'y', [[(10.5, 24.6), (0.8, 31.8), (-8.4, 31.9), (-8.4, 24.8)],
                             [(-10.2, 24.9), (-10.2, 32.0), (-20.0, 32.1), (-27.0, 29.6), (-27.0, 25.4)]])
    c.engrave('glass', 'x', [symq((y(17.0), 24.4), (y(14.8), 33.4))], 1)                  # windscreen
    c.engrave('glass', 'z', box(-36.0, -21.6, -y(13.0), y(13.0), 26.0, 35.0))             # hatch glass
    for s in (1, -1):
        c.engrave('glass', 'z', box(38.5, 45.0, *sorted((s * y(11.5), s * y(18.2))), 15, 30))   # pop-up lamp lids (kept on the deck, off the shoulder roll)
    c.engrave('accent', 'y', [rect(-47.0, 47.0, 6.6, 11.4)])                               # two-tone lower band
    c.engrave('accent', 'x', [rect(-y(20.4), y(20.4), 7.4, 10.8)], 0)                       # dark bumpers, both ends
    c.engrave('accent', 'x', [rect(-y(20.0), y(20.0), 20.4, 23.6)], -1)                     # tail-lamp panel
    c.engrave('accent', 'x', [rect(-y(17.0), y(17.0), 12.6, 14.6)], 1)                      # grille slot
    c.arch_roof = 'basket'          # low bonnet over the wheels
    c.mount = (-10.0, 35.5)
    c.build('mesh')
    c.body = drop_slivers(c.body)
    return c
