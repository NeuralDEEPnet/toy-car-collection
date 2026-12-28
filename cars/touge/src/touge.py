"""Touge: an eighties rear-drive hatch coupe. Details on the 3DJ body shell; fit values come from shared/garage.py.
The shell (touge-shell.3dj.js, built in 3DJ CAD) is a long flat bonnet, a low glasshouse with a fast hatch, pop-up
lamps standing on the nose and a dark lower half. This file adds the glass, the lamps and the wheels."""
from garage import *  # noqa: F401,F403
from cabin import *  # noqa: F401,F403

ZB = 5.4
ROOF = 34.2


def see_through():
    """The open cabin of a right-hand-drive hatch: a helmeted driver, a passenger seat and a parcel on the back shelf."""
    def interior(k):
        f, h = k.floor, k.half
        yield dash(3.4, 6.0, h, f, f + 2.8)
        yield steering_wheel(2.8, -4.6, f, f + 4.2, 2.2)
        for y in (-4.6, 4.6):
            yield seat(-0.6, y, f, back=5.0, cushion=1.4)
        yield bot(0.1, -4.6, f + 1.4, scale=0.92)
        yield parcel(-11.6, 3.0, f, 4.0, 7.0, 3.0)
    return Cabin(12.2, (-22.0, 7.4), 16.6, 23.15, [-19.0, -14.5, -9.0, -4.5, 0.0, 4.5], 5.6, interior, rows=5.5)

def build(open_top=False):
    c = Car('touge', 101, 44, ZB, [(30.5, 9), (-27.5, 9)])
    sh = shell('touge')
    c.base = sh['base'] + sh['cabin']
    c.adds.append(sh['pods'])
    c.top = sh['bumper']                                 # bumpers and the lower half show in the dark 'top' colour
    c.clad, c.clad_top = sh['band'], True
    c.fine = True
    # side glass: the door window, a slim pillar, and a quarter window whose rear edge runs with the hatch
    c.engrave('glass', 'y', [[(14.4, 25.6), (6.0, 32.4), (-6.6, 32.4), (-6.6, 25.6)],
                             [(-9.0, 25.6), (-9.0, 32.4), (-19.8, 32.4), (-32.6, 27.2), (-34.0, 25.6)]])
    c.engrave('glass', 'z', lean_z([(17.4, 16.6, 24.2), (8.2, 14.2, 31.7), (8.2, -14.2, 31.7), (17.4, -16.6, 24.2)], 32), 32)         # windscreen
    c.engrave('glass', 'z', lean_z([(-21.6, 13.6, 32.7), (-39.6, 15.4, 25.6), (-39.6, -15.4, 25.6), (-21.6, -13.6, 32.7)], -20), -20)  # hatch glass
    # nose: a slim grille between amber corner lamps, lenses on the raised pods, fog lamps in the bumper
    c.engrave('glass', 'x', [rect(-12.2, 12.2, 15.4, 17.6)], 1)
    c.raised('accent', 'x', [rect(14.0, 19.0, 15.6, 17.4), rect(-19.0, -14.0, 15.6, 17.4)], 1)
    c.engrave('glass', 'x', [rect(10.0, 18.4, 21.0, 24.2), rect(-18.4, -10.0, 21.0, 24.2)], 1)
    c.raised('accent', 'x', [rect(9.0, 13.6, 9.4, 11.2), rect(-13.6, -9.0, 9.4, 11.2)], 1)
    # tail: wide red and amber lamps, either side of a dark centre panel that carries the number plate
    c.raised('lamp', 'x', [rect(8.0, 13.6, 17.8, 21.4), rect(-13.6, -8.0, 17.8, 21.4)], -1)
    c.raised('accent', 'x', [rect(14.8, 18.4, 17.8, 21.4), rect(-18.4, -14.8, 17.8, 21.4)], -1)
    c.engrave('glass', 'x', [rect(-6.2, 6.2, 16.8, 21.8)], -1)
    # details: the parts from the shell
    for part, colour in (('mirrors', 'top'), ('handles', 'top'), ('spoiler', 'paint'), ('lip', 'top'), ('tips', 'trim'), ('plates', 'paint')):
        c.detail(sh[part], colour)
    c.engrave('glass', 'x', [circle(-10.4, 7.14, 1.2, 12), circle(-14.8, 7.14, 1.2, 12)], -1, over=sh['tips'])   # exhaust bores
    # period details: louvres over the hatch glass, a pair of wipers, and a round driving lamp beside each fog lamp
    c.raised('trim', 'z', [rect(x - 0.9, x + 0.9, -13.0, 13.0) for x in (-25.0, -29.5, -34.0)], -20, h=0.9)
    c.raised('trim', 'z', [[(11.6, -11.0), (13.1, -11.4), (15.6, -1.4), (14.2, -1.0)], [(11.6, 0.6), (13.1, 0.2), (15.6, 10.2), (14.2, 10.6)]], 32, h=0.5)
    c.raised('accent', 'x', [circle(s * 6.2, 10.3, 1.7, 14) for s in (1, -1)], 1, h=1.0)
    c.arch_roof = 'basket'
    c.mount = (-7.0, ROOF)
    if open_top:
        c.cabin = see_through()
    c.build('six')
    c.body = drop_slivers(c.body)
    for shell_ in tm(c.body).split(only_watertight=False):   # in the open cabin a thin sealed pocket is left under one louvre
        if shell_.volume < 0:                                # a shell turned inside out is a void: fill it
            lo, hi = shell_.bounds
            c.body += box(lo[0] - 0.01, hi[0] + 0.01, lo[1] - 0.01, hi[1] + 0.01, lo[2] - 0.01, hi[2] + 0.01)
    return c
