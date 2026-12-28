"""Ironhorn: an armoured rhino monster truck on giant wheels. Sculpted in print size with shared/monster.py; fit values come from shared/garage.py."""
from monster import *  # noqa: F401,F403


def build():
    t = Truck('ironhorn', 100, 'dish')
    t.body(frame())
    t.add(frame() ^ box(-60, 60, -30, 30, ZB, 15.4), 'top')
    S = {-40.6: keel(14.0, 24, 35, 40.0, 7.0), -31.0: keel(17.8, 33, 40, 47.5, 10.0), -18.0: keel(22.5, 35, 42, 51.0, 11.0), -7.0: keel(20.0, 34, 41, 50.0, 11.0),
         7.0: keel(20.5, 34, 42, 51.0, 11.0), 17.0: keel(22.5, 35, 44, 53.0, 10.0), 27.0: keel(18.0, 33, 41, 48.0, 8.0)}
    t.body(loft([(-45.0, [(7.0, 22.5), (11.0, 28.0), (10.0, 34.0), (6.0, 37.0)])] + list(S.items())))
    # head: long and low, chin rising from the frame
    t.body(loft([(26.0, [(12.0, 15.4), (16.0, 20.0), (17.0, 38.0), (8.0, 47.0)]), (40.8, [(11.5, 15.4), (13.0, 19.0), (12.4, 34.6), (6.4, 40.0)]),
                 (47.6, [(8.0, 25.0), (10.0, 28.0), (9.5, 34.0), (5.0, 37.5)]), (50.4, [(6.5, 28.6), (8.0, 31.0), (7.0, 34.0), (4.0, 35.8)])]))
    # armour: three bevelled bands wrapped over the body, with bolt heads
    def band_at(x0, x1, grow, colour):
        xs = sorted(S)
        lerp = lambda x: next([tuple(p + (q - p) * (x - a) / (b - a) for p, q in zip(u, v)) for u, v in zip(S[a], S[b])] for a, b in zip(xs[:-1], xs[1:]) if a <= x <= b)
        def fat(x, d):
            p = lerp(x)
            hw = p[1][0] + d
            return [(12.0, 15.4), (hw, 15.4 + (hw - 12.0) * UP), (hw, p[2][1]), (p[3][0] + d, p[3][1] + d * 0.6), (p[4][0] + d * 0.3, p[4][1] + d)]
        mid = [x for x in xs if x0 + 1.5 < x < x1 - 1.5]
        t.add(loft([(x0, fat(x0, 0.1)), (x0 + 1.5, fat(x0 + 1.5, grow))] + [(x, fat(x, grow)) for x in mid] + [(x1 - 1.5, fat(x1 - 1.5, grow)), (x1, fat(x1, 0.1))]), colour)
        return fat
    for x0, x1 in ((13.6, 26.0), (-26.0, -13.6)):
        band_at(x0, x1, 1.7, 'paint')
        skin = t.parts[-1][0]
        for x in (x0 + 3.6, x1 - 3.6):
            t.add(sym(ball((x, surface(skin, 'y', 1, x, 38.5) - 0.2, 38.5), (1.5, 1.4, 1.5))), 'trim')
    band_at(-39.5, -29.0, 1.5, 'top')
    # cab under the hump: slit windows in a dark visor band
    t.add(loft([(-11.5, [(18.4, 41.0), (13.5, 50.6), (11.0, 53.6)]), (11.5, [(18.6, 41.0), (13.5, 52.0), (11.0, 55.0)])]), 'top')
    cab = t.parts[-1][0]
    win = [[(-9.4, 43.6), (-0.4, 43.6), (-0.4, 50.2), (-7.6, 50.2)], [(1.6, 43.6), (9.4, 43.6), (7.8, 50.2), (1.6, 50.2)]]
    for pts in win:
        ys = [(x, surface(cab, 'y', 1, x, z), z) for x, z in pts]
        t.add(sym(hull(*[(x, y - 1.2, z) for x, y, z in ys], *[(x + (0.5 if x < sum(q[0] for q in pts) / 4 else -0.5), y + 0.45, z + (0.5 if z < 47 else -0.5)) for x, y, z in ys])), 'glass')
    # horns, ears, brow, eyes, nostrils, lip
    t.add(sweep([((44.4, 0, 33.5), (5.4, 5.0, 4.0)), ((48.2, 0, 41.5), 4.0), ((50.8, 0, 50.5), 2.9), ((51.2, 0, 60.5), 1.6)], 10), 'accent')
    t.add(sweep([((33.5, 0, 42.0), (4.6, 4.0, 3.4)), ((36.2, 0, 48.0), 2.9), ((37.2, 0, 54.0), 1.6)], 10), 'accent')
    t.add(sym(hull((29.5, 9.0, 43.0), (30.0, 16.8, 40.0), (39.5, 12.6, 36.8), (39.0, 8.0, 40.0), (30.5, 15.8, 43.4), (38.8, 12.0, 39.8), (30.0, 10.0, 45.6))), 'top')
    t.add(sym(hull((32.0, 9.0, 33.4), (38.4, 9.0, 32.4), (32.0, 16.6, 36.0), (38.4, 13.8, 34.6), (38.4, 12.6, 38.0), (32.0, 15.8, 40.6), (32.0, 8.0, 40.0), (38.4, 7.0, 38.0))), 'lamp')
    t.add(sym(hull((24.5, 7.5, 46.0), (17.0, 8.5, 48.0), (18.5, 16.0, 45.0), (24.0, 14.5, 44.0), (23.0, 8.6, 55.5), (19.2, 9.6, 59.0), (17.6, 10.6, 58.6), (18.6, 13.6, 57.0), (22.4, 13.8, 54.0))), 'paint')
    t.add(sym(hull((46.4, 5.0, 29.0), (50.8, 4.0, 30.6), (51.0, 7.2, 31.4), (46.4, 9.0, 31.0), (50.6, 6.8, 33.4), (50.6, 4.2, 33.4), (46.4, 5.0, 34.4))), 'top')
    # bull bar: a skid plate and two hooks under the chin
    t.add(hull(*[(x, y, z) for y in (-11.0, 11.0) for x, z in ((36.0, 11.0), (39.8, 11.0), (47.6, 20.4), (45.8, 23.6), (38.0, 23.6))], *[(x, y, z) for y in (-9.6, 9.6) for x, z in ((41.0, 11.0), (48.8, 20.2), (46.8, 24.6))]), 'trim')
    # stacks behind the cab, a light bar on the roof, studs on the rump, tail lamps, a stub tail
    t.add(sym(rod((-16.5, 13.5, 47.0), (-18.0, 14.8, 65.0), 2.5) + rod((-16.7, 13.7, 50.0), (-17.4, 14.3, 58.0), 3.2)), 'trim')
    t.add(hull(*[(x, y, z) for y in (-10.5, 10.5) for x, z in ((2.0, 54.0), (7.0, 54.0), (6.2, 59.0), (3.2, 59.0))], *[(4.7, y, 56.0) for y in (-11.6, 11.6)]), 'top')
    for y in (-7.5, 0.0, 7.5):
        t.add(hull(*[(5.0, y + a, z) for a in (-2.6, 2.6) for z in (55.0, 58.4)], *[(7.7, y + a, z) for a in (-2.0, 2.0) for z in (56.2, 58.0)]), 'lamp')
    for x, z in ((-36.6, 33.4), (-32.2, 37.6), (-32.0, 30.4)):
        y = surface(t.parts[[c for _, c in t.parts].index('top')][0] + t.base, 'y', 1, x, z)
        t.add(sym(hull(*[(x + a, y - 0.8, z + b) for a in (-2.4, 2.4) for b in (-2.6, 2.4)], (x - 0.6, y + 3.0, z + 1.6), (x + 0.6, y + 3.0, z + 1.6), (x + 0.6, y + 3.0, z + 2.0), (x - 0.6, y + 3.0, z + 2.0))), 'accent')
    t.add(sym(hull(*[(-40.6, y, z) for y in (7.0, 11.6) for z in (27.0, 34.0)], *[(-46.4, y, z) for y in (6.4, 9.2) for z in (31.0, 33.8)])), 'lamp')
    t.add(sweep([((-41.0, 0, 33.0), 3.6), ((-46.0, 0, 40.5), 2.6), ((-47.5, 0, 47.5), 1.8)]), 'paint')
    # rocker armour between the wheels
    t.add(sym(hull(*[(x, 11.0, 15.4) for x in (-6.8, 6.8)], *[(x, 12.6, 15.4) for x in (-6.8, 6.8)], *[(x, 21.4, 25.1) for x in (-6.0, 6.0)], *[(x, 21.4, 27.0) for x in (-6.0, 6.0)], *[(x, 18.0, 29.0) for x in (-6.0, 6.0)])), 'top')
    t.add(shocks(29.5), 'trim')
    return t.build()
