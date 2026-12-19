"""Wangan GT: nineties grand tourer. Shape definition only; fit values come from shared/garage.py.
A long low nose with one oval intake, swept lamps on the front corners, a bubble cabin set well back,
four round tail lamps and a hoop wing on the deck. The space under the wing is a solid, dark-painted block,
so it reads as open but prints with no bridge."""
from garage import *  # noqa: F401,F403

ZB = 5.4
KY = 0.957


def build():
    c = Car('wangan', 100, 44, ZB, [(30, 10), (-28, 10)])
    st = [
        (50.0, deck_station(19.0, 13.6, 14.6, ZB + 2.2, tuck=2.0, sc=1.8, edge=14.0, crown=0.6)),
        (45.0, deck_station(21.6, 17.6, 17.8, ZB, tuck=2.4, sc=2.6, edge=16.5, crown=0.8)),
        (39.0, station(23.0, 23.0, (15.0, 22.2), (9.5, 20.6), (4.5, 20.2), 20.0, ZB, sc=4.0)),
        (30.0, station(23.2, 23.4, (15.0, 22.8), (9.5, 21.6), (4.5, 21.3), 21.2, ZB, sc=4.0)),
        (14.0, station(23.0, 22.8, (17.4, 23.4), (10.0, 23.4), (5.0, 23.4), 23.4, ZB, sc=3.0)),
        (1.0, station(22.9, 23.4, (19.6, 24.2), (15.6, 32.0), (12.6, 33.6), 34.2, ZB, sc=2.4)),
        (-9.0, station(23.0, 23.8, (19.8, 24.6), (15.6, 32.8), (12.4, 34.4), 35.0, ZB, sc=2.4)),
        (-19.0, station(23.4, 24.8, (19.8, 25.6), (14.8, 30.8), (11.8, 32.0), 32.4, ZB, sc=2.6)),
        (-28.0, station(23.6, 25.8, (18.8, 26.8), (12.4, 27.4), (6.0, 27.5), 27.5, ZB, sc=3.0)),
        (-40.0, deck_station(23.4, 25.2, 26.6, ZB, sc=2.8, edge=18.4, crown=0.3)),
        (-47.0, deck_station(23.0, 24.6, 26.2, ZB, sc=2.6, edge=18.2, crown=0.2)),
        (-50.0, deck_station(22.0, 22.8, 24.0, ZB + 2.6, tuck=2.2, sc=2.2, edge=17.6, crown=0.2)),
    ]
    c.base = subd_loft(st, KY, plan=(30.0, 3.0, -28.0, 2.0), waist=(-20.0, 22.0, 1.0), crease=SUBD_CREASE, round=0.6)   # Blender subd body: one long, smooth gesture
    c.fine = True                   # smooth body: recesses sample the skin densely
    c.lip_in = 4.0                  # arch lips reach in to the tapered nose and tail
    y = lambda v: v * KY
    # hoop wing: chamfered uprights, a 3 mm wing and a solid block under it (painted dark from behind)
    for s in (1, -1):
        c.adds.append(cbox(-46.4, -41.6, *sorted((s * y(17.0), s * y(20.4))), 24.0, 31.0, 0.8))
    c.adds.append(cbox(-47.6, -40.4, -y(21.6), y(21.6), 30.0, 33.0, 0.9))
    c.adds.append(box(-46.0, -42.0, -y(17.4), y(17.4), 24.4, 30.4))
    c.engrave('glass', 'y', [[(11.6, 24.6), (1.6, 31.0), (-9.0, 32.0), (-17.5, 29.8), (-24.0, 27.0), (-24.0, 25.9)]])
    c.engrave('glass', 'x', [symq((y(15.2), 24.4), (y(12.4), 33.2))], 1)                  # windscreen
    c.engrave('glass', 'z', box(-26.5, -15.5, -y(10.6), y(10.6), 27.0, 34.0))             # rear glass
    c.engrave('glass', 'x', [[(7.0 * KY * math.cos(a), 11.2 + 1.8 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)]], 1)   # oval intake
    c.engrave('glass', 'x', [rect(-y(16.8), y(16.8), 25.8, 29.8)], -1)                     # shadow under the wing
    for s in (1, -1):
        c.engrave('glass', 'z', ext_z([(40.0, s * y(12.0)), (47.0, s * y(14.0)), (47.0, s * y(19.6)), (40.0, s * y(20.6))], 12, 30))   # swept lamps
    c.engrave('accent', 'x', [[(s * y(cy) + 2.4 * math.cos(a), 18.6 + 2.4 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)]
                              for s in (1, -1) for cy in (9.0, 15.6)], -1)                  # four round tail lamps
    c.engrave('accent', 'y', [rect(-16.0, 16.0, 9.6, 11.4)])                                # side character line
    c.arch_roof = 'basket'          # low bonnet over the wheels
    c.mount = (-9.0, 35.0)
    c.build('turbo')
    c.body = drop_slivers(c.body)
    return c
