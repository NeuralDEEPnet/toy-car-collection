"""Pebble: a cyberpunk microbus. Details on the 3DJ body shell; fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403
from cabin import *  # noqa: F401,F403


def see_through():
    """The open cabin: three rows of seats, a robot at the wheel, a robot dog beside it and crates in the back."""
    def interior(k):
        f, h = k.floor, k.half
        yield dash(19.0, 24.0, h, f, f + 5.0)
        yield steering_wheel(16.6, 4.6, f, f + 6.4)
        for x in (12.0, -1.5, -13.0):
            for y in (4.6, -4.6):
                yield seat(x, y, f, back=8.0)
        yield bot(12.6, 4.6, f + 1.8)
        yield bot(12.6, -4.6, f + 1.8, ears=True)
        yield bot(-0.9, -4.6, f + 1.8, scale=0.9)
        yield parcel(-19.5, 3.0, f, 6.0, 6.0, 5.0)
        yield parcel(-19.0, -4.5, f, 5.0, 5.0, 3.5)
    top = 32.2                                           # the clear roof sits where the pod and rails were
    return Cabin((-25.6, 25.6, 13.4), 34.4, 20.0,
                 [[(13.0, 24.3), (27.9, 24.3), (24.05, top), (13.0, top)], rect(-5.6, 10.08, 24.3, top), rect(-22.6, -8.64, 24.3, top)], interior)


def build(open_top=False):
    c = Car('pebble', 92, 44, 5.4, [(27, 10), (-27, 10)])
    s = shell('pebble')                                  # body, roof pod, cladding and bumpers: pebble-shell.3dj.js, built in 3DJ
    c.base, c.top, c.trim, c.clad = s['base'], s['pod'], s['bumper'], s['cladding']
    c.clad_trim = True                                   # armoured lower body: cladding and arch flares in the dark trim colour
    c.engrave('glass', 'x', [symq((17.4, 31.6), (15.2, 43.4))], 1)                           # visor windscreen
    c.engrave('glass', 'y', [[(38.6, 34.0), (34.6, 42.4), (16.0, 42.4), (16.0, 34.0)], rect(-10.0, 14.0, 34.0, 42.4), rect(-37.0, -12.0, 34.0, 42.4)])   # one glass band
    c.engrave('glass', 'x', [symq((15.4, 34.0), (14.2, 42.4))], -1)
    c.raised('accent', 'x', [rect(-17.2, 17.2, 22.2, 24.4)], 1)                             # light bar across the face
    c.engrave('glass', 'x', [symq((8.4, 15.8), (10.0, 19.4))], 1, d=1.0)                            # intake under it
    if open_top:                                         # no roof pod or rails: the whole roof is the clear plate
        c.top = None
    else:
        c.raised('accent', 'x', [symq((7.2, 49.4), (6.8, 50.6))], 1, h=0.8)                  # scanner strip on the roof pod
    c.raised('lamp', 'x', [rect(15.4, 17.8, 18.4, 30.6), rect(-17.8, -15.4, 18.4, 30.6)], -1)   # tall tail lamps
    c.raised('accent', 'x', [rect(-11.0, 11.0, 29.2, 30.8)], -1)
    c.raised('accent', 'y', [rect(-12.6, 12.6, 13.8, 15.2)], h=0.8)                         # light strip along the sill
    # details: the rail of the sliding door, engine slats, and the parts from the shell
    c.raised('trim', 'y', [rect(-36.0, -9.0, 28.4, 30.0)])
    c.raised('trim', 'x', [rect(-11.0, 11.0, z, z + 1.4) for z in (17.2, 21.0, 24.8)], -1)      # engine louvres: slats
    for part, colour in (('mirrors', 'trim'), ('handles', 'trim'), ('rails', 'top'), ('overriders', 'trim'), ('steps', 'trim')):
        if not (open_top and part == 'rails'):
            c.detail(s[part], colour)
    c.engrave('accent', 'x', [rect(sy * 21.6 - 1.4, sy * 21.6 + 1.4, 30.4, 32.8) for sy in (1, -1)], 1, over=s['mirrors'])      # camera lenses
    c.raised('accent', 'x', [circle(sy * 12.3, 15.4, 0.9, 8) for sy in (1, -1)], 1, h=0.8, over=s['overriders'])                     # fog lamps
    c.mount = (-14, 51.3)
    if open_top:
        c.mount = (-14, 47.8)
        c.cabin = see_through()
    c.arch = 'suv'
    return c.build('turbo')
