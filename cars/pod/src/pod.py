"""Pod: a cyberpunk shuttle. Details on the 3DJ body shell; fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403
from cabin import *  # noqa: F401,F403


def see_through():
    """The open cabin: two benches face each other across a table with a data crystal, and four robots ride."""
    def interior(k):
        f = k.floor
        yield table(0.0, f, f + 6.0, 3.6)
        for face in (1, -1):
            for y in (4.8, -4.8):
                yield seat(-13.0 * face, y, f, face=face, back=8.6)
        yield bot(-12.4, 4.8, f + 1.8)
        yield bot(-12.4, -4.8, f + 1.8, scale=0.9, ears=True)
        yield bot(12.4, -4.8, f + 1.8, face=-1)
        yield parcel(18.0, 4.0, f, 4.0, 5.0, 4.0)
    top = 29.9
    return Cabin((-22.6, 22.6, 13.6), 32.1, 19.8,
                 [rect(7.92, 19.6, 22.3, top), rect(-5.18, -1.58, 22.3, top), rect(1.58, 5.18, 22.3, top), rect(-19.6, -7.92, 22.3, top)], interior)


def build(open_top=False):
    c = Car('pod', 94, 46, 5.4, [(28, 10), (-28, 10)])
    s = shell('pod')                                     # capsule, door module and cladding: pod-shell.3dj.js, built in 3DJ
    c.base, c.top, c.trim, c.clad = s['base'], s['top'], s['bumper'], s['cladding']
    c.clad_trim = True                                   # skirt and arch flares in the dark trim colour
    c.engrave('glass', 'y', [rect(11.0, 36.0, 31.2, 39.6), rect(-7.2, -2.2, 31.2, 39.6), rect(2.2, 7.2, 31.2, 39.6), rect(-36.0, -11.0, 31.2, 39.6)])   # glass band
    ring = [[(r * math.cos(a), 26.6 + r * math.sin(a)) for r, a in ((9.2, a0 - 0.27), (11.0, a0 - 0.29), (11.0, a0 + 0.29), (9.2, a0 + 0.27))]
            for a0 in np.linspace(0, 2 * math.pi, 8, endpoint=False)]
    c.raised('accent', 'x', ring, 1)                                             # a ring of light on each end: one colour
    c.raised('lamp', 'x', ring, -1)                                              # leads, the other follows
    c.engrave('glass', 'x', [circle(0, 26.6, 7.2, 20)], 1)                                     # round end windows
    c.engrave('glass', 'x', [circle(0, 26.6, 7.2, 20)], -1)
    c.raised('accent', 'y', [rect(-35.4, -11.6, 27.0, 28.4), rect(11.6, 35.4, 27.0, 28.4)], h=0.8)  # waist line
    # details: the parts from the shell
    for part, colour in (('sensors', 'trim'), ('steps', 'trim')):
        if not (open_top and part == 'sensors'):         # the corner sensors would stand in the clear roof
            c.detail(s[part], colour)
    lenses = [rect(sy * 11.6 - 1.9, sy * 11.6 + 1.9, 42.6, 45.8) for sy in (1, -1)]
    if not open_top:
        c.engrave('accent', 'x', lenses, 1, over=s['sensors'])
        c.engrave('lamp', 'x', lenses, -1, over=s['sensors'])
    c.mount = (0, 44.6)
    if open_top:
        c.cabin = see_through()
    return c.build('dish')
