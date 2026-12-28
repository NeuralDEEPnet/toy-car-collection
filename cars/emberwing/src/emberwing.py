"""Emberwing: a dragon monster truck on giant wheels. Sculpted in print size with shared/monster.py; fit values come from shared/garage.py.

The mouth is open 48 degrees, so its roof prints without supports, and the fire inside it carries the upper jaw.
"""
from monster import *  # noqa: F401,F403


def build():
    t = Truck('emberwing', 101, 'hex')
    t.body(frame())
    t.add(frame() ^ box(-60, 60, -30, 30, ZB, 15.4), 'top')
    # torso: narrow keel on the frame, broad shoulders over the wheels, a waist between them
    sec = lambda hw, lo, a, b, top, tw: [(12.0, 15.5), (min(hw, 12.0 + (lo - 15.5) / UP), lo), (hw, a), (hw - 1.6, b), (tw, top)]
    t.body(loft([
        (-44.5, [(6.0, 21.5), (12.0, 29.0), (12.5, 34.5), (7.0, 39.0)]),
        (-40.6, [(9.0, 15.4), (19.0, 27.0), (20.0, 37.0), (11.0, 43.0)]),
        (-22.0, sec(23.5, 28.0, 36.0, 40.0, 45.0, 12.0)),
        (-9.0, sec(20.5, 25.0, 34.0, 39.0, 46.0, 12.0)),
        (8.0, sec(20.0, 24.5, 34.0, 39.0, 46.0, 12.0)),
        (20.0, sec(23.0, 28.0, 36.0, 40.0, 44.0, 12.0)),
        (30.0, [(12.0, 15.5), (18.0, 24.0), (18.0, 36.0), (11.0, 43.0)]),
    ]))
    # cab: a low, raked canopy between the shoulders
    t.body(loft([(-14.0, [(14.0, 40.0), (10.0, 46.5)]), (-9.0, [(16.0, 41.0), (11.5, 52.0), (7.0, 53.5)]),
                 (4.0, [(16.0, 41.0), (11.5, 52.0), (7.0, 53.5)]), (15.0, [(14.5, 41.0), (12.0, 43.0)])]))
    t.window('y', [[(2.0, 44.0), (9.0, 44.0), (3.0, 50.2), (2.0, 50.2)], [(-9.5, 44.0), (0.0, 44.0), (0.0, 50.2), (-7.5, 50.2)]])

    # ---- head ----
    jaw = loft([(28.0, [(12.0, 15.4), (15.0, 18.8), (15.0, 25.0)]), (40.8, [(10.6, 15.4), (13.5, 21.0), (13.0, 26.5)]),
                (47.0, [(6.0, 26.5), (9.0, 29.0), (8.0, 30.5)])])
    skull = loft([(16.0, [(13.0, 36.0), (15.0, 41.0), (9.0, 47.0)]), (27.0, [(13.0, 27.0), (17.0, 38.0), (15.0, 45.0), (8.0, 49.0)]),
                  (36.0, [(14.5, 36.0), (14.5, 42.0), (7.0, 48.5)]), (45.0, [(9.5, 46.0), (9.5, 48.5), (5.0, 51.5)]),
                  (48.5, [(7.0, 50.2), (6.5, 52.0), (4.0, 53.0)])])
    t.add(jaw, 'paint')
    t.add(skull, 'paint')
    # fire: a tongue of flame that fills the throat and holds up the roof of the mouth
    fire = loft([(27.0, [(11.0, 24.0), (11.0, 34.0), (5.0, 38.0)]), (36.0, [(9.0, 25.5), (8.5, 36.0), (4.0, 38.5)]),
                 (42.0, [(5.5, 28.0), (5.5, 40.0), (3.0, 44.0)])])
    for y, x, z in ((0.0, 47.0, 45.0), (4.2, 44.5, 39.5), (-4.2, 44.5, 39.5)):
        fire += sweep([((37.0, y, 31.0), 3.6), ((42.5, y, 33.5), 2.8), ((x, y, z), 1.5)])
    t.add(fire, 'lamp')
    # teeth stand on the lower jaw; the four long fangs reach the upper jaw, so nothing hangs
    tooth = lambda x, y, z, h, r=1.7: hull(*[(x + r * sx, y + r * sy, z - 4.0) for sx in (1, -1) for sy in (1, -1)],
                                           *[(x + 0.8 * sx, y + 0.8 * sy, z + h) for sx in (1, -1) for sy in (1, -1)])
    teeth = None
    for x, y, z, h in ((44.0, 6.0, 30.2, 7.0), (39.6, 8.8, 28.0, 4.6), (35.6, 10.6, 26.4, 4.0)):
        k = sym(tooth(x, y, z, h))
        teeth = k if teeth is None else teeth + k
    under = loft([(28.0, [(12.0, 15.4), (14.6, 18.8), (14.6, 45.0)]), (40.8, [(10.0, 16.0), (12.4, 21.6), (12.4, 45.0)]), (46.6, [(5.6, 27.4), (8.2, 29.4), (8.2, 45.0)])])
    t.add(teeth ^ under, 'accent')          # rooted in the jaw, never through its underside
    # brows, eyes, nostrils
    t.add(sym(hull((24.0, 11.0, 46.0), (25.0, 19.0, 45.0), (27.0, 18.0, 41.5), (39.0, 11.0, 46.5), (38.0, 7.0, 48.0), (25.0, 11.0, 51.5), (28.0, 17.5, 49.5), (38.0, 10.0, 49.5))), 'top')
    t.add(sym(hull((28.0, 13.0, 39.0), (36.0, 13.0, 41.0), (36.5, 11.0, 45.0), (28.0, 14.0, 45.0), (29.0, 17.9, 40.0), (35.0, 15.6, 42.0), (35.0, 14.6, 45.0), (29.0, 17.4, 44.4))), 'lamp')
    t.add(sym(sweep([((44.0, 4.6, 51.0), 2.4), ((41.0, 5.0, 53.2), 1.7)])), 'top')
    # horns: the big pair sweeps back over the cab, a small pair guards the cheeks
    t.add(sym(sweep([((24.0, 11.5, 47.0), 3.8), ((18.5, 14.0, 53.5), 3.1), ((13.0, 15.5, 60.5), 2.3), ((9.5, 15.0, 67.5), 1.5)])), 'accent')
    t.add(sym(sweep([((24.5, 15.4, 39.4), 2.8), ((20.5, 20.0, 41.5), 2.2), ((16.5, 22.0, 47.5), 1.5)])), 'accent')
    # spine plates from the crown to the tail
    for x, z, h, w in ((14.5, 45.0, 13.0, 9.0), (-14.0, 46.0, 14.0, 9.0), (-22.5, 44.0, 13.0, 8.5), (-30.5, 42.0, 11.0, 8.0)):
        t.add(plate([(x + w / 2, z - 2), (x - w / 2, z - 2), (x - w / 2 - 2.0, z + h * 0.45), (x - w / 2 - 2.6, z + h), (x - w / 2 - 0.4, z + h), (x + w / 2 - 2.0, z + h * 0.4)], 'y', 0.0, 1.7), 'accent')
    # tail
    t.add(sweep([((-36.0, 0, 33.0), 7.5), ((-42.5, 0, 41.0), 5.2), ((-46.5, 0, 50.0), 3.6), ((-47.5, 0, 57.0), 2.5)]), 'paint')
    t.add(plate([(-47.5, 53.5), (-52.5, 60.0), (-48.5, 69.0), (-47.0, 69.0), (-42.5, 60.0)], 'y', 0.0, 1.8), 'accent')
    # wings: a thick arm and three fingers with the membrane between them, swept up and back from the shoulders
    root, wrist = (2.0, 18.0, 37.0), (-6.0, 26.5, 60.0)
    tips = [(-19.0, 30.5, 66.5), (-31.0, 29.5, 59.0), (-35.0, 25.5, 48.0)]
    heel = (-24.0, 19.0, 37.0)
    web = None
    fan = [wrist] + tips
    for a, b in zip(fan[:-1], fan[1:]):
        dip = tuple(0.5 * (p + q) for p, q in zip(a, b)) if a is wrist else tuple(0.5 * (p + q) * 0.80 + 0.20 * r for p, q, r in zip(a, b, (-8.0, 19.5, 40.0)))
        for q in (M.batch_hull([ball(v, 1.35) for v in tri]) for tri in ((a, dip, (-8.0, 19.0, 38.0)), (dip, b, (-8.0, 19.0, 38.0)))):
            web = q if web is None else web + q
    web += M.batch_hull([ball(v, 1.35) for v in (tips[-1], heel, (-8.0, 19.0, 38.0))])
    t.add(sym(web), 'top')
    arm = sweep([(root, 3.2), (wrist, 2.3), ((-4.0, 27.5, 66.0), 1.5)])
    for tip in tips:
        arm += sweep([(root, 2.0), (wrist, 2.0), (tip, 1.6)]) if tip is tips[0] else sweep([((-6.0, 19.0, 38.0), 2.0), (tip, 1.6)])
    t.add(sym(arm), 'paint')
    # scales on the flanks and lapped belly plates between the wheels, shocks, tail lamps
    t.add(scales(t.base, (-19.0, 13.0), (30.5, 34.2, 37.6)), 'paint')
    for z0, z1 in ((16.0, 19.6), (19.6, 23.2)):
        y = lambda z, d=0.0: 12.0 + (z - 15.4) / UP + d
        t.add(sym(hull(*[(x, y(z0) - 1.5, z0) for x in (-7.0, 7.0)], *[(x, y(z0), z0) for x in (-7.0, 7.0)], *[(x, y(z1, 0.9), z1) for x in (-6.2, 6.2)],
                       *[(x, y(z1), z1 + 0.9) for x in (-6.2, 6.2)], *[(x, y(z1) - 2.5, z1 + 0.9) for x in (-6.2, 6.2)])), 'accent')
    t.add(shocks(29.5), 'trim')
    t.add(sym(hull((-40.0, 8.0, 30.0), (-40.0, 14.5, 31.0), (-40.0, 14.0, 36.5), (-40.0, 8.0, 37.5), (-45.4, 9.0, 33.4), (-44.6, 12.4, 33.8), (-44.6, 12.2, 35.6), (-45.4, 9.0, 36.0))), 'lamp')
    return t.build()
