"""Big Block: a fifties show pickup on giant wheels, with a blown V8 through the hood. Sculpted in print size with shared/monster.py; fit values come from shared/garage.py."""
from monster import *  # noqa: F401,F403


def build():
    t = Truck('bigblock', 98, 'spoke')
    t.round_arches = True
    t.body(frame())
    t.add(frame() ^ box(-60, 60, -30, 30, ZB, 15.4), 'top')
    # hood and nose
    t.body(loft([(11.0, keel(17.5, 34, 42, 46.0, 9.0)), (30.0, keel(15.0, 33, 41, 45.0, 8.0)), (40.8, [(12.0, 15.4), (14.5, 18.4), (14.5, 38.0), (12.0, 42.0), (7.0, 43.8)]),
                 (44.0, [(11.5, 22.0), (13.5, 25.0), (13.5, 36.0), (11.0, 39.5), (6.0, 41.0)])]))
    # cab, waist and bed walls
    t.body(loft([(-13.0, keel(20.0, 34, 40, 43.0, 14.0)), (12.0, keel(20.0, 34, 40, 43.0, 14.0))]))
    t.body(loft([(-12.5, [(18.0, 40.0), (17.4, 44.0), (15.4, 56.0), (12.0, 59.5), (8.0, 60.4)]), (-9.0, [(18.4, 40.0), (17.8, 44.0), (15.8, 56.0), (12.4, 60.0), (8.0, 61.0)]),
                 (2.0, [(18.4, 40.0), (17.8, 44.0), (15.6, 56.0), (12.4, 59.8), (8.0, 60.6)]), (5.0, [(18.2, 40.0), (17.6, 44.0), (14.6, 56.5), (12.0, 58.4), (8.0, 59.0)]),
                 (11.5, [(17.8, 40.0), (17.0, 43.5), (12.0, 44.5)])]))
    bed = loft([(-40.8, keel(16.0, 32, 43, 44.0, 14.6, 1.0)), (-12.0, keel(17.5, 34, 43, 44.0, 16.0, 1.0))])
    t.body(bed - hull(*[(x, y, z) for x, y, z in ((-35.0, 12.6, 37.0), (-15.5, 13.6, 37.0), (-35.6, 13.4, 50.0), (-14.9, 14.4, 50.0))], *[(x, -y, z) for x, y, z in ((-35.0, 12.6, 37.0), (-15.5, 13.6, 37.0), (-35.6, 13.4, 50.0), (-14.9, 14.4, 50.0))]))
    # pontoon fenders over the tyres
    def fender(x0, x1, x2, x3, top):
        half = [(x0, [(14.0, 27.0), (17.0, 31.5), (16.0, 35.0)]), (x1, [(13.0, 17.0), (24.0, 29.5), (24.0, 35.0), (19.0, top), (13.0, top)]),
                (x2, [(13.0, 17.0), (24.5, 30.0), (24.5, 35.5), (19.0, top + 0.6), (13.0, top + 0.6)]), (x3, [(13.0, 24.0), (20.0, 31.7), (19.5, 34.5), (13.0, 38.0)])]
        ring = lambda x, yz: [(x, y, z) for y, z in yz] + [(x, 10.0, z) for z in (min(q for _, q in yz), max(q for _, q in yz))]
        return sym(M.batch_boolean([M.hull_points(ring(*a) + ring(*b)) for a, b in zip(half[:-1], half[1:])], m3.OpType.Add))
    t.body(fender(8.0, 19.0, 34.0, 43.5, 40.0))
    t.body(fender(-43.0, -34.0, -20.0, -9.0, 40.0))
    # glass
    t.window('x', [[(1.0, 46.0), (14.2, 46.0), (11.6, 55.4), (1.0, 55.4)], [(-14.2, 46.0), (-1.0, 46.0), (-1.0, 55.4), (-11.6, 55.4)]], 1)
    t.window('y', [[(-9.5, 46.0), (5.4, 46.0), (3.2, 55.0), (-8.2, 55.0)]])
    t.window('x', [[(-10.0, 48.0), (10.0, 48.0), (8.6, 55.0), (-8.6, 55.0)]], -1)
    # sun visor and roof lamps
    t.add(hull(*[(x, y, z) for y in (-13.4, 13.4) for x, z in ((3.0, 55.8), (8.4, 58.6), (8.2, 59.8), (2.0, 60.4))], *[(1.0, y, 60.8) for y in (-8.0, 8.0)]), 'trim')
    # engine: blower with ribs, belt drive, scoop, and four headers a side
    t.add(hull(*[(x, y, z) for x in (17.0, 34.0) for y in (-7.4, 7.4) for z in (40.0, 46.4)], *[(x, y, 47.6) for x in (18.0, 33.0) for y in (-6.4, 6.4)]), 'top')
    blower = hull(*[(x, y, z) for x in (18.5, 32.5) for y in (-5.8, 5.8) for z in (46.0, 52.0)], *[(x, y, 53.4) for x in (19.5, 31.5) for y in (-4.2, 4.2)])
    for x in np.arange(20.4, 32.0, 2.9):
        blower += hull(*[(x + a, y, z) for a in (-1.0, 1.0) for y in (-5.8, 5.8) for z in (46.6, 52.0)], *[(x + a, y, z) for a in (-0.6, 0.6) for y in (-6.7, 6.7) for z in (47.8, 51.2)])
    blower += M.batch_hull([cprism([(3.6 * math.cos(a), 49.4 + 3.6 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 12, endpoint=False)], 'x', 31.5, 34.6, 0.6)])
    t.add(blower, 'trim')
    t.add(hull(*[(x, y, z) for y in (-5.2, 5.2) for x, z in ((20.0, 53.0), (29.5, 53.0), (33.6, 58.0), (33.4, 62.0), (21.0, 58.0))], *[(x, y, z) for y in (-4.0, 4.0) for x, z in ((33.0, 63.2), (20.6, 59.2))]), 'accent')
    t.add(hull(*[(x, y, z) for y in (-3.9, 3.9) for x, z in ((31.0, 57.0), (34.1, 58.8), (34.0, 61.2), (31.0, 61.2))]), 'glass')
    pipes = None
    for x in (18.6, 22.8, 27.0, 31.2):
        p = sym(sweep([((x, 8.0, 41.5), 1.9), ((x - 0.6, 12.0, 46.0), 1.8), ((x - 2.6, 16.2, 53.0), 1.9)]))
        pipes = p if pipes is None else pipes + p
    t.add(pipes, 'trim')
    # chrome grille, headlamps in the fenders, bumpers
    t.add(hull(*[(x, y, z) for x, a, z0, z1 in ((43.0, 12.0, 22.6, 38.8), (45.2, 10.8, 26.0, 37.4)) for y, z in ((-a, z0), (a, z0), (-a, z1), (a, z1))]), 'glass')
    bars = None
    for y in np.arange(-9.0, 9.1, 3.6):
        b = hull(*[(x, y + a, z) for a in (-1.0, 1.0) for x, z in ((43.0, 22.0), (46.4, 26.4), (46.4, 36.4), (43.0, 38.6))])
        bars = b if bars is None else bars + b
    t.add(bars, 'trim')
    lamp = lambda x, r, n=12: [(x, 19.4 + r * math.cos(a), 34.0 + r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    t.add(sym(M.hull_points(lamp(43.0, 4.1) + [(36.0, y, z) for _, y, z in lamp(0, 3.4)] + [(36.0, 19.4, 25.6)])), 'trim')
    t.add(sym(M.hull_points(lamp(42.0, 3.0) + lamp(43.6, 3.0) + lamp(44.4, 2.0))), 'lamp')
    front = hull(*[(x, y, z) for y in (-10.0, 10.0) for x, z in ((36.0, 11.0), (39.8, 11.0), (49.6, 23.0), (49.6, 26.4), (47.4, 27.4), (38.0, 24.0))])
    front += sym(hull(*[(x, 9.0, z) for x, z in ((38.0, 16.0), (43.2, 16.0), (49.6, 23.0), (49.6, 26.4), (47.4, 27.4), (40.0, 24.0))], *[(x, 20.5, z) for x, z in ((40.0, 28.4), (44.6, 28.4), (44.6, 30.0), (43.0, 30.8), (40.0, 30.8))]))
    t.add(front, 'trim')
    t.add(sym(ball((48.2, 6.0, 26.8), (2.0, 2.0, 3.0))), 'trim')
    t.add(hull(*[(x, y, z) for y in (-13.0, 13.0) for x, z in ((-39.5, 15.4), (-41.0, 15.4), (-47.4, 23.0), (-47.4, 26.4), (-45.8, 27.4), (-39.5, 27.4))]), 'trim')
    t.add(sym(hull(*[(-37.0, y, z) for y in (15.0, 20.0) for z in (30.5, 38.0)], *[(-43.6, y, z) for y in (15.6, 18.6) for z in (33.4, 36.8)])), 'accent')
    # flames licking back from the front fender over the door
    skin = t.base
    for pts in ([(15.0, 28.6), (15.0, 31.6), (6.0, 31.8), (-4.0, 29.8), (5.0, 28.6)], [(15.0, 32.4), (15.0, 35.4), (4.0, 35.8), (-8.5, 33.6), (3.0, 32.2)], [(15.0, 36.2), (15.0, 38.8), (7.0, 39.2), (-1.0, 37.8), (7.0, 36.2)]):
        ys = [(x, surface(skin, 'y', 1, x, z), z) for x, z in pts]
        cx, cz = np.mean([p[0] for p in pts]), np.mean([p[1] for p in pts])
        t.add(sym(hull(*[(x, y - 1.0, z) for x, y, z in ys], *[(x + (cx - x) * 0.06, y + 0.9, z + (cz - z) * 0.35 + 0.3) for x, y, z in ys])), 'accent')
    # roll bar with roof lamps and braces down to the tailgate
    hoop = hull(*[(x, y, z) for x in (-18.4, -15.0) for y in (-14.6, 14.6) for z in (38.0, 58.5)], *[(x, y, 61.5) for x in (-18.0, -15.4) for y in (-12.0, 12.0)])
    hoop -= hull(*[(x, y, 36.0) for x in (-30, 0) for y in (-10.6, 10.6)], *[(x, y, 46.5) for x in (-30, 0) for y in (-10.6, 10.6)], *[(x, y, 57.6) for x in (-30, 0) for y in (-0.6, 0.6)])
    t.add(hoop + sym(rod((-34.0, 13.4, 41.0), (-17.0, 13.0, 59.6), 1.8)), 'trim')
    for y in (-9.0, 0.0, 9.0):
        t.add(M.hull_points([(x, y + r * math.cos(a), 63.2 + r * math.sin(a)) for x, r in ((-18.2, 2.4), (-15.4, 2.8), (-14.4, 2.0)) for a in np.linspace(0, 2 * math.pi, 10, endpoint=False)] + [(x, y + b, 60.4) for x in (-18.0, -15.4) for b in (-1.6, 1.6)]), 'lamp')
    # side steps and shocks
    t.add(sym(hull(*[(x, y, 15.4) for x in (-6.8, 6.8) for y in (11.0, 12.8)], *[(x, 21.8, z) for x in (-6.0, 6.0) for z in (25.4, 27.0)], *[(x, 18.0, 28.0) for x in (-6.0, 6.0)])), 'trim')
    t.add(shocks(29.5), 'trim')
    return t.build()
