"""Boxer 73: seventies rear-engined coupe. Shape definition only; fit values come from shared/garage.py.
Frog-eye lamps stand on the front wings with the bonnet dropped between them, one roof arc runs from the
header down to a ducktail, and the rear arches flare over bigger rear tyres."""
from garage import *  # noqa: F401,F403

ZB = 5.4
KY = 0.957                      # body side meets the shared arch flare at the axles


def build():
    c = Car('boxer', 100, 44, ZB, [(30, 10), (-25, 11)])
    st = [
        (50.0, deck_station(20.4, 15.4, 15.8, ZB + 1.8, tuck=2.0, sc=1.8, edge=16.2, crown=0.4)),
        (48.6, station(22.2, 23.6, (13.0, 20.2), (8.0, 19.7), (4.0, 19.5), 19.4, ZB, tuck=2.4, sc=5.4)),
        (46.0, station(22.6, 24.1, (13.0, 20.9), (8.0, 20.4), (4.0, 20.2), 20.1, ZB, tuck=2.4, sc=5.4)),
        (38.0, station(23.0, 24.3, (13.0, 21.6), (8.0, 21.1), (4.0, 20.9), 20.8, ZB, sc=5.4)),
        (30.0, station(23.2, 24.2, (13.6, 22.6), (8.0, 22.0), (4.0, 21.8), 21.7, ZB, sc=5.0)),
        (17.0, station(22.9, 23.7, (17.0, 23.9), (11.0, 23.6), (5.0, 23.5), 23.4, ZB, sc=3.0)),
        (4.0, station(22.8, 24.0, (20.0, 24.6), (16.0, 33.6), (13.2, 35.4), 36.0, ZB, sc=2.2)),
        (-6.0, station(22.9, 24.2, (20.0, 24.8), (15.8, 34.2), (13.0, 36.4), 37.0, ZB, sc=2.2)),
        (-16.0, station(23.3, 24.8, (20.2, 25.4), (15.0, 32.6), (12.4, 34.4), 35.0, ZB, sc=2.4)),
        (-25.0, station(23.8, 25.6, (20.0, 26.0), (14.0, 29.8), (11.0, 31.2), 31.8, ZB, sc=2.8)),
        (-34.0, station(23.6, 25.0, (19.4, 25.4), (13.0, 27.0), (9.0, 27.6), 27.9, ZB, sc=2.8)),
        (-42.0, deck_station(23.0, 23.0, 24.2, ZB, sc=2.6, edge=18.2, crown=0.6)),
        (-46.0, deck_station(22.6, 23.2, 25.4, ZB, sc=2.0, edge=18.0, crown=0.2)),
        (-48.0, deck_station(22.2, 22.6, 25.2, ZB, sc=1.8, edge=17.8, crown=0.2)),
        (-50.0, deck_station(21.0, 19.4, 20.0, ZB + 2.4, tuck=2.0, sc=1.6, edge=17.0, crown=0.3)),
    ]
    c.base = subd_loft(st, KY, plan=(30.0, 3.0, -25.0, 1.5), waist=(-20.0, 22.0, 1.0), crease=SUBD_CREASE, round=0.7)   # Blender subd body: soft die-cast, rear haunches
    c.fine = True                   # smooth body: recesses sample the skin densely
    c.lip_in = 4.0                  # arch lips reach in to the tapered nose and tail
    y = lambda v: v * KY
    c.engrave('glass', 'y', [[(15.0, 25.2), (5.0, 33.0), (-7.0, 33.8), (-19.5, 30.4), (-22.0, 26.8), (-22.0, 25.9)]])
    c.engrave('glass', 'x', [symq((y(14.2), 24.6), (y(12.0), 34.8))], 1)                  # windscreen
    c.engrave('glass', 'x', [symq((y(10.8), 29.2), (y(9.0), 34.0))], -1)                  # rear glass on the arc
    c.engrave('glass', 'x', [[(y(14.2) + 3.0 * math.cos(a), 18.9 + 3.0 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 16, endpoint=False)],
                             [(-y(14.2) + 3.0 * math.cos(a), 18.9 + 3.0 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 16, endpoint=False)]], 1)  # frog-eye lamps
    for y0 in (2.6, -5.6):                                                                 # twin bonnet stripes
        c.engrave('accent', 'z', box(18.6, 48.0, y(y0), y(y0 + 3.0), 18, 26), d=0.6)
    for i in range(5):                                                                     # engine-lid slats
        c.engrave('accent', 'z', box(-42.6 + i * 1.7, -41.6 + i * 1.7, -y(7.0), y(7.0), 22, 28), d=0.6)
    c.engrave('accent', 'y', [rect(-14.0, 18.0, 8.4, 10.6)])                                # door stripe
    c.engrave('accent', 'x', [rect(-y(18.0), y(18.0), 16.0, 18.2)], -1)                    # tail lamp band
    c.arch_roof = 'basket'          # low bonnet over the wheels
    c.mount = (-6.0, 37.0)
    c.bumper = 5.5
    c.build('petal')
    c.body = drop_slivers(c.body)
    return c
